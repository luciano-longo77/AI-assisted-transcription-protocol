#!/usr/bin/env python3
"""Registra una bozza in bozze/ con la sua provenienza, e la rende immutabile.

La bozza e il dato grezzo dell'esperimento: senza, la misura non e rifacibile da
un terzo e il log non si puo ricavare dal confronto. Si registra com'e uscita
dalla fonte, senza ritocchi: i ritocchi sono gia il lavoro dell'editore e vanno
nella sorgente, non qui.

  registra  python3 scripts/registra_bozza.py A31 014 claude 1 bozza.txt \
                   --modello claude-opus-4-8 --via interfaccia --facciate 006v,007r
  verifica  python3 scripts/registra_bozza.py --verifica .

Una bozza registrata non si sovrascrive: se la fonte viene rieseguita, e un'altra
passata e prende un numero nuovo.
"""
import argparse, datetime, hashlib, json, os, re, sys

VERSIONI = {'prompt': '1.9', 'prompt_file': 'prompts/prompt-A-diplomatica.md', 'protocollo': '1.3'}

def impronta(testo):
    return hashlib.sha256(testo.encode('utf-8')).hexdigest()

def controlla(testo):
    """Le violazioni che il Prompt A vieta esplicitamente, piu le forme sospette."""
    fermi, avvisi = [], []
    righe = [r for r in testo.split('\n') if r.strip()]
    if not righe:
        fermi.append('la bozza e vuota')
        return fermi, avvisi
    if re.match(r'^(ecco|here|certo|di seguito|trascrizione\s*:|questa e)', righe[0].strip(), re.I):
        fermi.append(f'preambolo alla prima riga, vietato da R1: {righe[0][:60]!r}')
    if '```' in testo:
        fermi.append('la bozza contiene un blocco di codice: R1 vuole solo il testo')
    if not re.search(r'//\s*\(c\.\s*[^)]+\)', testo):
        fermi.append('manca il marcatore di carta // (c. ...), richiesto dalla regola 7')
    if '/' not in testo:
        fermi.append('nessuna barra di cambio riga: la bozza non riporta la mise en page')
    if re.search(r'\*\*|^#{1,6} ', testo, re.M):
        avvisi.append('marcatura markdown nel testo: il prompt non la prevede')
    if '=/' not in testo:
        avvisi.append('nessun =/ : nessuna parola spezzata a fine riga, verifica che sia vero')
    for segno in ('—', '–'):
        if segno in testo:
            avvisi.append(f'lineetta {segno} nel testo: il manoscritto non la porta')
    return fermi, avvisi

def registra(ar):
    testo = open(ar.file, encoding='utf-8').read()
    fermi, avvisi = controlla(testo)
    for a in avvisi:
        print(f'  avviso: {a}')
    if fermi and not ar.forza:
        for f in fermi:
            print(f'  errore: {f}', file=sys.stderr)
        sys.exit('bozza non registrata. Correggi la fonte e rilancia, oppure usa --forza '
                 'se la bozza e davvero cosi e lo vuoi registrare.')

    cartella = os.path.join(ar.radice, 'bozze', ar.testimone, f'img{ar.immagine}')
    nome = f'{ar.fonte}-{ar.passata}'
    os.makedirs(cartella, exist_ok=True)
    txt, meta = os.path.join(cartella, nome + '.txt'), os.path.join(cartella, nome + '.json')
    if os.path.exists(txt):
        sys.exit(f'{txt} esiste gia: una bozza registrata non si sovrascrive. '
                 f'Se hai rieseguito la fonte, e la passata {ar.passata + 1}.')

    open(txt, 'w', encoding='utf-8').write(testo if testo.endswith('\n') else testo + '\n')
    json.dump({
        'testimone': ar.testimone,
        'immagine': ar.immagine,
        'facciate': ar.facciate.split(',') if ar.facciate else [],
        'fonte': ar.fonte,
        'passata': ar.passata,
        'modello': ar.modello,
        'via': ar.via,
        'prompt': VERSIONI['prompt_file'],
        'versione_prompt': ar.versione_prompt or VERSIONI['prompt'],
        'protocollo': ar.protocollo or VERSIONI['protocollo'],
        'data': ar.data or datetime.date.today().isoformat(),
        'operatore': ar.operatore,
        'sha256': impronta(testo),
        'righe': len([r for r in testo.split('\n') if r.strip()]),
        'parole': len(testo.split()),
        'avvisi': avvisi,
        'nota': ar.nota or '',
    }, open(meta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(f'registrata {txt}')
    print(f"  {ar.fonte} passata {ar.passata} · {ar.modello} · via {ar.via}")
    print(f"  {len(testo.split())} parole · sha256 {impronta(testo)[:16]}")

def verifica(radice):
    base = os.path.join(radice, 'bozze')
    if not os.path.isdir(base):
        sys.exit(f'{base} non esiste')
    viste, rotte, orfane = 0, [], []
    for cartella, _, file in os.walk(base):
        for f in sorted(file):
            if not f.endswith('.json'):
                continue
            meta = json.load(open(os.path.join(cartella, f), encoding='utf-8'))
            txt = os.path.join(cartella, f[:-5] + '.txt')
            if not os.path.exists(txt):
                orfane.append(txt)
                continue
            viste += 1
            if impronta(open(txt, encoding='utf-8').read()) != meta.get('sha256'):
                rotte.append(txt)
    for t in orfane:
        print(f'  provenienza senza bozza: {t}', file=sys.stderr)
    for t in rotte:
        print(f'  bozza modificata dopo la registrazione: {t}', file=sys.stderr)
    if rotte or orfane:
        sys.exit(f'{len(rotte)} bozze alterate, {len(orfane)} provenienze orfane')
    print(f'{viste} bozze, tutte corrispondono alla loro impronta')

def main():
    ap = argparse.ArgumentParser(description='registra una bozza con la sua provenienza')
    ap.add_argument('testimone', nargs='?')
    ap.add_argument('immagine', nargs='?', help='numero dell immagine, es. 014')
    ap.add_argument('fonte', nargs='?', help='claude, gemini, ...')
    ap.add_argument('passata', nargs='?', type=int)
    ap.add_argument('file', nargs='?', help='il file con la bozza come l ha restituita la fonte')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--facciate', default='', help='es. 006v,007r')
    ap.add_argument('--modello', default='', help='nome esatto dichiarato dal servizio')
    ap.add_argument('--via', default='interfaccia', choices=['interfaccia', 'api'])
    ap.add_argument('--versione-prompt', dest='versione_prompt')
    ap.add_argument('--protocollo')
    ap.add_argument('--data')
    ap.add_argument('--operatore', default='Luciano Longo')
    ap.add_argument('--nota')
    ap.add_argument('--forza', action='store_true')
    ap.add_argument('--verifica', metavar='RADICE')
    ar = ap.parse_args()
    if ar.verifica:
        return verifica(ar.verifica)
    if not all((ar.testimone, ar.immagine, ar.fonte, ar.passata, ar.file)):
        ap.error('servono testimone, immagine, fonte, passata e file')
    registra(ar)

if __name__ == '__main__':
    main()
