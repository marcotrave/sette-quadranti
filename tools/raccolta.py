#!/usr/bin/env python3
"""Mostra la raccolta notturna dei feed (raccolta/ultime36h.json) per le aree richieste.

Uso:
  python3 tools/raccolta.py africa latam            # voci delle ultime 36 ore per area, più recenti prima
  python3 tools/raccolta.py --trasversali           # agenzie e testate internazionali (BBC, DW, France 24, ...)
  python3 tools/raccolta.py --stato                 # quando è stata generata e quali feed non funzionano
  python3 tools/raccolta.py --analisi mena africa   # solo centri e riviste di analisi, ultimi 10 giorni (14 latam)
NON aprire i link della raccolta con WebFetch: nelle sessioni senza nessuno presente vengono rifiutati.
Per leggere l'articolo cercane il titolo con WebSearch e apri il link dei risultati. Eccezione: la sessione delle
letture li apre con mcp__Parallel_Search__web_fetch (istruzioni/comuni.md, decisione di Marco del 31/12). Un link della raccolta si può
citare senza aprirlo solo alle condizioni di istruzioni/notizie.md ("Citare dalla raccolta").
Le voci senza data vanno verificate."""
import json, os, sys
from datetime import datetime, timezone

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raccolta')


def main(a):
    p = os.path.join(RADICE, 'analisi.json' if '--analisi' in a else 'ultime36h.json')
    if not os.path.exists(p):
        print('Raccolta assente: procedi solo con la ricerca e annotalo nella nota.'); return
    r = json.load(open(p, encoding='utf-8'))
    gen = datetime.fromisoformat(r['generato'])
    ore = (datetime.now(timezone.utc) - gen).total_seconds() / 3600
    print(f"Raccolta generata {r['generato']} ({ore:.1f} ore fa){' — VECCHIA: integra con la ricerca' if ore > 12 else ''}")
    if '--stato' in a:
        print(open(os.path.join(RADICE, 'rapporto.md'), encoding='utf-8').read()); return
    aree = ['trasversale'] if '--trasversali' in a else [x for x in a if not x.startswith('--')]
    for area in aree:
        voci = sorted((v for v in r['voci'] if v['area'] == area), key=lambda v: v['data'] or '', reverse=True)
        print(f'\n=== {area.upper()} === {len(voci)} voci')
        for v in voci:
            d = (v['data'] or 'senza data')[:16].replace('T', ' ')
            print(f"- [{d}] {v['testata']}: {v['titolo']}\n    {v['link']}")


if __name__ == '__main__':
    main(sys.argv[1:])
