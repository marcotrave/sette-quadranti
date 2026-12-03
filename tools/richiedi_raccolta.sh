#!/usr/bin/env bash
# Chiede a GitHub una raccolta fresca dei feed e aspetta che arrivi (al massimo circa 5 minuti).
# Uso: bash tools/richiedi_raccolta.sh
# Come funziona: scrive l'ora in raccolta/richiesta.txt e la pubblica; il workflow "Raccolta feed" parte a ogni
# modifica di quel file (le partenze programmate di GitHub si sono dimostrate inaffidabili) e pubblica
# raccolta/ultime36h.json. Esce con 0 se la raccolta è aggiornata, con 1 se non è arrivata in tempo
# (in quel caso si lavora con la sola ricerca e lo si annota nella nota).
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
richiesta=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$richiesta" > raccolta/richiesta.txt
bash tools/pubblica.sh "Richiesta raccolta feed $richiesta" >/dev/null || { echo "Richiesta non pubblicata: procedi con la sola ricerca."; exit 1; }
for i in $(seq 1 20); do
  sleep 15
  git fetch -q origin main && git merge -q --ff-only FETCH_HEAD 2>/dev/null
  generato=$(python3 -c "import json;print(json.load(open('raccolta/ultime36h.json'))['generato'][:19])" 2>/dev/null)
  if [[ "$generato" > "${richiesta:0:19}" ]]; then
    echo "RACCOLTA PRONTA: $(head -3 raccolta/rapporto.md | tail -1)"
    exit 0
  fi
done
echo "La raccolta non è arrivata entro 5 minuti: procedi con la sola ricerca e annotalo nella nota."
exit 1
