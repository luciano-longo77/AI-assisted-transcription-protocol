#!/usr/bin/env python3
"""Esporta il ground truth testuale dalle carte validate, riga per riga.

Per addestrare un modello di lettura servono due meta: la riga sull'immagine e
la sua trascrizione. La seconda e cio che costa, ed e gia fatta: sta in carte/,
una riga per ogni riga del manoscritto. Questo script la esporta in una forma
che qualunque strumento di addestramento puo consumare, con il riferimento
all'immagine e alla riga, e con le convenzioni dichiarate.

  python3 scripts/ground_truth.py A31
  python3 scripts/ground_truth.py A31 --escludi 006v,007r     carte di prova fuori

La segmentazione delle righe sull'immagine non la fa questo script, e non e un
dettaglio rimandato: e l'altra meta del ground truth, e va prodotta con lo
strumento che addestra. Qui si dichiara con precisione che cosa sta su quale
riga di quale immagine, cosi che l'allineamento sia una corrispondenza da
verificare e non da indovinare.
"""
import argparse, collections, json, os, re, sys

LICENZA = 'CC-BY-4.0'

def immagine(facciata, prefisso, verso, recto):
    """L'unita digitale e una coppia di facciate affacciate: NNNv e (NNN+1)r stanno
    sulla stessa immagine. Gli scarti sono verificati sull'ultima carta del testimone."""
    m = re.fullmatch(r'(\d+)([rv])', facciata)
    if not m:
        return None
    n = int(m.group(1))
    return f'{prefisso}{n + (verso if m.group(2) == "v" else recto):06d}'

def righe_carta(percorso):
    """[(riga, testo, tipo)] come stanno sulla carta, richiamo compreso."""
    fuori = []
    for i, r in enumerate(open(percorso, encoding='utf-8'), 1):
        r = r.rstrip('\n')
        if not r.strip():
            continue
        tipo = 'richiamo' if r.startswith('<richiamo:') else 'testo'
        testo = re.sub(r'^<richiamo:\s*(.*?)\s*>$', r'\1', r) if tipo == 'richiamo' else r
        fuori.append((len(fuori) + 1, testo.strip(), tipo))
    return fuori

def main():
    ap = argparse.ArgumentParser(description='esporta il ground truth testuale dalle carte validate')
    ap.add_argument('testimone')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--prefisso', default='2_Qq_A_31', help='prefisso dei file immagine')
    ap.add_argument('--scarto-verso', type=int, default=8)
    ap.add_argument('--scarto-recto', type=int, default=7)
    ap.add_argument('--escludi', default='', help='facciate tenute fuori, separate da virgola')
    ap.add_argument('--dove', default='ground-truth')
    ar = ap.parse_args()

    st = json.load(open(os.path.join(ar.radice, 'norma', f'{ar.testimone}-struttura.json'),
                        encoding='utf-8'))
    fuori_prova = {f.strip() for f in ar.escludi.split(',') if f.strip()}

    righe, escluse, senza_immagine = [], [], []
    for carta in st['ordine']:
        p = os.path.join(ar.radice, 'carte', ar.testimone, f'{carta}.txt')
        if not os.path.exists(p):
            sys.exit(f'manca {p}')
        img = immagine(carta, ar.prefisso, ar.scarto_verso, ar.scarto_recto)
        if img is None:
            senza_immagine.append(carta)
        for n, testo, tipo in righe_carta(p):
            voce = {
                'id': f'{ar.testimone}_{carta}_{n:02d}',
                'testimone': ar.testimone,
                'immagine': img,
                'facciata': st['pb'].get(carta, carta),
                'riga': n,
                'tipo': tipo,
                'testo': testo,
                'caratteri': len(testo),
                'spezzata': testo.endswith('='),
            }
            (escluse if carta in fuori_prova else righe).append(voce)

    alfabeto = collections.Counter(c for v in righe for c in v['testo'])
    cartella = os.path.join(ar.radice, ar.dove, ar.testimone)
    os.makedirs(cartella, exist_ok=True)
    with open(os.path.join(cartella, 'righe.jsonl'), 'w', encoding='utf-8') as f:
        for v in righe:
            f.write(json.dumps(v, ensure_ascii=False) + '\n')
    if escluse:
        with open(os.path.join(cartella, 'prova.jsonl'), 'w', encoding='utf-8') as f:
            for v in escluse:
                f.write(json.dumps(v, ensure_ascii=False) + '\n')

    manifesto = {
        'testimone': ar.testimone,
        'licenza': LICENZA,
        'righe': len(righe),
        'righe_di_prova': len(escluse),
        'facciate': len({v['facciata'] for v in righe}),
        'immagini': sorted({v['immagine'] for v in righe if v['immagine']}),
        'caratteri': sum(v['caratteri'] for v in righe),
        'righe_spezzate': sum(1 for v in righe if v['spezzata']),
        'richiami': sum(1 for v in righe if v['tipo'] == 'richiamo'),
        'alfabeto': {c: n for c, n in sorted(alfabeto.items(), key=lambda x: -x[1])},
        'convenzioni': [
            'Una voce per riga di manoscritto, nell ordine in cui stanno sulla carta.',
            'Il segno materiale di a capo e reso con un uguale a fine riga, qualunque sia '
            'sulla carta (due punti, uguale, trattino): il campo spezzata lo dice.',
            'Il richiamo e una riga come le altre, con tipo richiamo e le parentesi uncinate tolte.',
            'La cartulazione, le note di possesso e le segnature non sono trascritte e '
            'quindi non compaiono: il ground truth non copre quelle righe della pagina.',
            'Le abbreviazioni sono nella forma vergata, non sciolte.',
        ],
        'manca': 'La segmentazione delle righe sull immagine. Questo esporto porta il testo e '
                 'il suo luogo, non le coordinate: l allineamento va prodotto con lo strumento '
                 'che addestra, e verificato riga per riga.',
        'provenienza': 'Trascrizione diplomatica validata dall editore sull originale, sotto il '
                       'protocollo dichiarato in protocollo/ e i prompt in prompts/.',
    }
    json.dump(manifesto, open(os.path.join(cartella, 'manifesto.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    print(f'{len(righe)} righe · {manifesto["facciate"]} facciate · '
          f'{len(manifesto["immagini"])} immagini · {manifesto["caratteri"]} caratteri')
    print(f'  di cui richiami {manifesto["richiami"]} · righe spezzate {manifesto["righe_spezzate"]}')
    if escluse:
        print(f'  tenute fuori come prova: {len(escluse)} righe, {sorted(fuori_prova)}')
    if senza_immagine:
        print(f'  senza numero di immagine: {senza_immagine} (carte preliminari, '
              f'il numero va dichiarato a mano)')
    print(f'  alfabeto: {len(alfabeto)} caratteri distinti')
    rari = [c for c, n in alfabeto.items() if n <= 2]
    if rari:
        print(f'  visti due volte o meno: {" ".join(sorted(rari))}')
    print(f'scritto in {os.path.join(ar.dove, ar.testimone)}/')

if __name__ == '__main__':
    main()
