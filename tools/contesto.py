#!/usr/bin/env python3
"""Contesto per le sessioni di Sette quadranti: che cosa è già uscito.

Uso:
  python3 tools/contesto.py                 # tutte le aree
  python3 tools/contesto.py africa latam    # solo alcune aree
Stampa, per area: i titoli delle notizie degli ultimi 7 giorni (per evitare doppioni),
gli ultimi 3 editoriali sull'area, le ultime letture e le crisi in evidenza attive con l'ultima voce.
"""
import json, os, sys
from datetime import date, timedelta

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati')
AREE = ['europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale']


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from salva import carica  # unico punto che conosce la struttura dei file (anche quelli mensili)


def main(aree):
    oggi = date.today()
    limite = (oggi - timedelta(days=7)).isoformat()
    notizie = carica('notizie'); editoriali = carica('editoriali')
    letture = carica('letture'); crisi = carica('evidenza')
    for a in aree:
        print(f'=== {a.upper()} ===')
        print('Notizie degli ultimi 7 giorni:')
        for d in sorted((d for d in notizie if d.get('area') == a and d.get('data', '') >= limite),
                        key=lambda d: d['data'], reverse=True):
            for v in d.get('voci', []):
                print(f"  {d['data']}  {v.get('titolo', '')}")
        ed = [e for e in editoriali if e.get('area') == a][:3]
        if ed:
            print('Ultimi editoriali:')
            for e in ed:
                print(f"  {e['data']}  {e.get('titolo', '')}")
        le = [l for l in letture if l.get('area') == a][:5]
        if le:
            print('Ultime letture (istituzione da non ripetere entro 14 giorni):')
            for l in le:
                print(f"  {l['data']}  {(l.get('fonte') or {}).get('nome', '')}: {l.get('titolo', '')}")
        cr = [c for c in crisi if c.get('area') == a and c.get('attiva')]
        if cr:
            print('Crisi in evidenza attive:')
            for c in cr:
                ult = (c.get('cronologia') or [{}])[-1]
                print(f"  {c['id']} ({c.get('titolo', '')}), ultima voce {ult.get('data', '')}: {str(ult.get('testo', ''))[:160]}")
        print()


if __name__ == '__main__':
    scelte = [a for a in sys.argv[1:] if a in AREE] or AREE
    main(scelte)
