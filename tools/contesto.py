#!/usr/bin/env python3
"""Contesto per le sessioni di Sette quadranti: che cosa è già uscito.

Uso:
  python3 tools/contesto.py                 # tutte le aree
  python3 tools/contesto.py africa latam    # solo alcune aree
  python3 tools/contesto.py mena --incipit  # in più: come sono costruiti gli ultimi 5 editoriali
Stampa, per area: i titoli delle notizie degli ultimi 7 giorni (per evitare doppioni),
gli ultimi 3 editoriali sull'area, tutte le letture degli ultimi 14 giorni (più l'ultima, se più vecchia; con * quelle degli ultimi 7, le cui istituzioni non si ripetono) e le crisi in evidenza attive con l'ultima voce.
"""
import json, os, sys
from datetime import date, timedelta

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati')
AREE = ['europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale']


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from salva import carica  # unico punto che conosce la struttura dei file (anche quelli mensili)


def incipit():
    from salva import ANTITESI, prima_frase
    ed = sorted(carica('editoriali'), key=lambda e: e['data'])[-5:]
    print('=== COME SONO COSTRUITI GLI ULTIMI 5 EDITORIALI (non riprenderne la costruzione) ===')
    for e in ed:
        par = [p for p in e.get('testo', '').split('\n\n') if p.strip()]
        ant = '  [apertura antitetica]' if ANTITESI.search(prima_frase(e.get('testo', ''))) else ''
        print(f"{e['data']} ({len(e.get('titolo', '').split())} parole) {e.get('titolo', '')}{ant}")
        for k, p in enumerate(par, 1):
            print(f'  §{k} {prima_frase(p)[:110]}')
    print()


def main(aree):
    oggi = date.today()
    limite = (oggi - timedelta(days=7)).isoformat()
    limite_le = (oggi - timedelta(days=14)).isoformat()
    limite_ist = (oggi - timedelta(days=7)).isoformat()  # istituzioni bloccate: 7 giorni (Marco, 25/12)
    notizie = carica('notizie'); editoriali = carica('editoriali')
    letture = carica('letture'); crisi = carica('evidenza')
    for a in aree:
        print(f'=== {a.upper()} ===')
        print('Notizie degli ultimi 7 giorni:')
        for d in sorted((d for d in notizie if d.get('area') == a and d.get('data', '') >= limite),
                        key=lambda d: d['data'], reverse=True):
            for v in d.get('voci', []):
                print(f"  {d['data']}  {v.get('titolo', '')}")
        ed = sorted((e for e in editoriali if e.get('area') == a), key=lambda e: e['data'], reverse=True)[:3]
        if ed:
            print('Ultimi editoriali:')
            for e in ed:
                print(f"  {e['data']}  {e.get('titolo', '')}")
        # carica() unisce i mesi senza ordinarli: qui si ordina per data, altrimenti le letture recenti spariscono
        le = sorted((l for l in letture if l.get('area') == a), key=lambda l: l['data'], reverse=True)
        le = [l for l in le if l['data'] >= limite_le] or le[:1]
        if le:
            print('Letture degli ultimi 14 giorni (* = istituzione da non ripetere, ultimi 7 giorni):')
            for l in le:
                print(f"  {'*' if l['data'] >= limite_ist else ' '}{l['data']}  {(l.get('fonte') or {}).get('nome', '')}: {l.get('titolo', '')}")
        cr = [c for c in crisi if c.get('area') == a and c.get('attiva')]
        if cr:
            print('Crisi in evidenza attive:')
            for c in cr:
                ult = (c.get('cronologia') or [{}])[-1]
                print(f"  {c['id']} ({c.get('titolo', '')}), ultima voce {ult.get('data', '')}: {str(ult.get('testo', ''))[:160]}")
        print()


if __name__ == '__main__':
    if '--incipit' in sys.argv:
        incipit()
    scelte = [a for a in sys.argv[1:] if a in AREE] or AREE
    main(scelte)
