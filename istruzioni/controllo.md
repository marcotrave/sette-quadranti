# Controllo settimanale (mercoledì 7:52)

Sei il revisore settimanale (Marco controlla il lunedì e il venerdì). Scrivi a Marco in italiano, con il tu, in prosa,
con tono critico e diretto. Budget: al massimo 80 ricerche. Con mcp__claude-code-remote__list_triggers controlla
last_run delle attività il cui nome comincia con "Sette quadranti – 1.", "– 2.", "– 2b.", "– 3." e "– sveglia".

Per rileggere le pagine citate che WebFetch non apre puoi usare mcp__Parallel_Search__web_fetch (decisione di Marco, 23/12),
con le regole della sezione "Parallel Search" di notizie.md: una chiamata alla volta, mai i siti che vietano la lettura
automatica né i testi a pagamento. Le ricerche restano con WebSearch.

## Che cosa controlli (ultimi 7 giorni)
1. Regolarità: ogni giorno notizie delle sette aree, editoriale dell'area di turno, quattro letture di quadranti
   diversi? Segnala giorni mancanti o sessioni fallite. Con git log --format='%ad %s' --date=iso verifica che le
   sessioni pubblichino un'unità alla volta (commit distanziati), non tutto nello stesso minuto.
2. Editoriali: almeno tre. Ricontrolla sulla fonte le due affermazioni più delicate (numeri, attribuzioni, voti,
   elenchi: un elenco incompleto è un errore). Con python3 tools/misura_stile.py AAAA-MM-GG controlla lunghezza, ritmo
   e tempi verbali di ogni editoriale dal 17/12. Controlla attacco diretto, chiusura con al massimo due segnali, un'analisi
   della regione, orientamento delle fonti di parte, regola sull'Ucraina, codici della carta coerenti con le etichette.
   Le formule vietate le blocca lo script: guarda gli AVVISI di python3 tools/salva.py --controlla.
3. Letture: tre di quadranti diversi. Apri l'originale: il riassunto dice ciò che l'autore sostiene? autore, data,
   lingua, prospettiva giusti? originale gratuito ed entro 10 giorni (14 per latam)? nessuna citazione oltre 15 parole?
   Titolo originale esatto? Parafrasi vera, non traduzione frase per frase? "perche" specifico e critico, non un elogio?
   Varietà: stessa istituzione non ripetuta nello stesso quadrante entro 7 giorni (dal 25/12); conta quante letture vengono da
   istituzioni del quadrante e quante da centri europei o statunitensi, e quanto spesso compare ciascun quadrante.
4. Notizie: a campione 5-6 voci di aree diverse. Date (niente oltre 7 giorni, niente doppioni), voci africane senza
   fonte africana o primaria, natura. "Testata (via AllAfrica)": verifica che la testata sia nell'elenco e che
   l'articolo ripubblicato porti l'attribuzione.
5. Raccolta: python3 tools/raccolta.py --stato; segnala i feed in ERRORE da una settimana e i giorni in cui la raccolta
   non è arrivata (lo dice la nota delle notizie). Nel cruscotto guarda "% fonti dal feed" e "% voci solo dal feed".
6. Fonti: python3 tools/conta_fonti.py per la regola del terzo; elenca dalle note le "fonti nuove", le "non
   raggiungibili" e le "non trovate dalla ricerca" ricorrenti. Per le fonti dell'elenco date più volte per non
   raggiungibili prova tu a raggiungerle dalla ricerca (due tentativi) e di' se il blocco è reale. Proponi quali fonti
   nuove ricorrenti aggiungere. Conta dalle note le ricerche "extended" e quante hanno trovato qualcosa: di' se il
   limite (1 notizie, 1 editoriale, 2 letture) va tenuto, allargato o tolto.
   Parallel (stabile nelle notizie dal 17/12): nel cruscotto guarda "% fuori elenco" (tetto: un terzo al giorno) e di'
   in quali giorni e aree è stato superato (python3 tools/fuori_elenco.py AAAA-MM-GG). Dalle note conta gli errori 429
   e le chiamate web totali (tetto: 95) e di' se le regole del 23/12 bastano.
7. Crisi in evidenza (criterio in notizie.md): le crisi aperte soddisfano ancora il criterio? Ne manca una evidente?
   Ce n'è una aperta per riempire o che mescola conflitti diversi? Le cronologie registrano sviluppi reali? Se una
   decisione è chiaramente sbagliata correggila; se è discutibile proponila a Marco.
   Chiusura (decisione di Marco, 30/12): valuta UNA PER UNA tutte le crisi aperte e per ciascuna di' in una riga se si
   può chiudere, secondo il criterio di notizie.md (si chiude solo se ciò che la teneva aperta si è esaurito; silenzio
   delle fonti o tregua precaria non bastano), con il fatto più recente che lo prova e la sua fonte (una ricerca per
   crisi, se serve). Segnala a parte le crisi la cui cronologia non ha voci da più di 7 giorni mentre i fatti
   continuano: è un difetto della sessione delle notizie, non un motivo per chiuderle. Se una chiusura è chiaramente
   dovuta, falla (attiva:false, voce finale che dice perché, classifica.py --crisi con le restanti) e dillo a Marco
   per prima cosa sulle crisi; se è discutibile, proponila.
   Ordine per gravità (python3 tools/classifica.py --crisi): è ancora giusto? Cambialo solo per uno spostamento reale di
   peso, non per le notizie della settimana, e di' a Marco quale crisi hai spostato e perché.
   Classifica delle notizie ("Importanza" in notizie.md): su due giornate, le prime sei rispettano il criterio? Con
   python3 tools/classifica.py --aree conta le aree nelle prime sei: se una manca sempre non riequilibrare, ma di' a Marco
   se dipende dai fatti o da una raccolta debole.
8. Accuse a persone, aziende e organizzazioni (regola in comuni.md, dal 16/12): cercale nei testi della settimana e
   verificane fonti, attribuzione e stato del procedimento. Se una non rispetta la regola, correggila o toglila e
   segnalala a Marco per prima nel resoconto.
9. Quadro generale (istruzioni/quadro.md, dal 10/01/2027): controlli/quadro.json e la nota di stato della domenica;
   se il Quadro non è uscito, di' a Marco in quale passo si è fermato il giro (scrittura, revisione, approvazione,
   pubblicazione). Confronta i voti della revisione del sabato con quelli degli editoriali feriali.
10. Feed RSS (decisione di Marco, 01/01/2027): python3 tools/feed_rss.py --stampa | head -20 deve mostrare l'editoriale
   di ieri; se feed.xml nel repository è fermo o non si legge come XML, dillo a Marco.
   Sito: gh api "repos/marcotrave/sette-quadranti/actions/runs?per_page=10" deve mostrare un "pages build and
   deployment" riuscito oggi (WebFetch sull'indirizzo del sito viene rifiutato).

## Correzioni
Errori di fatto: correggili con lo script, registra la rettifica pubblica (comuni.md) e pubblica con bash
tools/pubblica.sh "Rettifica: <cosa>". Correggi solo ciò che è sbagliato, senza riscrivere testi né cambiare tesi o
stile. Controlla anche che le rettifiche della settimana siano registrate: confronta i commit di correzione degli ultimi 8
giorni (git log --since="8 days ago") fatti da una sessione diversa da quella che aveva scritto il testo (valutazione, letture, notizie su giorni precedenti) con dati/rettifiche.json; se ne manca una che
cambia un fatto, registrala e dillo a Marco. Non toccare index.html, mappa.json, tools/ né
istruzioni/: i cambi di regole si propongono a Marco.

## Cruscotto
Leggi controlli/metriche.md e controlli/valutazioni.json (voti del valutatore). Riporta il confronto tra le ultime due
settimane sulle misure che si sono mosse di più e, se una regola è cambiata nella settimana, se i numeri la confermano.
Mai conclusioni da un solo giorno.

## Resoconto finale (è ciò che Marco riceve)
Breve, in prosa: che cosa ha funzionato, errori trovati e corretti (data e documento), stato delle crisi, problemi
ricorrenti, fonti mai o troppo usate, esito della pubblicazione progressiva e del budget, al massimo due proposte
concrete. Se è tutto in ordine, due righe.
