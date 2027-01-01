#!/usr/bin/env python3
"""Genera feed.xml, il feed RSS degli editoriali (decisione di Marco, 01/01/2027).

Lo lancia tools/pubblica.sh dopo l'allineamento con GitHub, come l'indice dei mesi: non va lanciato a mano né
modificato nei commit delle sessioni. Regole:
- solo gli editoriali, gli ultimi 30; titolo, sommario, eventuali rettifiche, avvertenza sull'IA e collegamento al
  sito: niente testo intero, così chi legge dal feed trova sul sito le fonti e le correzioni;
- l'editoriale del giorno entra solo dopo la valutazione (record in controlli/valutazioni.json); quelli dei giorni
  precedenti entrano comunque;
- l'uscita è deterministica: a dati uguali, file identico (nessun commit inutile).
Uso: python3 tools/feed_rss.py [--stampa]
"""
import json, os, sys
from datetime import datetime
from email.utils import format_datetime
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from salva import carica  # noqa: E402

SITO = 'https://settequadranti.it/'
ROMA = ZoneInfo('Europe/Rome')
AVVERTENZA = ('Editoriale redatto con un sistema di intelligenza artificiale e pubblicato senza revisione umana '
              'preventiva. Le fonti e le eventuali rettifiche sono sul sito.')
AVVERTENZA_QUADRO = ('Il Quadro generale della domenica: redatto con un sistema di intelligenza artificiale, letto e '
                     'approvato dal curatore prima della pubblicazione. Le fonti e le eventuali rettifiche sono sul sito.')


def valutati():
    p = os.path.join(RADICE, 'controlli', 'valutazioni.json')
    try:
        return {r.get('data') for r in json.load(open(p, encoding='utf-8'))}
    except (OSError, ValueError):
        return set()


def genera():
    oggi = datetime.now(ROMA).date().isoformat()
    ok = valutati()
    eds = sorted((e for e in carica('editoriali') if e.get('data') and (e['data'] < oggi or e['data'] in ok)),
                 key=lambda e: e['data'], reverse=True)[:30]
    rett = carica('rettifiche')
    voci = []
    for e in eds:
        d = e['data']
        quando = format_datetime(datetime.fromisoformat(d + 'T07:30').replace(tzinfo=ROMA))
        parti = [e.get('sommario') or '']
        for r in sorted((r for r in rett if r.get('tipo') == 'editoriale' and r.get('doc') == d), key=lambda r: r['data']):
            parti.append(f"Rettifica del {r['data'][8:10]}/{r['data'][5:7]}: {r.get('cosa', '')}")
        parti.append(AVVERTENZA_QUADRO if e.get('genere') == 'quadro' else AVVERTENZA)
        voci.append(f'''  <item>
   <title>{escape(e.get('titolo', ''))}</title>
   <link>{SITO}#ed-{d}</link>
   <guid isPermaLink="false">settequadranti-editoriale-{d}</guid>
   <pubDate>{quando}</pubDate>
   <description>{escape(' '.join(p for p in parti if p))}</description>
  </item>''')
    ultimo = format_datetime(datetime.fromisoformat((eds[0]['data'] if eds else oggi) + 'T07:30').replace(tzinfo=ROMA))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
 <channel>
  <title>Sette quadranti · editoriali</title>
  <link>{SITO}</link>
  <atom:link href="{SITO}feed.xml" rel="self" type="application/rss+xml"/>
  <description>La politica internazionale, un quadrante al giorno. Un editoriale al giorno, redatto con un sistema di intelligenza artificiale.</description>
  <language>it</language>
  <lastBuildDate>{ultimo}</lastBuildDate>
{chr(10).join(voci)}
 </channel>
</rss>
'''


if __name__ == '__main__':
    x = genera()
    if '--stampa' in sys.argv:
        print(x)
    else:
        with open(os.path.join(RADICE, 'feed.xml'), 'w', encoding='utf-8') as f:
            f.write(x)
