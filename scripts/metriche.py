#!/usr/bin/env python3
"""Calcola la densita di intervento D e il criterio M4 dalle sorgenti e dal log.

  python3 scripts/metriche.py A31
  python3 scripts/metriche.py A31 --serie log/A31/serie.csv

Il numeratore e l'intervento editoriale distinto, non l'evento registrato: due
fonti che sbagliano nello stesso punto danno due righe di log e un intervento
solo. Si deduplica per LUOGO + TIPO_ERRORE + CORREZIONE_UMANA e si sommano gli
N_INTERVENTI delle righe superstiti, come prescrive schema/data-dictionary.md.

Al livello A il numeratore misura gli interventi su cio che una fonte ha letto.
Al livello B misura i luoghi che la norma non decide da sola: dal 13 dicembre
2026 quel livello non lo produce un modello ma scripts/normalizza.py, e i due
numeri non sono confrontabili senza dichiarare il cambio.
"""
import argparse, csv, glob, importlib.util, json, os, sys
from collections import Counter, defaultdict

THETA, FINESTRA = 5.0, 10

def motore(radice):
    sp = importlib.util.spec_from_file_location('nz', os.path.join(radice, 'scripts', 'normalizza.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

def unita(radice, testimone):
    """[(immagine, [facciate])] dalle provenienze delle bozze registrate."""
    fuori = []
    for cartella in sorted(glob.glob(os.path.join(radice, 'bozze', testimone, 'img*'))):
        metadati = sorted(glob.glob(os.path.join(cartella, '*.json')))
        if not metadati:
            continue
        meta = json.load(open(metadati[0], encoding='utf-8'))
        fuori.append((os.path.basename(cartella)[3:], meta.get('facciate', [])))
    return fuori

def carta(radice, testimone, facciata):
    return os.path.join(radice, 'carte', testimone, f'{facciata}.txt')

def perimetro(radice, testimone):
    """Le unita che entrano nella misura e quelle escluse, con la ragione.

    Un'unita entra solo se tutte le sue facciate hanno la carta validata in
    carte/<T>/: le bozze di un'unita non ancora validata non hanno un testo
    contro cui misurarsi, e le sue facciate non devono entrare ne nella
    finestra ne nel conteggio delle parole. Restituisce
    (incluse, escluse) con incluse = [(immagine, [facciate])] ed
    escluse = [(immagine, ragione)].
    """
    incluse, escluse = [], []
    for img, ff in unita(radice, testimone):
        if not ff:
            escluse.append((img, 'provenienza senza facciate dichiarate'))
            continue
        mancano = [f for f in ff if not os.path.exists(carta(radice, testimone, f))]
        if mancano:
            ragione = ('bozze senza carte validate' if len(mancano) == len(ff)
                       else 'facciate senza carta validata: ' + ', '.join(mancano))
            escluse.append((img, ragione))
        else:
            incluse.append((img, ff))
    return incluse, escluse

def segmento(facciate):
    """La stessa forma che log_dal_diff.py scrive in SEGMENTO."""
    return 'cc. ' + '-'.join(f.lstrip('0') for f in facciate) if len(facciate) > 1 \
        else 'c. ' + facciate[0].lstrip('0')

def parole(radice, testimone, facciate, contate=None):
    """Parole validate delle facciate date. Una facciata senza carta e un errore:
    contarla zero farebbe divergere in silenzio la finestra dal denominatore.
    Se si passa una lista in `contate`, vi si aggiungono le facciate contate."""
    n = 0
    for f in facciate:
        p = carta(radice, testimone, f)
        if not os.path.exists(p):
            raise FileNotFoundError(f'{f}: nessuna carta validata in {p}')
        with open(p, encoding='utf-8') as fh:
            for r in fh:
                if r.strip() and not r.startswith('<richiamo:'):
                    n += len(r.replace('=', '').split())
        if contate is not None:
            contate.append(f)
    return n

def leggi_log(radice, testimone):
    """Solo i csv che hanno la forma del log: in log/ ne vivono anche altri."""
    righe = []
    for p in sorted(glob.glob(os.path.join(radice, 'log', testimone, '*.csv'))):
        lettore = csv.DictReader(open(p, encoding='utf-8'))
        if 'LIVELLO' not in (lettore.fieldnames or []):
            continue
        righe += list(lettore)
    return righe

def deduplica(righe):
    """Un intervento per punto distinto: LUOGO + TIPO_ERRORE + CORREZIONE_UMANA."""
    visti = {}
    for r in righe:
        k = (r['LUOGO'], r['TIPO_ERRORE'], r['CORREZIONE_UMANA'])
        if k not in visti:
            visti[k] = r
    return list(visti.values())

def sistematico(righe):
    """Ricorre nella finestra su piu unita con la stessa causa e la stessa correzione."""
    per_classe = defaultdict(set)
    for r in righe:
        per_classe[r['TIPO_ERRORE']].add((r['SEGMENTO'], r['CORREZIONE_UMANA']))
    fuori = set()
    for classe, coppie in per_classe.items():
        per_correzione = defaultdict(set)
        for seg, corr in coppie:
            per_correzione[corr].add(seg)
        if any(len(s) > 1 for s in per_correzione.values()):
            fuori.add(classe)
    return fuori

def densita(interventi, n_parole):
    return interventi / (n_parole / 1000) if n_parole else 0.0

def esito(d, classe, sist, finestra_piena):
    if not finestra_piena:
        return 'finestra incompleta'
    if classe in sist:
        return 'ricorrente (intervento sistematico)'
    return 'stabilizzato' if d <= THETA else 'ricorrente'

def main():
    ap = argparse.ArgumentParser(description='densita di intervento D e criterio M4')
    ap.add_argument('testimone')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--theta', type=float, default=THETA)
    ap.add_argument('--finestra', type=int, default=FINESTRA)
    ap.add_argument('--serie', help='csv con una riga per unita')
    ar = ap.parse_args()

    U, escluse = perimetro(ar.radice, ar.testimone)
    facciate = [f for _, ff in U for f in ff]
    contate = []
    n_parole = parole(ar.radice, ar.testimone, facciate, contate)
    if contate != facciate:
        sys.exit('perimetro incoerente: le facciate della finestra non sono quelle contate')
    righe = leggi_log(ar.radice, ar.testimone)
    piena = len(facciate) >= ar.finestra

    print(f'TESTIMONE {ar.testimone} · unita {len(U)} · facciate {len(facciate)} '
          f'· parole validate {n_parole}')
    print('unita misurate: ' + (' · '.join(f'img{i} ({"-".join(ff)})' for i, ff in U) or 'nessuna'))
    for img, ragione in escluse:
        print(f'img{img} esclusa: {ragione}')
    print(f'parametri dichiarati: theta {ar.theta} per mille · finestra {ar.finestra} facciate')
    if not piena:
        print(f'la finestra non e piena: {len(facciate)} facciate su {ar.finestra}, '
              f'nessuna classe puo stabilizzarsi')

    # ---------------------------------------------------------- livello A
    dentro = {segmento(ff) for _, ff in U}
    A = [r for r in righe if r['LIVELLO'] == 'A' and r['SEGMENTO'] in dentro]
    fuori = Counter(r['SEGMENTO'] for r in righe if r['LIVELLO'] == 'A' and r['SEGMENTO'] not in dentro)
    for seg, c in sorted(fuori.items()):
        print(f'{seg}: {c} eventi esclusi, segmento fuori dalle unita misurate')
    distinti = deduplica(A)
    interventi = sum(int(r['N_INTERVENTI'] or 1) for r in distinti)
    sist = sistematico(distinti)
    print(f'\nLIVELLO A · eventi {len(A)} · punti distinti {len(distinti)} '
          f'· interventi {interventi} · D {densita(interventi, n_parole):.1f}')
    print(f"{'classe':34s} {'ev':>4s} {'int':>4s} {'D':>7s}  esito")
    for classe, _ in Counter(r['TIPO_ERRORE'] for r in distinti).most_common():
        d_righe = [r for r in distinti if r['TIPO_ERRORE'] == classe]
        n = sum(int(r['N_INTERVENTI'] or 1) for r in d_righe)
        d = densita(n, n_parole)
        print(f'{classe:34s} {sum(1 for r in A if r["TIPO_ERRORE"] == classe):4d} '
              f'{n:4d} {d:7.1f}  {esito(d, classe, sist, piena)}')
    if A:
        print('per fonte: ' + ' · '.join(
            f'{m} {c} eventi' for m, c in Counter(r['MODELLO'] for r in A).most_common()))

    # ---------------------------------------------------------- livello B
    nz = motore(ar.radice)
    try:
        lex = nz.carica_lessico(ar.testimone, ar.radice)
    except SystemExit:
        print('\nLIVELLO B: manca il lessico del testimone, nessuna misura')
        lex = None
    if lex:
        ordine, carte = nz.leggi_carte(ar.testimone, ar.radice)
        intero, allerta = nz.normalizza((' ' + nz.CONF + ' ').join(carte[c] for c in ordine), lex)
        tutte = len(carte)
        n_b = parole(ar.radice, ar.testimone, ordine)
        aperti = [a for a in allerta if 'decide l' in a[2] or 'da sciogliere' in a[2]]
        applicati = [a for a in allerta if a not in aperti]
        print(f'\nLIVELLO B · il testo lo genera normalizza.py, non un modello')
        print(f'facciate {tutte} · parole {n_b}')
        print(f'  luoghi segnalati          {len(allerta):4d} · densita {densita(len(allerta), n_b):5.1f}')
        print(f'  di cui applicati          {len(applicati):4d} · la norma ha deciso, '
              f'il luogo resta solo da verificare')
        print(f'  di cui non decisi         {len(aperti):4d} · densita {densita(len(aperti), n_b):5.1f}'
              f' · e questo il lavoro che resta all editore')
        print('  i luoghi del livello B non si sommano agli interventi del livello A: '
              'quelli sono errori di una fonte, questi sono rinvii della norma.')
        for titolo, gruppo in (('segnalati', allerta), ('non decisi', aperti)):
            if gruppo:
                print(f'  {titolo}: ' + ' · '.join(
                    f'{cl} {c}' for cl, c in Counter(a[0] for a in gruppo).most_common()))

    # ---------------------------------------------------------- serie
    if ar.serie:
        dest = os.path.join(ar.radice, ar.serie)
        os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
        with open(dest, 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(['UNITA', 'FACCIATE', 'PAROLE', 'EVENTI', 'PUNTI_DISTINTI',
                        'INTERVENTI', 'D'])
            for img, ff in U:
                seg = segmento(ff)
                ev = [r for r in A if r['SEGMENTO'] == seg]
                dd = deduplica(ev)
                n = sum(int(r['N_INTERVENTI'] or 1) for r in dd)
                p = parole(ar.radice, ar.testimone, ff)
                w.writerow([img, ' '.join(ff), p, len(ev), len(dd), n,
                            f'{densita(n, p):.1f}'])
        print(f'\nserie per unita scritta in {ar.serie}')

if __name__ == '__main__':
    main()
