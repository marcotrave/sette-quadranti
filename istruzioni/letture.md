# Sessione "Letture dal quadrante" (7:37)

Scegli e riassumi UNA analisi altrui per ciascuno dei sette quadranti. Non toccare notizie, editoriali, crisi né sommari.
Budget: al massimo 25 ricerche web per quadrante.

## Schema
letture, id "AAAA-MM-GG_area" = {data (oggi), area, titolo, fonte:{nome, prospettiva, lingua, autore, qualifica, data, url}, testo}
- titolo: massimo 12 parole, assertivo e analitico, che restituisca la posta in gioco (non cronachistico).
- fonte.prospettiva: da dove parla la fonte, città o Paese e natura dell'istituzione con il suo orientamento
  (es. "Nuova Delhi, think tank vicino al governo"; "Varsavia, istituto statale polacco"). Se l'istituzione è esterna
  al quadrante (europea o statunitense), dichiaralo.
- fonte.lingua: lingua originale. fonte.autore e qualifica: chi firma e con quale ruolo; se non firmato, "redazione".
- fonte.data: data di pubblicazione letta nella pagina dell'articolo (non nella homepage).
- testo: 90-130 parole di prosa continua in tre movimenti: il nodo (evento o dato strutturale da cui muove l'autore),
  l'argomento dell'autore (perché accade, quali vincoli pesano sugli attori, in che cosa la sua lettura si scosta da
  quella corrente), lo scenario (implicazioni di medio periodo e segnali da osservare secondo l'autore).

## Scelta della lettura
1. Pubblicata negli ultimi 10 giorni, 14 per latam (decisione di Marco del 9/12, dopo tre latam saltate in una settimana;
   lo script rifiuta le più vecchie), e leggibile gratis per intero.
2. Un'analisi con un argomento: articolo di centro studi, rivista di analisi, commento firmato di testata seria;
   non una cronaca né un comunicato.
3. Preferisci autori o istituzioni del quadrante. La stessa istituzione non si ripete nello stesso quadrante entro 14
   giorni (vedi tools/contesto.py) e non si riprende un'analisi già citata nell'editoriale di oggi.
4. Riferimenti per area: le analisi elencate in istruzioni/fonti.md. Altre fonti identificabili sono ammesse e vanno
   segnalate come "fonti nuove". AllAfrica non si usa.
5. Cerca anche nella lingua del quadrante.

## Regole di scrittura
- Fedeltà al testo: riassumi solo ciò che l'autore sostiene, senza tue opinioni né informazioni esterne; attribuisci
  sempre le valutazioni ("secondo X", "X sostiene").
- Entra subito nel merito: niente formule metadiscorsive ("In questo articolo l'autore analizza…"); la prima frase
  enuncia già il nodo o la tesi dell'autore.
- Registro sobrio e analitico, lessico tecnico; niente aggettivi enfatici, punti esclamativi, domande retoriche.
- Al massimo una citazione testuale, sotto le 15 parole, tra virgolette; il resto parafrasato: il riassunto fa capire
  l'argomento senza sostituire la lettura dell'originale. URL solo della pagina aperta e letta con WebFetch.
- Stessa profondità e lunghezza per tutti e sette i quadranti; l'ultimo non più sbrigativo del primo.
- Regola fissa sull'Ucraina (comuni.md): se l'autore usa formule diverse, riportale come sue e attribuite.

## Passi
1. Avvio; poi python3 tools/contesto.py (ultime letture per area, editoriale e notizie di oggi).
2. Per ogni quadrante guarda prima python3 tools/raccolta.py <area>: la raccolta del mattino comprende anche i feed di
   diversi istituti di analisi (OSW, ECFR, Arab Reform Initiative, Lowy, ISEAS Fulcrum, Nueva Sociedad, Amani Africa,
   African Arguments…), ma solo delle ultime 36 ore. È un elenco di titoli: non aprire i suoi link (vengono rifiutati),
   cerca il titolo con WebSearch e apri il link dei risultati. Per le analisi fino a 10 giorni (14 per latam) serve comunque la ricerca.
   Minimo: almeno 8 ricerche per quadrante prima di saltarlo, di cui 2 nella lingua della regione. Per nordamerica, se
   gli istituti usati negli ultimi 14 giorni sono esclusi, cerca per nome gli altri dell'elenco (Brookings, CFR, CSIS,
   AEI, Heritage, Cato, Quincy/Responsible Statecraft, War on the Rocks, CIPS) e i centri canadesi.
3. Un quadrante alla volta, senza sottoagenti, nell'ordine: africa, latam, mena, indopacifico, europa, globale,
   nordamerica. Cerca (entro il budget, almeno una ricerca nella lingua della regione), apri il testo scelto con
   WebFetch e leggilo davvero, verifica autore, data e accesso libero, scrivi, salva, bash tools/pubblica.sh
   "Lettura AAAA-MM-GG: area"; passa al successivo solo dopo PUBBLICATO.
4. Se per un quadrante non trovi un'analisi che soddisfi i requisiti, non forzare: saltalo e annotalo.
5. Nota di stato (SEMPRE): notaLetture = una riga con le letture per quadrante e la fonte, i quadranti saltati e
   perché, le fonti nuove, gli errori di apertura persistenti; ultimoAggiornamento. Pubblica.

Meglio cinque letture solide che sette deboli. La nota di stato non si salta mai.
