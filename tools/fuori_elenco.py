#!/usr/bin/env python3
"""Quante fonti delle notizie di un giorno sono fuori dall'elenco di istruzioni/fonti.md (tetto: un terzo).

Uso: python3 tools/fuori_elenco.py [AAAA-MM-GG]     predefinito: oggi, ora di Roma
Stesso calcolo della colonna "% fuori elenco" del cruscotto (le fonti primarie non contano). Non modifica nulla.
"""
import sys
from datetime import datetime
from zoneinfo import ZoneInfo
from metriche import AREE, in_elenco, tipo
from salva import carica

d = sys.argv[1] if len(sys.argv) > 1 else datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
tot = fuori = 0
for a in AREE:
    nomi = [f.get('nome', '') for x in carica('notizie') if x.get('data') == d and x.get('area') == a
            for v in x.get('voci', []) for f in v.get('fonti', []) if tipo(f) != 'primaria']
    f = [n for n in nomi if not in_elenco(n)]
    tot, fuori = tot + len(nomi), fuori + len(f)
    if nomi:
        print(f'{a}: {len(f)} su {len(nomi)}' + (' | ' + '; '.join(f) if f else ''))
if not tot:
    print(f'{d}: nessuna notizia.')
else:
    print(f'TOTALE {d}: {fuori} su {tot} ({round(100 * fuori / tot)}%) — ' +
          ('OLTRE IL TETTO di un terzo' if fuori * 3 > tot else 'entro il tetto di un terzo'))
