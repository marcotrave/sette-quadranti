#!/usr/bin/env python3
"""Pluralità delle testate (regola del terzo, decisa da Marco).

Uso:
  python3 tools/conta_fonti.py              # tutte le aree, ultimi 7 giorni
  python3 tools/conta_fonti.py africa       # una sola area
Conta le testate citate nelle notizie degli ultimi 7 giorni per area, escluse le fonti primarie
(governi, ONU, UA, corti, istituzioni), e segnala con >>> quelle sopra un terzo del totale:
per quelle testate oggi cerca conferme o alternative altrove.
"""
import json, os, re, sys
from collections import Counter
from datetime import date, timedelta

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati')
AREE = ['europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale']
PRIMARIE = re.compile(r'\b(ONU|UN News|Nazioni Unite|United Nations|Consiglio di sicurezza|Security Council|UNHCR|OCHA|'
                      r'Unione africana|African Union|AU |peaceau|ECOWAS|CEDEAO|IGAD|Commissione europea|Consiglio (UE|europeo)|'
                      r'European Commission|NATO|Casa Bianca|White House|State Department|Dipartimento di Stato|Congress|'
                      r'Federal Register|Corte|Court|ICJ|CIG|CPI|ICC|ministero|ministry|governo|government|presidenza|'
                      r'presidency|kremlin|MID|MOFA|IAEA|AIEA|WTO|OMC|FMI|IMF|World Bank|Banca mondiale|OSCE|ASEAN|'
                      r'missione permanente|permanent mission|parlamento|parliament)\b', re.I)


def testata(nome):
    # "Radio Okapi (via AllAfrica)" -> "Radio Okapi"; "The National (Abu Dhabi, filogovernativo)" -> "The National"
    n = re.sub(r'\s*\(.*?\)\s*', ' ', str(nome))
    n = re.split(r'\s*[,–—|]\s*|\s+-\s+', n)[0].strip()
    n = re.sub(r'^(The|La|Le|El|Il)\s+', '', n)
    n = re.sub(r'\s+(News|Online|English)$', '', n)
    return n


def main(aree):
    limite = (date.today() - timedelta(days=7)).isoformat()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from salva import carica
    notizie = carica('notizie')
    for a in aree:
        c = Counter()
        for d in notizie:
            if d.get('area') != a or d.get('data', '') < limite:
                continue
            for v in d.get('voci', []):
                for f in v.get('fonti', []):
                    n = testata(f.get('nome', ''))
                    if n and not PRIMARIE.search(f.get('nome', '')):
                        c[n] += 1
        tot = sum(c.values())
        print(f'=== {a.upper()} === {tot} citazioni non primarie negli ultimi 7 giorni')
        for n, k in c.most_common(8):
            segno = '>>>' if tot and k * 3 > tot else '   '
            print(f'  {segno} {n}: {k} ({k * 100 // max(tot, 1)}%)')
        if any(k * 3 > tot for k in c.values()):
            print('  >>> = sopra un terzo: oggi cerca conferme o alternative su altre testate')
        print()


if __name__ == '__main__':
    scelte = [a for a in sys.argv[1:] if a in AREE] or AREE
    main(scelte)
