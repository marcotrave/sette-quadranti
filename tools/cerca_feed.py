#!/usr/bin/env python3
"""Cerca i feed RSS/Atom delle testate il cui feed non funziona più (decisione di Marco, 30/12).

Gira su GitHub Actions a mano (.github/workflows/cerca_feed.yml), non nelle sessioni di Claude: i server di GitHub
raggiungono i siti che le sessioni non possono aprire. Per ogni testata in elenco legge la homepage (e le pagine
indicate), raccoglie i <link rel="alternate"> RSS/Atom e i link che sembrano feed, prova alcuni indirizzi comuni e
verifica quali rispondono con un feed valido e recente. Scrive raccolta/cerca_feed.md. Non modifica tools/feed.json:
gli indirizzi trovati si propongono a Marco.
Come raccogli.py ci si presenta per quello che si è; un rifiuto (403, 429) si annota e si rispetta.
"""
import os, re, sys, html
from datetime import datetime, timezone
from urllib.parse import urljoin, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from raccogli import scarica, analizza  # stesso User-Agent e stesso parser della raccolta

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# testata: pagine da cui partire (la prima è la homepage)
DA_CERCARE = {
    'Kyodo': ['https://english.kyodonews.net/'],
    'Observer Research Foundation': ['https://www.orfonline.org/', 'https://www.orfonline.org/research'],
    'Ojo Público': ['https://ojo-publico.com/'],
    'The Wire': ['https://thewire.in/', 'https://thewire.in/category/diplomacy/all'],
    'El Faro': ['https://elfaro.net/', 'https://elfaro.net/es'],
    'ISS Africa': ['https://issafrica.org/', 'https://issafrica.org/iss-today'],
    'Carnegie Middle East Center': ['https://carnegieendowment.org/middle-east',
                                    'https://carnegieendowment.org/middle-east/diwan'],
    'Carnegie Politika': ['https://carnegieendowment.org/russia-eurasia/politika'],
    'Africa Is a Country': ['https://africasacountry.com/'],
    "SEAE (Servizio europeo per l'azione esterna)": ['https://www.eeas.europa.eu/eeas/press-material_en',
                                                      'https://www.eeas.europa.eu/'],
}

COMUNI = ['/feed', '/feed/', '/rss', '/rss/', '/rss.xml', '/feed.xml', '/atom.xml', '/index.xml', '/feeds/all.rss',
          '/rss/all', '/en/rss.xml']


def candidati(pagina, base):
    trovati = []
    for m in re.finditer(r'<link[^>]+>', pagina, re.I):
        tag = m.group(0)
        if re.search(r'type=["\']application/(rss|atom)\+xml', tag, re.I):
            h = re.search(r'href=["\']([^"\']+)', tag)
            if h:
                trovati.append(urljoin(base, html.unescape(h.group(1))))
    for m in re.finditer(r'href=["\']([^"\']*(?:rss|feed|atom)[^"\']*)["\']', pagina, re.I):
        u = urljoin(base, html.unescape(m.group(1)))
        if urlparse(u).netloc.endswith(urlparse(base).netloc.split('www.')[-1]) and not u.endswith(('.png', '.svg', '.jpg')):
            trovati.append(u)
    return trovati


def prova(url):
    try:
        corpo, tipo = scarica(url, timeout=20)
    except Exception as e:
        return None, f'{type(e).__name__}: {str(e)[:80]}'
    voci = analizza(corpo)
    if not voci:
        return None, f'nessuna voce ({tipo.split(";")[0] or "tipo ignoto"})'
    date = sorted([v['data'] for v in voci if v.get('data')], reverse=True)
    ultima = date[0][:10] if date else 'senza date'
    return len(voci), ultima


def main():
    righe = [f'# Ricerca dei feed — {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC', '',
             'Per ogni testata: pagine lette, feed candidati e quelli che rispondono con voci (numero, data più recente).',
             'Gli indirizzi validi vanno proposti a Marco prima di cambiare tools/feed.json.', '']
    for testata, pagine in DA_CERCARE.items():
        righe.append(f'## {testata}')
        visti, cand = set(), []
        for p in pagine:
            try:
                corpo, _ = scarica(p, timeout=20)
                pag = corpo.decode('utf-8', 'replace')
                tit = re.search(r'<title[^>]*>(.*?)</title>', pag, re.S | re.I)
                c = candidati(pag, p)
                righe.append(f'- pagina {p}: letta, {len(corpo)} byte, titolo «{(tit.group(1).strip()[:60] if tit else "-")}», '
                             f'{len(c)} link a feed')
                cand += c
            except Exception as e:
                righe.append(f'- pagina {p}: {type(e).__name__}: {str(e)[:80]}')
        home = pagine[0]
        radice = f'{urlparse(home).scheme}://{urlparse(home).netloc}'
        cand += [radice + c for c in COMUNI]
        validi = 0
        for u in cand:
            if u in visti:
                continue
            visti.add(u)
            n, info = prova(u)
            if n:
                validi += 1
                righe.append(f'- VALIDO {u} — {n} voci, ultima {info}')
            else:
                righe.append(f'  - {u}: {info}')
        if not validi:
            righe.append(f'- nessun feed valido tra {len(visti)} indirizzi provati')
        righe.append('')
    with open(os.path.join(RADICE, 'raccolta', 'cerca_feed.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(righe) + '\n')
    print('\n'.join(righe))


if __name__ == '__main__':
    main()
