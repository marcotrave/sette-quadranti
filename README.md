# Sette quadranti

*La politica internazionale, un quadrante al giorno.*

Osservatorio di politica internazionale diviso in sette aree, curato da Marco Trave. Ogni mattina escono le notizie delle sette aree, quattro letture da quadranti diversi (analisi altrui riassunte, con autore, prospettiva e lingua originale) e un editoriale su un'area a rotazione: domenica Ordine globale, lunedì Europa e spazio post-sovietico, martedì Medio Oriente e Nord Africa, mercoledì Indo-Pacifico, giovedì Nord America, venerdì America Latina e Caraibi, sabato Africa subsahariana.

Leggi il sito: https://marcotrave.github.io/sette-quadranti/

## Avvertenza

Notizie ed editoriali sono selezionati e redatti da un sistema di intelligenza artificiale (Claude, di Anthropic) e pubblicati senza revisione umana preventiva. Ogni affermazione rimanda alla sua fonte: in caso di dubbio fa fede la fonte. La cronologia di questo repository registra ogni modifica, comprese le correzioni.

## Struttura

- `index.html`: la pagina (HTML, CSS e JavaScript in un solo file; mappe con d3 e topojson).
- `mappa.json`: confini dei Paesi (world-atlas, Natural Earth 1:50m). La Crimea è disegnata come territorio ucraino.
- `dati/editoriali/`, `dati/letture/`, `dati/notizie/`: i contenuti, un file per mese (`AAAA-MM.json`), elencati in `dati/indice.json`; `dati/sommari.json`, `dati/evidenza.json`, `dati/stato.json`.
- `istruzioni/`: le regole delle sessioni automatiche; `tools/`: gli script (salvataggio con controlli, pubblicazione, raccolta dei feed); `raccolta/`: i titoli raccolti ogni notte dai feed.
- `tools/salva.py`: salva e verifica i documenti (`python3 tools/salva.py --controlla`).

Conservazione: editoriali e letture permanenti; notizie complete per 90 giorni, poi condensate in sommari settimanali per area; le crisi in evidenza mantengono la cronologia intera.
