#!/usr/bin/env python3
"""Cruscotto di Sette quadranti: misura ogni giorno il lavoro delle sessioni, per decidere i cambiamenti sui numeri.

Uso: python3 tools/metriche.py
Gira ogni mattina nella verifica quotidiana su GitHub. Scrive:
  controlli/metriche.json   un record per giorno
  controlli/metriche.md     tabella degli ultimi 14 giorni e confronto tra le ultime due settimane
I numeri tratti dai dati pubblicati si ricalcolano per tutti i giorni. Quelli tratti dalle note di stato (ricerche
usate) esistono solo per il giorno in cui la verifica gira, perché le note si sovrascrivono ogni giorno.
Come si usa: prima di cambiare una regola si guarda la media della settimana; dopo il cambiamento si confronta con la
settimana successiva, e la modifica resta solo se i numeri migliorano. Mai giudicare da una sola mattina.
"""
import json, os, re, sys
from collections import defaultdict
from datetime import date, timedelta
from zoneinfo import ZoneInfo
from datetime import datetime

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(RADICE, 'tools'))
from salva import carica  # noqa: E402
from conta_fonti import PRIMARIE, testata  # noqa: E402

AREE = ['europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale']
FRAGILI = ['africa', 'latam', 'mena', 'indopacifico']
TRASVERSALI = re.compile(r'^(Reuters|AP|Associated Press|AFP|Agence France|BBC|DW|Deutsche Welle|France ?24|RFI|Euronews|ANSA|'
                         r'Guardian|Il Post|ISPI|CNN|Al Jazeera|Bloomberg|Politico|Axios|NPR|Sky News)', re.I)
ELENCO = open(os.path.join(RADICE, 'istruzioni', 'fonti.md'), encoding='utf-8').read().lower()


ALTRI_NOMI = re.compile(r'^(deutsche welle|bbc|council on foreign relations|associated press|agence france)', re.I)


def in_elenco(nome):
    t = testata(nome).lower()
    if ALTRI_NOMI.search(t):  # nell'elenco con la sigla o con il nome della rete: DW, BBC, CFR, AP, AFP
        return True
    return bool(t) and (t in ELENCO or t.split(' ')[0] in ELENCO and len(t.split(' ')[0]) > 4)


def tipo(f):
    nome = str(f.get('nome', ''))
    if PRIMARIE.search(nome):
        return 'primaria'
    if TRASVERSALI.search(testata(nome)):
        return 'trasversale'
    return 'regionale'


def pct(a, b):
    return round(100 * a / b) if b else None


def giorno(d, notizie, editoriali, letture):
    r = {'data': d}
    nw = [x for x in notizie if x.get('data') == d]
    voci = [(x['area'], v) for x in nw for v in x.get('voci', [])]
    fonti = [(a, f) for a, v in voci for f in v.get('fonti', [])]
    r['aree'] = len({x['area'] for x in nw})
    r['voci'] = len(voci)
    r['voci_per_area'] = {a: sum(1 for b, _ in voci if b == a) for a in AREE}
    r['aree_una_voce'] = sum(1 for a in AREE if r['voci_per_area'][a] <= 1)
    r['voci_2_fonti_pct'] = pct(sum(1 for _, v in voci if len(v.get('fonti', [])) >= 2), len(voci))
    feed = lambda f: 'dal feed' in str(f.get('nome', '')).lower()
    r['fonti_feed_pct'] = pct(sum(1 for _, f in fonti if feed(f)), len(fonti))
    r['voci_solo_feed_pct'] = pct(sum(1 for _, v in voci if v.get('fonti') and all(feed(f) for f in v['fonti'])), len(voci))
    tipi = [tipo(f) for _, f in fonti]
    r['fonti'] = len(fonti)
    for t in ('primaria', 'trasversale', 'regionale'):
        r[f'fonti_{t}_pct'] = pct(tipi.count(t), len(tipi))
    frag = [tipo(f) for a, f in fonti if a in FRAGILI]
    r['fragili_regionali_pct'] = pct(frag.count('regionale'), len(frag))
    non_prim = [f for _, f in fonti if tipo(f) != 'primaria']
    r['fonti_fuori_elenco_pct'] = pct(sum(1 for f in non_prim if not in_elenco(f.get('nome', ''))), len(non_prim))
    ed = next((e for e in editoriali if e.get('data') == d), None)
    r['editoriale'] = bool(ed)
    if ed:
        r['ed_parole'] = len(str(ed.get('testo', '')).split())
        r['ed_fonti'] = len(ed.get('fonti', []))
    le = [x for x in letture if x.get('data') == d]
    r['letture'] = len(le)
    r['letture_non_inglese'] = sum(1 for x in le if 'ingl' not in str((x.get('fonte') or {}).get('lingua', '')).lower())
    r['letture_fuori_elenco'] = sum(1 for x in le if not in_elenco((x.get('fonte') or {}).get('nome', '')))
    return r


def ricerche_da_nota(testo):
    # la prima cifra dichiarata: "Ricerche web 78 in tutto", "Ricerche: 53", "11 ricerche web"
    m = re.search(r'[Rr]icerche(?: web)?(?: usate)?:?\s*(\d+)|(\d+)\s+ricerche', str(testo or ''))
    return int(m.group(1) or m.group(2)) if m else None


def main():
    oggi = datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
    p = os.path.join(RADICE, 'controlli', 'metriche.json')
    vecchi = {r['data']: r for r in (json.load(open(p, encoding='utf-8')) if os.path.exists(p) else [])}
    notizie, editoriali, letture = carica('notizie'), carica('editoriali'), carica('letture')
    date_ = sorted({x['data'] for x in notizie} | {x['data'] for x in editoriali} | {x['data'] for x in letture})
    pv = os.path.join(RADICE, 'controlli', 'valutazioni.json')
    valut = {v['data']: v for v in (json.load(open(pv, encoding='utf-8')) if os.path.exists(pv) else [])}
    st = carica('stato')
    out = []
    for d in date_:
        r = giorno(d, notizie, editoriali, letture)
        for k in ('ricerche_notizie', 'ricerche_editoriale', 'ricerche_letture'):
            if k in vecchi.get(d, {}):
                r[k] = vecchi[d][k]
        if d == oggi and str(st.get('ultimoAggiornamento', '')).startswith(oggi):
            r['ricerche_notizie'] = ricerche_da_nota(st.get('notaNotizie'))
            r['ricerche_editoriale'] = ricerche_da_nota(st.get('notaEditoriale'))
            r['ricerche_letture'] = ricerche_da_nota(st.get('notaLetture'))
        if d in valut:
            r['ed_voto'] = valut[d].get('media')
        out.append(r)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    col = [('data', 'giorno'), ('voci', 'voci'), ('aree_una_voce', 'aree ≤1 voce'), ('voci_2_fonti_pct', '% voci con 2 fonti'),
           ('fragili_regionali_pct', '% fonti regionali (aree fragili)'), ('fonti_trasversale_pct', '% agenzie/trasversali'),
           ('fonti_fuori_elenco_pct', '% fuori elenco'), ('fonti_feed_pct', '% fonti dal feed'),
           ('voci_solo_feed_pct', '% voci solo dal feed'), ('ricerche_notizie', 'ricerche notizie'),
           ('ed_fonti', 'fonti ed.'), ('ed_voto', 'voto ed.'), ('letture', 'letture'), ('letture_non_inglese', 'letture non in inglese')]
    righe = ['# Cruscotto di Sette quadranti', '',
             'Si aggiorna ogni mattina. Prima di cambiare una regola si guarda la media della settimana; dopo, si confronta '
             'con la settimana successiva. Una sola mattina non dice niente.', '',
             '| ' + ' | '.join(c[1] for c in col) + ' |', '|' + '---|' * len(col)]
    for r in out[-14:][::-1]:
        righe.append('| ' + ' | '.join('' if r.get(k) is None else str(r.get(k)) for k, _ in col) + ' |')

    def media(rs, k):
        v = [r[k] for r in rs if isinstance(r.get(k), (int, float))]
        return round(sum(v) / len(v), 1) if v else None
    ultima, prima = out[-7:], out[-14:-7]
    righe += ['', '## Ultimi 7 giorni rispetto ai 7 precedenti', '', '| misura | 7 precedenti | ultimi 7 |', '|---|---|---|']
    for k, nome in col[1:]:
        righe.append(f'| {nome} | {media(prima, k) if prima else ""} | {media(ultima, k)} |')
    open(os.path.join(RADICE, 'controlli', 'metriche.md'), 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
    print('\n'.join(righe[-16:]))


if __name__ == '__main__':
    main()
