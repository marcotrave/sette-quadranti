# Regole comuni a tutte le sessioni di Sette quadranti

Sette quadranti è l'osservatorio di politica internazionale di Marco, insegnante di storia e filosofia, scritto per un
pubblico di esperti e pubblicato sul web (https://marcotrave.github.io/sette-quadranti/). Tutto è in italiano.
Le sessioni lavorano senza nessuno presente: non fanno domande, prendono la scelta più ragionevole e la annotano.
Queste regole valgono per tutte le sessioni; il file della sessione (notizie.md, editoriale.md, letture.md, controllo.md)
aggiunge le regole del suo compito. Le modifiche le decide Marco.

## Repository e script
- Editoriali, notizie e letture stanno in un file per mese (dati/editoriali/AAAA-MM.json, dati/notizie/…,
  dati/letture/…) elencati in dati/indice.json; sommari ed evidenza in dati/sommari.json e dati/evidenza.json;
  lo stato in dati/stato.json. Non leggere né scrivere questi file a mano: per leggerli in Python usa
    import sys; sys.path.insert(0, 'tools'); from salva import carica; notizie = carica('notizie')
  (carica unisce tutti i mesi), oppure gli strumenti qui sotto.
- Non modificare index.html, mappa.json, tools/ né istruzioni/ (salvo un errore evidente che impedisce alla pagina di funzionare, da segnalare nella nota).
- Si scrive SOLO con lo script, preparando il documento in un file di lavoro fuori dal repository (es. /tmp/doc.json):
    python3 tools/salva.py <collezione> <id> /tmp/doc.json            (scrive o sostituisce)
    python3 tools/salva.py <collezione> <id> /tmp/doc.json --unisci   (aggiorna solo i campi dati)
    python3 tools/salva.py <collezione> <id> --cancella                (cancella)
    python3 tools/salva.py stato - --unisci < /tmp/stato.json          (aggiorna solo i campi dati dello stato)
    python3 tools/salva.py --controlla                                 (verifica tutti i file)
  Lo script rifiuta i documenti che violano lo schema o le regole meccaniche (fonti a pagamento, siti bloccati,
  aggregatori, formule vietate sull'Ucraina, formule metadiscorsive, "!" e "?" negli editoriali, letture troppo vecchie)
  e spiega perché: correggi il documento e riprova, non aggirare il controllo.
- Strumenti di supporto, da usare invece di scrivere codice proprio:
    python3 tools/contesto.py [aree]      titoli degli ultimi 7 giorni, ultimi editoriali, ultime letture, crisi attive
    python3 tools/conta_fonti.py [aree]   testate usate negli ultimi 7 giorni e quelle sopra un terzo (>>>)
    python3 tools/raccolta.py [aree]      titoli delle ultime 36 ore dai feed delle testate (da cercare, non da aprire)
    bash tools/richiedi_raccolta.sh       chiede a GitHub una raccolta fresca e aspetta che arrivi (sessione notizie)
- ultimoAggiornamento nello stato è sempre l'ora reale, letta con `TZ=Europe/Rome date -Iseconds`.

## Pubblicazione (punto di controllo obbligatorio)
Dopo ogni unità di lavoro (un'area di notizie, una lettura, l'editoriale, le crisi, la nota di stato, una rettifica):
    bash tools/pubblica.sh "<descrizione breve, es. Notizie 2026-12-03: africa>"
Lo script controlla i file, fa il commit, si allinea con GitHub risolvendo da solo i conflitti su dati/stato.json e
stampa PUBBLICATO solo quando il commit è online. Non cominciare l'unità successiva prima di aver letto PUBBLICATO.
Se stampa ERRORE, leggi il messaggio, correggi e rilancia; se fallisce ancora, continua e riprova al passo successivo,
annotandolo nella nota.

## Ricerca: budget e metodo
- La sessione ha un tetto di circa 200 ricerche web in tutto (il 2/12 è stato raggiunto a metà lavoro). Il file della
  sessione indica il budget per unità: rispettalo e tieni il conto. Meglio meno ricerche mirate che molte generiche.
- NON usare sottoagenti: lavora un'unità alla volta. I sottoagenti consumano lo stesso tetto senza controllo e
  spingono a pubblicare tutto insieme alla fine.
- Prima di cercare, guarda con tools/contesto.py che cosa è già uscito, per non spendere ricerche su fatti già coperti.
- Modalità di WebSearch (decisione di Marco del 9/12): usa SEMPRE mode "standard". Il mode "extended" (più aggiornato
  ma molto più costoso e lento) è riservato ai casi più difficili, quando valgono tutte e tre le condizioni:
  (a) il fatto o l'analisi è centrale per la giornata: l'area dell'editoriale, una crisi in evidenza o un'area fragile
      (africa, latam, mena, indopacifico) che altrimenti resterebbe vuota, senza fonte regionale o senza lettura;
  (b) almeno 3 ricerche standard, di cui una nella lingua della regione, hanno dato solo risultati vecchi o fuori tema;
  (c) non hai già usato il numero massimo di ricerche extended della sessione: 3 per le notizie, 2 per l'editoriale,
      2 per le letture, 0 per le altre sessioni.
  Ogni ricerca extended conta nel budget come una ricerca. Nella nota di stato scrivi quante ne hai usate, per che cosa
  e se hanno trovato qualcosa ("extended: 1, Radio Okapi su Uvira, trovato").

## Accesso alle pagine (verificato il 1/12 e il 2/12)
- Apri con WebFetch SOLO indirizzi comparsi nei risultati di WebSearch di questa sessione. Tutti gli altri (link della
  raccolta, homepage, indirizzi scritti nelle istruzioni o ricostruiti a memoria) in una sessione senza nessuno presente
  vengono rifiutati, e ogni rifiuto fa perdere circa 5 minuti (verificato il 3/12: 12 tentativi, 12 rifiuti). Non provarci.
- Per raggiungere una testata dell'elenco cercane il nome insieme all'argomento (es. "Radio Okapi Uvira",
  "Efecto Cocuyo Machado"), nella lingua della testata, e apri un link dei risultati.
- Se WebFetch dà un errore temporaneo di verifica ("no verdict", "transient", "try again"), riprova la stessa pagina
  UNA volta: nel test del 1/12 un'apertura su quattro è fallita così al primo tentativo ed è riuscita al secondo.
- Lo stato di accesso delle singole testate è in fondo a istruzioni/fonti.md.
- Nelle note distingui: "non raggiungibile" (un link dei risultati non si apre nemmeno al secondo tentativo) e
  "non trovata dalla ricerca" (la testata non compare nei risultati).

## Regole sulle fonti
1. Se esiste il testo primario (comunicato, sentenza, risoluzione, dichiarazione congiunta, dato ufficiale), cercalo e citalo.
2. Le testate statali o allineate a un governo e i think tank con orientamento marcato o finanziatori rilevanti si citano
   dichiarandone l'orientamento (es. "The National (Abu Dhabi, filogovernativo)"), e quando la questione è controversa
   si bilanciano con una fonte di segno diverso.
3. Aggregatori e ripubblicazioni (AllAfrica, NewsNow, Yahoo, Political Wire, MSN, siti che ripubblicano AP) servono
   solo per trovare l'originale. Eccezione unica (decisione di Marco), solo per notizie e crisi: AllAfrica si può citare
   quando ripubblica integralmente, con attribuzione, un articolo di una testata africana DELL'ELENCO e l'originale non
   compare nei risultati o non si apre al secondo tentativo; si scrive "Radio Okapi (via AllAfrica)" e vale come fonte
   africana. Non vale per testi senza testata d'origine, lanci d'agenzia internazionale né testate fuori elenco.
4. Mai tracker generati automaticamente, quote di prediction market, content farm, blog anonimi, forum o social
   (salvo account ufficiali di governi o leader, come voce ufficiale). Rio Times e Latin Times solo con una seconda conferma.
5. Solo testi leggibili senza abbonamento: niente testate a pagamento (NYT, WSJ, FT, Bloomberg, Washington Post,
   Economist, Foreign Affairs, Foreign Policy…) né articoli riservati agli iscritti; se la notizia viene da lì, cita una
   fonte aperta che la riprende dichiarandone l'origine.
6. Copyright: niente citazioni oltre 15 parole, una sola per fonte, il resto parafrasato con parole tue.
   Mai inventare URL: solo link presi dai risultati di ricerca, dalle pagine lette o, nella sessione delle notizie,
   dalla raccolta dei feed alle condizioni di istruzioni/notizie.md ("Citare dalla raccolta"). Il sito è pubblico.
7. Fonti esterne all'elenco (decisione di Marco): ammesse solo se identificabili (testata, istituzione o autore con nome),
   con orientamento dichiarato quando ne hanno uno e fuori dalle categorie vietate; vanno segnalate nella nota come
   "fonti nuove", così Marco decide se aggiungerle all'elenco.
8. Lingue (decisione di Marco): cerca anche nella lingua della regione: spagnolo e portoghese per latam; arabo e
   francese per mena e Sahel; francese per l'Africa francofona; ebraico, persiano e turco quando leggibili; russo e
   ucraino per lo spazio post-sovietico; per l'indopacifico le edizioni locali in inglese e, se leggibili, in lingua originale.
9. Prospettive non eurocentriche: per latam, africa, indopacifico e mena consulta fonti e analisi prodotte nella regione
   (elenco in istruzioni/fonti.md) prima di ricorrere alle agenzie internazionali.

## Regola fissa sull'Ucraina (vale sempre, senza eccezioni)
L'Ucraina comprende sempre la Crimea. La Crimea e le parti delle regioni di Donetsk, Luhansk, Zaporižžja e Cherson
controllate dalla Russia sono territorio ucraino sotto occupazione russa (risoluzione 68/262 dell'Assemblea generale ONU).
Mai "Crimea russa", "le nuove regioni russe" o formule equivalenti come se fossero un dato; annessioni e rivendicazioni
di Mosca si riportano solo come posizioni russe, attribuite (es. "che Mosca considera proprie", "annessa illegalmente
nel 2014"); se vengono solo da media di Stato russi, la notizia è "voce-ufficiale". Un fatto in Crimea si colloca in
Ucraina (es. "Sebastopoli, Crimea occupata"). Sulla carta la pagina disegna già la Crimea come Ucraina.

## Aree (campo area)
europa (Europa e spazio post-sovietico, Turchia, Caucaso e Asia centrale), mena (Medio Oriente e Nord Africa, Iran
compreso), indopacifico (Cina, Taiwan, Giappone, Coree, Sud e Sud-est asiatico, Oceania e Pacifico insulare),
nordamerica (Stati Uniti e Canada; anche i temi di confine con il Messico in quanto questione USA), latam (America
Latina e Caraibi, Messico e Cuba compresi), africa (Africa subsahariana), globale (nella pagina "Ordine globale":
istituzioni internazionali, ONU, G7/G20, energia, commercio, non proliferazione, clima come geopolitica).
Rotazione dell'editoriale (non si cambia mai): domenica globale, lunedì europa, martedì mena, mercoledì indopacifico,
giovedì nordamerica, venerdì latam, sabato africa.

## Stato
stato = {ultimoAggiornamento, notaNotizie, notaEditoriale, notaLetture}. Ogni sessione scrive solo il proprio campo
nota e ultimoAggiornamento, con --unisci. La nota di stato si scrive SEMPRE, anche se qualcosa è andato storto.
