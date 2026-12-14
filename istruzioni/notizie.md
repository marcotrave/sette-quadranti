# Sessione delle notizie (4:47)

Raccoglie le notizie delle sette aree, aggiorna le crisi in evidenza e cura l'archivio. Non scrive editoriale né letture.

## Ordine e budget
Calcola la data di oggi (Europe/Rome) e l'area dell'editoriale di oggi (rotazione in comuni.md). Ordine: prima l'area
dell'editoriale, poi africa, latam, mena, indopacifico, europa, globale, nordamerica (saltando quella già fatta); poi
crisi, conservazione, nota di stato, verifica. Budget: al massimo 22 ricerche per area e 30 per le crisi (in tutto
meno di 190).
Minimi: per africa, latam, mena e indopacifico ALMENO 12 ricerche, di cui 2 nella lingua della regione e 2 dedicate per
nome a un'analisi prodotta nella regione ("Amani Africa", "ISS Africa", "Nueva Sociedad", "Latinoamérica21", "Arab
Reform Initiative", "ISEAS Fulcrum"… con l'argomento); per le altre aree almeno 8. "Non trovato in tempo" non è una
giustificazione: un'area con una sola voce o senza analisi regionale va motivata nella nota con il numero di ricerche.

## Raccolta dei feed
All'avvio: bash tools/richiedi_raccolta.sh (titoli delle ultime 36 ore da circa 85 testate; attesa massima 5 minuti).
Per ogni area, PRIMA delle ricerche: python3 tools/raccolta.py <area> (una volta anche --trasversali). Serve a vedere
l'agenda delle testate regionali e scegliere i candidati. Per leggere un articolo della raccolta usa Parallel (sotto)
oppure cercane il titolo con WebSearch e apri il link dei risultati; mai WebFetch sui link della raccolta. Se la
raccolta non arriva, annotalo e procedi con la ricerca.

## Citare "dal feed"
Un articolo della raccolta che non riesci a leggere in nessun modo si può citare senza aprirlo, se:
- il fatto sta nel titolo o nel sommario (python3 tools/raccolta.py --sommari <area>) e la sintesi non aggiunge nulla
  che non vi sia scritto; la data è quella del feed; niente voci senza data o sommari che ripetono solo il titolo;
- la fonte si scrive "Testata (dal feed)" con il link esatto della raccolta;
- al massimo UNA fonte "dal feed" per voce; le altre vanno cercate e lette. Se resta l'unica fonte, la sintesi comincia
  con "Fonte unica (dal feed): …" (lo script controlla entrambe le cose);
- Rapporteur (ex Euractiv, in abbonamento) non si cita mai "dal feed".
Conta le citazioni "dal feed" nella nota.

## Parallel Search (prova fino al 16/12)
Se c'è mcp__Parallel_Search__web_fetch (ToolSearch "parallel web_fetch"), usalo per leggere i link della raccolta e le
pagine che WebFetch non apre.
- Indirizzi esatti, più URL con lo stesso scopo in una chiamata, "objective" breve (data, fatti, autore); full_content
  spento. Controlla la data nella pagina.
- Estratto povero (solo titolo, menu o attacco): riprova UNA volta con un objective più preciso e search_queries di
  3-6 parole; se resta povero, non usarlo per dettagli che non vi compaiono.
- Una pagina letta così si cita come fonte normale, senza "(dal feed)".
- Mai per i siti che vietano la lettura automatica (fonti.md) né per testi a pagamento.
- Confronto 14-16/12: per ogni area, sui primi 2 candidati usa mcp__Parallel_Search__web_search come prima ricerca,
  poi la WebSearch equivalente, e confronta freschezza, pertinenza e fonti regionali. Conta nel budget; minimi e tetto
  restano. Fuori dal confronto, usalo come seconda ricerca quando WebSearch non trova nulla.
- Nella nota: "Parallel: N pagine lette (N link della raccolta), N errori, N estratti poveri (N recuperati)" e
  "Confronto ricerche: N casi, Parallel meglio N, WebSearch meglio N, pari N", con un esempio per tipo. Il 16/12 aggiungi
  un bilancio della prova in due righe. Se lo strumento manca o non risponde, scrivilo e lavora come prima.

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

## Schema
- notizie, id "AAAA-MM-GG_area" = {data, area, voci:[{titolo, sintesi, natura, fonti:[{nome, titolo?, url}]}]}.
  natura: "fatto", "valutazione" (analisi di think tank, agenzie, esperti) o "voce-ufficiale" (governi e media di Stato;
  una notizia che viene solo da un media di Stato è sempre "voce-ufficiale"). Sintesi: 1-3 frasi tue con date precise.
- evidenza, id = slug = {titolo, area, attiva, aperta, cronologia:[{data, testo, fonti:[{nome,url}]}]}
- sommari, id "AAAA-Www_area" = {settimana, dal (lunedì), al (domenica), area, testo, fonti:[{nome,url}]}

## Crisi in evidenza
Una crisi entra per GRAVITÀ, non per novità (anche una guerra lunga), se in corso ha almeno uno di: (1) molte vittime o
sfollati; (2) coinvolgimento diretto di più Stati; (3) effetti sull'ordine internazionale (rotte, energia, alleanze, non
proliferazione). Nessun numero fisso; mai per riempire. Ogni crisi è una scheda distinta, non un contenitore di conflitti
diversi. Si chiude (attiva:false, con una voce finale che dice perché) solo quando ciò che la teneva aperta si è
esaurito: silenzio delle fonti o tregua precaria non bastano. La cronologia registra solo sviluppi che cambiano qualcosa:
aggiungi una voce solo in quel caso (parti dalle notizie di oggi), risalva il documento intero. Annota aperture e
chiusure; il controllo del mercoledì le rivede.

## Conservazione
Notizie più vecchie di 90 giorni: per settimana ISO e area scrivi il sommario (120-200 parole, fatti chiave, fino a 6
fonti), poi cancella quei documenti con --cancella. Editoriali, letture e crisi non si cancellano mai.

## Passi
1. Avvio; bash tools/richiedi_raccolta.sh, python3 tools/contesto.py, python3 tools/conta_fonti.py.
2. Le aree UNA ALLA VOLTA, nell'ordine: raccolta dell'area, ricerche, scelta, salvataggio (id oggi_area), bash
   tools/pubblica.sh "Notizie AAAA-MM-GG: area"; la successiva solo dopo PUBBLICATO.
3. Crisi, poi conservazione; pubblica dopo ciascuna.
4. Nota di stato (SEMPRE): notaNotizie = "GG/MM: …" con voci per area (e aree vuote), ricerche per area, fonti regionali
   e lingue, analisi regionali trovate (o perché mancano), fonti nuove, citazioni "dal feed" e "via AllAfrica", fonti
   "non raggiungibili" e "non trovate dalla ricerca" (distinte), raccolta (arrivata o no, quante voci), crisi
   aggiornate, aperte o chiuse, ciò che hai saltato. Aggiorna ultimoAggiornamento. Pubblica.
5. Verifica: python3 tools/salva.py --controlla (gli AVVISI sui documenti vecchi non bloccano, gli ERRORI sì); rileggi
   due voci a campione (URL, date, natura, orientamento dichiarato, regola sull'Ucraina). Correggi e pubblica.

Se tempo o budget scarseggiano, rinuncia in quest'ordine: conservazione, crisi, nordamerica. Mai all'area
dell'editoriale né alla nota di stato; scrivi nella nota che cosa hai saltato.
