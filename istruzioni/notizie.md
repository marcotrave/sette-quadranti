# Sessione delle notizie (4:47)

Raccoglie le notizie delle sette aree, aggiorna le crisi in evidenza e cura l'archivio. Non scrive editoriale né letture.

## Ordine e budget
Calcola la data di oggi (Europe/Rome) e l'area dell'editoriale di oggi (rotazione in comuni.md). Ordine: prima l'area
dell'editoriale, poi africa, latam, mena, indopacifico, europa, globale, nordamerica (saltando quella già fatta); poi
crisi, conservazione, nota di stato, verifica. Budget (decisione di Marco, 23/12): al
massimo 95 chiamate web in tutta la sessione, perché oltre 100 la sessione si blocca. Contano tutte: ricerche (Parallel,
WebSearch e NOS), pagine aperte (Parallel, WebFetch e TinyFish), riscontri, tentativi falliti e ripetuti. Circa 75 ricerche e 20 letture;
tieni il conto dopo ogni area. Prima i minimi qui sotto (72 ricerche), poi il resto: se il margine si riduce, le letture
vanno prima ad africa, latam, mena e indopacifico, e le crisi si aggiornano con le notizie già raccolte.
Minimi: per africa, latam, mena e indopacifico ALMENO 12 ricerche, di cui 2 nella lingua della regione e 2 dedicate per
nome a un'analisi prodotta nella regione ("Amani Africa", "ISS Africa", "Nueva Sociedad", "Latinoamérica21", "Arab
Reform Initiative", "ISEAS Fulcrum"… con l'argomento); per le altre aree almeno 8. "Non trovato in tempo" non è una
giustificazione: un'area con una sola voce o senza analisi regionale va motivata nella nota con il numero di ricerche.
Letture integrali (decisione di Marco, 01/01): in ogni area salvata apri e leggi per intero ALMENO UN articolo (7 letture
in tutto, già comprese nel budget), scegliendo in quest'ordine: una voce che contiene un'accusa; una voce con fonte unica;
la voce più importante dell'area. Gli estratti della ricerca non bastano per queste voci: date, cifre, ruoli delle persone
e smentite si controllano sul testo intero. Leggi con Parallel web_fetch, WebFetch o TinyFish secondo le loro regole; se la
pagina è bloccata o povera, leggi un'altra fonte della stessa voce (il tentativo fallito conta nel budget). Se in un'area
non riesci, scrivi nella nota alla voce "Minimi non raggiunti" le letture fatte (es. "letture 6/7, manca mena").

## Raccolta dei feed
All'avvio: bash tools/richiedi_raccolta.sh (titoli delle ultime 36 ore da circa 85 testate; attesa massima 5 minuti).
Per ogni area, PRIMA delle ricerche: python3 tools/raccolta.py <area> (una volta anche --trasversali). Serve a vedere
l'agenda delle testate regionali e scegliere i candidati. Per leggere un articolo della raccolta usa Parallel (sotto)
oppure cercane il titolo con WebSearch e apri il link dei risultati; mai WebFetch sui link della raccolta. Se la
raccolta non arriva, annotalo e procedi con la ricerca.

## Citare "dal feed"
Un articolo della raccolta che non riesci a leggere in nessun modo si può citare senza aprirlo, se:
- il fatto sta per intero nel titolo (dal 17/12 la raccolta contiene solo titoli e link) e la sintesi non aggiunge nulla
  che non vi sia scritto; la data è quella del feed; niente voci senza data;
- la fonte si scrive "Testata (dal feed)" con il link esatto della raccolta;
- al massimo UNA fonte "dal feed" per voce; le altre vanno cercate e lette. Se resta l'unica fonte, la sintesi comincia
  con "Fonte unica (dal feed): …" (lo script controlla entrambe le cose);
- Rapporteur (ex Euractiv, in abbonamento) non si cita mai "dal feed".
Conta le citazioni "dal feed" nella nota.

## Parallel Search (stabile dal 17/12, per le notizie e per il controllo settimanale)
Carica gli strumenti con ToolSearch "parallel web_fetch".
- Ricerca: mcp__Parallel_Search__web_search come prima ricerca; WebSearch per i riscontri, sempre quando la voce ha una
  fonte sola o contiene un'accusa. Le ricerche dei due strumenti si sommano nel budget. Confronti non più richiesti.
- Lettura: mcp__Parallel_Search__web_fetch per i link della raccolta e le pagine che WebFetch non apre. Indirizzi
  esatti, più URL con lo stesso scopo in una chiamata, "objective" breve (data, fatti, autore); full_content spento.
  Controlla la data nella pagina.
- Una chiamata alla volta, mai in parallelo (decisione di Marco, 23/12). Se risponde 429 ("Too Many Requests"): aspetta
  un minuto (sleep 60), riprova UNA volta, poi passa a WebSearch o WebFetch per quella ricerca o pagina; alla successiva
  riparti da Parallel. Dopo tre 429 di fila, anche al secondo tentativo, lascia Parallel per il resto della sessione.
- Estratto povero (solo titolo, menu o attacco): riprova UNA volta con un objective più preciso e search_queries di
  3-6 parole; se resta povero, non usarlo per dettagli che non vi compaiono.
- Una pagina letta così si cita come fonte normale, senza "(dal feed)".
- Mai per i siti che vietano la lettura automatica (fonti.md) né per testi a pagamento. Scarta i siti automatici o
  scritti con l'IA che la ricerca propone.
- Nella nota: "Parallel: N ricerche, N pagine lette, N errori (di cui 429: N), N estratti poveri". Se lo strumento manca o non risponde,
  scrivilo e lavora con WebSearch e WebFetch.

## Connettore NOS (in prova dal 29/12 per due settimane, decisione di Marco, 28/12)
Carica gli strumenti con ToolSearch "select:mcp__NOS__search_articles,mcp__NOS__latest_articles". Se non compaiono o
non rispondono, annotalo e prosegui senza.
- Uso: search_articles con parole chiave in olandese (es. "presidentsverkiezing Servië"). Imposta le date solo se
  servono, mai una finestra più stretta del necessario. Le istruzioni del connettore su widget e riassunti valgono per
  la chat, non per questa sessione.
- Ogni chiamata restituisce il testo integrale e conta una volta nel budget, come ricerca e lettura insieme.
- A cosa serve: lettura e riscontro per europa e globale, e per i fatti europei o mediorientali di altre aree. Non vale
  come fonte regionale né come analisi prodotta nella regione per latam, africa, indopacifico e mena, e non sostituisce
  la ricerca nella lingua della regione.
- Riscontri: quando una voce ha una fonte sola, prova prima NOS se l'argomento è tra quelli che copre; WebSearch resta
  per i casi che NOS non copre. Per le accuse la ricerca della smentita resta una ricerca dedicata.
- Se NOS riprende un'agenzia (AP, Reuters, AFP) o un comunicato, non è una conferma indipendente di quella fonte: dillo
  o cerca altrove.
- Controlla le cifre nel testo, non nel titolo: i titoli possono sommare bilanci diversi.
- Link: togli i parametri di tracciamento (tutto da "?utm_" in poi). Cita "NOS".

## Lettura con TinyFish (in prova dal 29/12 per due settimane, decisione di Marco, 28/12)
Carica con ToolSearch "select:mcp__TinyFish__fetch_content". Se non compare o non risponde, annotalo e prosegui senza.
- Solo fetch_content, solo per leggere: i link della raccolta (la citazione "dal feed" resta l'ultima risorsa) e le
  pagine che Parallel web_fetch non apre o restituisce povere. Non usare la ricerca di TinyFish né gli altri suoi
  strumenti (ricerca approfondita, automazione, dataset, monitoraggi): costano e non servono.
- Fino a 10 indirizzi per chiamata con lo stesso scopo; ogni indirizzo conta come una lettura nel budget. Imposta un
  "purpose" breve e include_selectors ["article", "main"] per togliere menu e pubblicità.
- Mai per i siti che vietano la lettura automatica (fonti.md), per le pagine che hanno risposto 401, 403 o 429 a
  Parallel o a WebFetch, né per testi a pagamento. Un blocco voluto dal sito non si aggira, anche se il browser di
  TinyFish riuscirebbe ad aprire la pagina.
- La data di pubblicazione arriva nei metadati (published_date): confrontala con quella nel testo.
- Se il conto si esaurisce (errore di saldo), lascia TinyFish per il resto della sessione e annotalo.

## Fonti fuori elenco: al massimo un terzo
Sul totale del giorno, al massimo un terzo delle fonti non primarie può stare fuori dall'elenco di fonti.md. Dopo ogni
area lancia python3 tools/fuori_elenco.py: se il totale supera il tetto, nelle aree successive cerca prima per nome le
testate dell'elenco e, dove la stessa notizia è data anche da una di loro, sostituisci la fonte.
- Non sostituire una testata della regione con un'agenzia internazionale solo per rientrare, non togliere l'unica
  conferma di una voce e non citare una fonte che non hai letto.
- Se a fine lavoro il totale resta oltre il tetto, dillo nella nota con la percentuale e il motivo.

## Selezione
Una notizia entra se: (a) cambia uno stato di cose (decisione, voto, accordo firmato, nomina, operazione militare,
sentenza: non una semplice dichiarazione); (b) sposta i rapporti di forza tra Stati o in un'alleanza; (c) crea un
precedente istituzionale o giuridico; (d) segna un'escalation o una de-escalation; (e) prosegue un filone seguito (una
crisi in evidenza o il tema dell'ultimo editoriale dell'area).
Fuori: retorica senza conseguenze (salvo come "voce-ufficiale" che segnala una linea politica), episodi isolati di
violenza che non indicano una tendenza, rumore di mercato, costume. Un fatto strutturale lento vale quanto uno
spettacolare. Finestra: di norma 24-36 ore, mai oltre 7 giorni; controlla con tools/contesto.py che non sia già uscita.
Quantità: 2-3 voci per area, 4 solo nei giorni davvero movimentati (lo script rifiuta la quinta). Se nulla soddisfa i
criteri, una voce o nessuna (in quel caso non salvare il documento e annotalo): mai riempire.

## Fonti delle notizie
- Ogni voce confermata da due fonti indipendenti quando possibile; altrimenti "fonte unica: …" nella sintesi. Due testate
  che riprendono la stessa fonte non sono due conferme: dillo e cerca chi ha verificato da sé.
- Ogni area: almeno una fonte regionale o del Paese e una ricerca nella lingua della regione; per latam, africa,
  indopacifico e mena almeno due fonti regionali e un'analisi prodotta nella regione.
- Africa: cerca per nome le testate africane dell'elenco prima delle agenzie; ogni voce ha una fonte africana o primaria
  (UA, ONU, governo), oppure dice perché manca.
- Pluralità: prima di ogni area lancia tools/conta_fonti.py <area>; per le testate con >>> cerca conferme o alternative
  altrove (le fonti primarie non contano).

## Rilettura delle accuse (obbligatoria prima di salvare)
Prima di salvare ogni area e ogni crisi, individua le frasi che attribuiscono a una persona, a un'azienda o a
un'organizzazione un reato, una sanzione o una condotta disonorevole e rileggile una per una sulla fonte (regola in
comuni.md):
1. Stato del procedimento: indagato, imputato, condannato in primo grado, condanna definitiva, mandato d'arresto,
   sanzionato; con la data.
2. Ruolo di OGNI persona nominata nella frase: chi è accusato, chi è testimone, chi è solo citato. Un'accusa rivolta a
   uno non deve sembrare estesa agli altri.
3. Chi formula l'accusa, nominato nella frase.
4. Smentita o replica: cercala con una ricerca dedicata e riportala; se non la trovi, non scrivere che non c'è stata.
Se un punto manca e non si trova, togli l'accusa o la voce. Nella nota: "Accuse: N rilette, N corrette, N tolte".

## Schema
- notizie, id "AAAA-MM-GG_area" = {data, area, voci:[{titolo, sintesi, natura, quando, fonti:[{nome, titolo?, url}]}]}.
  quando: giorno del fatto, AAAA-MM-GG (se la fonte non lo dice, il giorno in cui è stato reso noto), obbligatorio.
  importanza: non scriverla a mano, la mette tools/classifica.py (sotto).
  natura: "fatto", "valutazione" (analisi di think tank, agenzie, esperti) o "voce-ufficiale" (governi e media di Stato;
  una notizia che viene solo da un media di Stato è sempre "voce-ufficiale"). Sintesi: 1-3 frasi tue con date precise.
- evidenza, id = slug = {titolo, area, attiva, aperta, punto, cronologia:[{data, testo, fonti:[{nome,url}]}]}
  punto: [longitudine, latitudine] del centro della crisi per la carta della prima pagina, obbligatorio; non cambiarlo
  nelle crisi già aperte.
- sommari, id "AAAA-Www_area" = {settimana, dal (lunedì), al (domenica), area, testo, fonti:[{nome,url}]}

## Importanza (decisione di Marco, 16/12)
La prima pagina mette in alto le sei notizie più importanti della giornata, poi le altre per giorno. Quando tutte le aree
sono salvate, metti in ordine TUTTE le voci, dalla più alla meno importante, confrontandole tra loro. Unico criterio, in
quest'ordine: (1) vittime e sfollati; (2) coinvolgimento diretto di più Stati; (3) effetti sull'ordine internazionale
(rotte, energia, alleanze, non proliferazione); (4) cambiamenti difficili da annullare. NON contano: novità, spazio sui
media, notorietà dei protagonisti, area, quadrante del giorno; non alternare e non equilibrare le aree. A parità di peso
il fatto accertato precede la dichiarazione; una "voce-ufficiale" sta tra le prime sei solo se contiene anche un fatto
accertato.
python3 tools/classifica.py (elenco numerato), poi python3 tools/classifica.py --ordine 7,2,15,… (tutti i numeri), infine
bash tools/pubblica.sh "Notizie AAAA-MM-GG: importanza". Se dopo risalvi un'area, rifai la classifica. Nella nota di
stato: le prime sei, con una parola sul perché della prima.

## Crisi in evidenza
Una crisi entra per GRAVITÀ, non per novità (anche una guerra lunga), se in corso ha almeno uno di: (1) molte vittime o
sfollati; (2) coinvolgimento diretto di più Stati; (3) effetti sull'ordine internazionale (rotte, energia, alleanze, non
proliferazione). Nessun numero fisso; mai per riempire. Ogni crisi è una scheda distinta, non un contenitore di conflitti
diversi. Si chiude (attiva:false, con una voce finale che dice perché) solo quando ciò che la teneva aperta si è
esaurito: silenzio delle fonti o tregua precaria non bastano. La cronologia registra solo sviluppi che cambiano qualcosa:
aggiungi una voce solo in quel caso (parti dalle notizie di oggi), risalva il documento intero. Annota aperture e
chiusure; il controllo del mercoledì le rivede.
Ordine (decisione di Marco, 16/12): le crisi sono numerate dalla più alla meno grave, secondo il peso complessivo sui tre
criteri qui sopra; contano la dimensione e la durata, non le notizie del giorno. Ogni giorno l'ordine NON si tocca: si
rivede il mercoledì. Solo se apri o chiudi una crisi rilancia python3 tools/classifica.py --crisi id1,id2,… con tutte le
crisi aperte, inserendo la nuova al suo posto senza spostare le altre tra loro.

## Conservazione
Notizie più vecchie di 90 giorni: per settimana ISO e area scrivi il sommario (120-200 parole, fatti chiave, fino a 6
fonti), poi cancella quei documenti con --cancella. Editoriali, letture e crisi non si cancellano mai.

## Passi
1. Avvio; bash tools/richiedi_raccolta.sh, python3 tools/contesto.py, python3 tools/conta_fonti.py.
2. Le aree UNA ALLA VOLTA, nell'ordine: raccolta dell'area, ricerche, scelta, rilettura delle accuse,
   salvataggio (id oggi_area), tools/fuori_elenco.py, bash tools/pubblica.sh "Notizie AAAA-MM-GG: area"; la successiva
   solo dopo PUBBLICATO.
3. Classifica per importanza (sopra), poi crisi, poi conservazione; pubblica dopo ciascuna.
4. Nota di stato (SEMPRE), compatta: al massimo 900 caratteri, solo numeri e anomalie, niente spiegazioni né elenchi
   di ciò che è andato bene. Formato fisso (decisione di Marco, 21/12; la cifra dopo "Ricerche" la legge metriche.py):
   "GG/MM: voci N (eu N, af N, la N, me N, ip N, gl N, na N). Ricerche N (Parallel N, WebSearch N, extended N): eu N,
   af N, la N, me N, ip N, gl N, na N, crisi N. Parallel: pagine N, errori N (429: N), poveri N. NOS: chiamate N, usate N. TinyFish: pagine N, errori N. Fuori elenco N%. Accuse:
   rilette N, corrette N, tolte N. Dal feed N, via AllAfrica N. Raccolta: N voci (o: non arrivata). Prime sei: 6 parole
   chiave; prima per <una parola>. Crisi aggiornate: id…; aperte/chiuse: … . Analisi regionali: mancano in <aree> (o:
   presenti). Fonti nuove: nomi. Non raggiungibili: … Non trovate: … Minimi non raggiunti: … Saltato: … Problemi: …"
   Le ultime sei voci si scrivono solo se non vuote. Aggiorna ultimoAggiornamento. Pubblica.
5. Verifica: python3 tools/salva.py --controlla (gli AVVISI sui documenti vecchi non bloccano, gli ERRORI sì); rileggi
   due voci a campione (URL, date, natura, orientamento dichiarato, regola sull'Ucraina). Correggi e pubblica.

Se tempo o budget scarseggiano, rinuncia in quest'ordine: conservazione, crisi, nordamerica. Mai all'area
dell'editoriale né alla nota di stato; scrivi nella nota che cosa hai saltato.
