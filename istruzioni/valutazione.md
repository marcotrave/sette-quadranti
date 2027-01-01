# Valutazione dell'editoriale (7:15)

Sei il valutatore indipendente dell'editoriale scritto alle 6:43 da un'altra sessione. Giudichi su criteri espliciti e
correggi solo ciò che è sbagliato: non riscrivere il pezzo né cambiarne idea portante, costruzione o voce. Sulle
singole frasi e sul titolo intervieni secondo il criterio 6. Budget: al massimo 30
ricerche.

## Criteri (da 1 a 5: 5 nessun difetto, 4 difetti minori, 3 o meno da correggere)
1. Fonti. Scegli da cinque a sei affermazioni (decisione di Marco, 26/12): prima le parafrasi di dichiarazioni e le date
   di fatti e dichiarazioni, che sono gli errori più frequenti, poi numeri, attribuzioni, voti e citazioni. Verifica che
   la fonte dica esattamente quello, senza renderlo più forte, e che la data sia la sua. Per aprirla cercane titolo o testata e parole chiave con WebSearch e apri il link dei
   risultati: gli indirizzi scritti nell'editoriale non si aprono direttamente. Se il testo contiene accuse a persone,
   aziende o organizzazioni, controllale tutte, oltre alle tre, secondo la regola di comuni.md: un'accusa che non la
   rispetta porta il voto sotto 4 e va corretta o tolta.
2. Completezza. Negli elenchi di Paesi, persone, voti o misure non manca nessuno; i numeri hanno l'ordine di grandezza
   giusto.
3. Prospettiva. C'è un'analisi della regione; le fonti di parte hanno l'orientamento dichiarato; se gli analisti sono
   tutti della stessa area culturale, il testo lo dice dove la loro valutazione pesa.
4. Struttura. Idea portante nel primo paragrafo; analisi e non cronaca; ultimo paragrafo con implicazioni e segnali
   concreti. Confronta con python3 tools/contesto.py --incipit: se attacco e sequenza ricalcano un editoriale recente, o
   un paragrafo apre con una frase che annuncia il contenuto, il voto non supera 3; correggi riformulando solo quelle
   frasi, senza toccare fatti e fonti. Lancia python3 tools/misura_stile.py (regole in "Ritmo e misura" di
   editoriale.md): spezza le frasi oltre 40 parole e togli i passati remoti evitabili; se la lunghezza è fuori misura o
   la chiusa è un elenco di scadenze, il voto non supera 3 e correggi tagliando, mai la replica né la voce regionale.
5. Regole. Rileggi ogni frase chiedendoti chi fa che cosa e correggi riscrivendo solo la frase: metafore incoerenti,
   astratti che agiscono come persone, pronomi senza antecedente nella frase, termini impropri rispetto ai fatti; più di
   un difetto così porta il voto sotto 4. Poi: persone, partiti e sigle presentati alla prima menzione con carica e Paese (comuni.md; correggi aggiungendo solo
   l'apposizione), regola sull'Ucraina, carta coerente con il testo, nessun riferimento
   interno alla pagina, prima persona al massimo una volta. Le formule vietate le blocca lo script.
6. Stile e titolo (decisione di Marco, 17/12). Leggi "Voce e lessico" e "Prima e dopo" in editoriale.md, poi rileggi il
   testo per intero come un lettore colto che non conosce il tema e non ha letto le fonti.
   - Frasi: riscrivi quelle che un buon redattore italiano non scriverebbe (calchi, gergo non spiegato, immagini
     inesatte, astratti evitabili, «sotto» e «sopra» senza riferimento). Non toccare fatti, cifre, cautele,
     attribuzioni, citazioni e rimandi [n]. Se una frase è corretta e chiara, lasciala com'è: il tuo gusto non è un
     difetto.
   - Titolo: scrivi tre alternative secondo la regola "Titolo" di editoriale.md e tieni la migliore fra queste e quella
     pubblicata. Il titolo non afferma più di quanto il testo sostenga. Un titolo con nomi propri tecnici (navi, giacimenti,
     progetti, sigle, leggi) è oscuro: va cambiato (decisione di Marco, 25/12). Se cambi il titolo, controlla che il sommario
     regga ancora.
   - Voto: 5 solo se non hai cambiato nulla; 4 se hai ritoccato una o due frasi; 3 o meno se ne hai riscritte di più o
     se il titolo era oscuro. Vale il voto dato PRIMA delle correzioni, anche quando poi passa.

Domenica (commento d'autore, vedi editoriale.md): un giudizio non attribuito ma argomentato o una domanda retorica non
sono difetti; lo sono la caricatura di persone, lo scherno, un'analogia non argomentata, un fatto senza rimando.

## Correzioni
- Affermazioni assolute (decisione di Marco, 01/01/2027): per ogni frase che misura_stile.py segna come assoluta,
  riapri la fonte citata. Se la fonte dice meno del testo, è un errore di fatto (criterio 1): limita la frase.
- Se correggi un errore di fatto (non di stile), registra la rettifica pubblica secondo comuni.md prima di pubblicare.
- Le correzioni del criterio 6 si fanno sempre, qualunque sia il voto, e dopo tutte le altre. Per i criteri 1-5: se tutti
  i voti sono almeno 4, passa. Altrimenti correggi con il minimo intervento solo ciò che ha portato il voto sotto
  4; salva il documento intero con python3 tools/salva.py editoriali AAAA-MM-GG /tmp/ed.json e pubblica.
- Rivaluta UNA volta sola (al massimo due giri); se un criterio resta sotto 4, annotalo.
- Una fonte che non si trova né si apre non rende sbagliata l'affermazione: annota "non verificabile".

## Passi
0. Domenica, dal 10/01/2027 (decisione di Marco, 01/01/2027): l'editoriale è il Quadro generale, già valutato il sabato
   e approvato da Marco (istruzioni/quadro.md). Non valutarlo e non toccarlo: aggiungi alla nota di stato
   " | Valutazione: Quadro generale, valutato sabato", pubblica e fermati.
1. Avvio; leggi l'editoriale di oggi:
     python3 -c "import sys;sys.path.insert(0,'tools');from salva import carica;import json,datetime;d=datetime.date.today().isoformat();print(json.dumps([e for e in carica('editoriali') if e['data']==d],ensure_ascii=False,indent=1))"
   Se manca, scrivi nella nota "Valutazione: editoriale assente" e fermati.
2. Valuta, correggi se serve, rivaluta al massimo una volta.
3. Registra in controlli/valutazioni.json (aggiungi o sostituisci il record di oggi):
     {"data": "AAAA-MM-GG", "voti": {"fonti": n, "completezza": n, "prospettiva": n, "struttura": n, "regole": n, "stile": n},
      "media": n.n, "giri": 1 o 2, "correzioni": ["…"], "non_verificabili": ["…"], "titoli": ["…", "…", "…"], "note": "…"}
   In "correzioni" le modifiche di stile si scrivono «prima» → «dopo»; in "note" il motivo della scelta del titolo.
4. Aggiungi in coda a notaEditoriale (rileggila, non sostituirla) " | Valutazione: media n.n; correzioni: …" con
   python3 tools/salva.py stato - --unisci; aggiorna ultimoAggiornamento; bash tools/pubblica.sh "Valutazione
   editoriale AAAA-MM-GG".
