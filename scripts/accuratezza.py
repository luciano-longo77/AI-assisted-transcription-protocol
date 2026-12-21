#!/usr/bin/env python3
"""Accuratezza di una bozza rispetto alla sorgente validata: CER, WER, conservazione.

  python3 scripts/accuratezza.py A31              tutte le unita registrate
  python3 scripts/accuratezza.py A31 014          una sola
  python3 scripts/accuratezza.py A31 --scrivi log/A31/accuratezza.csv

CER e WER dicono quanto la fonte ha letto male. D, che si ricava dal log, dice
quanto lavoro editoriale resta. Sono grandezze diverse e vanno lette accanto:
una fonte piu accurata puo costare di piu, se sbaglia dove la decisione e
difficile invece che dove e meccanica.

Accanto si misurano due cose che CER non vede, perche al livello A sono
violazioni della norma e non errori di lettura:
  conservazione   quante delle forme intoccabili del testimone sopravvivono
  ammodernamento  quante forme la fonte ha modernizzato di sua iniziativa
"""
import argparse, csv, difflib, glob, json, os, re, sys, unicodedata
from collections import Counter

PUNT = '.,;:!?«»"()[]'

def distanza(a, b):
    """Levenshtein, due righe sole in memoria."""
    if a == b:
        return 0
    if not a or not b:
        return len(a) or len(b)
    prec = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prec[j] + 1, cur[j - 1] + 1, prec[j - 1] + (ca != cb)))
        prec = cur
    return prec[-1]

def senza_accenti(p):
    return ''.join(c for c in unicodedata.normalize('NFD', p) if not unicodedata.combining(c))

def nudo(p):
    return p.strip(PUNT + "'’")

# ---------------------------------------------------------------- testi
def testo_validato(radice, testimone, facciata):
    righe = [r.rstrip('\n').strip() for r in
             open(os.path.join(radice, 'carte', testimone, f'{facciata}.txt'), encoding='utf-8')]
    righe = [r for r in righe if r and not r.startswith('<richiamo:')]
    t = ''
    for r in righe:
        t = t[:-1] + r if t.endswith('=') else (t + ' ' + r).strip()
    return ' '.join(t.split())

def bozza_per_carta(testo, facciate=()):
    """{segnatura: testo corrente}, dai marcatori // (c. Nr) della bozza.

    Una passata cieca non conosce la segnatura e scrive // (c. ?): le carte senza
    segnatura prendono, nell ordine, quelle che il .json dichiara in `facciate` e
    che la bozza non nomina. Il testo prima del primo marcatore, se c e, e una
    carta di cui la fonte non ha emesso il marcatore."""
    pezzi = re.split(r'//\s*\(c\.\s*([^)]*)\)', testo)
    voci = [(None, pezzi[0])] if pezzi[0].strip() else []
    voci += [(pezzi[i].strip(), pezzi[i + 1]) for i in range(1, len(pezzi), 2)]
    nominate = {s for s, _ in voci if s not in (None, '?')}
    libere = iter(sigla_di(f) for f in facciate if sigla_di(f) not in nominate)
    fuori = {}
    for sigla, t in voci:
        if sigla in (None, '?'):
            sigla = next(libere, '?')
        t = re.sub(r'<richiamo:[^>]*>', ' ', t)
        t = re.sub(r'\s*=\s*/\s*', '=', t)
        t = re.sub(r'(?<=\w)=(?=\w)', '', t).replace('/', ' ')
        fuori[sigla] = ' '.join(t.split())
    return fuori

def sigla_di(facciata):
    return facciata.lstrip('0')

# ---------------------------------------------------------------- norma
def modernizza(p):
    """Le trasformazioni che il livello A vieta: servono a riconoscerle, non a farle."""
    t = senza_accenti(p).lower()
    t = re.sub(r'(?<=[aeiou])u(?=[aeiou])', 'v', t)
    t = re.sub(r'^u(?=[aeiou])', 'v', t)
    t = re.sub(r'\bh(?=[aeiou])', '', t)
    t = re.sub(r'tt?ion', 'zion', t)
    t = re.sub(r'\bch(?=[raou])', 'c', t)
    return t

def misura(validato, reso, intoccabili):
    rif_c, rif_p = list(validato), validato.split()
    d_c = distanza(rif_c, list(reso))
    d_p = distanza(rif_p, reso.split())
    presenti = [f for f in intoccabili if f in validato]
    sopravvissute = [f for f in presenti if f in reso]
    moderne = 0                                    # allineate, non per posizione:
    res_p = reso.split()                           # una parola persa sposta tutte le altre
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, rif_p, res_p,
                                                      autojunk=False).get_opcodes():
        if op != 'replace' or (i2 - i1) != (j2 - j1):
            continue
        for a, b in zip(rif_p[i1:i2], res_p[j1:j2]):
            na, nb = nudo(a), nudo(b)
            if na != nb and modernizza(na) == modernizza(nb) \
                    and senza_accenti(na).lower() != senza_accenti(nb).lower():
                moderne += 1
    return {
        'caratteri': len(rif_c), 'parole': len(rif_p),
        'CER': d_c / len(rif_c) if rif_c else 0.0,
        'WER': d_p / len(rif_p) if rif_p else 0.0,
        'intoccabili_presenti': len(presenti), 'intoccabili_conservate': len(sopravvissute),
        'perse': [f for f in presenti if f not in reso],
        'ammodernate': moderne,
    }

def main():
    ap = argparse.ArgumentParser(description='CER, WER e conservazione per ogni bozza registrata')
    ap.add_argument('testimone')
    ap.add_argument('immagine', nargs='?')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--scrivi')
    ar = ap.parse_args()

    g = os.path.join(ar.radice, 'norma', 'guardie.json')
    intoccabili = json.load(open(g, encoding='utf-8')).get('intoccabili', []) if os.path.exists(g) else []

    cartelle = sorted(glob.glob(os.path.join(ar.radice, 'bozze', ar.testimone,
                                             f'img{ar.immagine}' if ar.immagine else 'img*')))
    if not cartelle:
        sys.exit('nessuna bozza registrata')

    righe = []
    for cartella in cartelle:
        for m in sorted(glob.glob(os.path.join(cartella, '*.json'))):
            meta = json.load(open(m, encoding='utf-8'))
            pezzi = bozza_per_carta(open(m[:-5] + '.txt', encoding='utf-8').read(),
                                    meta.get('facciate', []))
            tot = Counter()
            perse = []
            for f in meta.get('facciate', []):
                reso = pezzi.get(sigla_di(f))
                if reso is None:
                    print(f'  {os.path.basename(m)}: la bozza non porta c. {sigla_di(f)}',
                          file=sys.stderr)
                    continue
                v = misura(testo_validato(ar.radice, ar.testimone, f), reso, intoccabili)
                perse += v.pop('perse')
                tot['caratteri'] += v['caratteri']; tot['parole'] += v['parole']
                tot['d_c'] += v['CER'] * v['caratteri']; tot['d_p'] += v['WER'] * v['parole']
                tot['pres'] += v['intoccabili_presenti']; tot['cons'] += v['intoccabili_conservate']
                tot['mod'] += v['ammodernate']
            if not tot['caratteri']:
                continue
            righe.append({
                'UNITA': os.path.basename(cartella)[3:],
                'FONTE': f"{meta['fonte']}-{meta['passata']}",
                'MODELLO': meta.get('modello', ''),
                'PAROLE': tot['parole'],
                'CER': round(100 * tot['d_c'] / tot['caratteri'], 2),
                'WER': round(100 * tot['d_p'] / tot['parole'], 2),
                'CONSERVAZIONE': round(100 * tot['cons'] / tot['pres'], 1) if tot['pres'] else '',
                'AMMODERNATE': tot['mod'],
                'AMMODERNATE_PER_1000': round(tot['mod'] / (tot['parole'] / 1000), 1),
                'FORME_PERSE': ' · '.join(sorted(set(perse))),
            })

    campi = ['UNITA', 'FONTE', 'MODELLO', 'PAROLE', 'CER', 'WER', 'CONSERVAZIONE',
             'AMMODERNATE', 'AMMODERNATE_PER_1000', 'FORME_PERSE']
    print(f"{'unita':6s} {'fonte':10s} {'parole':>6s} {'CER%':>6s} {'WER%':>6s} "
          f"{'cons.%':>7s} {'ammod/1000':>11s}")
    for r in righe:
        print(f"{r['UNITA']:6s} {r['FONTE']:10s} {r['PAROLE']:6d} {r['CER']:6.2f} "
              f"{r['WER']:6.2f} {str(r['CONSERVAZIONE']):>7s} {r['AMMODERNATE_PER_1000']:11.1f}")
    if righe:
        print(f"\nmedia: CER {sum(r['CER'] for r in righe) / len(righe):.2f}% · "
              f"WER {sum(r['WER'] for r in righe) / len(righe):.2f}%")
        print('CER e WER dicono quanto la fonte ha letto male; D, dal log, dice quanto '
              'lavoro resta. Vanno letti accanto, non uno al posto dell altro.')
    if ar.scrivi:
        dest = os.path.join(ar.radice, ar.scrivi)
        os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
        with open(dest, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=campi)
            w.writeheader(); w.writerows(righe)
        print(f'scritto {ar.scrivi}')

if __name__ == '__main__':
    main()
