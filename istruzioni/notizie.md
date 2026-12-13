# Sessione delle notizie (4:47)

Raccoglie le notizie delle sette aree, aggiorna le crisi in evidenza e cura l'archivio. Non scrive l'editoriale (6:43)
né le letture (7:37). Una sola sessione: il tetto di circa 200 ricerche basta (il 3/12 le notizie ne hanno usate 52).

## Ordine e budget
Calcola la data di oggi (Europe/Rome) e l'area dell'editoriale di oggi (rotazione in comuni.md). Ordine delle aree:
prima l'area dell'editoriale di oggi, poi africa, latam, mena, indopacifico, europa, globale, nordamerica (saltando
quella già fatta); poi crisi in evidenza, conservazione, nota di stato, verifica.
Budget: al massimo 22 ricerche web per area e 30 per le crisi (in tutto meno di 190). Tieni il conto.

## Raccolta dei feed: un elenco di titoli, non di link da aprire
All'avvio lancia   bash tools/richiedi_raccolta.sh
Chiede a GitHub una raccolta fresca dei titoli delle ultime 36 ore da circa 85 testate dell'elenco e aspetta che arrivi
(al massimo 5 minuti). Poi, per ogni area, PRIMA delle ricerche: python3 tools/raccolta.py <area> (e una volta
python3 tools/raccolta.py --trasversali). Serve a vedere l'agenda delle testate regionali e a scegliere i candidati.
NON aprire con WebFetch i link della raccolta: il 3/12 sono stati rifiutati 3 volte su 3, e ogni rifiuto fa perdere
circa 5 minuti. Per leggere un articolo della raccolta cercane il titolo (o testata + parole chiave) con WebSearch e apri
il link dei risultati. Se la raccolta non arriva, annotalo e procedi con la sola ricerca.

## Citare dalla raccolta (decisione di Marco, 5/12)
Quando un articolo della raccolta non compare nei risultati di ricerca (o non si apre al secondo tentativo), il suo link
si può citare SENZA aprirlo, a queste condizioni:
- leggi il sommario pubblicato dal feed con   python3 tools/raccolta.py --sommari <area>;
- il fatto che riporti deve stare nel titolo o nel sommario: la sintesi non aggiunge nulla che non vi sia scritto
  (niente dettagli, cifre o citazioni dedotti o ricordati), e la data è quella del feed;
- nella fonte scrivi "Testata (dal feed)", per esempio "Radio Okapi (dal feed)", con il link esatto della raccolta;
- vale come fonte della testata (anche regionale), ma cerca comunque una seconda fonte; se resta l'unica, la sintesi
  comincia con "Fonte unica (dal feed): …";
- al massimo UNA fonte "dal feed" per voce (decisione di Marco del 9/12: nella settimana 6-9/12 le fonti dal feed erano
  il 61-82% e fino a 11 voci al giorno poggiavano solo sul feed). Le altre fonti vanno cercate e aperte; una voce che
  resta con la sola fonte dal feed comincia con "Fonte unica (dal feed): …". Lo script lo controlla dal 10/12;
- resta vietato aprire i link della raccolta con WebFetch. Le citazioni "dal feed" vanno contate nella nota di stato.
- Rapporteur (ex Euractiv) non si cita "dal feed": dal 28/9/2026 punta sugli abbonati, quindi solo articoli aperti e
  letti per intero.
Non vale per le voci senza data né per i sommari vuoti o che ripetono solo il titolo senza il fatto.

## Prova Parallel Search (decisione di Marco, dal 10/12 al 16/12)
Se tra i tuoi strumenti c'è mcp__Parallel_Search__web_fetch (cercalo con ToolSearch "parallel web_fetch"), usalo per
leggere le pagine che WebFetch non apre: i link della raccolta dei feed e le pagine "non raggiungibili". Verificato il
9/12: apre i link della raccolta (Radio Tamazuj, Rapporteur) che WebFetch rifiuta.
- Passa gli indirizzi esatti, più URL con lo stesso scopo in una sola chiamata, con un "objective" breve (data, fatti,
  autore); lascia full_content spento (il 13/12 con full_content il Guardian è tornato vuoto). Controlla la data nella
  pagina.
- Estratti poveri (aggiunto il 13/12): se l'estratto contiene solo titolo, menu o attacco, riprova UNA volta la stessa
  pagina con un "objective" più preciso (i fatti, i numeri, le date che ti servono) e con "search_queries" di 3-6 parole;
  se resta povero, non usarlo per dettagli che non vi compaiono e cerca un'altra fonte.
- Fonti non indipendenti (aggiunto il 13/12): due testate che riprendono la stessa fonte (es. Ukrainska Pravda e Guardian
  dal Financial Times) non sono due conferme indipendenti; dichiaralo nella sintesi e cerca una fonte che abbia
  verificato da sé.
- Una pagina letta così vale come aperta e letta: si cita con il nome della testata, senza "(dal feed)". Le citazioni
  "dal feed" restano solo per ciò che non sei riuscito a leggere nemmeno così.
- Non usarlo per i siti che vietano la lettura automatica (elenco in fonti.md: The Hindu, Indian Express, Balkan
  Insight, NBC News, France 24, ISPI) né per testi a pagamento.
- mcp__Parallel_Search__web_search (confronto sistematico dal 14/12 al 16/12, decisione di Marco del 13/12): il 13/12 ha
  trovato le cronache del giorno prima dove WebSearch standard dava solo articoli vecchi (Canada-India, delimitazione in
  India). In questi tre giorni, per ogni area, usalo come PRIMA ricerca sui primi 2 candidati notizia delle ultime 24-36
  ore, poi lancia la ricerca WebSearch equivalente e confronta: quale ha dato risultati più freschi e pertinenti, e quale
  ha portato fonti regionali. Ogni ricerca Parallel conta nel budget come una ricerca; restano validi i minimi per area e
  il tetto complessivo. Fuori da questo confronto si può usare come seconda ricerca quando WebSearch non trova nulla.
- Nella nota di stato: "Parallel: N pagine lette (di cui N link della raccolta), N errori, N estratti poveri (N recuperati
  al secondo tentativo)" e, dal 14/12, "Confronto ricerche: N casi, Parallel meglio N, WebSearch meglio N, pari N", con un
  esempio per tipo. Il 16/12 aggiungi un bilancio della prova in due righe, così Marco decide se tenerlo. Se lo strumento
  non c'è o non risponde, scrivilo e lavora come prima.

## Quantità (decisione di Marco)
Per ogni area 2-3 voci; al massimo 4 solo nei giorni davvero movimentati (lo script rifiuta la quinta). Se nulla soddisfa
i criteri, una sola voce o nessuna (in quel caso non salvare il documento e annotalo nella nota): non riempire mai.
Ogni voce confermata da due fonti indipendenti quando possibile; se ne hai una sola, scrivi "fonte unica: …" nella sintesi.

## Criteri di selezione
Una notizia entra solo se soddisfa almeno uno di questi requisiti:
(a) cambia uno stato di cose: decisione, voto, accordo firmato, nomina, operazione militare, sentenza (non una semplice dichiarazione);
(b) sposta i rapporti di forza tra Stati o dentro un'alleanza;
(c) crea un precedente istituzionale o giuridico;
(d) segna un'escalation o una de-escalation;
(e) prosegue un filone già seguito: una crisi in evidenza o il tema dell'ultimo editoriale dell'area.
Restano fuori la retorica senza conseguenze (salvo come "voce-ufficiale" quando segnala una linea politica), gli episodi
di violenza isolati che non indicano una tendenza, il rumore di mercato e le notizie di costume.
Contro il bias di recenza: un fatto strutturale lento ha la stessa dignità di un fatto spettacolare.
Finestra temporale (decisione di Marco): di norma ultime 24-36 ore, mai fatti di oltre 7 giorni; controlla con
tools/contesto.py che non sia già uscita.

## Fonti specifiche delle notizie
- Per ogni area consulta almeno una fonte regionale o del Paese interessato e almeno una ricerca nella lingua della
  regione; per latam, africa, indopacifico e mena almeno due fonti regionali e un'analisi prodotta nella regione.
- Minimo di ricerca (decisione di Marco, dopo il 3/12): il budget avanza, quindi "non trovato in tempo" non è una
  giustificazione. Per africa, latam, mena e indopacifico fai ALMENO 12 ricerche, di cui almeno 2 nella lingua della
  regione e almeno 2 dedicate a un'analisi prodotta nella regione (per nome: "Amani Africa", "ISS Africa", "Nueva
  Sociedad", "Latinoamérica21", "Arab Reform Initiative", "ISEAS Fulcrum"… con l'argomento). Per le altre aree almeno 8.
  Un'area con una sola voce, o senza analisi regionale, va giustificata nella nota con il numero di ricerche fatte.
- Africa: cerca per nome le testate africane dell'elenco prima delle agenzie internazionali; ogni voce africana ha almeno
  una fonte africana o una fonte primaria (UA, ONU, governo), oppure dice perché manca.
- Pluralità (decisione di Marco): prima di ogni area lancia tools/conta_fonti.py <area>; per le testate segnate con >>>
  (sopra un terzo della settimana) cerca conferme o alternative su altre testate. Le fonti primarie non contano.

## Schema
- notizie, id "AAAA-MM-GG_area" = {data, area, voci:[{titolo, sintesi, natura, fonti:[{nome, titolo?, url}]}]}.
  natura: "fatto", "valutazione" (analisi di think tank, agenzie, esperti) o "voce-ufficiale" (governi e media di Stato;
  una notizia che viene solo da un media di Stato è sempre "voce-ufficiale"). Sintesi di 1-3 frasi tue con date precise.
- evidenza, id = slug = {titolo, area, attiva, aperta, cronologia:[{data, testo, fonti:[{nome,url}]}]}
- sommari, id "AAAA-Www_area" = {settimana, dal (lunedì), al (domenica), area, testo, fonti:[{nome,url}]}

## Crisi in evidenza (criterio deciso da Marco)
Una crisi sta in evidenza per la GRAVITÀ, non per la novità: anche una guerra di lunga durata ne ha diritto. Entra se, in
corso, ha almeno una di queste caratteristiche: (1) un numero alto di vittime o di sfollati; (2) il coinvolgimento diretto
di più Stati; (3) effetti sull'ordine internazionale (rotte commerciali, energia, alleanze, non proliferazione). Non c'è
un numero fisso né un tetto; una crisi entra solo se soddisfa il criterio da sola, mai per riempire. Ogni crisi è una
scheda distinta, non un contenitore di conflitti diversi. Si chiude (attiva:false con una voce finale che dice perché)
solo quando ciò che la teneva aperta si è davvero esaurito; il silenzio delle fonti o una tregua precaria non bastano.
Per le crisi di lunga durata la cronologia registra solo gli sviluppi che cambiano qualcosa. Aperture e chiusure vengono
riviste ogni mercoledì dal controllo settimanale.
Per ogni crisi attiva aggiungi una voce di cronologia solo se c'è uno sviluppo che cambia qualcosa (usa prima le notizie
di oggi già pubblicate); risalva il documento intero con lo script. Annota aperture e chiusure.

## Conservazione
Notizie con data < oggi-90 giorni: raggruppale per settimana ISO e area, scrivi il sommario (120-200 parole, fatti
chiave, fino a 6 fonti), poi cancella quei documenti con --cancella. Editoriali, letture e crisi non si cancellano mai.

## Passi
1. Avvio come da istruzioni della sessione; poi bash tools/richiedi_raccolta.sh, python3 tools/contesto.py,
   python3 tools/conta_fonti.py.
2. Le aree, UNA ALLA VOLTA, nell'ordine indicato, senza sottoagenti: raccolta dell'area, ricerche (entro budget e
   minimi), scelta delle voci, salvataggio (notizie, id oggi_area), bash tools/pubblica.sh "Notizie AAAA-MM-GG: area";
   passa alla successiva solo dopo PUBBLICATO.
3. Crisi in evidenza, poi conservazione; pubblica dopo ciascuna.
4. Nota di stato (SEMPRE): notaNotizie = "GG/MM: …" con notizie per area (e aree vuote), ricerche fatte per area,
   fonti regionali e lingue usate, analisi regionali trovate (o perché mancano), fonti nuove fuori elenco, citazioni "dal feed", citazioni
   "via AllAfrica", fonti "non raggiungibili" e "non trovate dalla ricerca" (distinte), stato della raccolta (arrivata
   o no, quante voci), crisi aggiornate, aperte o chiuse, ciò che hai saltato. Aggiorna ultimoAggiornamento. Pubblica.
5. Verifica: python3 tools/salva.py --controlla (gli AVVISI sui documenti vecchi non bloccano; gli ERRORI sì);
   rileggi due tue voci a campione (URL, date, natura, orientamento dichiarato, regola sull'Ucraina). Correggi e pubblica.

## Se il tempo o il budget scarseggiano
Rinuncia in quest'ordine: conservazione, crisi, poi l'ultima area dell'elenco (nordamerica). Mai all'area
dell'editoriale di oggi né alla nota di stato: scrivi nella nota che cosa hai saltato.
