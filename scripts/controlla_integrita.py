#!/usr/bin/env python3
"""Segnala quando un documento perde improvvisamente gran parte del suo contenuto.

Serve contro un errore di caricamento ricorrente: si carica su GitHub una copia
vecchia del file, rimasta nella cartella dei download, e il repository la accetta
senza che nulla lo segnali. E' successo tre volte in otto giorni, e ogni volta e'
stato trovato per caso.

Il controllo e' grossolano di proposito: non sa che cosa sia giusto, sa solo che
un documento che perde piu' di un terzo delle righe in un commit solo e' quasi
sempre un incidente. I file di testo si misurano in righe, le cartelle di lavoro
xlsx in righe per foglio.

Per una riduzione voluta si scrive  [riduzione voluta]  nel messaggio del commit.

Uso:  python3 scripts/controlla_integrita.py <commit_prima> <commit_dopo>
"""
import subprocess, sys, os

SOGLIA = 0.33
TESTO = ('.md', '.xml', '.txt', '.yml', '.yaml', '.json', '.csv', '.py')

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout

def righe_testo(commit, path):
    r = subprocess.run(['git', 'show', f'{commit}:{path}'], capture_output=True)
    return None if r.returncode else r.stdout.decode('utf-8', 'replace').count('\n') + 1

def righe_xlsx(commit, path):
    r = subprocess.run(['git', 'show', f'{commit}:{path}'], capture_output=True)
    if r.returncode:
        return None
    try:
        import openpyxl, io
        wb = openpyxl.load_workbook(io.BytesIO(r.stdout), read_only=True)
        return sum(ws.max_row or 0 for ws in wb.worksheets)
    except Exception:
        return None

def csv_colonne(commit, path):
    """quante colonne ha un csv: il valore piu' frequente fra le sue righe"""
    import csv, io
    from collections import Counter
    r = subprocess.run(['git', 'show', f'{commit}:{path}'], capture_output=True)
    if r.returncode:
        return None
    try:
        righe = [x for x in csv.reader(io.StringIO(r.stdout.decode('utf-8-sig', 'replace'))) if x]
    except Exception:
        return 0
    if len(righe) < 2:
        return None
    return Counter(len(x) for x in righe).most_common(1)[0][0]


def main(prima, dopo):
    if '[riduzione voluta]' in git('log', '-1', '--format=%B', dopo):
        print('Il messaggio del commit dichiara una riduzione voluta: controllo saltato.')
        return 0

    allarmi = []
    for path in git('diff', '--name-only', prima, dopo).splitlines():
        if not path:
            continue
        est = os.path.splitext(path)[1].lower()

        # un csv che cambia numero di colonne non e' piu' lo stesso file
        if est == '.csv':
            ca, cb = csv_colonne(prima, path), csv_colonne(dopo, path)
            if ca and cb and ca != cb:
                allarmi.append(f'  FORMA     {path}: il csv passa da {ca} colonne a {cb}')

        # un documento che perde gran parte delle righe in un commit solo
        misura = righe_xlsx if est == '.xlsx' else (righe_testo if est in TESTO else None)
        if misura is None:
            continue
        a, b = misura(prima, path), misura(dopo, path)
        if a is None or b is None or a < 20:
            continue       # file nuovo, cancellato, o troppo corto perche' il rapporto significhi
        if (a - b) / a > SOGLIA:
            allarmi.append(f'  CONTENUTO {path}: da {a} a {b} righe, perde il {(a-b)/a*100:.0f}%')

    if not allarmi:
        print('Nessun documento perde contenuto o cambia forma in questo commit.')
        return 0
    for riga in allarmi:
        print(riga)
    print(f'\n{len(allarmi)} segnalazioni. Di solito significa che e stata caricata la copia')
    print('sbagliata di un file. Se la modifica e voluta, rifai il commit scrivendo')
    print('[riduzione voluta] nel messaggio.')
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
