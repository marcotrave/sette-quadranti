#!/usr/bin/env python3
"""Verifica quotidiana di Sette quadranti (gira su GitHub Actions alle 9, ora di Roma).

Controlla che oggi ci siano notizie, editoriale e letture, che i file siano integri e che la raccolta dei feed sia
recente. Scrive il resoconto su stdout e nel riepilogo del workflow.
Esce con 1 se c'è un problema serio: il workflow apre allora una segnalazione (issue) che arriva a Marco per email.
Uso: python3 tools/verifica.py [AAAA-MM-GG]   (data facoltativa, per prove)
"""
import json, os, subprocess, sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(RADICE, 'tools'))
from salva import carica  # noqa: E402

AREE = ['europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale']
ROTAZIONE = {6: 'globale', 0: 'europa', 1: 'mena', 2: 'indopacifico', 3: 'nordamerica', 4: 'latam', 5: 'africa'}  # weekday()


def main(a):
    adesso = datetime.now(ZoneInfo('Europe/Rome'))
    oggi = a[0] if a else adesso.date().isoformat()
    turno = ROTAZIONE[datetime.fromisoformat(oggi).weekday()]
    gravi, avvisi, ok = [], [], []

    r = subprocess.run([sys.executable, os.path.join(RADICE, 'tools', 'salva.py'), '--controlla'], capture_output=True, text=True)
    (ok if r.returncode == 0 else gravi).append('Integrità dei file: ' + ('in ordine' if r.returncode == 0 else 'ERRORI\n' + r.stdout[-1500:]))

    nw = [d for d in carica('notizie') if d.get('data') == oggi]
    aree = sorted({d['area'] for d in nw})
    mancano = [x for x in AREE if x not in aree]
    msg = f'Notizie di oggi: {len(aree)} aree su 7, {sum(len(d.get("voci", [])) for d in nw)} voci'
    if len(aree) < 5:
        gravi.append(msg + f' (mancano: {", ".join(mancano)})')
    elif mancano:
        avvisi.append(msg + f' (mancano: {", ".join(mancano)}; un\'area vuota può essere una scelta, vedi la nota di stato)')
    else:
        ok.append(msg)

    ed = [e for e in carica('editoriali') if e.get('data') == oggi]
    if not ed and datetime.fromisoformat(oggi).weekday() == 6 and oggi >= '2027-01-10':
        # Quadro generale (istruzioni/quadro.md): esce solo con l'approvazione di Marco, anche alle 12:31 o per niente
        try: q = json.load(open(os.path.join(RADICE, 'controlli', 'quadro.json'), encoding='utf-8'))
        except (OSError, ValueError): q = {}
        stato = q.get('stato', 'assente') if q.get('domenica') == oggi else 'bozza assente'
        (avvisi if stato in ('da leggere', 'scritta') else gravi).append(f'Quadro generale di oggi non pubblicato (stato: {stato})')
    elif not ed:
        gravi.append(f'Editoriale di oggi assente (area di turno: {turno})')
    elif ed[0].get('area') != turno:
        avvisi.append(f'Editoriale di oggi sull\'area {ed[0].get("area")}, ma il turno era {turno}')
    else:
        ok.append(f'Editoriale di oggi: «{ed[0].get("titolo", "")}»')

    le = [x for x in carica('letture') if x.get('data') == oggi]
    (gravi if len(le) < 2 else avvisi if len(le) != 4 else ok).append(f'Letture di oggi: {len(le)} su 4')

    st = carica('stato')
    ua = str(st.get('ultimoAggiornamento', ''))
    (ok if ua.startswith(oggi) else gravi).append(f'Ultimo aggiornamento dello stato: {ua or "assente"}')

    pr = os.path.join(RADICE, 'raccolta', 'ultime36h.json')
    if os.path.exists(pr):
        gen = datetime.fromisoformat(json.load(open(pr, encoding='utf-8'))['generato'])
        ore = (datetime.now(timezone.utc) - gen).total_seconds() / 3600
        (ok if ore < 12 else avvisi).append(f'Raccolta dei feed: generata {ore:.0f} ore fa')
    else:
        avvisi.append('Raccolta dei feed assente')

    righe = [f'# Verifica di Sette quadranti — {oggi}', '']
    if gravi:
        righe += ['## Problemi', ''] + [f'- {x}' for x in gravi] + ['']
    if avvisi:
        righe += ['## Da guardare', ''] + [f'- {x}' for x in avvisi] + ['']
    righe += ['## In ordine', ''] + [f'- {x}' for x in ok] + ['', 'Sito: https://settequadranti.it/']
    testo = '\n'.join(righe)
    print(testo)
    out = os.environ.get('GITHUB_STEP_SUMMARY')
    if out:
        open(out, 'a', encoding='utf-8').write(testo + '\n')
    return 1 if gravi else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
