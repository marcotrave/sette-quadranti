#!/usr/bin/env python3
"""Misura lunghezza, ritmo e tempi verbali di un editoriale (regole in istruzioni/editoriale.md, "Ritmo e misura").

Uso: python3 tools/misura_stile.py /tmp/ed.json      un documento o un file di testo non ancora salvato
     python3 tools/misura_stile.py [AAAA-MM-GG]      un editoriale già salvato (predefinito: oggi, ora di Roma)
Segnala, non corregge: i passati remoti sono candidati da giudicare uno per uno. Non modifica nulla.
Segnala anche le affermazioni assolute ("nessuno", "mai", "per la prima volta"…; decisione di Marco, 01/01/2027):
ciascuna va provata da una fonte che dice proprio quello, oppure limitata o tolta (regola in editoriale.md).
"""
import json, os, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo

NO = {'può', 'ciò', 'però', 'perciò', 'cioè', 'più', 'giù', 'così', 'sì', 'lì', 'qui', 'oblò', 'falò', 'casinò', 'comò',
      'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'mezzodì', 'oggidì', 'acciocché'}
IRREG = ('fu furono ebbe ebbero fece fecero disse dissero prese presero chiese chiesero decise decisero venne vennero '
         'mise misero scrisse scrissero vinse vinsero perse persero assolse assolsero rispose risposero chiuse chiusero '
         'nacque nacquero divenne divennero diede diedero stette stettero vide videro rimase rimasero tenne tennero '
         'ottenne ottennero mantenne mantennero sostenne sostennero propose proposero impose imposero espulse espulsero '
         'sorse sorsero colse colsero raccolse raccolsero accolse accolsero tolse tolsero volle vollero seppe seppero '
         'ruppe ruppero corse corsero scelse scelsero uccise uccisero promise promisero permise permisero ammise ammisero '
         'trasse trassero ridusse ridussero condusse condussero produsse produssero introdusse introdussero lesse lessero '
         'resse ressero visse vissero mosse mossero concesse concessero discusse discussero intervenne intervennero '
         'avvenne avvennero convinse convinsero costrinse costrinsero respinse respinsero spinse spinsero giunse giunsero '
         'aggiunse aggiunsero raggiunse raggiunsero').split()


def documento(arg):
    if arg and os.path.exists(arg):
        t = open(arg, encoding='utf-8').read()
        try:
            return json.loads(t)
        except ValueError:
            return {'testo': t}
    from salva import carica
    d = arg or datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
    return next((e for e in carica('editoriali') if e.get('data') == d), {})


doc = documento(sys.argv[1] if len(sys.argv) > 1 else None)
grezzo = doc.get('testo', '') or ''
# Quadro generale della domenica (istruzioni/quadro.md): 1.100-1.400 parole, almeno 7 frasi brevi
MIN, MAX, BREVI = (1100, 1400, 7) if doc.get('genere') == 'quadro' else (700, 850, 5)
t = re.sub(r'\s*\[\d+\]', '', grezzo)
if not t.strip():
    sys.exit('Editoriale non trovato.')
frasi = [x for x in re.split(r'(?<=[.!?])\s+', t) if x.strip()]
n = [len(x.split()) for x in frasi]
tot, media = len(t.split()), sum(n) / len(n)
brevi, lunghe = sum(x <= 10 for x in n), [x for x in frasi if len(x.split()) > 40]
print(f'Parole: {tot} ({MIN}-{MAX}){"" if MIN <= tot <= MAX else "  <<< FUORI MISURA"}')
print(f'Parole per frase, in media: {media:.1f} (18-23){"" if 18 <= media <= 23 else "  <<< FUORI MISURA"}')
print(f'Frasi di 10 parole o meno: {brevi} su {len(n)} (almeno {BREVI}){"" if brevi >= BREVI else "  <<< POCHE"}')
print(f'Frasi oltre 40 parole: {len(lunghe)} (nessuna)')
for x in lunghe:
    print('   <<<', len(x.split()), 'parole:', x[:110] + '…')
fuori = re.sub(r'«[^»]*»', '', t)  # le citazioni testuali non contano
cand = [w for w in re.findall(r"[a-zàèéìòù]+", fuori) if w in IRREG or
        (w not in NO and re.search(r'(ò|arono|irono|erono|ettero)$', w)) or (w not in NO and len(w) > 3 and w.endswith('ì'))]
print('Possibili passati remoti:', ', '.join(cand) if cand else 'nessuno')
ASSOLUTI = re.compile(r"\b(nessun[oa]?|mai|per la prima volta|senza precedenti|unic[oaie]|inedit[oaie])\b", re.I)
ass = [x for x in re.split(r'(?<=[.!?])\s+', re.sub(r'«[^»]*»', '', grezzo)) if ASSOLUTI.search(x)]
print(f'Affermazioni assolute da provare con la fonte o da limitare: {len(ass)}')
for x in ass:
    rif = ', '.join(re.findall(r'\[\d+\]', x)) or 'nessun rimando'
    print(f'   <<< «{ASSOLUTI.search(x).group(0)}» ({rif}):', x[:150] + ('…' if len(x) > 150 else ''))
