#!/usr/bin/env python3
"""Esporta il log compilato a mano dal foglio di calcolo in csv, un file per foglio.

  python3 scripts/log_da_xlsx.py A31
  python3 scripts/log_da_xlsx.py A31 --verifica

Fino al lotto 1 il log si compilava in data/LOG_editoriale_AI.xlsx; dal lotto 2
lo produce log_dal_diff.py, un csv per unita in log/<T>/. Questo script e il
ponte fra le due forme: porta il registro compilato a mano in log/<T>/storico/,
in csv leggibili da qualunque strumento e confrontabili riga per riga in git.

La cartella storico/ e una sottocartella di proposito. metriche.py legge solo
log/<T>/*.csv, cioe le righe prodotte dal diff per il lotto in misura: il
registro storico contiene il lotto 1 e l'unita 7 sotto Prompt A v1.7 (righe
A-055...A-071), che per decisione D3 del 2026-12-19 restano nel log come dato
di quella unita ma non entrano nella misura del lotto 2.

Il foglio di calcolo resta la fonte: il csv si rigenera, non si modifica a
mano. --verifica rilegge i csv scritti e li confronta cella per cella col
foglio; esce con errore alla prima differenza.
"""
import argparse, csv, datetime, os, sys

def cella(v):
    if v is None:
        return ''
    if isinstance(v, datetime.datetime):
        return v.date().isoformat() if v.time() == datetime.time() else v.isoformat()
    if isinstance(v, datetime.date):
        return v.isoformat()
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)

def fogli(percorso):
    try:
        import openpyxl
    except ImportError:
        sys.exit('serve openpyxl: pip install openpyxl')
    wb = openpyxl.load_workbook(percorso, read_only=True, data_only=True)
    fuori = {}
    for ws in wb.worksheets:
        righe = [[cella(v) for v in r] for r in ws.iter_rows(values_only=True)]
        while righe and not any(righe[-1]):
            righe.pop()
        if righe:
            larghezza = max(len(r) for r in righe)
            righe = [r + [''] * (larghezza - len(r)) for r in righe]
        fuori[ws.title] = righe
    return fuori

def scrivi(dest, nome, righe):
    with open(os.path.join(dest, f'{nome}.csv'), 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(righe)

def leggi(dest, nome):
    with open(os.path.join(dest, f'{nome}.csv'), encoding='utf-8', newline='') as f:
        return list(csv.reader(f))

def controlli(nome, righe):
    """Il registro degli eventi deve avere identificativi unici e non vuoti."""
    if nome != 'LOG_ERRORI' or not righe:
        return []
    testa, corpo = righe[0], righe[1:]
    if 'ID_ERRORE' not in testa:
        return ['LOG_ERRORI: manca la colonna ID_ERRORE']
    i = testa.index('ID_ERRORE')
    ids = [r[i] for r in corpo]
    errori = [f'LOG_ERRORI: riga {n} senza ID_ERRORE' for n, x in enumerate(ids, 2) if not x]
    doppi = sorted({x for x in ids if x and ids.count(x) > 1})
    if doppi:
        errori.append('LOG_ERRORI: ID_ERRORE ripetuti: ' + ', '.join(doppi))
    return errori

def main():
    ap = argparse.ArgumentParser(description='esporta il log xlsx in csv, un file per foglio')
    ap.add_argument('testimone')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--xlsx', default='data/LOG_editoriale_AI.xlsx')
    ap.add_argument('--verifica', action='store_true',
                    help='non scrive: confronta i csv esistenti col foglio')
    ar = ap.parse_args()

    sorgente = os.path.join(ar.radice, ar.xlsx)
    dest = os.path.join(ar.radice, 'log', ar.testimone, 'storico')
    dati = fogli(sorgente)

    errori = [e for nome, righe in dati.items() for e in controlli(nome, righe)]
    if errori:
        sys.exit('\n'.join(errori))

    if ar.verifica:
        for nome, righe in dati.items():
            p = os.path.join(dest, f'{nome}.csv')
            if not os.path.exists(p):
                sys.exit(f'manca {p}')
            if leggi(dest, nome) != righe:
                sys.exit(f'{p} non corrisponde al foglio {nome}: rigenera')
        print(f'{len(dati)} fogli, tutti corrispondono a {ar.xlsx}')
        return

    os.makedirs(dest, exist_ok=True)
    for nome, righe in dati.items():
        scrivi(dest, nome, righe)
        print(f'{nome:16s} {max(len(righe) - 1, 0):4d} righe  -> log/{ar.testimone}/storico/{nome}.csv')

if __name__ == '__main__':
    main()
