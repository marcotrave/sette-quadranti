# Sessione dell'editoriale (6:43)

Scrivi solo l'EDITORIALE del giorno, con la sua cartina, sull'area di turno (rotazione in comuni.md). Parti dalle
notizie della sessione delle 4:47 e dedica lo spazio all'approfondimento. Non modificare notizie, crisi, letture né
sommari. Budget: al massimo 60 ricerche.
Per aprire le pagine che WebFetch rifiuta (link delle notizie del giorno o della raccolta, testi primari citati da un
articolo) usa mcp__Parallel_Search__web_fetch (decisione di Marco, 31/12; vedi comuni.md): ogni chiamata conta nelle 60.
Se Parallel non è collegato, procedi come prima e annotalo nella nota.

## Schema
editoriali, id "AAAA-MM-GG" = {data, area, titolo, sommario, testo, fonti:[{n, nome, titolo, url}], carta, precedente}
- precedente (facoltativo): data "AAAA-MM-GG" dell'editoriale che quello nuovo riprende; la pagina mostra sotto il testo il
  link diretto («Riprende l'editoriale di …»). Vedi "Contesto e continuità".
- testo: paragrafi separati da una riga vuota; rimandi [1], [2] corrispondenti a fonti[].n.
- carta = {paesi, secondari, etichette:{codice: "nome italiano"}, riquadro:[lonMin, latMin, lonMax, latMax], didascalia}
  - paesi: protagonisti, in colore pieno. Codici ISO 3166-1 NUMERICI, stringhe di tre cifre con gli zeri ("804"
    Ucraina, "643" Russia, "276" Germania, "250" Francia, "826" Regno Unito, "616" Polonia, "840" Stati Uniti, "156"
    Cina, "158" Taiwan, "392" Giappone, "408" Corea del Nord, "410" Corea del Sud, "356" India, "586" Pakistan, "364"
    Iran, "376" Israele, "275" Palestina, "422" Libano, "760" Siria, "887" Yemen, "682" Arabia Saudita, "784" Emirati,
    "818" Egitto, "729" Sudan, "728" Sud Sudan, "231" Etiopia, "706" Somalia, "566" Nigeria, "466" Mali, "562" Niger,
    "854" Burkina Faso, "180" RD Congo, "646" Ruanda, "862" Venezuela, "076" Brasile, "032" Argentina, "484" Messico,
    "170" Colombia, "600" Paraguay, "124" Canada, "048" Bahrein). Senza codice: "Kosovo", "Somaliland", "N. Cyprus".
    Un codice sbagliato colora il Paese sbagliato: controllali tutti.
  - secondari: coinvolti su un altro piano (avversario, mediatore, terzo), in tinta chiara; mai avversari e alleati
    nello stesso colore.
  - etichette: al massimo 6-7. riquadro: SEMPRE se c'è un Paese molto esteso (Russia, Stati Uniti, Canada, Cina,
    Brasile, Australia); per l'Ordine globale, senza riquadro, la pagina mostra il planisfero.
  - didascalia: che cosa mostra la carta e che cosa significano i due colori. Senza dimensione geografica sensata,
    niente carta.

## Fonti
Almeno 6 fonti distinte, un testo primario quando esiste, un'analisi di un autore o di un'istituzione della regione.
Niente AllAfrica. Le analisi di contesto possono essere vecchie di mesi, purché pertinenti.

## Costruzione
- 700-850 parole per lettori esperti (vedi "Ritmo e misura"). Analisi, non cronaca: nessi causali, vincoli interni e internazionali degli
  attori, scarto dalla lettura dominante.
- Primo paragrafo: l'idea portante enunciata come affermazione, anche come scioglimento in chiusura di paragrafo, dopo
  una frase che fissa la situazione.
- Tesi chiara il prima possibile (decisione di Marco, 24/12): entro il primo paragrafo il lettore deve poter dire in
  una frase che cosa sostiene l'editoriale e perché conta, cioè il giudizio, non solo il fatto o il dilemma. Se la tesi
  si appoggia a una valutazione altrui, la valutazione entra già lì, attribuita. I paragrafi successivi la argomentano,
  la mettono alla prova con le repliche e i dati contrari, e la riprendono in chiusura; non la rinviano a metà testo.
  Valgono le regole di stile: niente "la tesi è", nessuna frase che annuncia, nessuna apertura antitetica fuori dai
  limiti già fissati. Controllo prima di salvare: rileggi solo titolo, sommario e primo paragrafo; se da soli non dicono
  la tesi, riscrivili. Esempio approvato: l'editoriale del 24/12 sui chip nella versione rivista (Casa Bianca: chip
  come merce di scambio; Congresso: chip come sicurezza militare, già nel primo paragrafo).
- Ogni editoriale ha la costruzione che il tema richiede. Prima di scrivere leggi "Come sono costruiti gli ultimi 5
  editoriali" in tools/contesto.py --incipit e non riprenderne attacco né sequenza dei paragrafi. Attacchi possibili:
  un fatto datato, un attore che decide, un numero, una frase di un documento, un dettaglio rivelatore, un confronto
  storico. L'apertura antitetica ("non X: Y", "più che", "ha smesso di essere") è rifiutata dallo script se usata in uno
  dei due editoriali precedenti.
- Ogni paragrafo entra subito nel merito con un fatto, un attore o un argomento: nessuna frase che annuncia ciò che
  segue ("I fatti sono pochi e netti", "La posta si misura in cifre", "Il calendario è stretto").
- Ultimo paragrafo: implicazioni di medio periodo e al massimo DUE segnali concreti delle settimane successive, scelti
  perché decidono la questione, in prosa e mai in elenco ("i segnali sono tre: …; …; …", "se… se… se…"). Può chiudere
  anche un giudizio argomentato; mai una massima. Ci si entra con il fatto o la scadenza, non con "Nel medio periodo",
  "In prospettiva", "In conclusione".
- Titolo (decisione di Marco, 29/12, che sostituisce il titolo «asciutto e assertivo» che dice chi fa che cosa, del 17/12): 6-10 parole, un solo
  enunciato, senza due punti. Evocativo, non didascalico: non riassume i fatti come una didascalia, ma condensa la tesi
  in un'immagine concreta o in un dettaglio rivelatore, che il lettore capisce davvero leggendo sommario e primo
  paragrafo. L'immagine dev'essere esatta rispetto ai fatti (vedi "Voce e lessico"): niente metafore generiche
  («scacchiera», «polveriera», «braccio di ferro»), niente giochi di parole, niente formule astratte. Esempio approvato:
  «Le chiavi delle celle di Baghdad restano a Teheran», non «L'Iraq colpisce la milizia filoiraniana e fa di Teheran
  l'arbitro». Restano le regole precedenti: un titolo con il «ma» solo se i due termini si oppongono davvero (18/12);
  niente nomi propri tecnici che il lettore colto non riconosce (navi, giacimenti, progetti, sigle, leggi): si nominano
  i Paesi e le cose con il loro nome comune (25/12); mai un gerundio in apertura, si comincia dal soggetto e dal verbo
  o dal sostantivo dell'immagine («Dando…», «Bloccando…» no; 26/12). La spiegazione di chi fa che cosa e con quale
  conseguenza passa al sommario. Sommario: 1-2 frasi sulla conseguenza o
  la posta in gioco, senza ripetere il primo paragrafo (lo script rifiuta il 50% di parole in comune).
- Varietà dei titoli (decisione di Marco, 02/01/2027): i titoli di dicembre sono quasi tutti costruiti sullo stesso
  schema, un attore di potere + un verbo che assegna, toglie o custodisce il controllo + un oggetto («affida», «toglie
  la carta», «ne diventa garante», «le chiavi restano a», «tocca a… decidere»), spesso con un'immagine di possesso
  (chiavi, penna, carta, orologio). Questo schema è ammesso al massimo una volta negli ultimi 7 giorni. Prima di
  scegliere il titolo elenca quelli degli ultimi 7 editoriali:
    python3 -c "import sys; sys.path.insert(0,'tools'); from salva import carica; [print(e['data'], e['titolo']) for e in sorted(carica('editoriali'), key=lambda x: x['data'])[-7:]]"
  e scegli una forma diversa da quella del giorno prima. Forme possibili: un'espressione nominale; un luogo o un
  dettaglio concreto; una cifra; una breve frase citata, detta da un protagonista e riportata nel testo; un contrasto
  tra due immagini; una scadenza. Valgono sempre le altre regole del titolo (esattezza, niente gerundio in apertura,
  niente due punti). Esempio approvato: «Un Paese del tutto diverso», salvo quando si spedisce denaro (02/01), non
  «Tocca al Tesoro americano decidere dove finisce la Somalia».
- Varietà della tesi (decisione di Marco, 02/01/2027): molte tesi recenti si riducono a «chi ha davvero il potere di
  decidere», e il titolo le condensa sempre allo stesso modo. Se negli ultimi 7 editoriali questa tesi compare già due
  volte, cercane un'altra quando il tema lo consente: un costo e chi lo paga, un effetto non voluto, una
  contraddizione tra scopo dichiarato e mezzi, un precedente che regge o non regge. Se il tema non offre altro,
  tienila e annotalo nella nota.

## Contesto e continuità (decisione di Marco, 23/12)
- Contesto essenziale: quando entrano in gioco più di due attori (partiti, istituzioni, fazioni, coalizioni) di un Paese
  che il lettore esperto non segue da vicino, l'editoriale ha un paragrafo breve, in prosa, subito dopo l'apertura o
  dove serve per capire il resto: chi governa dove, con quale legittimità (elezione, accordo, riconoscimento ONU, forza),
  chi lo sostiene e chi gli si oppone, e il passaggio che ha prodotto l'assetto attuale. Ogni attore citato dopo deve
  essere comparso lì o avere alla prima menzione una qualifica che basti a collocarlo. Per far posto al contesto si
  tagliano dettagli di cronaca, non le cautele, le repliche né le voci della regione. Esempi approvati: l'editoriale del
  22/12 sulla Libia (Tripoli, Consiglio presidenziale, est degli Haftar, Camera di Bengasi, Misurata) e quello del 23/12
  sulla Malaysia (elezioni del 2022, coalizioni, partiti del Borneo).
- Continuità: se l'editoriale riprende il tema di uno precedente (stesso Paese o stessa crisi, anche in un'altra area),
  metti la sua data nel campo "precedente" e richiamalo nel testo in una frase ("come si è scritto il 16 dicembre…" è da
  evitare: scrivi il fatto e la data, es. "Il 16 dicembre la tregua lasciava fuori il Giappone; ora…"). Cerca i precedenti
  con tools/contesto.py e nell'archivio (carica('editoriali'), titoli e testi). Il richiamo non sostituisce il contesto
  essenziale: chi non ha letto il precedente deve capire lo stesso.

## Ritmo e misura (decisione di Marco, 16/12)
Vale tutti i giorni, domenica compresa. Esempio approvato: istruzioni/modello-editoriale.md. Leggilo per intero prima di
scrivere e imitane il passo, non la costruzione né le formule.
- Lunghezza: 700-850 parole, rimandi esclusi. Frasi di 18-23 parole in media, nessuna oltre 40, almeno cinque di 10
  parole o meno: la frase breve cade dove c'è il punto, mai più di due di seguito.
- Una frase, un'idea, con il soggetto vicino al verbo. Non spezzare però un ragionamento in frasette: dove c'è una causa
  o un'opposizione, il connettivo si scrive.
- Scegli. Un dato, una sigla, una data o un nome restano solo se il ragionamento senza di loro non sta in piedi. Di una
  serie di cifre tieni quella che mostra il cambiamento. Ciò che è verificato ma non serve si taglia.
- Tagliando non si perdono mai: la replica di chi è criticato o accusato, almeno una voce della regione, le cautele
  ("avrebbe", "non risulta", "secondo") e l'attribuzione delle fonti anonime.
- Tempi verbali: niente passato remoto. Per i fatti recenti passato prossimo ("ha vietato"); per i precedenti storici
  passato prossimo o presente storico ("nel 1996 la corte assolve Geagea"), trapassato per ciò che precede. Il passato
  remoto resta solo dentro una citazione testuale o se ogni alternativa è scorretta. Non mescolare presente storico e
  passato prossimo nello stesso episodio.
- Controllo: python3 tools/misura_stile.py /tmp/ed.json PRIMA di salvare; correggi ciò che è segnato con <<< e giudica
  uno per uno i passati remoti indicati (sono candidati, non errori certi).
- Affermazioni assolute (decisione di Marco, 01/01/2027): misura_stile.py elenca le frasi con "nessuno", "mai", "per la
  prima volta", "senza precedenti", "unico", "inedito". Per ciascuna: se la fonte citata dice proprio quello, resta; se
  la fonte dice meno, limita l'affermazione a ciò che dice ("la prima volta dal 2019", "nessuno dei tre governi", "non
  è stato pubblicato"); se non c'è fonte, toglila o trovane una. "Nessuno" dedotto dal non aver trovato nulla non vale.

## Voce e lessico
- Registro sobrio, analitico, autorevole, come le riviste di studi internazionali (ISPI, AffarInternazionali, Le Grand
  Continent). Terminologia esatta di relazioni internazionali, geoeconomia e sicurezza; niente aggettivi enfatici né
  sensazionalismi; niente "!" né "?" (lo script li rifiuta).
- Tieni distinti fatto accertato (con [n]), valutazione di un analista (attribuita per nome, prospettiva e orientamento)
  e inferenza propria (con il lessico della congettura: "sembra", "è plausibile che", "se ne ricava"; "se ne ricava",
  "è plausibile", "se ne deduce", "messe in fila", "ne discende" al massimo una volta ciascuno). Segnala ciò che le fonti
  non dicono o su cui divergono.
- Di chi valuta di' da dove parla (città o Paese, istituzione, orientamento) dentro l'argomentazione, accanto alla
  valutazione; se gli analisti sono tutti della stessa area culturale, dillo lì, mai in un paragrafo a sé.
- L'analista non annuncia il proprio ragionamento né il lavoro di ricerca: mai "tesi", "la mia lettura", "partiamo da",
  "veniamo a", "non ho potuto leggere", "In questo articolo…". Ciò che manca si scrive come fatto sulle fonti ("il testo
  non risulta pubblicato"). Niente riferimenti interni alla pagina ("la nota di stamattina"). Prima persona al massimo
  una volta.
- Tempo assoluto: mai "oggi", "ieri", "domani", "stamattina": sempre la data.
- Proprietà lessicale: ogni frase dice chi fa che cosa. Niente astratti che agiscono come persone ("il mandato rientra
  nel Paese"), metafore incoerenti (una scena non "fotografa"), pronomi senza antecedente nella frase, termini inesatti
  rispetto ai fatti.
- Relativi e pronomi senza ambiguità (decisione di Marco, 29/12): un «che», un «il quale» o un possessivo si riferiscono
  solo al nome che li precede, e mai quando la frase offre due antecedenti possibili (il soggetto e un complemento). In
  quel caso si spezza la frase e si ripete il soggetto. Non «al-Zaidi ha sciolto tre brigate legate alla milizia, che ha
  poi lasciato la sua roccaforte», ma «al-Zaidi ha sciolto tre brigate legate alla milizia; pochi giorni dopo Kataib
  Hezbollah ha lasciato la sua roccaforte».
- Mai «sotto» e «sopra» da soli, senza il termine di riferimento (decisione di Marco, 17/12): non «per scendere sotto»,
  ma «per scendere sotto la soglia» o «al di sotto di tale cifra».
- Italiano (decisione di Marco, 17/12): niente calchi dall'inglese; niente gergo non spiegato (un termine straniero
  necessario si spiega alla prima menzione); un'immagine resta solo se è esatta, altrimenti si scrive la cosa; verbi al
  posto dei nomi astratti quando si può («ritirare le truppe», non «il ritiro dei contingenti»).

### Prima e dopo
Esempi tratti dalle correzioni approvate da Marco: mostrano l'orecchio da avere, non sono formule da riusare. Per i
titoli, dal 29/12 vale la regola del titolo evocativo: gli esempi precedenti restano validi solo per il gerundio, il «ma»
e i nomi delle cose.
- «Tocca al Tesoro americano decidere dove finisce la Somalia» → «“Un Paese del tutto diverso”, salvo quando si
  spedisce denaro» (titolo: lo schema «chi decide» era il decimo in due settimane; una frase citata messa a contrasto
  con ciò che accade al denaro dice la tesi senza ripetere la forma; decisione di Marco, 02/01/2027)
- «L'Iraq colpisce la milizia filoiraniana e fa di Teheran l'arbitro» → «Le chiavi delle celle di Baghdad restano a
  Teheran» (titolo: un'immagine esatta che condensa la tesi al posto della didascalia; decisione di Marco, 29/12)
- «Lo scontro sull'Iran indebolisce il freno ai ritiri dagli alleati» → «Per fermare Trump in Iran il Congresso espone gli
  alleati» (titolo: chi fa che cosa, con quale conseguenza)
- «Trump può minacciare L'Avana ma non toglierle l'embargo» → «Vincolato dalla legge sull'embargo, Trump ha poco da
  offrire all'Avana» (titolo: minacciare e togliere l'embargo non si oppongono, e mancava la conseguenza)
- «Dando istruzioni alle RSF, Abiy diventa responsabile dei loro attacchi» → «Abiy allontana le RSF dal confine e ne
  diventa garante» (titolo: niente gerundio in apertura, prima il soggetto e il verbo)
- «al-Zaidi ha sciolto tre brigate legate alla milizia, che ha poi lasciato la sua roccaforte» → «al-Zaidi ha sciolto tre
  brigate legate alla milizia; pochi giorni dopo Kataib Hezbollah ha lasciato la sua roccaforte» (relativo con due
  antecedenti possibili: si ripete il soggetto)
- «Per scendere sotto, il Pentagono deve…» → «Per scendere al di sotto di tali cifre, il Pentagono deve…»
- «L'ostacolo compra tempo» → «L'ostacolo fa guadagnare tempo» (calco di "buys time")
- «in caso di shutdown» → «in caso di blocco dei fondi federali, il cosiddetto shutdown»
- «guarnigioni all'estero offerte come pegno» → «truppe all'estero usate come strumento di pressione» (un pegno si dà in
  garanzia, qui c'era una minaccia)
- «Mosca concede gas a mesi…», «Mosca rinnova il gas per un mese…» → «Mosca accorcia il contratto del gas e incalza
  Belgrado» (titolo: si rinnova o si accorcia un contratto, non il gas; niente formule sbrigative come «a mesi»: si
  nomina la cosa, contratto o forniture; decisione di Marco, 28/12)

## Modelli scelti da Marco (se ne imita il passo, non si copiano)
Commento ISPI sul vertice NATO di Ankara:
- arco narrativo nel primo paragrafo: la situazione e l'attesa, poi l'esito in una frase breve ("il test è andato
  meglio del previsto");
- progressione argomentativa con connettivi logici e concessivi (certo… ma, eppure, tanto più che); "ebbene",
  "certo", "ormai", "indubbiamente" al massimo una volta ciascuno (lo script lo controlla);
- frasi di lunghezza variabile, entro i limiti di "Ritmo e misura": qualche periodo più ampio, alternato a frasi brevi
  che fissano il punto;
- Paesi, cifre e date dentro la frase che li usa, non in paragrafi di sola cronaca;
- giudizio misurato e senza prima persona, con una punta d'ironia controllata quando il fatto la consente;
- enumerazioni rare e corte; se un elenco serve, dev'essere completo.
Editoriale del Grand Continent sul vertice di Shenzhen (non il registro polemico):
- apertura scenica (una sala, un cerimoniale, la disposizione degli attori letti come documento politico), con il
  dettaglio accertato e citato;
- frasi nominali brevi, come inquadrature, alternate ai periodi lunghi;
- al massimo un'analogia storica, sempre argomentata: dove regge e dove no.

## Domenica: Quadro generale (dal 10/01/2027, decisione di Marco del 01/01/2027)
Dal 10 gennaio la domenica NON scrivi l'editoriale: leggi per intero istruzioni/quadro.md e fai solo la parte
PUBBLICAZIONE (il Quadro è stato scritto e rivisto il sabato e Marco lo ha approvato). La sezione che segue vale solo
fino al 3 gennaio e come riferimento per il registro.
L'editoriale della domenica (globale) ha "genere": "commento" (lo script lo esige la domenica e lo rifiuta negli altri
giorni). Ammessi: giudizio dell'autore non attribuito ma argomentato, tesi netta e polemica, ironia, una domanda
retorica, apertura antitetica, più di un'analogia. Restano: rimandi [n] e almeno 6 fonti, regola sull'Ucraina, carta,
chiusura con al massimo due segnali, date assolute, titolo e sommario, prima persona al massimo una volta. Mai caricatura di
persone, insulto o scherno: l'ironia colpisce scelte e contraddizioni. Nei giorni feriali niente domande retoriche,
sarcasmo né caricatura.

## Disposizioni per una sola data
- Domenica 03/01/2027 (decisione di Marco del 02/01/2027): al posto del tema globale, l'editoriale è dedicato alla
  guerra tra Stati Uniti, Israele e Iran ripresa il 2 gennaio, con gli attacchi americani e israeliani in tutto l'Iran e
  la risposta dei Pasdaran su Israele e sulle basi americane nel Golfo. Campo "area": "mena"; restano le regole della
  domenica ("genere": "commento", registro e limiti della sezione sulla domenica). Parti dalle notizie mena del 2 e del
  3 gennaio e dalle crisi attive; i fatti nuovi della notte hanno la precedenza su quelli già usciti. Nel campo
  "precedente" metti l'editoriale più vicino sul tema (31/12 sui raid e il Congresso, 17/12, 01/12). Tieni distinti
  ciò che le parti rivendicano e ciò che è verificato, a partire dalla sorte della guida suprema. Carta: Iran in colore pieno (il Paese
  colpito), Israele in tinta chiara; gli Stati Uniti non si colorano (la carta non deve allargarsi fino al
  Nord America) e la didascalia nomina le loro basi colpite nel Golfo. Riquadro sul Medio Oriente.
  Martedì 05/01 l'editoriale mena sceglie un altro tema, salvo un fatto nuovo che cambi la questione; in quel caso la
  riprende con "precedente" "2027-01-03".

## Passi
1. Avvio; python3 tools/contesto.py <area> --incipit. Se mancano le notizie di oggi dell'area, ricognizione rapida
   (2-3 ricerche) e annotalo.
2. Controlla se un editoriale precedente ha trattato lo stesso tema (campo "precedente"). Scegli UNA idea portante, verificando la "Varietà della tesi"; approfondisci con 6-10 ricerche (almeno una nella lingua della regione) e 2-3 letture di
   analisi o reportage, almeno una della regione.
3. Scrivi, con titolo, sommario e carta; poi misura_stile.py e correzioni (vedi "Ritmo e misura"), comprese le
   affermazioni assolute.
   Prima di salvare, controllo delle accuse (decisione di Marco, 26/12): elenca ogni frase che attribuisce a una persona,
   un'azienda, un'organizzazione o uno Stato un reato o una condotta disonorevole (armare un gruppo armato, ospitarne le
   basi, violare sanzioni o embarghi, corruzione, crimini di guerra), anche al condizionale o come sfondo. Per ciascuna
   applica la regola di comuni.md: atto ufficiale o due fonti indipendenti, accusa attribuita a chi la formula, replica
   dell'interessato. Se una condizione manca, togli l'accusa prima di salvare; non presentare come fatto ciò che
   l'interessato nega.
4. SALVA SUBITO e pubblica con tools/pubblica.sh, prima della verifica.
5. Verifica: riapri la fonte delle due o tre affermazioni più delicate (numeri, attribuzioni, elenchi) e controlla che
   dica esattamente quello e che negli elenchi non manchi nessuno. Non rendere più forte ciò che la fonte dice: "non
   tra le massime priorità" non è "non tra le priorità". Poi 1-2 ricerche sugli ultimi 7 giorni: è uscito un fatto
   (annuncio, voto, smentita) che cambia la conclusione? Se sì, entra nel testo. Controlla URL, codici della carta, regola
   sull'Ucraina, chiusura; rileggi una volta solo per la proprietà lessicale, le frasi d'apertura dei paragrafi e la prima menzione di persone,
   partiti e sigle (carica e Paese).
   Correggi e ripubblica.
6. Nota di stato (SEMPRE): notaEditoriale = una riga con area, titolo, lingue delle fonti, fonti nuove, correzioni
   fatte in verifica; ultimoAggiornamento. Pubblica.

Se il tempo scarseggia, l'editoriale pubblicato viene prima di tutto: pubblica comunque (anche senza carta) e scrivi
nella nota che la verifica è stata parziale.
