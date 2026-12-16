#!/usr/bin/env python3
"""Ordina per importanza le notizie di una giornata (criterio in istruzioni/notizie.md, "Importanza").

  python3 tools/classifica.py [AAAA-MM-GG]                 # elenco numerato delle voci del giorno (predefinito: oggi)
  python3 tools/classifica.py [AAAA-MM-GG] --ordine 7,2,15,…  # salva la classifica: TUTTI i numeri dell'elenco, dalla più importante
  python3 tools/classifica.py --aree [giorni]              # quante volte ogni area è nelle prime sei (predefinito: 7 giorni)
"""
import sys, os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from salva import carica, scrivi, controlla_doc, AREE, DATA

PRIME = 6


def main(a):
    tutte = carica('notizie')
    if a[:1] == ['--aree']:
        n = int(a[1]) if len(a) > 1 else 7
        giorni = sorted({d['data'] for d in tutte if any(v.get('importanza') for v in d.get('voci', []))}, reverse=True)[:n]
        conto = {x: 0 for x in sorted(AREE)}
        for d in tutte:
            if d['data'] in giorni:
                conto[d['area']] += sum(1 for v in d.get('voci', []) if 0 < (v.get('importanza') or 99) <= PRIME)
        print(f'Voci tra le prime {PRIME}, {len(giorni)} giorni con classifica:')
        for x, k in sorted(conto.items(), key=lambda t: -t[1]): print(f'  {x}: {k}')
        return
    giorno = a.pop(0) if a and DATA.match(a[0]) else datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
    docs = sorted((d for d in tutte if d.get('data') == giorno), key=lambda d: d['area'])
    voci = [(d, v) for d in docs for v in d.get('voci', [])]
    if not voci: sys.exit(f'Nessuna notizia del {giorno}')
    if a[:1] != ['--ordine']:
        for i, (d, v) in enumerate(voci, 1):
            print(f"{i}. [{d['area']}, {v.get('natura')}, {v.get('quando', 'senza giorno')}, importanza {v.get('importanza', '-')}] {v['titolo']}")
        return
    ordine = [int(x) for x in ' '.join(a[1:]).replace(',', ' ').split()]
    if sorted(ordine) != list(range(1, len(voci) + 1)):
        manca = sorted(set(range(1, len(voci) + 1)) - set(ordine))
        sys.exit(f'Classifica NON salvata: servono tutti i numeri da 1 a {len(voci)}, una volta sola (mancano: {manca})')
    for posto, n in enumerate(ordine, 1): voci[n - 1][1]['importanza'] = posto
    err = [e for d in docs for e in controlla_doc('notizie', d)]
    if err: sys.exit('Classifica NON salvata:\n' + '\n'.join(err))
    scrivi('notizie', tutte)
    print(f'Classifica del {giorno} salvata. Prime {PRIME}:')
    for posto, n in enumerate(ordine[:PRIME], 1): print(f"  {posto}. [{voci[n-1][0]['area']}] {voci[n-1][1]['titolo']}")


if __name__ == '__main__':
    main(sys.argv[1:])
