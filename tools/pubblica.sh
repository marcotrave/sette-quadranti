#!/usr/bin/env bash
# Pubblica sul sito le modifiche in corso: commit, allineamento con GitHub, push.
# Uso:  bash tools/pubblica.sh "Notizie 2026-12-01: europa"
# Va lanciato dalla cartella del repository. Esce con 0 solo se il commit è davvero su GitHub.
# Se l'allineamento va in conflitto su dati/stato.json, rifà la propria modifica allo stato
# sopra la versione remota (gli altri campi dello stato restano quelli scritti dalle altre sessioni).
set -u
msg="${1:?serve un messaggio di commit}"
cd "$(git rev-parse --show-toplevel)" || exit 2
G=(git -c user.name="Sette quadranti (Claude)" -c user.email="noreply@anthropic.com")

python3 tools/salva.py --controlla >/dev/null || { echo "ERRORE: i file non passano il controllo, non pubblico"; python3 tools/salva.py --controlla; exit 3; }

git add -A
if git diff --cached --quiet; then
  echo "Niente da pubblicare."
else
  "${G[@]}" commit -q -m "$msg" || { echo "ERRORE: commit fallito"; exit 4; }
fi

for tentativo in 1 2 3; do
  git fetch -q origin main || { sleep 5; continue; }
  if git rebase -q origin/main 2>/dev/null; then
    :
  else
    # conflitto: si risolve solo se riguarda stato.json
    conflitti=$(git diff --name-only --diff-filter=U)
    if [ "$conflitti" = "dati/stato.json" ]; then
      mio=$(git show REBASE_HEAD:dati/stato.json)
      git show origin/main:dati/stato.json > dati/stato.json
      # riapplica i campi che questo commit aveva cambiato rispetto al suo genitore
      python3 - "$mio" <<'PY'
import json, subprocess, sys
mio = json.loads(sys.argv[1])
try:
    prima = json.loads(subprocess.run(['git','show','REBASE_HEAD~1:dati/stato.json'],capture_output=True,text=True).stdout or '{}')
except Exception:
    prima = {}
cur = json.load(open('dati/stato.json'))
for k, v in mio.items():
    if prima.get(k) != v:
        cur[k] = v
json.dump(cur, open('dati/stato.json','w'), ensure_ascii=False, indent=1)
PY
      git add dati/stato.json
      GIT_EDITOR=true git rebase --continue >/dev/null || { git rebase --abort; echo "ERRORE: conflitto non risolto"; exit 5; }
    else
      git rebase --abort
      echo "ERRORE: conflitto su file diversi da stato.json: $conflitti"; exit 5
    fi
  fi
  if git -c push.negotiate=true push -q origin HEAD:main 2>/dev/null; then
    git fetch -q origin main
    if [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ]; then
      echo "PUBBLICATO: $(git log -1 --format='%h %s')"
      exit 0
    fi
  fi
  sleep 5
done
echo "ERRORE: push non riuscito dopo 3 tentativi"
exit 6
