#!/usr/bin/env python3
"""Salva, aggiorna o cancella documenti nei file di dati di Sette quadranti.

I dati stanno in dati/<collezione>.json: un array di documenti, ognuno con un campo "id".
Collezioni: editoriali, notizie, sommari, evidenza, letture. Lo stato sta in dati/stato.json (oggetto).

Uso:
  python3 tools/salva.py notizie 2026-11-30_europa doc.json        # scrive (sostituisce) il documento
  python3 tools/salva.py editoriali 2026-11-30 doc.json --unisci     # unisce i campi dati a quelli esistenti
  python3 tools/salva.py notizie 2026-08-01_africa --cancella        # cancella il documento
  python3 tools/salva.py stato - --unisci < campi.json               # aggiorna lo stato (solo i campi dati)
  python3 tools/salva.py --controlla                                 # verifica tutti i file
Il file del documento può essere "-" per leggere da stdin.
"""
import json, re, sys, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati')
COLL = ('editoriali', 'notizie', 'sommari', 'evidenza', 'letture')
AREE = {'europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale'}
NATURE = {'fatto', 'valutazione', 'voce-ufficiale'}
DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def percorso(c):
    return os.path.join(BASE, c + '.json')


def carica(c):
    p = percorso(c)
    if not os.path.exists(p):
        return {} if c == 'stato' else []
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def scrivi(c, dati):
    if c != 'stato':
        chiave = 'dal' if c == 'sommari' else ('aperta' if c == 'evidenza' else 'data')
        dati.sort(key=lambda d: (str(d.get(chiave, '')), d['id']), reverse=True)
    tmp = percorso(c) + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(dati, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, percorso(c))


def fonti_ok(fonti, dove, err):
    if not isinstance(fonti, list):
        err.append(f'{dove}: fonti deve essere una lista')
        return
    for f in fonti:
        if not isinstance(f, dict) or not f.get('nome'):
            err.append(f'{dove}: fonte senza nome')
        u = (f or {}).get('url')
        if u and not str(u).startswith(('http://', 'https://')):
            err.append(f'{dove}: url non valido {u}')


def controlla_doc(c, d):
    err = []
    i = d.get('id', '?')
    if c == 'notizie':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        if i != f"{d.get('data')}_{d.get('area')}": err.append(f'{i}: id deve essere data_area')
        for k, v in enumerate(d.get('voci') or []):
            if not v.get('titolo'): err.append(f'{i} voce {k}: titolo mancante')
            if v.get('natura') not in NATURE: err.append(f'{i} voce {k}: natura non valida')
            fonti_ok(v.get('fonti', []), f'{i} voce {k}', err)
        if not d.get('voci'): err.append(f'{i}: nessuna voce')
    elif c == 'editoriali':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if i != d.get('data'): err.append(f'{i}: id deve essere la data')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        for k in ('titolo', 'testo'):
            if not d.get(k): err.append(f'{i}: {k} mancante')
        fonti_ok(d.get('fonti', []), i, err)
        nf = {int(f.get('n', k + 1)) for k, f in enumerate(d.get('fonti') or [])}
        for n in set(int(x) for x in re.findall(r'\[(\d{1,2})\]', d.get('testo', ''))):
            if n not in nf: err.append(f'{i}: rimando [{n}] senza fonte')
        car = d.get('carta')
        if car:
            for k in ('paesi', 'secondari'):
                for p in car.get(k, []):
                    if not (re.match(r'^\d{3}$', str(p)) or str(p) in ('Kosovo', 'Somaliland', 'N. Cyprus')):
                        err.append(f'{i}: codice paese non valido {p}')
    elif c == 'letture':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        if i != f"{d.get('data')}_{d.get('area')}": err.append(f'{i}: id deve essere data_area')
        if not d.get('titolo'): err.append(f'{i}: titolo mancante')
        t = d.get('testo') or ''
        n = len(t.split())
        if n < 60 or n > 160: err.append(f'{i}: testo di {n} parole (servono 60-160)')
        f = d.get('fonte') or {}
        for k in ('nome', 'prospettiva', 'lingua', 'url'):
            if not f.get(k): err.append(f'{i}: fonte.{k} mancante')
        if f.get('url') and not str(f['url']).startswith(('http://', 'https://')): err.append(f'{i}: url non valido')
        if f.get('data') and not DATA.match(str(f['data'])): err.append(f'{i}: fonte.data deve essere AAAA-MM-GG')
    elif c == 'sommari':
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        for k in ('dal', 'al'):
            if not DATA.match(str(d.get(k, ''))): err.append(f'{i}: {k} mancante')
    elif c == 'evidenza':
        if not d.get('titolo'): err.append(f'{i}: titolo mancante')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
    return err


def controlla_tutto():
    err = []
    for c in COLL:
        ids = set()
        for d in carica(c):
            if d.get('id') in ids: err.append(f'{c}: id doppio {d.get("id")}')
            ids.add(d.get('id'))
            err += [f'{c}/{e}' for e in controlla_doc(c, d)]
    st = carica('stato')
    if not isinstance(st, dict): err.append('stato: deve essere un oggetto')
    return err


def main(a):
    if a[:1] == ['--controlla']:
        e = controlla_tutto()
        print('\n'.join(e) if e else 'Tutto in ordine.')
        sys.exit(1 if e else 0)
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    c, ident, resto = a[0], a[1], a[2:]
    if c not in COLL + ('stato',):
        sys.exit(f'Collezione sconosciuta: {c}')
    if '--cancella' in resto:
        if c == 'stato': sys.exit('Lo stato non si cancella')
        dati = [d for d in carica(c) if d.get('id') != ident]
        scrivi(c, dati); print(f'Cancellato {c}/{ident}'); return
    fonte = next((x for x in resto if not x.startswith('--')), ident if c == 'stato' else '-')
    testo = sys.stdin.read() if fonte == '-' else open(fonte, encoding='utf-8').read()
    doc = json.loads(testo)
    unisci = '--unisci' in resto
    if c == 'stato':
        st = carica('stato')
        st = {**st, **doc} if unisci else doc
        scrivi('stato', st); print('Stato aggiornato.'); return
    dati = carica(c)
    vecchio = next((d for d in dati if d.get('id') == ident), None)
    if unisci and vecchio:
        doc = {**vecchio, **doc}
    doc['id'] = ident
    e = controlla_doc(c, doc)
    if e:
        sys.exit('Documento NON salvato:\n' + '\n'.join(e))
    dati = [d for d in dati if d.get('id') != ident] + [doc]
    scrivi(c, dati)
    print(f'Salvato {c}/{ident}')


if __name__ == '__main__':
    main(sys.argv[1:])
