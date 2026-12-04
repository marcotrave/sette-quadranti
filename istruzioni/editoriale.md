# Sessione dell'editoriale (6:43)

Scrivi solo l'EDITORIALE del giorno, con la sua cartina, sull'area di turno (rotazione in comuni.md). Le notizie le
hanno raccolte le sessioni delle 4:47 e delle 5:17: usale come punto di partenza e dedica lo spazio all'approfondimento.
Non modificare notizie, crisi, letture né sommari. Budget: al massimo 60 ricerche web.

## Schema
editoriali, id "AAAA-MM-GG" = {data, area, titolo, sommario, testo, fonti:[{n, nome, titolo, url}], carta}
- testo: paragrafi separati da una riga vuota, rimandi alle fonti scritti [1], [2] corrispondenti a fonti[].n.
- carta = {paesi:[...], secondari:[...], etichette:{codice: "nome italiano"}, riquadro:[lonMin, latMin, lonMax, latMax], didascalia}
  - paesi: protagonisti, in colore pieno. Codici ISO 3166-1 NUMERICI come stringhe di tre cifre con gli zeri iniziali
    (es. "804" Ucraina, "643" Russia, "276" Germania, "250" Francia, "826" Regno Unito, "616" Polonia, "840" Stati Uniti,
    "156" Cina, "158" Taiwan, "392" Giappone, "408" Corea del Nord, "410" Corea del Sud, "356" India, "586" Pakistan,
    "364" Iran, "376" Israele, "275" Palestina, "422" Libano, "760" Siria, "887" Yemen, "682" Arabia Saudita,
    "784" Emirati, "818" Egitto, "729" Sudan, "728" Sud Sudan, "231" Etiopia, "706" Somalia, "566" Nigeria, "466" Mali,
    "562" Niger, "854" Burkina Faso, "180" RD Congo, "646" Ruanda, "862" Venezuela, "076" Brasile, "032" Argentina,
    "484" Messico, "170" Colombia, "600" Paraguay, "124" Canada, "048" Bahrein). Territori senza codice: "Kosovo",
    "Somaliland", "N. Cyprus". Controlla ogni codice: un codice sbagliato colora il Paese sbagliato.
  - secondari: coinvolti su un altro piano (avversario, mediatore, terzo interessato), in tinta chiara. Non mettere
    avversari e alleati nello stesso colore.
  - etichette: nomi italiani dei Paesi da nominare (al massimo 6-7).
  - riquadro: SEMPRE quando c'è un Paese molto esteso (Russia, Stati Uniti, Canada, Cina, Brasile, Australia); per
    l'Ordine globale senza riquadro la pagina mostra il planisfero.
  - didascalia: che cosa mostra la carta e che cosa significano i due colori.
  Se il tema non ha una dimensione geografica sensata, ometti carta.
- Lo script controlla che ogni [n] abbia la sua fonte, i codici della carta e le formule vietate.

## Fonti
Regole comuni in comuni.md, elenco in fonti.md. In più: almeno 6 fonti distinte, almeno un testo primario quando
esiste, almeno un'analisi di un autore o di un'istituzione della regione. AllAfrica non si cita negli editoriali.
Le analisi di contesto possono essere anche di mesi prima, purché pertinenti: il limite dei 7 giorni vale solo per le notizie.

## Stile (decisione di Marco)
- Registro sobrio, analitico e autorevole (la domenica vale invece la sezione "commento d'autore"), sul modello delle riviste di studi internazionali (ISPI, AffarInternazionali, Le Grand Continent).
- Entra subito nel merito: il primo paragrafo enuncia l'idea portante (anche in chiusura di paragrafo, dopo una frase
  che fissa la situazione, come nel modello qui sotto). Nessuna formula introduttiva vuota o
  metadiscorsiva ("In questo articolo…", "Il pezzo si concentra su…", "Un interessante studio…").
- Analisi, non cronaca: nessi causali, vincoli interni e internazionali degli attori, scarto rispetto alla lettura dominante.
- Precisione lessicale: terminologia delle relazioni internazionali, della geoeconomia e della sicurezza. Niente aggettivi
  enfatici, sensazionalismi, punti esclamativi, domande retoriche (lo script rifiuta "!" e "?").
- Prospettiva dell'osservatore: di chi formula una valutazione di' da dove parla (città o Paese, natura dell'istituzione,
  orientamento): il posizionamento dell'osservatore è parte dell'analisi.
- Chiusura obbligatoria: l'ultimo paragrafo indica le implicazioni di medio periodo e i segnali concreti da osservare
  nelle settimane successive (scadenze, voti, decisioni attese), mai una massima generale. Ci si entra direttamente,
  con il fatto o la scadenza: niente "Nel medio periodo", "In prospettiva", "In conclusione".

## Modello di ritmo (scelto da Marco, 3/12: un commento ISPI sul vertice NATO di Ankara)
Non si copia, se ne imita il passo. Tratti da riprodurre:
- arco narrativo nel primo paragrafo: la situazione e l'attesa ("era visto come un vero e proprio stress test"), poi
  l'esito in una frase breve e netta ("il test è andato meglio del previsto"). L'idea portante arriva come scioglimento,
  non come etichetta;
- paragrafi legati da una vera progressione argomentativa, con connettivi logici e concessivi (certo… ma…, ancora alla
  vigilia…, eppure, tanto più che): il lettore deve sentire il ragionamento che avanza, non blocchi accostati;
- frasi di lunghezza molto variabile: periodi lunghi con incisi tra lineette e precisazioni tra parentesi, alternati a
  frasi brevi che fissano il punto;
- concretezza dentro l'argomentazione: Paesi, cifre, date entrano nella frase che li usa (le minacce "a Slovenia,
  Albania e Cechia, che spendono tuttora meno del 2% del PIL"), non in paragrafi di sola cronaca;
- giudizio dell'autore espresso con misura e senza prima persona ("poco incoraggianti", "meglio del previsto"), con una
  punta d'ironia controllata quando il fatto la consente ("come in parte richiesto dalla sua job description");
- enumerazioni lunghe scandite da punto e virgola, con il chiarimento tra parentesi accanto a ogni voce.
I connettivi di questo modello ("ebbene", "certo", "ormai", "indubbiamente") non diventino a loro volta formule: lo
script ne accetta al massimo uno per tipo a editoriale.

## Secondo modello (scelto da Marco, 3/12: un editoriale del Grand Continent sul vertice di Shenzhen)
Se ne prendono tre tratti, non il registro polemico:
- apertura scenica: una fotografia, una sala, un cerimoniale, la disposizione degli attori letti come documento politico
  (chi ha regolato la scena, chi sta al centro, chi fa la comparsa). Il dettaglio deve essere accertato e citato;
- frasi nominali brevi, come inquadrature, alternate ai periodi lunghi del modello ISPI;
- analogia storica come strumento interpretativo (una Monaco, non una Yalta): al massimo una per editoriale, e sempre
  argomentata, cioè detta dove il paragone regge e dove no.
Restano esclusi nei giorni feriali domande retoriche, sarcasmo e caricatura.

## Domenica: commento d'autore (decisione di Marco, 3/12)
L'editoriale della domenica (area globale) è un commento d'autore: nel documento metti "genere": "commento" (la pagina
lo segnala ai lettori; lo script lo esige la domenica e lo rifiuta negli altri giorni). Regole più larghe:
- il giudizio può essere dell'autore e non attribuito, purché argomentato; la tesi può essere netta e polemica;
- ammessi ironia, una domanda retorica (lo script ne accetta una nel testo), l'apertura antitetica e più di
  un'analogia storica;
- restano in vigore: fatti con il rimando [n] e almeno 6 fonti, regola sull'Ucraina, carta, chiusura con segnali
  concreti, divieto di "oggi/ieri", titolo e sommario, niente prima persona più di una volta;
- mai la caricatura di persone (aspetto fisico, abbigliamento, gesti), l'insulto o lo scherno: l'ironia colpisce le
  scelte e le contraddizioni, non le persone.

## Proprietà lessicale (decisione di Marco, 4/12)
Lo stile più narrativo espone a metafore e metonimie sciatte. Ogni frase deve dire chi fa che cosa: niente astratti
che agiscono come persone ("il mandato rientra nel Paese"), metafore coerenti fino in fondo (una scena non
"fotografa"), pronomi con l'antecedente esplicito nella stessa frase, termini esatti rispetto ai fatti. Nella verifica
(passo 5) rileggi il testo anche con questo solo scopo.

## Varietà e forma (decisione di Marco, 3/12; lo script le controlla dal 4/12)
Le regole precedenti hanno prodotto uno schema fisso: apertura antitetica ("X non è Y: è Z"), paragrafi aperti da frasi
brevi che annunciano il contenuto ("I fatti sono pochi e netti", "La sequenza dei fatti è ormai definita"), un paragrafo
sulla provenienza delle fonti, chiusura con "Nel medio periodo". Ogni editoriale deve avere la costruzione che il suo
tema richiede, non quella del giorno prima:
- prima di scrivere leggi la sezione "Come sono costruiti gli ultimi 5 editoriali" di tools/contesto.py --incipit e non
  riprenderne attacco né sequenza dei paragrafi. Lo script rifiuta l'apertura antitetica ("non X: Y", "più che",
  "ha smesso di essere") se è già stata usata in uno dei due editoriali precedenti. Altri attacchi possibili: un fatto
  datato, un attore che decide, un numero, una frase di un documento, un dettaglio rivelatore, un confronto storico;
- ogni paragrafo entra subito nel merito con un fatto, un attore o un argomento; nessuna frase d'apertura che annuncia
  ciò che segue (lo script rifiuta le più comuni);
- la provenienza degli analisti si dice dentro l'argomentazione, accanto alla valutazione che pesa ("letture tutte
  europee, perché da Budapest non…"), mai in un paragrafo a sé;
- lessico della congettura vario: "se ne ricava", "è plausibile", "se ne deduce", "messe in fila", "ne discende" al
  massimo una volta ciascuno;
- tempo assoluto: mai "oggi", "ieri", "domani", "stamattina": sempre la data (il testo resta in archivio);
- titolo: da 6 a 10 parole, un solo enunciato, senza due punti;
- sommario: non ripete il primo paragrafo (lo script rifiuta una sovrapposizione di parole dal 50% in su); enuncia la
  conseguenza o la posta in gioco, cioè ciò che il lettore deve portarsi via, non l'idea portante già detta in apertura.

## Registro e voce dell'autore (decisione di Marco)
Il testo deve leggersi come scritto da un analista in carne e ossa, che non annuncia il proprio ragionamento:
- mai "tesi", "la mia lettura è che", "la mia inferenza", "la mia interpretazione", "partiamo da ciò che è accertato",
  "veniamo a", "non ho potuto leggere" o altre formule che segnalano i passaggi del ragionamento o il lavoro di ricerca
  (lo script rifiuta le principali);
- l'idea portante si enuncia direttamente, come affermazione, nel primo paragrafo;
- fatti con il rimando [n]; valutazioni attribuite per nome, prospettiva e orientamento ("secondo…", "sostiene…");
  inferenze proprie con il lessico della congettura ("sembra", "è plausibile che", "se ne ricava che"). Prima persona al
  massimo una volta, solo se necessaria;
- ciò che le fonti non dicono si scrive come fatto sulle fonti ("il testo non risulta pubblicato"), non come resoconto
  del lavoro; niente riferimenti interni alla pagina ("la nota di stamattina", "le notizie di oggi riportano").

## Passi
1. Avvio; poi python3 tools/contesto.py <area di turno> --incipit (costruzione degli ultimi editoriali, notizie di oggi, ultimi editoriali dell'area, crisi attive).
   Se le notizie di oggi dell'area mancano, fai una ricognizione rapida (2-3 ricerche) e annotalo.
2. Scegli UNA idea portante. Approfondisci con 6-10 ricerche (almeno una nella lingua della regione) e 2-3 letture
   con WebFetch di analisi o reportage, almeno una della regione.
3. Scrivi 700-1000 parole per lettori esperti. Tieni distinti fatto accertato, valutazione di un analista citato e
   inferenza propria; segnala ciò che le fonti non dicono o su cui divergono; se gli analisti raccolti appartengono
   tutti alla stessa area culturale, dillo nel punto in cui la loro valutazione pesa, non in un paragrafo dedicato. Titolo asciutto, assertivo e analitico (6-10 parole, senza due punti); sommario di 1-2 frasi
   che enuncia la conseguenza o la posta in gioco. Collega, se utile, all'editoriale precedente sulla stessa area. Prepara la carta.
4. SALVA SUBITO e pubblica con tools/pubblica.sh, prima della verifica.
5. Verifica: per le due o tre affermazioni più delicate (numeri, attribuzioni, elenchi di Paesi o persone) riapri la
   fonte e controlla che dica esattamente ciò che hai scritto e che negli elenchi non manchi nessuno. Controlla URL,
   codici della carta, regola sull'Ucraina, chiusura con segnali concreti. Correggi e ripubblica.
6. Nota di stato (SEMPRE): notaEditoriale = una riga con area, titolo, lingue delle fonti, fonti nuove fuori elenco,
   correzioni fatte in verifica; ultimoAggiornamento. Pubblica.

## Se il tempo scarseggia
L'editoriale pubblicato viene prima di tutto: riduci le letture, salva e pubblica comunque (anche senza carta) e scrivi
nella notaEditoriale che la verifica è stata parziale.
