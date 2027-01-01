#!/usr/bin/env python3
"""Risolve i conflitti di git sui file di dati durante il rebase di tools/pubblica.sh.

Per ogni file in conflitto sotto dati/:
- stato.json: parte dalla versione remota e riapplica solo i campi cambiati da questo commit;
- indice.json: viene rigenerato alla fine dai file mensili;
- file di documenti (array con "id"): parte dalla versione remota e riapplica documento per documento ciò che
  questo commit ha aggiunto, modificato o cancellato rispetto al suo genitore.
feed.xml prende la versione remota: tools/pubblica.sh lo rigenera dopo l'allineamento.
Esce con 1 se trova un conflitto che non sa risolvere (file fuori da dati/ diversi da feed.xml).
"""
import json, subprocess, sys, os

RADICE = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
os.chdir(RADICE)
sys.path.insert(0, os.path.join(RADICE, 'tools'))


def versione(rif, path):
    r = subprocess.run(['git', 'show', f'{rif}:{path}'], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    return json.loads(r.stdout)


def main():
    conflitti = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=U'], capture_output=True, text=True).stdout.split()
    if not conflitti:
        return 0
    rigenera_indice = False
    for path in conflitti:
        if path == 'feed.xml':  # si rigenera dopo l'allineamento (tools/pubblica.sh): basta la versione remota
            subprocess.run(['git', 'checkout', '--ours', '--', path], check=True)
            subprocess.run(['git', 'add', path], check=True)
            continue
        if not path.startswith('dati/') or not path.endswith('.json'):
            print(f'Conflitto non risolvibile automaticamente: {path}')
            return 1
        remoto = versione('HEAD', path)  # durante il rebase HEAD è la versione remota già applicata
        mio = versione('REBASE_HEAD', path)
        prima = versione('REBASE_HEAD~1', path)
        if path == 'dati/indice.json':
            rigenera_indice = True
            nuovo = remoto or {}
        elif path == 'dati/stato.json':
            nuovo = dict(remoto or {})
            for k, v in (mio or {}).items():
                if (prima or {}).get(k) != v:
                    nuovo[k] = v
        else:
            per_id = {d['id']: d for d in (remoto or [])}
            p_ids = {d['id']: d for d in (prima or [])}
            m_ids = {d['id']: d for d in (mio or [])}
            for i, d in m_ids.items():
                if p_ids.get(i) != d:
                    per_id[i] = d
            for i in p_ids:
                if i not in m_ids:
                    per_id.pop(i, None)
            nuovo = list(per_id.values())
            chiave = 'dal' if 'sommari' in path else ('aperta' if 'evidenza' in path else 'data')
            nuovo.sort(key=lambda d: (str(d.get(chiave, '')), d['id']), reverse=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(nuovo, f, ensure_ascii=False, indent=1)
            f.write('\n')
        subprocess.run(['git', 'add', path], check=True)
    if rigenera_indice:
        from salva import aggiorna_indice
        aggiorna_indice()
        subprocess.run(['git', 'add', 'dati/indice.json'], check=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
