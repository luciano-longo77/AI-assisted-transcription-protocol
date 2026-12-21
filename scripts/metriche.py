#!/usr/bin/env python3
"""Calcola la densita di intervento D e il criterio M4 dalle sorgenti e dal log.

  python3 scripts/metriche.py A31
  python3 scripts/metriche.py A31 --serie log/A31/serie.csv
  python3 scripts/metriche.py A31 --esito

M4 si applica per classe e per modello (protocollo § M4, PARAMETRI.md): la tabella
per classe somma le fonti, le tabelle per modello deduplicano dentro ciascuna
fonte. --esito scrive in ESITO, riga per riga, il verdetto della classe per il
modello della riga, stabilizzato o ricorrente; non tocca le righe non_delegabile,
ne quelle in cui l'editore ha mutato il verdetto (DECISA_DALL_EDITORE nella nota,
con il verdetto di M4 accanto), e si rifiuta se la finestra non e piena.

Il numeratore e l'intervento editoriale distinto, non l'evento registrato: due
fonti che sbagliano nello stesso punto danno due righe di log e un intervento
solo. Si deduplica per LUOGO + TIPO_ERRORE + CORREZIONE_UMANA e si sommano gli
N_INTERVENTI delle righe superstiti, come prescrive schema/data-dictionary.md.

Al livello A il numeratore misura gli interventi su cio che una fonte ha letto.
Al livello B le misure sono due. Le passate cieche dei modelli (log B-<tratto>.csv)
si misurano come al livello A, per classe e per modello, contro il B validato e
sulle sue parole: le righe B portano come SEGMENTO il tratto, e l'unita a cui
appartengono si ricava dalla carta del LUOGO. Il testo dell'edizione invece dal
13 dicembre 2026 non lo produce un modello ma scripts/normalizza.py, e di quello
si contano i luoghi che la norma non decide da sola: le due cifre non si sommano.
"""
import argparse, csv, glob, importlib.util, json, os, re, sys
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

def carta_del_luogo(luogo):
    """'c. 5v, p. 78' -> '005v'."""
    m = re.match(r'c\. (\d+)([rv])', luogo or '')
    return f'{int(m.group(1)):03d}{m.group(2)}' if m else None

def unita_del_luogo(U):
    """{facciata: segmento dell'unita}: il SEGMENTO che una riga B avrebbe al livello A."""
    return {f: segmento(ff) for _, ff in U for f in ff}

def righe_B(righe, U):
    """Le righe B delle unita misurate, con SEGMENTO portato all'unita della carta."""
    di = unita_del_luogo(U)
    fuori = []
    for r in righe:
        if r['LIVELLO'] == 'B' and di.get(carta_del_luogo(r['LUOGO'])):
            fuori.append(dict(r, SEGMENTO=di[carta_del_luogo(r['LUOGO'])]))
    return fuori

def parole_B(radice, testimone, facciate):
    """Parole del B validato nelle facciate date: il denominatore delle passate B."""
    validati = sorted(glob.glob(os.path.join(radice, 'carte', testimone, 'livello-B', 'B-validato*.md')))
    if not validati:
        return 0
    testo = open(validati[0], encoding='utf-8').read()
    testo = testo.split('## Testo', 1)[1].split('\n', 1)[1] if '## Testo' in testo else testo
    pezzi = re.split(r'\*\*\((frontespizio)\)\*\*|/ \*\*\(c\. (\d+[rv])\)\*\*', testo)
    n = 0
    for i in range(1, len(pezzi) - 2, 3):
        nome = pezzi[i] or pezzi[i + 1].zfill(4)
        if nome in facciate:
            corpo = re.sub(r'^\*\*\d+\.\*\* ?', '', pezzi[i + 2], flags=re.M).replace('*', '')
            n += len(corpo.split())
    return n

def file_log(radice, testimone):
    """I csv che hanno la forma del log, in log/<T>/ e non nelle sottocartelle."""
    fuori = []
    for p in sorted(glob.glob(os.path.join(radice, 'log', testimone, '*.csv'))):
        with open(p, encoding='utf-8') as f:
            if 'LIVELLO' in (csv.DictReader(f).fieldnames or []):
                fuori.append(p)
    return fuori

def leggi_log(radice, testimone):
    """Solo i csv che hanno la forma del log: in log/ ne vivono anche altri."""
    righe = []
    for p in file_log(radice, testimone):
        with open(p, encoding='utf-8') as f:
            righe += list(csv.DictReader(f))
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

def esito(d, classe, sist, finestra_piena, theta=THETA):
    if not finestra_piena:
        return 'finestra incompleta'
    if classe in sist:
        return 'ricorrente (intervento sistematico)'
    return 'stabilizzato' if d <= theta else 'ricorrente'

def interventi_di(righe):
    return sum(int(r['N_INTERVENTI'] or 1) for r in righe)

def verdetti(eventi, n_parole, piena, theta=THETA):
    """{classe: (eventi, interventi, D, esito)} su un insieme di eventi, deduplicati."""
    distinti = deduplica(eventi)
    sist = sistematico(distinti)
    fuori = {}
    for classe, _ in Counter(r['TIPO_ERRORE'] for r in distinti).most_common():
        n = interventi_di(r for r in distinti if r['TIPO_ERRORE'] == classe)
        d = densita(n, n_parole)
        fuori[classe] = (sum(1 for r in eventi if r['TIPO_ERRORE'] == classe), n, d,
                         esito(d, classe, sist, piena, theta))
    return fuori

def tabella(v):
    print(f"{'classe':34s} {'ev':>4s} {'int':>4s} {'D':>7s}  esito")
    for classe, (ev, n, d, e) in v.items():
        print(f'{classe:34s} {ev:4d} {n:4d} {d:7.1f}  {e}')

def voce(e):
    """Il valore di ESITO nel vocabolario di data/LISTE.csv."""
    return 'ricorrente' if e.startswith('ricorrente') else e

DECISA_DALL_EDITORE = "decisione dell'editore:"

def scrivi_esito(percorsi, dentro, per_modello, livello='A', unita_di=None):
    """ESITO di ogni riga misurata = verdetto della sua classe per il suo modello.
    Al livello B la riga e misurata se la carta del suo LUOGO sta in `unita_di`."""
    cambiate = 0
    for p in percorsi:
        with open(p, encoding='utf-8', newline='') as f:
            lettore = csv.DictReader(f)
            campi, righe = lettore.fieldnames, list(lettore)
        for r in righe:
            misurata = r['SEGMENTO'] in dentro if livello == 'A' \
                else bool((unita_di or {}).get(carta_del_luogo(r['LUOGO'])))
            if r['LIVELLO'] != livello or not misurata or r['ESITO'] == 'non_delegabile' \
                    or DECISA_DALL_EDITORE in r.get('NOTE', ''):
                continue
            nuovo = voce(per_modello[r['MODELLO']][r['TIPO_ERRORE']][3])
            if r['ESITO'] != nuovo:
                r['ESITO'] = nuovo
                cambiate += 1
        with open(p, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=campi, lineterminator='\n')
            w.writeheader()
            w.writerows(righe)
    return cambiate

def main():
    ap = argparse.ArgumentParser(description='densita di intervento D e criterio M4')
    ap.add_argument('testimone')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--theta', type=float, default=THETA)
    ap.add_argument('--finestra', type=int, default=FINESTRA)
    ap.add_argument('--serie', help='csv con una riga per unita')
    ap.add_argument('--esito', action='store_true',
                    help='scrive in ESITO il verdetto M4 per classe e modello')
    ar = ap.parse_args()

    U, escluse = perimetro(ar.radice, ar.testimone)
    facciate = [f for _, ff in U for f in ff]
    contate = []
    n_parole = parole(ar.radice, ar.testimone, facciate, contate)
    if contate != facciate:
        sys.exit('perimetro incoerente: le facciate della finestra non sono quelle contate')
    percorsi = file_log(ar.radice, ar.testimone)
    righe = leggi_log(ar.radice, ar.testimone)
    piena = len(facciate) >= ar.finestra

    print(f'TESTIMONE {ar.testimone} · unita {len(U)} · facciate {len(facciate)} '
          f'· parole validate {n_parole}')
    print('unita misurate: ' + (' · '.join(f'img{i} ({"-".join(ff)})' for i, ff in U) or 'nessuna'))
    for img, ragione in escluse:
        print(f'img{img} esclusa: {ragione}')
    print(f'parametri dichiarati: theta {ar.theta} per mille · finestra {ar.finestra} facciate')
    print('log letti: ' + (' · '.join(os.path.basename(p) for p in percorsi) or 'nessuno'))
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
    interventi = interventi_di(distinti)
    print(f'\nLIVELLO A · eventi {len(A)} · punti distinti {len(distinti)} '
          f'· interventi {interventi} · D {densita(interventi, n_parole):.1f}')
    tabella(verdetti(A, n_parole, piena, ar.theta))
    if A:
        print('per fonte: ' + ' · '.join(
            f'{m} {c} eventi' for m, c in Counter(r['MODELLO'] for r in A).most_common()))
    per_modello = {}
    for m, _ in Counter(r['MODELLO'] for r in A).most_common():
        Am = [r for r in A if r['MODELLO'] == m]
        dm = deduplica(Am)
        print(f'\nLIVELLO A · {m} · eventi {len(Am)} · punti distinti {len(dm)} '
              f'· interventi {interventi_di(dm)} · D {densita(interventi_di(dm), n_parole):.1f}')
        per_modello[m] = verdetti(Am, n_parole, piena, ar.theta)
        tabella(per_modello[m])
    if ar.esito:
        if not piena:
            sys.exit('finestra non piena: M4 non si applica e ESITO non si scrive')
        n = scrivi_esito(percorsi, dentro, per_modello)
        print(f'\nESITO scritto: {n} righe cambiate in {len(percorsi)} csv')

    # ---------------------------------------------------------- livello B, passate
    B = righe_B(righe, U)
    n_pb = parole_B(ar.radice, ar.testimone, facciate)
    if B:
        dB = deduplica(B)
        print(f'\nLIVELLO B, passate cieche · parole del B validato {n_pb} · eventi {len(B)} '
              f'· punti distinti {len(dB)} · interventi {interventi_di(dB)} '
              f'· D {densita(interventi_di(dB), n_pb):.1f}')
        tabella(verdetti(B, n_pb, piena, ar.theta))
        per_modello_B = {}
        for m, _ in Counter(r['MODELLO'] for r in B).most_common():
            Bm = [r for r in B if r['MODELLO'] == m]
            dm = deduplica(Bm)
            print(f'\nLIVELLO B · {m} · eventi {len(Bm)} · punti distinti {len(dm)} '
                  f'· interventi {interventi_di(dm)} · D {densita(interventi_di(dm), n_pb):.1f}')
            per_modello_B[m] = verdetti(Bm, n_pb, piena, ar.theta)
            tabella(per_modello_B[m])
        if ar.esito:
            n = scrivi_esito(percorsi, dentro, per_modello_B, 'B', unita_del_luogo(U))
            print(f'\nESITO B scritto: {n} righe cambiate in {len(percorsi)} csv')

    # ---------------------------------------------------------- livello B, motore
    nz = motore(ar.radice)
    try:
        lex = nz.carica_lessico(ar.testimone, ar.radice)
    except SystemExit:
        print('\nLIVELLO B: manca il lessico del testimone, nessuna misura')
        lex = None
    if lex:
        ordine, carte = nz.leggi_carte(ar.testimone, ar.radice)
        ordine = [c for c in ordine if c in facciate]     # lo stesso perimetro del livello A
        intero, allerta = nz.normalizza((' ' + nz.CONF + ' ').join(carte[c] for c in ordine), lex)
        tutte = len(ordine)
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
