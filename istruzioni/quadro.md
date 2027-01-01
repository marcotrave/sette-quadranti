# Il Quadro generale (domenica; decisione di Marco, 01/01/2027)

Dal 10 gennaio 2027 il Quadro generale sostituisce l'editoriale domenicale sull'Ordine globale. È il pezzo di analisi
della settimana: individua i due o tre processi internazionali più importanti emersi o mossi negli ultimi sette giorni,
li collega tra quadranti diversi quando il nesso è reale e dice come cambiano gli equilibri. Non è una rassegna della
settimana, né un riassunto degli editoriali già usciti. Marco lo legge e lo approva prima della pubblicazione: è
l'unico testo del sito con revisione umana preventiva.

Giro (ora di Roma; le sessioni partono da sole):
- sabato 17:13, SCRITTURA: scrive la bozza in un documento privato di Marco (documenti Claude).
- sabato 18:47, REVISIONE: un'altra sessione la valuta e la corregge, poi avvisa Marco.
- sabato sera, entro mezzanotte: Marco legge, corregge direttamente nel testo o con commenti, e approva con un
  commento che contiene la parola "approvato".
- domenica 6:43, PUBBLICAZIONE: la sessione dell'editoriale pubblica il testo approvato.
- domenica 12:31, SECONDA CHIAMATA: se alle 6:43 l'approvazione mancava, ricontrolla e pubblica se c'è; altrimenti il
  Quadro di quella settimana non esce.
Se oggi è prima del 9 gennaio 2027, fermati subito: il giro comincia sabato 9.

Lo stato del giro sta in controlli/quadro.json, un solo oggetto:
  {"domenica": "AAAA-MM-GG", "doc": "<id del documento>", "link": "<link del documento>",
   "stato": "scritta" | "da leggere" | "pubblicato" | "non pubblicato", "note": "…"}
Lo scrivi SOLO con un file di lavoro fuori dal repository e cp, poi bash tools/pubblica.sh. Nel repository (pubblico)
non va mai il testo della bozza: solo questo stato.

## Documenti Claude
Carica con ToolSearch "select:mcp__Claude_Docs__read,mcp__Claude_Docs__query,mcp__Claude_Docs__create" (batch, update e
guide sono già presenti). Alla prima chiamata leggi guide(items=["topic.index","topic.comments"]) e seguilo. Se gli
strumenti non ci sono o non rispondono, fermati: scrivi in controlli/quadro.json stato e motivo, pubblica, e avvisa
Marco con PushNotification (una riga: che cosa non ha funzionato).
Struttura fissa del documento (la sessione della domenica la legge così; non cambiarla):
  # Quadro generale · <domenica in lettere> (bozza)
  byline (data e autore, come dice la guida)
  una riga per Marco: «Per approvare lascia un commento con la parola "approvato". Correggi pure nel testo.»
  ## Titolo            un paragrafo
  ## Sommario          un paragrafo
  ## Testo             i paragrafi, con i rimandi [n]
  ## Fonti             elenco numerato: «Nome della testata — titolo originale — url», nell'ordine dei rimandi
  ## Editoriali richiamati   elenco di date AAAA-MM-GG (o «nessuno»)
  ## Note per Marco    (non si pubblica) voti della revisione, affermazioni non verificabili, dubbi, scelte da decidere

## SCRITTURA (sabato 17:13)
Leggi per intero istruzioni/comuni.md, istruzioni/fonti.md, istruzioni/editoriale.md (valgono tutte le regole di voce,
lessico, accuse, assoluti, prima menzione, Ucraina) e questo file. Budget: 70 chiamate web.
1. python3 tools/contesto.py (tutte le aree: notizie, editoriali, letture e crisi degli ultimi 7 giorni) e
   python3 tools/classifica.py --aree. Scegli due o tre processi, non di più: quelli che spostano rapporti di forza,
   alleanze, regole o istituzioni, non i fatti più rumorosi. Se la settimana ha un solo processo vero, scrivi su uno.
   Un nesso tra quadranti entra solo se è documentato (stessi attori, stessa risorsa, stessa decisione), mai per
   analogia.
2. Ricerca: per ciascun processo almeno due fatti della settimana con fonte, un testo primario quando esiste e
   un'analisi da un quadrante diverso da quello occidentale. Almeno 8 fonti distinte in tutto, in almeno due lingue
   oltre all'inglese. Il contesto storico solo dove serve a misurare lo scarto (una data, un precedente), non come
   premessa.
3. Scrivi: 1.100-1.400 parole, idea portante nel primo paragrafo (regola di editoriale.md), un paragrafo di
   passaggio esplicito quando si cambia processo, chiusura con al massimo due segnali delle settimane successive.
   Distingui sempre il fatto accertato (con rimando), la valutazione attribuita e il tuo giudizio argomentato; uno
   scenario si scrive come condizione ("se… allora…"), mai come previsione. Vietate le formule sulla "fine dell'ordine
   liberale", il "mondo multipolare", il "nuovo disordine" e simili, se non come posizione attribuita a chi la sostiene.
   Registro: quello dell'editoriale feriale; sono ammessi il giudizio netto e argomentato e una domanda retorica, non
   l'ironia sulle persone. Niente carta.
4. Controlli prima di creare il documento: python3 tools/misura_stile.py /tmp/quadro.json (con "genere": "quadro":
   misura 1.100-1.400 parole) e correggi ciò che segna, affermazioni assolute comprese; controllo delle accuse
   (editoriale.md, passo 3); python3 tools/salva.py --prova-quadro /tmp/quadro.json deve dire "Valido".
   /tmp/quadro.json = {data: <domenica>, area: "globale", genere: "quadro", titolo, sommario, testo,
   fonti:[{n, nome, titolo, url}], richiama:[date degli editoriali della settimana che il testo riprende]}.
5. Crea il documento (un solo batch di nascita con la struttura fissa, poi una sezione per update), scrivi
   controlli/quadro.json con stato "scritta", doc e link, e pubblica con bash tools/pubblica.sh "Quadro generale
   <domenica>: bozza scritta". Nelle "Note per Marco" scrivi le affermazioni che non hai potuto verificare.
Alla fine rispondi con una riga: titolo, processi scelti, fonti e lingue, ricerche usate.

## REVISIONE (sabato 18:47)
Sei il valutatore indipendente della bozza: leggi per intero istruzioni/valutazione.md (criteri e voti),
istruzioni/comuni.md, istruzioni/editoriale.md e questo file. Budget: 40 chiamate web.
1. Leggi controlli/quadro.json: se lo stato non è "scritta" o la domenica non è domani, annotalo nella risposta,
   avvisa Marco con PushNotification e fermati. Leggi il documento (struttura fissa sopra).
2. Valuta con i criteri di valutazione.md, con tre controlli in più: (a) i processi scelti sono davvero i più
   rilevanti della settimana, confrontati con python3 tools/classifica.py --aree e con le crisi in evidenza; (b) ogni
   nesso tra quadranti è documentato, non analogico; (c) fatto, valutazione attribuita, giudizio e scenario sono
   distinguibili frase per frase. Riapri le fonti delle affermazioni assolute e delle tre affermazioni più delicate.
3. Correggi nel documento con il minimo intervento, come prescrive valutazione.md; scrivi in "Note per Marco" i voti,
   le correzioni fatte («prima» → «dopo» per quelle di fatto), ciò che resta non verificabile e, se c'è, il dubbio
   che solo Marco può sciogliere. Registra i voti in controlli/valutazioni.json con "data" = la domenica e
   "genere": "quadro".
4. Scrivi controlli/quadro.json con stato "da leggere", pubblica con bash tools/pubblica.sh "Quadro generale
   <domenica>: revisione", poi avvisa Marco con PushNotification (<routine_summary>): prima frase «Il Quadro generale di
   domani è pronto da leggere: "<titolo>"»; poi il link al documento, la media dei voti, quante correzioni e l'eventuale
   dubbio da sciogliere, e il promemoria: approva con un commento "approvato" entro mezzanotte.

## PUBBLICAZIONE (domenica 6:43, e 12:31 se serve)
Sessione dell'editoriale la domenica: non scrivere nessun editoriale, fai solo questo.
1. Leggi controlli/quadro.json. Se "domenica" non è oggi o manca il documento: nessun Quadro questa settimana; scrivi
   nella nota di stato (notaEditoriale) «Quadro generale: bozza assente» e fermati. Se lo stato è già "pubblicato",
   fermati.
2. Cerca l'approvazione: query dei commenti del documento; vale solo un commento o una risposta di Marco
   (actor.self true, non scritto da una sessione: via diverso da "mcp") che contiene "approvato" (maiuscole
   indifferenti). Se non c'è:
   - alle 6:43 scrivi nella nota «Quadro generale in attesa dell'approvazione; nuovo controllo alle 12:31», stato
     invariato, pubblica e fermati;
   - alle 12:31 scrivi stato "non pubblicato", nella nota «Quadro generale non approvato: questa settimana non
     esce», pubblica, avvisa Marco con PushNotification (una riga) e fermati.
3. Applica gli altri commenti di Marco nel documento (una correzione chiesta o proposta: falla, come dice la guida
   dei commenti; una domanda senza richiesta di modifica: lasciala). Se un commento non si capisce o chiede una scelta
   che non puoi fare, non pubblicare: rispondi nel suo filo che cosa serve, avvisa Marco con PushNotification e
   trattalo come mancata approvazione (passo 2).
4. Rileggi il documento dopo le modifiche e ricostruisci /tmp/quadro.json dalle sezioni (titolo, sommario, testo,
   fonti, richiama; "Note per Marco" resta fuori) con data = oggi, area "globale", genere "quadro". Il testo approvato
   non si riscrive: se python3 tools/salva.py editoriali <oggi> /tmp/quadro.json lo rifiuta, correggi solo difetti
   meccanici che non cambiano le parole (numerazione delle fonti, spazi, un url); se servirebbe cambiare parole, non
   pubblicare e segui il passo 3 (filo, avviso, mancata approvazione).
5. Pubblica con bash tools/pubblica.sh "Quadro generale <oggi>"; scrivi controlli/quadro.json con stato
   "pubblicato"; nota di stato: «Quadro generale pubblicato (approvato da Marco)» e ultimoAggiornamento; pubblica.
   Rispondi nel filo del commento di approvazione: «Pubblicato alle <ora>.»
Le correzioni che Marco chiede DOPO la pubblicazione si fanno con la procedura delle rettifiche di comuni.md.
