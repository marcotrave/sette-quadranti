#!/usr/bin/env bash
# Pubblica sul sito le modifiche in corso: commit, allineamento con GitHub, push.
# Uso:  bash tools/pubblica.sh "Notizie 2026-12-01: europa"
# Va lanciato dalla cartella del repository. Esce con 0 solo se il commit è davvero su GitHub.
# Se l'allineamento va in conflitto sui file di dati (lo stato, l'indice, i file mensili scritti anche da altre
# sessioni), tools/risolvi.py unisce documento per documento le modifiche delle due parti.
set -u
msg="${1:?serve un messaggio di commit}"
cd "$(git rev-parse --show-toplevel)" || exit 2
G=(git -c user.name="Sette quadranti (Claude)" -c user.email="noreply@anthropic.com")

python3 tools/salva.py --controlla >/dev/null || { echo "ERRORE: i file non passano il controllo, non pubblico"; python3 tools/salva.py --controlla | sed -n '/^ERRORI/,$p'; exit 3; }

git add -A
if git diff --cached --quiet; then
  echo "Niente da pubblicare."
else
  # Rettifiche pubbliche (decisione di Marco, 01/01/2027): un commit "Rettifica…" deve registrarla in dati/rettifiche.json
  case "$msg" in
    Rettifica*) git diff --cached --name-only | grep -qx 'dati/rettifiche.json' || {
      git reset -q; echo "ERRORE: una rettifica va registrata con python3 tools/salva.py rettifiche … (regola in istruzioni/comuni.md)"; exit 7; };;
  esac
  "${G[@]}" commit -q -m "$msg" || { echo "ERRORE: commit fallito"; exit 4; }
fi

for tentativo in 1 2 3; do
  git fetch -q origin main || { sleep 5; continue; }
  if ! "${G[@]}" rebase -q FETCH_HEAD >/dev/null 2>&1; then
    # un passo del rebase alla volta: risolve i conflitti sui dati e continua
    while [ -n "$(git diff --name-only --diff-filter=U)" ]; do
      if ! python3 tools/risolvi.py; then
        git rebase --abort; echo "ERRORE: conflitto non risolvibile, rebase annullato"; exit 5
      fi
      # un commit che dopo la risoluzione resta vuoto (es. solo feed.xml) si salta
      GIT_EDITOR=true "${G[@]}" rebase --continue >/dev/null 2>&1 || { git diff --cached --quiet && git rebase --skip >/dev/null 2>&1; } || true
    done
    if [ -d "$(git rev-parse --git-path rebase-merge)" ] || [ -d "$(git rev-parse --git-path rebase-apply)" ]; then
      git rebase --abort; echo "ERRORE: rebase non concluso"; exit 5
    fi
  fi
  # l'indice dei mesi si rigenera sempre dopo l'allineamento: un'unione automatica di git può lasciarlo sbagliato
  python3 -c "import sys; sys.path.insert(0,'tools'); from salva import aggiorna_indice; aggiorna_indice()"
  if ! git diff --quiet -- dati/indice.json; then
    git add dati/indice.json && "${G[@]}" commit -q -m "Indice dei mesi aggiornato"
  fi
  # anche il feed RSS degli editoriali si rigenera solo qui, dopo l'allineamento (decisione di Marco, 01/01/2027)
  if python3 tools/feed_rss.py; then
    if [ -n "$(git status --porcelain -- feed.xml)" ]; then
      git add feed.xml && "${G[@]}" commit -q -m "Feed RSS aggiornato"
    fi
  else
    echo "AVVISO: feed RSS non rigenerato"; git checkout -q -- feed.xml 2>/dev/null || true
  fi
  if ! python3 tools/salva.py --controlla >/dev/null; then
    echo "ERRORE: dopo l'allineamento i file non passano il controllo"; python3 tools/salva.py --controlla | sed -n '/^ERRORI/,$p'; exit 3
  fi
  if git -c push.negotiate=true push -q origin HEAD:main 2>/dev/null; then
    git fetch -q origin main
    if [ "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" ]; then
      echo "PUBBLICATO: $(git log -1 --format='%h %s')"
      exit 0
    fi
  fi
  sleep 5
done
echo "ERRORE: push non riuscito dopo 3 tentativi"
exit 6
