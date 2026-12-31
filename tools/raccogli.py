#!/usr/bin/env python3
"""Raccoglitore notturno dei feed RSS/Atom delle testate di Sette quadranti.

Gira su GitHub Actions (.github/workflows/raccolta.yml), non nelle sessioni di Claude.
Legge tools/feed.json, scarica i feed, tiene le voci delle ultime 36 ore e scrive:
  raccolta/ultime36h.json   voci {area, testata, titolo, link, data}
  raccolta/rapporto.md      stato di ogni feed (quante voci, errori, feed scoperto in automatico)
  raccolta/analisi.json     solo i feed segnati "analisi": true in feed.json, voci degli ultimi 10 giorni (14 per
                            latam), per la sessione delle letture (decisione di Marco, 31/12)
Se un feed indicato non risponde o è vuoto, prova a scoprirlo dalla homepage (<link rel="alternate">).
Solo libreria standard. I sommari pubblicati dai feed NON si salvano: il repository è pubblico e sono testi degli
editori (decisione di Marco, 17/12).
"""
import json, os, re, sys, html
import urllib.request, urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urljoin

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORE = 36
GIORNI_ANALISI = {'latam': 14}  # finestra della raccolta per le letture; le altre aree 10 giorni
UA = 'Mozilla/5.0 (compatible; SetteQuadranti-raccolta/1.0; +https://settequadranti.it/)'


def scarica(url, timeout=25):
    # Ci si presenta sempre per quello che si è: un raccoglitore di feed. Se un sito rifiuta (403, 429),
    # si rispetta il rifiuto e la testata resta da cercare nelle sessioni.
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip',
                                               'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, text/html;q=0.8, */*;q=0.5'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        corpo = r.read(5_000_000)
        if corpo[:2] == b'\x1f\x8b':
            import gzip
            corpo = gzip.decompress(corpo)
        return corpo.lstrip(b'\xef\xbb\xbf \r\n\t'), r.headers.get('Content-Type', '')


def testo(el):
    return html.unescape(re.sub(r'<[^>]+>', ' ', ''.join(el.itertext()) if el is not None else '')).strip()


def locale(tag):
    return tag.rsplit('}', 1)[-1].lower()


def figlio(el, *nomi):
    for c in el:
        if locale(c.tag) in nomi:
            return c
    return None


def data_di(s):
    s = (s or '').strip()
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.fromisoformat(s.replace('Z', '+00:00'))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc)


def analizza_grezzo(xml):
    """Per i feed con XML malformato: estrae item/entry con espressioni regolari."""
    t = xml.decode('utf-8', 'replace')
    voci = []
    for blocco in re.findall(r'<(?:item|entry)[\s>].*?</(?:item|entry)>', t, re.S | re.I):
        def campo(*nomi):
            for n in nomi:
                m = re.search(rf'<{n}[^>]*>(.*?)</{n}>', blocco, re.S | re.I)
                if m:
                    return html.unescape(re.sub(r'<!\[CDATA\[|\]\]>|<[^>]+>', ' ', m.group(1))).strip()
            return ''
        titolo = campo('title')
        m = re.search(r'<link[^>]+href=["\']([^"\']+)', blocco)
        link = campo('link') or (m.group(1) if m else '')
        d = data_di(campo('pubDate', 'published', 'updated', 'dc:date'))
        if titolo and link:
            voci.append({'titolo': re.sub(r'\s+', ' ', titolo), 'link': link.strip(), 'data': d})
    return voci


def analizza(xml):
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        return analizza_grezzo(xml)
    voci = []
    for el in root.iter():
        t = locale(el.tag)
        if t not in ('item', 'entry'):
            continue
        titolo = testo(figlio(el, 'title'))
        link = ''
        for c in el:
            if locale(c.tag) == 'link':
                link = c.get('href') or (c.text or '').strip()
                if c.get('rel') in (None, 'alternate') and link:
                    break
        d = None
        for nome in ('pubdate', 'published', 'updated', 'date', 'issued'):
            c = figlio(el, nome)
            if c is not None and (d := data_di(c.text)):
                break
        if titolo and link:
            voci.append({'titolo': re.sub(r'\s+', ' ', titolo), 'link': link.strip(), 'data': d})
    return voci


def scopri(home):
    corpo, _ = scarica(home)
    pagina = corpo.decode('utf-8', 'replace')
    for m in re.finditer(r'<link[^>]+>', pagina, re.I):
        tag = m.group(0)
        if re.search(r'type=["\']application/(rss|atom)\+xml', tag, re.I):
            h = re.search(r'href=["\']([^"\']+)', tag)
            if h:
                return urljoin(home, html.unescape(h.group(1)))
    return None


def elabora(f):
    esito = {'area': f['area'], 'testata': f['testata'], 'analisi': bool(f.get('analisi')), 'feed': f.get('feed'), 'configurato': f.get('feed'), 'voci': [], 'errore': None, 'scoperto': None}
    # 'alternativi': indirizzi da provare se il feed principale fallisce (feed spostati, varianti con o senza /)
    tentativi = [u for u in [f.get('feed')] + list(f.get('alternativi') or []) if u]
    for url in tentativi + ['__scopri__']:
        try:
            if url == '__scopri__':
                if not f.get('home'):
                    break
                url = scopri(f['home'])
                if not url or url in tentativi:
                    break
                esito['scoperto'] = url
            corpo, _ = scarica(url)
            voci = analizza(corpo)
            if voci:
                esito['voci'], esito['errore'] = voci, None
                esito['feed'] = url
                return esito
            esito['errore'] = 'feed vuoto o non riconosciuto'
        except Exception as e:
            esito['errore'] = f'{type(e).__name__}: {str(e)[:120]}'
    return esito


def main():
    fonti = json.load(open(os.path.join(RADICE, 'tools', 'feed.json'), encoding='utf-8'))
    adesso = datetime.now(timezone.utc)
    limite = adesso - timedelta(hours=ORE)
    with ThreadPoolExecutor(max_workers=12) as ex:
        esiti = list(ex.map(elabora, fonti))
    raccolta, righe, analisi = [], [], []
    for e in esiti:
        recenti = [v for v in e['voci'] if v['data'] and v['data'] >= limite]
        senza_data = [v for v in e['voci'] if not v['data']]
        for v in recenti + senza_data[:5]:
            raccolta.append({'area': e['area'], 'testata': e['testata'], 'titolo': v['titolo'], 'link': v['link'],
                             'data': v['data'].isoformat() if v['data'] else None})
        if e['analisi']:
            soglia = adesso - timedelta(days=GIORNI_ANALISI.get(e['area'], 10))
            for v in [v for v in e['voci'] if v['data'] and v['data'] >= soglia] + senza_data[:5]:
                analisi.append({'area': e['area'], 'testata': e['testata'], 'titolo': v['titolo'], 'link': v['link'],
                                'data': v['data'].isoformat() if v['data'] else None})
        stato = 'OK' if e['voci'] else 'ERRORE'
        nota = e['errore'] or ''
        if e['voci'] and e['feed'] != e['configurato'] and not e['scoperto']:
            nota = f'(feed alternativo: {e["feed"]})'
        if e['scoperto']:
            nota = (nota + ' ' if nota else '') + f'(feed scoperto: {e["scoperto"]})'
        righe.append(f"| {e['area']} | {e['testata']} | {stato} | {len(recenti)} | {len(e['voci'])} | {nota} |")
    raccolta.sort(key=lambda v: (v['area'], v['data'] or ''), reverse=False)
    os.makedirs(os.path.join(RADICE, 'raccolta'), exist_ok=True)
    with open(os.path.join(RADICE, 'raccolta', 'ultime36h.json'), 'w', encoding='utf-8') as fh:
        json.dump({'generato': adesso.isoformat(), 'ore': ORE, 'voci': raccolta}, fh, ensure_ascii=False, indent=1)
    analisi.sort(key=lambda v: (v['area'], v['data'] or ''))
    with open(os.path.join(RADICE, 'raccolta', 'analisi.json'), 'w', encoding='utf-8') as fh:
        json.dump({'generato': adesso.isoformat(), 'giorni': 10, 'giorni_per_area': GIORNI_ANALISI, 'voci': analisi},
                  fh, ensure_ascii=False, indent=1)
    ok = sum(1 for e in esiti if e['voci'])
    with open(os.path.join(RADICE, 'raccolta', 'rapporto.md'), 'w', encoding='utf-8') as fh:
        fh.write(f"# Raccolta feed — {adesso.strftime('%Y-%m-%d %H:%M')} UTC\n\n")
        fh.write(f"Feed funzionanti: {ok} su {len(esiti)}. Voci delle ultime {ORE} ore: {len(raccolta)}. "
                 f"Voci di analisi (10-14 giorni): {len(analisi)}.\n\n")
        fh.write('| area | testata | stato | voci ultime 36h | voci nel feed | note |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(sorted(righe)) + '\n')
    print(f'{ok}/{len(esiti)} feed funzionanti, {len(raccolta)} voci')


if __name__ == '__main__':
    main()
