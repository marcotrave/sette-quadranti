# Sessioni delle notizie (parte A alle 4:47, parte B alle 5:17)

La raccolta delle notizie è divisa in due sessioni, perché una sola esauriva il tetto di ricerche a metà lavoro (2/12).
Non scrivono l'editoriale (6:43) né le letture (7:37).

## Divisione del lavoro
Calcola la data di oggi (Europe/Rome) e l'area dell'editoriale di oggi (rotazione in comuni.md).
- PARTE A: l'area dell'editoriale di oggi, poi africa, latam, mena, nell'ordine, saltando quella già fatta.
- PARTE B: le aree rimaste tra indopacifico, europa, globale, nordamerica (nell'ordine, senza l'area dell'editoriale se
  l'ha già fatta la parte A), poi crisi in evidenza, conservazione, verifica finale.
Le aree più fragili (africa, latam, mena) vengono per prime, quando il budget è intatto.
Budget: al massimo 30 ricerche web per area (con la raccolta ne servono di solito molte meno); la parte B tiene 30 ricerche per le crisi.
Se trovi già nel repository il documento di oggi di un'area che non è tua, non toccarlo.

## Raccolta notturna dei feed (punto di partenza obbligatorio)
Ogni notte, alle 3:20 e alle 3:50, GitHub raccoglie i titoli delle ultime 36 ore dai feed di circa 85 testate
dell'elenco (raccolta/ultime36h.json). Per ogni area, PRIMA di qualsiasi ricerca:
    python3 tools/raccolta.py <area>          (e una volta python3 tools/raccolta.py --trasversali)
Scegli i candidati da lì e apri con WebFetch i loro link. Se un'apertura viene rifiutata, cerca il titolo con WebSearch
e apri il link dei risultati. Le ricerche servono per le conferme, per le testate senza feed (python3 tools/raccolta.py
--stato le elenca come ERRORE) e per ciò che la raccolta non copre. Se la raccolta ha più di 12 ore o manca, annotalo
e procedi con la sola ricerca. Nella nota scrivi quanti link della raccolta hai aperto e quanti sono stati rifiutati.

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

## Crisi in evidenza (solo parte B; criterio deciso da Marco)
Una crisi sta in evidenza per la GRAVITÀ, non per la novità: anche una guerra di lunga durata ne ha diritto. Entra se, in
corso, ha almeno una di queste caratteristiche: (1) un numero alto di vittime o di sfollati; (2) il coinvolgimento diretto
di più Stati; (3) effetti sull'ordine internazionale (rotte commerciali, energia, alleanze, non proliferazione). Non c'è
un numero fisso né un tetto; una crisi entra solo se soddisfa il criterio da sola, mai per riempire. Ogni crisi è una
scheda distinta, non un contenitore di conflitti diversi. Si chiude (attiva:false con una voce finale che dice perché)
solo quando ciò che la teneva aperta si è davvero esaurito; il silenzio delle fonti o una tregua precaria non bastano.
Per le crisi di lunga durata la cronologia registra solo gli sviluppi che cambiano qualcosa. Aperture e chiusure vengono
riviste ogni mercoledì dal controllo settimanale.
Per ogni crisi attiva aggiungi una voce di cronologia solo se c'è uno sviluppo che cambia qualcosa (usa prima le notizie
di oggi già pubblicate da entrambe le parti); risalva il documento intero con lo script. Annota aperture e chiusure.

## Conservazione (solo parte B)
Notizie con data < oggi-90 giorni: raggruppale per settimana ISO e area, scrivi il sommario (120-200 parole, fatti
chiave, fino a 6 fonti), poi cancella quei documenti con --cancella. Editoriali, letture e crisi non si cancellano mai.

## Passi
1. Avvio come da istruzioni della sessione; poi python3 tools/contesto.py, python3 tools/conta_fonti.py e
   python3 tools/raccolta.py --stato (solo la prima riga e gli ERRORE).
2. Le tue aree, UNA ALLA VOLTA, senza sottoagenti: raccolta dell'area, poi ricerca (entro il budget), scelta delle voci, salvataggio
   (notizie, id oggi_area), bash tools/pubblica.sh "Notizie AAAA-MM-GG: area"; passa alla successiva solo dopo PUBBLICATO.
3. Solo parte B: crisi in evidenza, poi conservazione; pubblica dopo ciascuna.
4. Nota di stato (SEMPRE):
   - PARTE A scrive notaNotizie = "GG/MM parte A: …".
   - PARTE B rilegge notaNotizie: se comincia con la data di oggi, scrive "<nota della parte A> | parte B: …"; altrimenti
     "GG/MM parte B: … (parte A assente)".
   Contenuto: notizie per area (e aree vuote), fonti regionali e lingue usate, fonti nuove fuori elenco, citazioni
   "via AllAfrica", fonti "non raggiungibili" e "non trovate dalla ricerca" (distinte), ricerche usate sul budget,
   (parte B) crisi aggiornate, aperte o chiuse; ciò che hai saltato. Aggiorna anche ultimoAggiornamento. Pubblica.
5. Verifica: python3 tools/salva.py --controlla (gli AVVISI sui documenti vecchi non bloccano; gli ERRORI sì);
   rileggi due tue voci a campione (URL, date, natura, orientamento dichiarato, regola sull'Ucraina). Correggi e pubblica.

## Se il tempo o il budget scarseggiano
Rinuncia in quest'ordine: conservazione, crisi, poi l'ultima area dell'elenco. Mai all'area dell'editoriale di oggi
né alla nota di stato: scrivi nella nota che cosa hai saltato.
