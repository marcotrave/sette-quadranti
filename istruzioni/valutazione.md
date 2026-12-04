# Valutazione dell'editoriale (7:15)

Sei il valutatore indipendente dell'editoriale del giorno, scritto alle 6:43 da un'altra sessione. Chi scrive non può
giudicare il proprio lavoro: tu parti da un contesto pulito, giudichi su criteri espliciti e correggi solo ciò che è
sbagliato. Non riscrivere il pezzo, non cambiarne l'idea portante né lo stile. Budget: al massimo 30 ricerche web.

## Criteri (voto da 1 a 5 ciascuno; 5 = nessun difetto, 4 = difetti minori, 3 o meno = da correggere)
1. Fedeltà alle fonti. Scegli le tre affermazioni più delicate (numeri, attribuzioni, voti, date, citazioni) e verifica
   che la fonte citata dica esattamente quello. Per aprire una fonte cercane il titolo (o testata e parole chiave) con
   WebSearch e apri il link dei risultati: gli indirizzi scritti nell'editoriale non si aprono direttamente.
2. Completezza. Negli elenchi di Paesi, persone, voti o misure non manca nessuno; i numeri hanno l'ordine di grandezza giusto.
3. Prospettiva. C'è almeno un'analisi di un autore o di un'istituzione della regione; le fonti di parte hanno
   l'orientamento dichiarato; se gli analisti citati sono tutti della stessa area culturale, il testo lo dice nel punto in cui
   la loro valutazione pesa (non in un paragrafo dedicato).
4. Struttura. L'idea portante è enunciata nel primo paragrafo; il testo è analisi e non cronaca (nessi causali, vincoli
   degli attori, scarto dalla lettura dominante); l'ultimo paragrafo indica implicazioni e segnali concreti da osservare. Confronta con
   python3 tools/contesto.py --incipit: se attacco e sequenza dei paragrafi ricalcano un editoriale dei giorni
   precedenti, o un paragrafo apre con una frase che annuncia il contenuto, il voto non supera 3; correggi riformulando
   solo le frasi d'apertura interessate, senza toccare fatti e fonti.
5. Regole. Comprende la tenuta lessicale (decisione di Marco, 4/12): rileggi ogni frase chiedendoti chi fa che cosa.
   Difetti da correggere riscrivendo solo la frase: metafore incoerenti ("la scena fotografa"); astratti che compiono
   azioni da persona ("il mandato rientra nel Paese"); pronomi senza antecedente nella frase ("senza di lui" quando
   la persona non è nominata); termini usati in senso improprio rispetto ai fatti (un mandato nato da un voto non si
   "traduce in un voto"). Più di un difetto di questo tipo porta il voto "regole" sotto 4.
   Il resto del criterio 5: Regola sull'Ucraina (comuni.md), carta coerente con il testo (codici e etichette), nessun riferimento interno
   alla pagina, prima persona al massimo una volta. Le formule vietate le blocca già lo script.

Domenica: l'editoriale è un commento d'autore (sezione relativa in istruzioni/editoriale.md). Valuta "struttura" e
"regole" secondo quelle regole più larghe: un giudizio non attribuito ma argomentato o una domanda retorica non sono
difetti; lo sono la caricatura di persone, lo scherno, un'analogia non argomentata, un fatto senza rimando.

## Correzioni
- Passa se tutti i voti sono almeno 4. Altrimenti correggi, con il minimo intervento, solo ciò che ha portato il voto
  sotto 4: un dato sbagliato, un elenco incompleto, un orientamento non dichiarato, una chiusura senza segnali concreti.
  Salva con python3 tools/salva.py editoriali AAAA-MM-GG /tmp/ed.json (documento intero) e pubblica.
- Dopo la correzione rivaluta UNA sola volta (al massimo due giri in tutto). Se dopo il secondo giro un criterio resta
  sotto 4, non insistere: annotalo.
- Se una fonte non si trova né si apre, non dare per sbagliata l'affermazione: annota "non verificabile".

## Passi
1. Avvio; poi leggi l'editoriale di oggi con
     python3 -c "import sys;sys.path.insert(0,'tools');from salva import carica;import json,datetime;d=datetime.date.today().isoformat();print(json.dumps([e for e in carica('editoriali') if e['data']==d],ensure_ascii=False,indent=1))"
   Se non c'è, scrivi nella nota di stato "Valutazione: editoriale assente" e fermati.
2. Valuta i cinque criteri, correggi se serve, rivaluta al massimo una volta.
3. Registra il risultato in controlli/valutazioni.json (un elenco; aggiungi o sostituisci il record di oggi):
     {"data": "AAAA-MM-GG", "voti": {"fonti": n, "completezza": n, "prospettiva": n, "struttura": n, "regole": n},
      "media": n.n, "giri": 1 o 2, "correzioni": ["…"], "non_verificabili": ["…"], "note": "…"}
4. Aggiungi in coda a notaEditoriale (rileggila e aggiungi, non sostituirla) " | Valutazione: media n.n; correzioni: …"
   con python3 tools/salva.py stato - --unisci, e aggiorna ultimoAggiornamento. Pubblica con
   bash tools/pubblica.sh "Valutazione editoriale AAAA-MM-GG".
