# Manutenzione di Sette quadranti (per le conversazioni con Marco, non per le sessioni automatiche)

Le sessioni automatiche non leggono questo file. Lo legge chi lavora con Marco su regole, pagina o attività programmate.
Una conversazione per blocco di lavoro: le decisioni stanno nei commit e in questo file, non nella memoria della chat.
Alla fine di ogni sessione di manutenzione aggiorna "Cose aperte" e pubblica.

## Dove stanno le cose
- Regole delle sessioni: istruzioni/comuni.md (tutte), fonti.md (elenco e stato di accesso), notizie.md, editoriale.md,
  valutazione.md, letture.md, controllo.md. Le decide Marco; ogni modifica nel commit dice "decisione di Marco, GG/MM".
- Caratteri e librerie (d3, topojson): cartella risorse/, con le licenze. La pagina non deve caricare nulla da altri
  siti (privacy dei lettori: niente Google Fonts, CDN, statistiche, video incorporati; decisione di Marco, 15/12).
- Indirizzo: https://settequadranti.it (dominio su Aruba, collegato il 16/12 con il file CNAME: non cancellarlo, o il
  sito torna al vecchio indirizzo github.io). DNS: quattro record A di GitHub Pages su @; www è un CNAME su @.
- Informativa: privacy.html (non indicizzata; titolare e conservazione delle e-mail, 24 mesi, approvati da Marco il
  16/12). Va aggiornata se cambiano hosting, posta o se si aggiungono statistiche, moduli o contenuti esterni.
  Segnalazioni: settequadrantiadmin@gmail.com (piè di pagina e pagina Metodo).
- Pagina: index.html (un solo file: HTML, CSS, JS). Dati in dati/ (mai a mano: tools/salva.py).
- Prima pagina (decisione di Marco, 16/12): a sinistra editoriale, carta delle crisi (campi "punto" e "ordine", da tools/classifica.py --crisi), letture; a destra le
  notizie, prime sei per importanza e poi per giorno (campi "importanza", da tools/classifica.py, e "quando").
- Schermi larghi (decisione di Marco, 16/12): da 1440 e da 1680 px la pagina si allarga e i caratteri crescono, stessa
  disposizione a due colonne. Le tre colonne sono state provate e scartate: penalizzano l'editoriale.
- Diritto d'autore (decisioni di Marco, 17/12): nella raccolta dei feed solo titoli e link, niente estratti; nelle letture
  titolo originale e riga di commento ("perche").
  Il 17/12 la cronologia è stata riscritta per togliere gli estratti dalle versioni passate: i codici dei commit anteriori
  sono cambiati.
- Controlli meccanici: tools/salva.py (schema, fonti vietate, formule, limiti: rifiuta i documenti fuori regola).
- Cruscotto: controlli/metriche.md (tools/metriche.py, aggiornato ogni mattina dalla Verifica quotidiana su GitHub);
  voti del valutatore in controlli/valutazioni.json.
- Storia delle decisioni: git log --format='%ad %s' --date=short -- istruzioni/ index.html tools/

## Attività programmate (ora di Roma; leggile con mcp__claude-code-remote__list_triggers, anche enabled=false)
- 4:47 "Sette quadranti – 1. notizie": comuni, fonti, notizie. Unica con il connettore Parallel Search (stabile dal 17/12).
- 6:43 "2. editoriale"; 7:15 "2b. valutazione editoriale"; 7:37 "3. letture dal quadrante" (sospesa da Marco dal 10 al
  15/12 per il piano, riattivata il 15/12); mercoledì 7:52 "controllo settimanale" (notifica push a Marco); 9:07 "sveglia verifica" (fa partire la
  Verifica quotidiana su GitHub, che apre una segnalazione per email se manca qualcosa).
- Fuori progetto ma sullo stesso piano: "Présidentielle 2027" ogni tre giorni alle 6:31 (altro repository).
- I prompt delle attività dicono quali file leggere e poco altro: se una regola nuova richiede un file in più o uno
  strumento nuovo, aggiorna il prompt (update_trigger) oltre al file. I connettori di un'attività li aggiunge Marco
  dall'app (Edit > Advanced settings > Connectors); i permessi dei singoli strumenti del connettore vanno su
  "Consenti sempre", altrimenti la sessione si ferma ad aspettare.

## Come si cambia una regola
1. Modifica il file in istruzioni/ (e, se serve un controllo meccanico, tools/salva.py con una data di decorrenza,
   come STILE_DAL o FEED_DAL, così i documenti vecchi restano solo "avvisi").
2. python3 tools/salva.py --controlla deve dare "Tutto in ordine".
3. bash tools/pubblica.sh "Regole: … (decisione di Marco, GG/MM)". Le sessioni la applicano dalla mattina dopo.

## Come si cambia la pagina
1. Copia index.html in prova.html, modifica la prova, poi: bash tools/prova_pagina.sh prova.html /tmp/prova
   (screenshot da computer e telefono con i dati veri, pagine Evidenza e Cerca, errori del browser; nel cloud lo script
   sostituisce da solo caratteri e librerie bloccati dalla rete).
2. Mostra a Marco gli screenshot prima/dopo. prova.html NON va nel repository (sarebbe pubblica): spostala fuori.
3. Con il suo sì: copia la prova su index.html, controlla, pubblica, verifica con
   gh api "repos/marcotrave/sette-quadranti/actions/runs?per_page=3" che "pages build and deployment" sia riuscito.

## Rettifiche ai contenuti
Correggi solo ciò che è sbagliato, con lo script (documento intero), registra la rettifica pubblica (comuni.md: compare
nella pagina #rettifiche e in calce al testo) e pubblica con un commit "Rettifica: <documento>, <cosa>".
Le pagine citate si aprono con WebFetch solo se vengono da una ricerca; altrimenti con Parallel (web_fetch).

## Piano d'uso
Marco ha un piano Pro: le sessioni consumano la quota settimanale anche quando lui non usa Claude. Prima di aggiungere
sessioni o ricerche "extended", stima il costo e chiedi.

## Cose aperte (aggiornate al 23/12)
- Fatto il 26/12 (decisione di Marco): un giorno della striscia apre il suo quadrante con l'editoriale e tutte le letture di
  quella data (#area-latam/2026-12-25); "Settimana precedente" sotto la striscia scorre le settimane.
- Pagina Letture: carica solo gli ultimi due mesi e mostra al massimo 140 testi, senza avviso (dal 1/1 mancherà novembre,
  dal 4/1 circa si taglia dicembre; tutto resta in Archivio). Correzione proposta, non decisa.
- Nuova prima pagina online dal 16/12: il 17/12 controllare che la sessione delle notizie abbia scritto "quando" e la
  classifica; il 23/12 rivedere con Marco la scelta delle prime sei.
- Fatto il 16/12 (decisione di Marco): contesto.py ordina per data e mostra tutte le letture degli ultimi 14 giorni;
  aperta la crisi "somalia". Nel controllo del 23/12 verificare che le istituzioni non si ripetano più.
- 25/12 (decisione di Marco): il divieto di ripetere la stessa istituzione nello stesso quadrante scende da 14 a 7
  giorni (letture.md, controllo.md); contesto.py mostra ancora 14 giorni e segna con * le letture degli ultimi 7.
- Parallel: tenuto per le notizie con tetto di un terzo alle fonti fuori elenco (decisione di Marco, 16/12); non esteso a
  editoriale e letture. Da guardare il 23/12: "% fuori elenco" e accuse rettificate nelle notizie.
- Parallel, regole del 23/12 (decisione di Marco): una chiamata alla volta, attesa di un minuto sui 429, 95 chiamate web
  per sessione (tutte: comuni.md, notizie.md, letture.md); ammesso anche per rileggere le pagine nel controllo settimanale. Il 30/12 guardare i 429:
  se continuano, controllare accesso e piano di Parallel.
- Stile degli editoriali: dal 17/12 regole "Ritmo e misura" e istruzioni/modello-editoriale.md, misurate con
  tools/misura_stile.py. Rileggere con Marco dopo una settimana: gli editoriali si somigliano troppo al modello?
- Testate fuori elenco ricorrenti e identificabili: proporre a Marco quali aggiungere a fonti.md.
- Controllo della pagina nel controllo del mercoledì (sola lettura, con tools/prova_pagina.sh): proposto, non deciso.
- Crisi ↔ editoriali: la pagina accetta un campo facoltativo "parole" nelle schede delle crisi per collegarle meglio;
  nessuna sessione lo compila ancora.
- Dominio: HTTPS attivo dal 16/12 ("Enforce HTTPS" spuntato da Marco). Da controllare che https://www.settequadranti.it si apra; se no,
  su Aruba puntare il CNAME www a marcotrave.github.io.
- Pagina Metodo: "il curatore del progetto" senza nome; Marco deve dire se vuole il suo nome.
- Pagine statiche per i motori di ricerca: rimandate (prima Metodo, poi eventualmente).
- Présidentielle 2027: istruzioni/aggiornamento.md di quel repository parla ancora di aggiornamento quotidiano e di
  24-36 ore; il prompt dell'attività lo scavalca, ma va allineato quando si lavora su quel repository.
- Dal controllo del 16/12, da decidere con Marco:
  - Budget di ricerca: 190 (notizie.md) e 120 (letture.md) superano il tetto tecnico di 100 chiamate web (ricerche più
    pagine) delle sessioni programmate; vanno riscritti.
  - Letture pubblicate tutte insieme e non una alla volta: quattro in 10 secondi il 16/12 e di nuovo il 17/12.
  - Arab Reform Initiative risulta "non trovata", ma ha testi di dicembre: si raggiunge limitando la ricerca al suo sito
    (allowed_domains di WebSearch). Provare lo stesso con gli altri centri dati per "senza testi recenti".
  - contesto.py elenca le istituzioni già usate ma non blocca le ripetizioni: se il 23/12 ce ne sono ancora, mettere il
    divieto in tools/salva.py.
- Feed in errore da settimane (23 su 118 al 9/12): da riparare o sostituire in tools/feed.json.
  Il 30/12: Il Post spostato su /mondo/feed/, tolti 21 feed (11 che rifiutano il raccoglitore, 10 senza feed pubblico),
  aggiunte 11 testate africane, 12 latinoamericane e 3 messicane (El Financiero escluso per volume), 9 mediorientali (IRNA come voce ufficiale). Da verificare la
  proprietà di Shafaq News. Restano senza feed: Yemen (Al-Masdar, South24), Haaretz, Jerusalem Post, WAFA.
  Indopacifico: aggiunte 6 testate; Bangladesh scoperto (feed del Daily Star fermo, altre testate senza feed o che
  rifiutano), India solo Scroll.
  Canada: tolti i due feed della CBC (non risponde), aggiunti Global News, Policy Options e Macdonald-Laurier. Da
  controllare: se La República e La Nación sommergono la raccolta latam, passare ai loro feed di sezione. Restano da verificare il finanziamento di Ethiopia Insight e, prima di aggiungerli,
  proprietà di Somali Guardian e firme di Sudan War Monitor. Strumento: azione «Cerca feed» con tools/cerca_feed.json.

## Quadro generale (decisione di Marco, 01/01/2027)
Tre sessioni programmate in più (istruzioni/quadro.md): scrittura sabato 17:13 (trig_01RWakeM1zKrV6W2gRSQiZ5u),
revisione sabato 18:47 (trig_01HXBQVL2P6Pvf7SoXWXD8NJ), seconda chiamata domenica 12:31 (trig_01HEeyVoGns2wHzQgDZUba3F);
la pubblicazione delle 6:43 è la sessione dell'editoriale. Primo giro: sabato 9 e domenica 10 gennaio. Da verificare al
primo giro: che le sessioni programmate possano scrivere nei documenti Claude senza chiedere approvazione e che l'avviso
a Marco arrivi (notifiche push o email attive per la sessione di revisione).
