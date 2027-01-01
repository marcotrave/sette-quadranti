#!/usr/bin/env python3
"""Salva, aggiorna o cancella documenti nei file di dati di Sette quadranti.

Collezioni: editoriali, notizie, letture (un file per mese: dati/<collezione>/AAAA-MM.json, più l'indice
dati/indice.json), sommari, evidenza e rettifiche (un file unico dati/<collezione>.json). Lo stato sta in dati/stato.json.
Ogni file è un array di documenti con un campo "id". Per LEGGERE i dati da Python, usa sempre lo script:
  import sys; sys.path.insert(0, 'tools'); from salva import carica; notizie = carica('notizie')

Uso:
  python3 tools/salva.py notizie 2026-11-30_europa doc.json        # scrive (sostituisce) il documento
  python3 tools/salva.py editoriali 2026-11-30 doc.json --unisci     # unisce i campi dati a quelli esistenti
  python3 tools/salva.py notizie 2026-08-01_africa --cancella        # cancella il documento
  python3 tools/salva.py stato - --unisci < campi.json               # aggiorna lo stato (solo i campi dati)
  python3 tools/salva.py --controlla                                 # verifica tutti i file
  python3 tools/salva.py --prova-quadro /tmp/quadro.json             # controlla una bozza del Quadro generale
  python3 tools/salva.py rettifiche 2027-01-02_2026-12-21 - < r.json # registra una rettifica (regola in comuni.md)
     r.json = {"data": "2027-01-02", "tipo": "editoriale|notizie|lettura|crisi", "doc": "<id del documento>",
               "cosa": "che cosa diceva di sbagliato e che cosa dice ora", "fonti": [{"nome", "url"}] (facoltativo)}
Oltre allo schema, lo script applica le regole meccaniche: niente fonti a pagamento, siti bloccati o aggregatori
(AllAfrica solo come "Testata (via AllAfrica)" nelle notizie e nelle crisi), niente formule vietate sull'Ucraina,
negli editoriali niente formule metadiscorsive, "!" o "?", nelle letture analisi di al massimo 10 giorni prima
(14 per latam, decisione di Marco del 9/12) e al massimo quattro letture al giorno; nelle notizie dal 10/12 al massimo una fonte "dal feed" per voce, e una
voce che poggia solo sul feed comincia con "Fonte unica (dal feed)".
Il file del documento può essere "-" per leggere da stdin.
"""
import json, re, sys, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati')
COLL = ('editoriali', 'notizie', 'sommari', 'evidenza', 'letture', 'rettifiche')
# Rettifiche pubbliche (decisione di Marco, 01/01/2027): tipo del documento corretto -> collezione
TIPI_RETTIFICA = {'editoriale': 'editoriali', 'notizie': 'notizie', 'lettura': 'letture', 'crisi': 'evidenza'}
MENSILI = ('editoriali', 'notizie', 'letture')
AREE = {'europa', 'mena', 'indopacifico', 'nordamerica', 'latam', 'africa', 'globale'}
NATURE = {'fatto', 'valutazione', 'voce-ufficiale'}
DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')

# --- Regole meccaniche (decise da Marco). Bloccano il salvataggio di un documento nuovo;
# --- con --controlla sui documenti già pubblicati compaiono solo come avvisi.
A_PAGAMENTO = ('nytimes.com', 'wsj.com', 'ft.com', 'bloomberg.com', 'washingtonpost.com', 'economist.com',
               'foreignaffairs.com', 'foreignpolicy.com', 'theatlantic.com', 'thetimes.co.uk', 'telegraph.co.uk')
BLOCCATI = ('thehindu.com', 'indianexpress.com', 'balkaninsight.com')
AGGREGATORI = ('news.yahoo.com', 'yahoo.com/news', 'newsnow.co.uk', 'politicalwire.com', 'msn.com/')
FORMULE_UCRAINA = re.compile(r'crimea russa|nuov[ei] regioni russe|nuov[ei] territori russi|regioni russe di (donetsk|luhansk|lugansk|zapori|cherson|kherson)', re.I)
SEDE_SUPERATA = re.compile(r'governo (sudanese )?di Port Sudan|\bPort Sudan (accusa|applaude|denuncia|chiede|respinge|nega|accoglie)\b|\btra Port Sudan e\b', re.I)
FORMULE_EDITORIALE = re.compile(r'\btesi\b|\bmia (lettura|inferenza|interpretazione)\b|\bpartiamo da\b|\bveniamo a\b|nota di stamattina|notizie di oggi riportano|non ho potuto leggere', re.I)
# Regole di stile degli editoriali decise da Marco il 3/12: valgono dagli editoriali del 4/12 in poi.
STILE_DAL = '2026-12-04'
# Citazioni "dal feed" (decisione di Marco del 9/12): valgono dalle notizie del 10/12 in poi.
FEED_DAL = '2026-12-10'
# Giorno del fatto ("quando") in ogni notizia e coordinate ("punto") in ogni crisi aperta: decisione di Marco del 16/12.
QUANDO_DAL = '2026-12-17'
# Titolo originale e riga di commento nelle letture: decisione di Marco del 17/12 (art. 70 legge sul diritto d'autore).
COMMENTO_DAL = '2026-12-18'
GIORNI_LETTURE = {'latam': 14}  # altrimenti 10
# Quadro generale al posto del commento domenicale (decisione di Marco, 01/01/2027): istruzioni/quadro.md
QUADRO_DAL = '2027-01-10'
DEITTICI = re.compile(r'\b(oggi|ieri|domani|stamattina|stamane|stasera|stanotte|l\'altro ieri|dopodomani)\b', re.I)
ANTITESI = re.compile(r'\bnon\b[^.]{0,160}?(:\s|\bbensì\b|\bma\b|;\s*ne\b)|\bha smesso di essere\b|\bpiù che\b', re.I)
INCIPIT_VIETATI = re.compile(r'^(nel medio periodo|nel lungo periodo|in prospettiva|in conclusione|(le|gli|i) (valutazioni|voci|analisi|analisti|fonti|commenti) (raccolt|citat|consultat)|(i fatti|la sequenza|il quadro|il nodo|i vincoli|il dispositivo|il contesto)\b[^.]{0,45}\.)', re.I)
CONGETTURE = ('se ne ricava', 'è plausibile', 'se ne deduce', 'messe in fila', 'ne discende',
              'ebbene', 'certo,', 'indubbiamente', 'vero e proprio', 'vera e propria')
FORMULE_META = re.compile(r'\bin questo (articolo|saggio|pezzo)\b|\bil pezzo si concentra\b|\bun interessante (studio|articolo|saggio)\b', re.I)


def dominio_in(url, elenco):
    u = re.sub(r'^https?://(www\.)?', '', str(url or '').lower())
    return any(u.startswith(d) or ('.' + d) in u.split('/')[0] or (('/' in d) and d in u) for d in elenco)


def regole_fonti(fonti, dove, err, allafrica_ok):
    for f in fonti or []:
        if not isinstance(f, dict):
            continue
        u, nome = f.get('url'), str(f.get('nome', ''))
        if dominio_in(u, A_PAGAMENTO): err.append(f'{dove}: fonte a pagamento ({u}): cita una fonte aperta che la riprende')
        if dominio_in(u, BLOCCATI): err.append(f'{dove}: sito bloccato ({u})')
        if dominio_in(u, AGGREGATORI): err.append(f'{dove}: aggregatore come fonte ({u}): cita l\'originale')
        if dominio_in(u, ('allafrica.com',)):
            if not allafrica_ok: err.append(f'{dove}: AllAfrica non è ammessa qui')
            elif 'via allafrica' not in nome.lower(): err.append(f'{dove}: AllAfrica va citata come "Testata originale (via AllAfrica)"')


def testi_di(c, d):
    if c == 'notizie':
        for v in d.get('voci') or []:
            yield v.get('titolo', ''); yield v.get('sintesi', '')
    elif c == 'evidenza':
        yield d.get('titolo', '')
        for v in d.get('cronologia') or []:
            yield v.get('testo', '')
    else:
        for k in ('titolo', 'sommario', 'testo', 'cosa'):
            yield d.get(k, '') or ''


def regole_doc(c, d):
    err = []
    i = d.get('id', '?')
    testo = '\n'.join(str(t) for t in testi_di(c, d))
    m = FORMULE_UCRAINA.search(testo)
    if m: err.append(f'{i}: formula vietata dalla regola sull\'Ucraina: "{m.group(0)}"')
    m = SEDE_SUPERATA.search(testo)
    if m: err.append(f'{i}: "{m.group(0)}": il governo sudanese è a Khartoum da gennaio 2026')
    if c == 'notizie':
        if len(d.get('voci') or []) > 4: err.append(f'{i}: più di 4 voci (massimo 4)')
        for k, v in enumerate(d.get('voci') or []):
            regole_fonti(v.get('fonti'), f'{i} voce {k}', err, allafrica_ok=True)
            if str(d.get('data', '')) >= FEED_DAL:
                ff = v.get('fonti') or []
                nf = sum(1 for f in ff if 'dal feed' in str(f.get('nome', '')).lower())
                if nf > 1:
                    err.append(f'{i} voce {k}: {nf} fonti "dal feed" (al massimo una per voce: cerca e apri le altre)')
                if ff and nf == len(ff) and not str(v.get('sintesi', '')).startswith('Fonte unica (dal feed)'):
                    err.append(f'{i} voce {k}: la voce poggia solo sul feed: la sintesi comincia con "Fonte unica (dal feed): …"')
                if str(d.get('data', '')) >= QUANDO_DAL:
                    from datetime import date, timedelta
                    q, dd = str(v.get('quando', '')), str(d['data'])
                    try: ok = (date.fromisoformat(dd) - timedelta(days=7)).isoformat() <= date.fromisoformat(q).isoformat() <= dd
                    except ValueError: ok = False
                    if not ok: err.append(f'{i} voce {k}: "quando" mancante o non valido (giorno del fatto, AAAA-MM-GG, negli ultimi 7 giorni)')
    elif c == 'evidenza':
        p = d.get('punto')
        if d.get('attiva') is not False and not (isinstance(p, list) and len(p) == 2 and all(isinstance(x, (int, float)) for x in p) and abs(p[0]) <= 180 and abs(p[1]) <= 85):
            err.append(f'{i}: "punto" mancante o non valido ([longitudine, latitudine] per la carta delle crisi)')
        for k, v in enumerate(d.get('cronologia') or []):
            regole_fonti(v.get('fonti'), f'{i} cronologia {k}', err, allafrica_ok=True)
    elif c == 'editoriali':
        regole_fonti(d.get('fonti'), i, err, allafrica_ok=False)
        for campo in ('titolo', 'sommario', 'testo'):
            t = d.get(campo) or ''
            m = FORMULE_EDITORIALE.search(t) or FORMULE_META.search(t)
            if m: err.append(f'{i}: formula vietata nel {campo}: "{m.group(0)}"')
            if '!' in t: err.append(f'{i}: punto esclamativo nel {campo}')
            nq = re.sub(r'https?://\S+', '', t).count('?')
            if nq > (1 if (domenica(d) and campo == 'testo') else 0):
                err.append(f'{i}: domanda (punto interrogativo) nel {campo}' + (' (la domenica al massimo una, nel testo)' if domenica(d) else ''))
        if str(d.get('data', '')) >= STILE_DAL:
            err += regole_stile(i, d)
    elif c == 'letture':
        regole_fonti([d.get('fonte') or {}], i, err, allafrica_ok=False)
        m = FORMULE_META.search(d.get('testo') or '')
        if m: err.append(f'{i}: formula metadiscorsiva "{m.group(0)}"')
        if str(d.get('data', '')) >= COMMENTO_DAL:
            if not (d.get('fonte') or {}).get('titolo'): err.append(f'{i}: fonte.titolo mancante (titolo originale, nella lingua originale)')
            np = len(str(d.get('perche') or '').split())
            if not 15 <= np <= 50: err.append(f'{i}: "perche" di {np} parole (riga di commento, 15-50)')
        fd, dd = (d.get('fonte') or {}).get('data'), d.get('data')
        if fd and dd and DATA.match(str(fd)) and DATA.match(str(dd)):
            from datetime import date
            gg = (date.fromisoformat(dd) - date.fromisoformat(fd)).days
            mx = GIORNI_LETTURE.get(d.get('area'), 10)
            if gg > mx: err.append(f'{i}: analisi di {gg} giorni prima (massimo {mx})')
            if gg < 0: err.append(f'{i}: data della fonte successiva alla data della lettura')
    elif c == 'rettifiche':
        regole_fonti(d.get('fonti'), i, err, allafrica_ok=True)
    return err


def parole(s):
    return {w for w in re.findall(r'[a-zà-ù]{5,}', str(s).lower())}


def prima_frase(testo):
    return re.split(r'(?<=\.)\s', str(testo).strip(), maxsplit=1)[0]


def domenica(d):
    from datetime import date
    try: return date.fromisoformat(str(d.get('data'))).weekday() == 6
    except ValueError: return False


def regole_stile(i, d):
    err = []
    dom_genere = 'quadro' if str(d.get('data', '')) >= QUADRO_DAL else 'commento'
    if domenica(d) and d.get('genere') != dom_genere:
        err.append(f'{i}: la domenica l\'editoriale ha "genere": "{dom_genere}"' + (' (Quadro generale, istruzioni/quadro.md)' if dom_genere == 'quadro' else ' (commento d\'autore)'))
    if not domenica(d) and d.get('genere') in ('commento', 'quadro'):
        err.append(f'{i}: il genere "{d.get("genere")}" è solo domenicale')
    tit, som, testo = str(d.get('titolo') or ''), str(d.get('sommario') or ''), str(d.get('testo') or '')
    n = len(tit.split())
    if not 6 <= n <= 10: err.append(f'{i}: titolo di {n} parole (da 6 a 10)')
    if ':' in tit: err.append(f'{i}: titolo con i due punti (un solo enunciato, senza sottotitolo)')
    for campo, t in (('titolo', tit), ('sommario', som), ('testo', testo)):
        m = DEITTICI.search(t)
        if m: err.append(f'{i}: "{m.group(0)}" nel {campo}: scrivi la data (il testo resta in archivio)')
    par = [p for p in testo.split('\n\n') if p.strip()]
    for k, p in enumerate(par[1:], 2):
        m = INCIPIT_VIETATI.match(p.strip())
        if m: err.append(f'{i}: il paragrafo {k} apre con una formula di passaggio ("{m.group(0)[:50]}"): entra nel merito')
    if par:
        s = parole(som)
        if s and len(s & parole(par[0])) / len(s) >= 0.5:
            err.append(f'{i}: il sommario ripete il primo paragrafo ({round(100 * len(s & parole(par[0])) / len(s))}% delle parole): indica la conseguenza, non l\'idea portante')
    low = testo.lower()
    for f in CONGETTURE:
        if low.count(f) > 1: err.append(f'{i}: "{f}" usato {low.count(f)} volte (al massimo una): varia il lessico')
    return err


def regole_serie(d, dati):
    """Regole che guardano gli editoriali precedenti: solo al salvataggio di un editoriale nuovo."""
    if str(d.get('data', '')) < STILE_DAL or domenica(d) or not ANTITESI.search(prima_frase(d.get('testo', ''))):
        return []
    prec = sorted((e for e in dati if e.get('data', '') < d.get('data', '')), key=lambda e: e['data'])[-2:]
    usati = [e['data'] for e in prec if ANTITESI.search(prima_frase(e.get('testo', '')))]
    if usati:
        return [f'{d.get("id")}: apertura antitetica ("non X: Y", "più che", "ha smesso di essere") già usata il '
                f'{", ".join(usati)}: apri in un altro modo (un fatto, una data, un attore, un dato, una citazione)']
    return []


def percorso(c):
    return os.path.join(BASE, c + '.json')


def _leggi(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def _scrivi_file(p, dati):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(dati, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, p)


def carica(c):
    """Tutti i documenti di una collezione (per le mensili, tutti i mesi uniti), o lo stato."""
    if c in MENSILI:
        dati = []
        cart = os.path.join(BASE, c)
        if os.path.isdir(cart):
            for nome in sorted(os.listdir(cart)):
                if re.match(r'^\d{4}-\d{2}\.json$', nome):
                    dati += _leggi(os.path.join(cart, nome))
        vecchio = percorso(c)  # formato precedente a file unico, letto solo per la migrazione
        if os.path.exists(vecchio):
            ids = {d.get('id') for d in dati}
            dati += [d for d in _leggi(vecchio) if d.get('id') not in ids]
        return dati
    p = percorso(c)
    if not os.path.exists(p):
        return {} if c == 'stato' else []
    return _leggi(p)


def aggiorna_indice():
    ind = {}
    for c in MENSILI:
        cart = os.path.join(BASE, c)
        mesi = {}
        if os.path.isdir(cart):
            for nome in sorted(os.listdir(cart), reverse=True):
                if re.match(r'^\d{4}-\d{2}\.json$', nome):
                    mesi[nome[:7]] = len(_leggi(os.path.join(cart, nome)))
        ind[c] = mesi
    _scrivi_file(os.path.join(BASE, 'indice.json'), ind)


def scrivi(c, dati):
    if c == 'stato':
        _scrivi_file(percorso(c), dati); return
    chiave = 'dal' if c == 'sommari' else ('aperta' if c == 'evidenza' else 'data')
    dati.sort(key=lambda d: (str(d.get(chiave, '')), d['id']), reverse=True)
    if c not in MENSILI:
        _scrivi_file(percorso(c), dati); return
    cart = os.path.join(BASE, c)
    os.makedirs(cart, exist_ok=True)
    per_mese = {}
    for d in dati:
        per_mese.setdefault(str(d.get('data', ''))[:7], []).append(d)
    for mese, docs in per_mese.items():
        _scrivi_file(os.path.join(cart, mese + '.json'), docs)
    for nome in os.listdir(cart):
        if nome.endswith('.json') and nome[:7] not in per_mese:
            os.remove(os.path.join(cart, nome))
    if os.path.exists(percorso(c)):
        os.remove(percorso(c))
    aggiorna_indice()


def fonti_ok(fonti, dove, err):
    if not isinstance(fonti, list):
        err.append(f'{dove}: fonti deve essere una lista')
        return
    for f in fonti:
        if not isinstance(f, dict) or not f.get('nome'):
            err.append(f'{dove}: fonte senza nome')
        u = (f or {}).get('url')
        if u and not str(u).startswith(('http://', 'https://')):
            err.append(f'{dove}: url non valido {u}')


def controlla_doc(c, d):
    err = []
    i = d.get('id', '?')
    if c == 'notizie':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        if i != f"{d.get('data')}_{d.get('area')}": err.append(f'{i}: id deve essere data_area')
        for k, v in enumerate(d.get('voci') or []):
            if not v.get('titolo'): err.append(f'{i} voce {k}: titolo mancante')
            if v.get('natura') not in NATURE: err.append(f'{i} voce {k}: natura non valida')
            if 'importanza' in v and not (isinstance(v['importanza'], int) and v['importanza'] > 0): err.append(f'{i} voce {k}: importanza non valida')
            fonti_ok(v.get('fonti', []), f'{i} voce {k}', err)
        if not d.get('voci'): err.append(f'{i}: nessuna voce')
    elif c == 'editoriali':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if i != d.get('data'): err.append(f'{i}: id deve essere la data')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        for k in ('titolo', 'testo'):
            if not d.get(k): err.append(f'{i}: {k} mancante')
        fonti_ok(d.get('fonti', []), i, err)
        nf = {int(f.get('n', k + 1)) for k, f in enumerate(d.get('fonti') or [])}
        for n in set(int(x) for x in re.findall(r'\[(\d{1,2})\]', d.get('testo', ''))):
            if n not in nf: err.append(f'{i}: rimando [{n}] senza fonte')
        ri = d.get('richiama')
        if ri is not None:
            if not isinstance(ri, list) or not all(DATA.match(str(x)) and str(x) < str(d.get('data', '')) for x in ri):
                err.append(f'{i}: "richiama" deve essere una lista di date AAAA-MM-GG di editoriali anteriori')
            else:
                esistenti = {x.get('data') for x in carica('editoriali')}
                for x in ri:
                    if x not in esistenti: err.append(f'{i}: "richiama" {x}: editoriale inesistente')
        pr = d.get('precedente')
        if pr is not None:
            if not DATA.match(str(pr)) or str(pr) >= str(d.get('data', '')):
                err.append(f'{i}: "precedente" deve essere la data AAAA-MM-GG di un editoriale anteriore')
            elif not any(x.get('data') == pr for x in carica('editoriali')):
                err.append(f'{i}: "precedente" {pr}: editoriale inesistente')
        car = d.get('carta')
        if car:
            for k in ('paesi', 'secondari'):
                for p in car.get(k, []):
                    if not (re.match(r'^\d{3}$', str(p)) or str(p) in ('Kosovo', 'Somaliland', 'N. Cyprus')):
                        err.append(f'{i}: codice paese non valido {p}')
    elif c == 'letture':
        if not DATA.match(str(d.get('data', ''))): err.append(f'{i}: data mancante o errata')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        if i != f"{d.get('data')}_{d.get('area')}": err.append(f'{i}: id deve essere data_area')
        if not d.get('titolo'): err.append(f'{i}: titolo mancante')
        t = d.get('testo') or ''
        n = len(t.split())
        if n < 60 or n > 160: err.append(f'{i}: testo di {n} parole (servono 60-160)')
        f = d.get('fonte') or {}
        for k in ('nome', 'prospettiva', 'lingua', 'url'):
            if not f.get(k): err.append(f'{i}: fonte.{k} mancante')
        if f.get('url') and not str(f['url']).startswith(('http://', 'https://')): err.append(f'{i}: url non valido')
        if f.get('data') and not DATA.match(str(f['data'])): err.append(f'{i}: fonte.data deve essere AAAA-MM-GG')
    elif c == 'sommari':
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
        for k in ('dal', 'al'):
            if not DATA.match(str(d.get(k, ''))): err.append(f'{i}: {k} mancante')
    elif c == 'evidenza':
        if not d.get('titolo'): err.append(f'{i}: titolo mancante')
        if d.get('area') not in AREE: err.append(f'{i}: area non valida')
    elif c == 'rettifiche':
        dt = str(d.get('data', ''))
        if not DATA.match(dt): err.append(f'{i}: data mancante o errata (giorno della rettifica, AAAA-MM-GG)')
        if not str(i).startswith(dt + '_'): err.append(f'{i}: id deve cominciare con la data della rettifica e "_"')
        if d.get('tipo') not in TIPI_RETTIFICA: err.append(f'{i}: tipo deve essere uno di {", ".join(TIPI_RETTIFICA)}')
        if not d.get('doc'): err.append(f'{i}: doc mancante (id del documento corretto)')
        nc = len(str(d.get('cosa') or '').split())
        if not 8 <= nc <= 80: err.append(f'{i}: "cosa" di {nc} parole (8-80: che cosa diceva di sbagliato e che cosa dice ora)')
        dd = str(d.get('doc', ''))[:10]
        if d.get('tipo') != 'crisi' and DATA.match(dd) and DATA.match(dt) and dd > dt:
            err.append(f'{i}: la rettifica è anteriore al documento che corregge')
        fonti_ok(d.get('fonti', []), i, err)
    return err


def controlla_tutto():
    err, avvisi = [], []
    for c in MENSILI:
        if os.path.exists(percorso(c)): err.append(f'{c}: esiste ancora il file unico dati/{c}.json (formato vecchio)')
        cart = os.path.join(BASE, c)
        for nome in (os.listdir(cart) if os.path.isdir(cart) else []):
            if nome.endswith('.json'):
                for d in _leggi(os.path.join(cart, nome)):
                    if not str(d.get('data', '')).startswith(nome[:7]):
                        err.append(f'{c}/{d.get("id")}: si trova nel file del mese sbagliato ({nome})')
    for c in COLL:
        ids = set()
        for d in carica(c):
            if d.get('id') in ids: err.append(f'{c}: id doppio {d.get("id")}')
            ids.add(d.get('id'))
            err += [f'{c}/{e}' for e in controlla_doc(c, d)]
            avvisi += [f'{c}/{e}' for e in regole_doc(c, d)]
    st = carica('stato')
    if not isinstance(st, dict): err.append('stato: deve essere un oggetto')
    pi = os.path.join(BASE, 'indice.json')
    if os.path.exists(pi):
        ind = _leggi(pi)
        for c in MENSILI:
            cart = os.path.join(BASE, c)
            reale = {n[:7]: len(_leggi(os.path.join(cart, n))) for n in (os.listdir(cart) if os.path.isdir(cart) else []) if n.endswith('.json')}
            if ind.get(c) != reale:
                avvisi.append(f'indice: i mesi di {c} non corrispondono ai file (si corregge con la prossima pubblicazione)')
    return err, avvisi


def main(a):
    if a[:1] == ['--migra']:
        for c in MENSILI:
            scrivi(c, carica(c))
        print('Migrazione ai file mensili completata.'); return
    if a[:1] == ['--prova-quadro'] and len(a) == 2:  # controlla una bozza del Quadro generale senza salvarla
        doc = json.loads(open(a[1], encoding='utf-8').read())
        doc['id'] = doc.get('data')
        e = controlla_doc('editoriali', doc) + regole_doc('editoriali', doc)
        if doc.get('genere') != 'quadro': e.append('manca "genere": "quadro"')
        print('Non valido:\n' + '\n'.join(e) if e else 'Valido'); sys.exit(1 if e else 0)
    if a[:1] == ['--controlla']:
        e, av = controlla_tutto()
        if av:
            print('AVVISI (regole non rispettate in documenti già pubblicati; non bloccano):')
            print('\n'.join('  ' + x for x in av))
        print('ERRORI:\n' + '\n'.join(e) if e else 'Tutto in ordine.')
        sys.exit(1 if e else 0)
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    c, ident, resto = a[0], a[1], a[2:]
    if c not in COLL + ('stato',):
        sys.exit(f'Collezione sconosciuta: {c}')
    if '--cancella' in resto:
        if c == 'stato': sys.exit('Lo stato non si cancella')
        dati = [d for d in carica(c) if d.get('id') != ident]
        scrivi(c, dati); print(f'Cancellato {c}/{ident}'); return
    fonte = next((x for x in resto if not x.startswith('--')), ident if c == 'stato' else '-')
    testo = sys.stdin.read() if fonte == '-' else open(fonte, encoding='utf-8').read()
    doc = json.loads(testo)
    unisci = '--unisci' in resto
    if c == 'stato':
        st = carica('stato')
        st = {**st, **doc} if unisci else doc
        scrivi('stato', st); print('Stato aggiornato.'); return
    dati = carica(c)
    vecchio = next((d for d in dati if d.get('id') == ident), None)
    if unisci and vecchio:
        doc = {**vecchio, **doc}
    if c == 'evidenza' and vecchio:  # ordine e coordinate non si perdono se la sessione riscrive la scheda
        doc = {**{k: vecchio[k] for k in ('ordine', 'punto') if k in vecchio}, **doc}
    doc['id'] = ident
    e = controlla_doc(c, doc) + regole_doc(c, doc)
    if c == 'editoriali':
        e += regole_serie(doc, dati)
    if c == 'letture':  # decisione di Marco del 9/12: quattro letture al giorno, da quadranti diversi
        stesse = [d for d in dati if d.get('data') == doc.get('data') and d.get('id') != ident]
        if len(stesse) >= 4:
            e.append(f'{ident}: ci sono già {len(stesse)} letture del {doc.get("data")} (massimo 4 al giorno)')
    if c == 'rettifiche' and doc.get('tipo') in TIPI_RETTIFICA:  # il documento corretto deve esistere (solo al salvataggio:
        if not any(x.get('id') == doc.get('doc') for x in carica(TIPI_RETTIFICA[doc['tipo']])):  # le notizie scadono)
            e.append(f'{ident}: {doc["tipo"]} "{doc.get("doc")}" non esiste')
    if e:
        sys.exit('Documento NON salvato:\n' + '\n'.join(e))
    dati = [d for d in dati if d.get('id') != ident] + [doc]
    scrivi(c, dati)
    print(f'Salvato {c}/{ident}')


if __name__ == '__main__':
    main(sys.argv[1:])
