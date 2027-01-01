# Regole comuni a tutte le sessioni di Sette quadranti

Sette quadranti è l'osservatorio di politica internazionale di Marco, insegnante di storia e filosofia, per un pubblico
di esperti, pubblicato su https://settequadranti.it/. Tutto è in italiano. Le sessioni lavorano senza
nessuno presente: non fanno domande, prendono la scelta più ragionevole e la annotano. Il file della sessione
(notizie.md, editoriale.md, letture.md, valutazione.md, controllo.md) aggiunge le regole del suo compito. Le regole le
decide Marco.

## Repository e script
- I dati (dati/editoriali|notizie|letture/AAAA-MM.json, dati/sommari.json, dati/evidenza.json, dati/stato.json) non si
  leggono né si scrivono a mano. Per leggerli in Python:
    import sys; sys.path.insert(0, 'tools'); from salva import carica; notizie = carica('notizie')
- Non modificare index.html, mappa.json, tools/ né istruzioni/ (salvo un errore evidente che blocca la pagina, da
  segnalare nella nota).
- Si scrive SOLO con lo script, da un file di lavoro fuori dal repository (es. /tmp/doc.json):
    python3 tools/salva.py <collezione> <id> /tmp/doc.json            scrive o sostituisce
    python3 tools/salva.py <collezione> <id> /tmp/doc.json --unisci   aggiorna solo i campi dati
    python3 tools/salva.py <collezione> <id> --cancella                cancella
    python3 tools/salva.py stato - --unisci < /tmp/stato.json          aggiorna i campi dello stato
    python3 tools/salva.py --controlla                                 verifica tutti i file
  Lo script rifiuta i documenti che violano schema o regole meccaniche e spiega perché: correggi e riprova, non
  aggirarlo.
- Strumenti, da usare invece di scrivere codice proprio:
    python3 tools/contesto.py [aree]      ultimi 7 giorni: titoli, editoriali, letture, crisi attive
    python3 tools/conta_fonti.py [aree]   testate usate in 7 giorni; >>> = sopra un terzo
    python3 tools/raccolta.py [aree]      titoli delle ultime 36 ore dai feed (da cercare, non da aprire con WebFetch)
    bash tools/richiedi_raccolta.sh       chiede una raccolta fresca e la aspetta (sessione notizie)
- ultimoAggiornamento è sempre l'ora reale: `TZ=Europe/Rome date -Iseconds`.

## Pubblicazione
Dopo ogni unità di lavoro (un'area, una lettura, l'editoriale, le crisi, la nota di stato, una rettifica):
    bash tools/pubblica.sh "<descrizione breve, es. Notizie 2026-12-03: africa>"
Passa all'unità successiva solo dopo aver letto PUBBLICATO. Se stampa ERRORE, correggi e rilancia; se fallisce ancora,
prosegui, riprova al passo successivo e annotalo.

## Rettifiche pubbliche (decisione di Marco, 01/01/2027)
Un testo conta come pubblicato quando è finita la sessione che l'ha scritto. Se correggi un errore di fatto in un testo
di un'altra sessione o di un giorno precedente, registralo: numero, data, nome, carica, attribuzione, luogo, esito, una
fonte che non dice ciò che le si fa dire, un fatto già noto omesso che cambia il senso del passo. Nel dubbio, registra.
Non si registrano stile, lunghezza, titolo, ordine, né la fonte aggiunta a un'affermazione giusta; non si registrano le
correzioni della verifica fatta dalla stessa sessione che ha scritto il testo.
    python3 tools/salva.py rettifiche <oggi>_<id del documento> /tmp/r.json
    r.json = {"data": "<oggi>", "tipo": "editoriale|notizie|lettura|crisi", "doc": "<id>", "cosa": "…", "fonti": [{"nome", "url"}]}
"cosa" (8-80 parole) è scritto per il lettore, in prosa: che cosa diceva il testo, che cosa dice ora e, se serve, su
quale fonte; niente gergo interno (sessione, valutatore, script). Compare nella pagina Rettifiche e in calce al testo.
Pubblica con bash tools/pubblica.sh "Rettifica: <documento>, <cosa>": lo script rifiuta un commit "Rettifica" che non
registra la rettifica.

## Ricerca
- Tetto di 95 chiamate web per sessione (decisione di Marco, 23/12), contando ricerche, pagine aperte e tentativi falliti;
  il file della sessione può dare un budget più basso: tieni il conto. Meglio poche
  ricerche mirate che molte generiche. Prima di cercare guarda tools/contesto.py, per non ricercare fatti già usciti.
- Niente sottoagenti: un'unità alla volta.
- WebSearch sempre in mode "standard". Il mode "extended" (più costoso e lento) solo se valgono tutte e tre:
  (a) il fatto è centrale (area dell'editoriale, crisi in evidenza, area fragile che resterebbe vuota, senza fonte
  regionale o senza lettura); (b) almeno 3 ricerche standard, una nella lingua della regione, hanno dato solo risultati
  vecchi o fuori tema; (c) non hai superato il limite: 1 per notizie, 1 per editoriale, 2 per letture, 0 per le altre.
  Conta come una ricerca. Nella nota: "extended: N, per che cosa, trovato o no".

## Accesso alle pagine
- WebFetch apre SOLO indirizzi comparsi nei risultati di WebSearch di questa sessione: gli altri (link della raccolta,
  homepage, indirizzi scritti a mano) vengono rifiutati dopo circa 5 minuti. Non provarci.
- Per una testata dell'elenco cerca nome + argomento nella sua lingua ("Radio Okapi Uvira") e apri un link dei risultati.
- Errore temporaneo di WebFetch ("no verdict", "transient", "try again"): riprova UNA volta.
- Eccezione (decisioni di Marco, 31/12): le sessioni letture ed editoriale possono aprire i link della raccolta e gli
  indirizzi di articoli trovati in altro modo (notizie del giorno, rimandi interni alle pagine lette) con
  mcp__Parallel_Search__web_fetch (caricalo con ToolSearch). Ogni chiamata conta nel tetto della sessione. Il campo publish_date aiuta a scartare i testi vecchi, ma la data da riportare resta quella letta
  nella pagina.
- Stato di accesso delle testate: in fondo a fonti.md.
- Nelle note distingui "non raggiungibile" (il link non si apre al secondo tentativo) da "non trovata dalla ricerca".

## Regole sulle fonti
1. Se esiste il testo primario (comunicato, sentenza, risoluzione, dichiarazione, dato ufficiale), cercalo e citalo.
2. Testate statali o allineate a un governo e think tank con orientamento marcato o finanziatori rilevanti: dichiarane
   l'orientamento (es. "The National (Abu Dhabi, filogovernativo)") e, se la questione è controversa, bilanciali con
   una fonte di segno diverso.
3. Aggregatori e ripubblicazioni (AllAfrica, NewsNow, Yahoo, Political Wire, MSN, siti che ripubblicano agenzie)
   servono solo a trovare l'originale. Unica eccezione, solo per notizie e crisi: AllAfrica che ripubblica per intero,
   con attribuzione, un articolo di una testata africana DELL'ELENCO, quando l'originale non si trova o non si apre al
   secondo tentativo; si scrive "Radio Okapi (via AllAfrica)" e vale come fonte africana. Mai per testi senza testata
   d'origine, lanci d'agenzia internazionale o testate fuori elenco.
4. Mai tracker automatici, quote di prediction market, content farm, blog anonimi, forum o social (salvo account
   ufficiali di governi o leader, come voce ufficiale). Rio Times e Latin Times solo con una seconda conferma.
5. Solo testi leggibili senza abbonamento: niente NYT, WSJ, FT, Bloomberg, Washington Post, Economist, Foreign Affairs,
   Foreign Policy né articoli per iscritti; se la notizia viene da lì, cita una fonte aperta che la riprende, dicendolo.
6. Citazioni: al massimo 15 parole, una per fonte, il resto parafrasato con struttura e parole proprie (mai una
   traduzione frase per frase). Nel repository non si salvano brani di articoli altrui: è pubblico. Mai inventare URL: solo link dai risultati di
   ricerca, dalle pagine lette o, per le notizie, dalla raccolta alle condizioni di notizie.md. Il sito è pubblico.
7. Fonti fuori elenco: ammesse se identificabili (testata, istituzione o autore con nome), con orientamento dichiarato e
   fuori dalle categorie vietate; segnalale nella nota come "fonti nuove".
8. Cerca anche nella lingua della regione: spagnolo e portoghese per latam; arabo e francese per mena e Sahel;
   francese per l'Africa francofona; ebraico, persiano e turco quando leggibili; russo e ucraino per lo spazio
   post-sovietico; per l'indopacifico le edizioni locali in inglese e, se leggibili, in lingua originale.
9. Per latam, africa, indopacifico e mena consulta fonti e analisi prodotte nella regione (fonti.md) prima delle
   agenzie internazionali.

## Persone, partiti e sigle (tutti i testi)
Il lettore è colto ma non conosce la politica interna di ogni Paese. Alla prima menzione ogni persona ha carica e Paese
("il presidente kazako Kassym-Jomart Tokayev", "il ministro dell'Economia armeno Gevorg Papoyan", "Lilit Dallakyan,
politologa di Erevan"); vale anche per i leader noti, con una formula breve ("il presidente statunitense Donald
Trump"). Ogni partito ha Paese e posizione ("Contratto civile, il partito di governo armeno"; "l'UBP, il partito
nazionalista turco-cipriota"). Ogni sigla si scioglie alla prima menzione, salvo ONU, UE, NATO, USA. Dopo la prima
menzione basta il cognome.

## Attribuzioni in italiano naturale (decisione di Marco, 17/12; tutti i testi, titoli compresi)
Mai "dire", "dichiarare" e simili con oggetto e participio ("Khartoum li dice partiti dall'Etiopia", "fonti militari
dicono i velivoli partiti", "lo dichiara concluso"). Scrivi "secondo X", "X accusa: …" o "X sostiene che …". Restano le
formule giuridiche correnti ("dichiarare nullo", "dichiarare colpevole").

## Capitali al posto dei governi (tutti i testi)
Una città si usa per indicare un governo solo se ne è la capitale o la sede attuale: nel dubbio scrivi "il governo
sudanese". Il governo sudanese è tornato da Port Sudan a Khartoum l'11 gennaio 2026: mai "Port Sudan" per indicarlo (la
città si nomina solo come luogo). Se una fonte usa ancora una sede superata, non copiarla.

## Accuse a persone, aziende e organizzazioni (tutti i testi)
Un reato o una condotta disonorevole si riporta solo con un atto ufficiale o due fonti indipendenti, sempre attribuendo
l'accusa a chi la formula. Indica lo stato esatto del procedimento (indagato, imputato, condannato in primo grado,
condanna definitiva, mandato d'arresto) e la sua data. Senza condanna definitiva non presentare la colpevolezza come un
fatto. Se l'interessato ha smentito, riportalo. Non nominare privati cittadini coinvolti in accuse. Se manca una di
queste condizioni, l'accusa non si pubblica.

## Territori contesi e occupati (regola generale)
Status e confini contestati si descrivono secondo il diritto internazionale e le risoluzioni delle Nazioni Unite, non
secondo la posizione di una parte. Le annessioni e le rivendicazioni non riconosciute si riportano come posizioni
attribuite ("che Mosca considera proprie", "che Israele ha annesso nel 1981", "rivendicata da Pechino"), mai come dato.
Riferimenti: Crimea e regioni ucraine occupate (AG 68/262); Cisgiordania e Gerusalemme Est, territori palestinesi
occupati (CdS 2334); alture del Golan (CdS 497); Cipro Nord, entità riconosciuta solo dalla Turchia (CdS 541); Sahara
occidentale, territorio non autonomo secondo l'ONU; Abcasia e Ossezia del Sud, regioni della Georgia riconosciute come
Stati solo dalla Russia e da pochi altri. Dove manca una posizione univoca dell'ONU (Taiwan, Kosovo) si descrive la
situazione di fatto e si attribuiscono le posizioni delle parti. Le fonti che usano formule di parte si citano
riportando quelle formule come loro.

## Regola fissa sull'Ucraina (applicazione della regola generale, senza eccezioni; lo script la controlla)
L'Ucraina comprende sempre la Crimea. La Crimea e le parti delle regioni di Donetsk, Luhansk, Zaporižžja e Cherson
controllate dalla Russia sono territorio ucraino sotto occupazione russa (risoluzione 68/262 dell'Assemblea generale).
Mai "Crimea russa", "le nuove regioni russe" o formule equivalenti come dato; annessioni e rivendicazioni di Mosca solo
come posizioni russe attribuite ("che Mosca considera proprie", "annessa illegalmente nel 2014"); se vengono solo da
media di Stato russi la notizia è "voce-ufficiale". Un fatto in Crimea si colloca in Ucraina ("Sebastopoli, Crimea
occupata").

## Aree (campo area)
europa (Europa e spazio post-sovietico, Turchia, Caucaso, Asia centrale); mena (Medio Oriente e Nord Africa, Iran
compreso); indopacifico (Cina, Taiwan, Giappone, Coree, Asia meridionale e sud-orientale, Oceania e Pacifico);
nordamerica (Stati Uniti e Canada, anche i temi del confine col Messico come questione USA); latam (America Latina e
Caraibi, Messico e Cuba compresi); africa (Africa subsahariana); globale ("Ordine globale": istituzioni internazionali,
ONU, G7/G20, energia, commercio, non proliferazione, clima come geopolitica).
Rotazione dell'editoriale (fissa): domenica globale (dal 10/01/2027 il Quadro generale, istruzioni/quadro.md),
lunedì europa, martedì mena, mercoledì indopacifico, giovedì
nordamerica, venerdì latam, sabato africa.

## Stato
stato = {ultimoAggiornamento, notaNotizie, notaEditoriale, notaLetture}. Ogni sessione scrive solo il proprio campo e
ultimoAggiornamento, con --unisci. La nota di stato si scrive SEMPRE, anche se qualcosa è andato storto.
