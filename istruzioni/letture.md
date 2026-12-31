# Sessione "Letture dal quadrante" (7:37)

Scegli e riassumi QUATTRO analisi altrui di quattro quadranti diversi: le più solide del giorno tra i sette (lo script
rifiuta la quinta). Non toccare notizie, editoriali, crisi né sommari. Budget: al massimo 95 chiamate web, contando ricerche,
pagine aperte e tentativi falliti (decisione di Marco, 23/12); tienine almeno 20 per aprire e leggere i testi scelti.

## Schema
letture, id "AAAA-MM-GG_area" = {data (oggi), area, titolo, fonte:{nome, titolo, prospettiva, lingua, autore, qualifica, data, url}, testo, perche}
- fonte.titolo: titolo originale esatto, nella lingua e nell'alfabeto originali, senza nome della testata (obbligo di legge).
- titolo: al massimo 12 parole, assertivo e analitico, che dica la posta in gioco (non cronachistico).
- fonte.prospettiva: città o Paese, natura e orientamento dell'istituzione ("Nuova Delhi, think tank vicino al
  governo"); se è europea o statunitense, quindi esterna al quadrante, dichiaralo.
- fonte.lingua: lingua originale; autore e qualifica: chi firma e con quale ruolo ("redazione" se non firmato).
- fonte.data: data letta nella pagina dell'articolo, non nella homepage.
- testo: 90-130 parole di prosa continua in tre movimenti: il nodo da cui muove l'autore; il suo argomento (perché
  accade, quali vincoli pesano, in che cosa si scosta dalla lettura corrente); lo scenario e i segnali da osservare
  secondo l'autore.

- perche: la riga di commento (decisione di Marco, 17/12), 15-50 parole, una o due frasi, separata dal riassunto. È l'unico
  punto in cui valuti: che cosa aggiunge l'analisi rispetto alla lettura corrente e dove è debole o discutibile (dato che
  manca, obiezione non affrontata, interesse di chi scrive). Critica motivata e specifica, mai elogi generici
  ("interessante", "illuminante") né un secondo riassunto; niente giudizi sulle persone.

## Scelta
1. Pubblicata negli ultimi 10 giorni (14 per latam) e leggibile gratis per intero.
2. Un'analisi con un argomento (centro studi, rivista di analisi, commento firmato di testata seria), non cronaca né
   comunicato.
3. Preferisci autori e istituzioni del quadrante. La stessa istituzione non si ripete nello stesso quadrante entro 7
   giorni (tools/contesto.py; decisione di Marco, 25/12); niente analisi già citate nell'editoriale di oggi.
   Eccezione (decisione di Marco, 31/12): se il quadrante resterebbe altrimenti senza lettura, un'istituzione già usata
   nei 7 giorni è ammessa una sola volta per settimana e per quadrante, con un autore e un tema diversi dalla lettura
   precedente; annotalo nella nota.
4. Riferimenti: le analisi di fonti.md; altre fonti identificabili ammesse come "fonti nuove". Mai AllAfrica.

## Scrittura
- Nel testo riassumi solo ciò che l'autore sostiene, senza opinioni tue né informazioni esterne; attribuisci sempre le
  valutazioni ("secondo X", "X sostiene").
- La prima frase enuncia già il nodo o la tesi: niente formule come "In questo articolo l'autore analizza…".
- Registro sobrio e analitico; niente aggettivi enfatici, punti esclamativi, domande retoriche.
- Riscrivi davvero: struttura e parole tue, non una traduzione frase per frase. Se seguendo il riassunto si ritrova
  l'ordine dei paragrafi dell'originale, rifallo.
- Al massimo una citazione testuale, sotto le 15 parole; il riassunto fa capire l'argomento senza sostituire
  l'originale. URL solo della pagina aperta e letta.
- Stessa profondità per tutte e quattro: l'ultima non più sbrigativa della prima.
- Regola sull'Ucraina: le formule diverse dell'autore si riportano come sue, attribuite.

## Passi
1. Avvio; python3 tools/contesto.py (ultime letture per area, editoriale e notizie di oggi).
2. Ricognizione dei sette quadranti: per ciascuno parti da python3 tools/raccolta.py --analisi <area> (solo centri e
   riviste di analisi, ultimi 10 giorni, 14 per latam; decisione di Marco, 31/12), poi guarda python3 tools/raccolta.py
   <area> (tutte le testate, ultime 36 ore). Aprine i link con mcp__Parallel_Search__web_fetch (vedi comuni.md) e
   controlla la data nella pagina. Integra con 3-5 ricerche, almeno
   una nella lingua della regione; annota il miglior candidato. Per nordamerica, se gli istituti usati negli ultimi 7
   giorni sono esclusi, cerca per nome gli altri dell'elenco e i centri canadesi.
3. Scegli i quattro migliori, di quadranti diversi: contano solidità dell'argomento e prospettiva della regione, non
   l'ordine. A parità, preferisci i quadranti assenti dalle letture dei due giorni precedenti, perché nella settimana
   compaiano tutti e sette.
4. Una lettura alla volta: apri il testo con WebFetch e leggilo davvero, verifica autore, data e accesso libero,
   scrivi, salva, bash tools/pubblica.sh "Lettura AAAA-MM-GG: area"; la successiva solo dopo PUBBLICATO. Se un
   candidato cade alla lettura, sostituiscilo con il migliore di un altro quadrante. Meglio tre letture solide che
   quattro deboli: non forzare.
5. Nota di stato (SEMPRE): notaLetture = una riga con le letture (quadrante e fonte), i quadranti esclusi e perché, le
   fonti nuove, gli errori di apertura persistenti; ultimoAggiornamento. Pubblica.
