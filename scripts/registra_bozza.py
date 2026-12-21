#!/usr/bin/env python3
"""Registra una bozza in bozze/ con la sua provenienza, e la rende immutabile.

La bozza e il dato grezzo dell'esperimento: senza, la misura non e rifacibile da
un terzo e il log non si puo ricavare dal confronto. Si registra com'e uscita
dalla fonte, senza ritocchi: i ritocchi sono gia il lavoro dell'editore e vanno
nella sorgente, non qui.

  registra  python3 scripts/registra_bozza.py A31 014 claude 1 bozza.txt \
                   --modello claude-opus-4-8 --via interfaccia --facciate 006v,007r
  livello B python3 scripts/registra_bozza.py A31 lotto-2 claude 1 passata.txt --livello B \
                   --modello ... --facciate 005v,006r,...,010r
  verifica  python3 scripts/registra_bozza.py --verifica .

Al livello A la bozza e di un'immagine e va in bozze/<T>/img<NNN>/; al livello B
la passata e di un tratto (il livello B si fa sul diplomatico validato di un
lotto, non su un'immagine) e va in bozze/<T>/livello-B/<tratto>/. Le due notazioni
sono diverse e si controllano diversamente: il Prompt A vuole `/` a ogni cambio
di riga, `=/` sulla parola spezzata e `// (c. Nr)`; il Prompt B nessuna barra di
riga, nessun `=/`, e `/ (c. Nr)` con una barra sola.

Una bozza registrata non si sovrascrive: se la fonte viene rieseguita, e un'altra
passata e prende un numero nuovo.
"""
import argparse, datetime, hashlib, json, os, re, sys

VERSIONI = {
    'A': {'prompt': '1.9', 'prompt_file': 'prompts/prompt-A-diplomatica.md', 'protocollo': '1.3'},
    'B': {'prompt': '2.5', 'prompt_file': 'prompts/prompt-B-interpretativa.md', 'protocollo': '1.3'},
}
CARTA_A = re.compile(r'//\s*\(c\.\s*[^)]+\)')
CARTA_B = re.compile(r'(?<!/)/\s*\(c\.\s*[^)]+\)')

def righe_ms(testo):
    """Le righe del manoscritto che la bozza del livello A rende.

    Non sono le righe del file: una fonte va a capo a ogni riga, un'altra mette
    una carta intera su una riga sola. Una riga del manoscritto e cio che sta fra
    due segni di confine, la barra di riga, il marcatore di carta, il richiamo.
    """
    t = CARTA_A.sub('\n', testo)
    t = re.sub(r'<richiamo:[^>]*>', '\n', t)
    return len([x for x in re.split(r'[/\n]', t) if x.strip()])

def carte(testo, livello):
    return len((CARTA_A if livello == 'A' else CARTA_B).findall(testo))

def impronta(testo):
    return hashlib.sha256(testo.encode('utf-8')).hexdigest()

def controlla(testo, livello='A'):
    """Le violazioni che il prompt del livello vieta esplicitamente, piu le forme sospette."""
    fermi, avvisi = [], []
    righe = [r for r in testo.split('\n') if r.strip()]
    if not righe:
        fermi.append('la bozza e vuota')
        return fermi, avvisi
    if re.match(r'^(ecco|here|certo|di seguito|trascrizione\s*:|questa e)', righe[0].strip(), re.I):
        fermi.append(f'preambolo alla prima riga, vietato da R1: {righe[0][:60]!r}')
    if '```' in testo:
        fermi.append('la bozza contiene un blocco di codice: R1 vuole solo il testo')
    if re.search(r'\*\*|^#{1,6} ', testo, re.M):
        avvisi.append('marcatura markdown nel testo: il prompt non la prevede')
    if livello == 'B':
        if CARTA_A.search(testo):
            fermi.append('marcatore di carta // (c. ...) del livello A: il Prompt B lo rende / (c. ...)')
        if not CARTA_B.search(testo):
            fermi.append('manca il marcatore di carta / (c. ...), richiesto dal Prompt B (R9)')
        if '=/' in testo:
            fermi.append('=/ nel testo: il Prompt B ricompone la parola spezzata')
        if '/' in CARTA_B.sub('', CARTA_A.sub('', testo)):
            fermi.append('barra di riga nel testo: nessuna / di riga sopravvive al livello B (R9)')
    else:
        if not CARTA_A.search(testo):
            fermi.append('manca il marcatore di carta // (c. ...), richiesto dalla regola 7')
        if '/' not in testo:
            fermi.append('nessuna barra di cambio riga: la bozza non riporta la mise en page')
        if '=/' not in testo:
            avvisi.append('nessun =/ : nessuna parola spezzata a fine riga, verifica che sia vero')
    for segno in ('—', '–'):
        if segno in testo:
            avvisi.append(f'lineetta {segno} nel testo: il manoscritto non la porta')
    return fermi, avvisi

def registra(ar):
    testo = open(ar.file, encoding='utf-8').read()
    testo = testo if testo.endswith('\n') else testo + '\n'
    fermi, avvisi = controlla(testo, ar.livello)
    for a in avvisi:
        print(f'  avviso: {a}')
    if fermi and not ar.forza:
        for f in fermi:
            print(f'  errore: {f}', file=sys.stderr)
        sys.exit('bozza non registrata. Correggi la fonte e rilancia, oppure usa --forza '
                 'se la bozza e davvero cosi e lo vuoi registrare.')

    if ar.livello == 'B':
        cartella = os.path.join(ar.radice, 'bozze', ar.testimone, 'livello-B', ar.immagine)
    else:
        cartella = os.path.join(ar.radice, 'bozze', ar.testimone, f'img{ar.immagine}')
    nome = f'{ar.fonte}-{ar.passata}'
    os.makedirs(cartella, exist_ok=True)
    txt, meta = os.path.join(cartella, nome + '.txt'), os.path.join(cartella, nome + '.json')
    if os.path.exists(txt):
        sys.exit(f'{txt} esiste gia: una bozza registrata non si sovrascrive. '
                 f'Se hai rieseguito la fonte, e la passata {ar.passata + 1}.')

    v = VERSIONI[ar.livello]
    open(txt, 'w', encoding='utf-8').write(testo)
    json.dump({
        'testimone': ar.testimone,
        'livello': ar.livello,
        ('tratto' if ar.livello == 'B' else 'immagine'): ar.immagine,
        'facciate': ar.facciate.split(',') if ar.facciate else [],
        'fonte': ar.fonte,
        'passata': ar.passata,
        'modello': ar.modello,
        'via': ar.via,
        'prompt': v['prompt_file'],
        'versione_prompt': ar.versione_prompt or v['prompt'],
        'protocollo': ar.protocollo or v['protocollo'],
        'data': ar.data or datetime.date.today().isoformat(),
        'operatore': ar.operatore,
        'sha256': impronta(testo),
        'righe': righe_ms(testo) if ar.livello == 'A' else None,
        'carte': carte(testo, ar.livello),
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
    viste, rotte, orfane, contate_male = 0, [], [], []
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
            testo = open(txt, encoding='utf-8').read()
            if impronta(testo) != meta.get('sha256'):
                rotte.append(txt)
            elif meta.get('livello', 'A') == 'A' and meta.get('righe') != righe_ms(testo):
                contate_male.append((txt, meta.get('righe'), righe_ms(testo)))
    for t in orfane:
        print(f'  provenienza senza bozza: {t}', file=sys.stderr)
    for t in rotte:
        print(f'  bozza modificata dopo la registrazione: {t}', file=sys.stderr)
    for t, scritte, vere in contate_male:
        print(f'  avviso: {t}: righe {scritte} nella provenienza, {vere} del manoscritto '
              f'(conteggio anteriore alla correzione del campo)')
    if rotte or orfane:
        sys.exit(f'{len(rotte)} bozze alterate, {len(orfane)} provenienze orfane')
    print(f'{viste} bozze, tutte corrispondono alla loro impronta')

def main():
    ap = argparse.ArgumentParser(description='registra una bozza con la sua provenienza')
    ap.add_argument('testimone', nargs='?')
    ap.add_argument('immagine', nargs='?',
                    help='livello A: numero dell immagine, es. 014; livello B: il tratto, es. lotto-2')
    ap.add_argument('fonte', nargs='?', help='claude, gemini, ...')
    ap.add_argument('passata', nargs='?', type=int)
    ap.add_argument('file', nargs='?', help='il file con la bozza come l ha restituita la fonte')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--livello', default='A', choices=['A', 'B'])
    ap.add_argument('--facciate', default='', help='es. 006v,007r')
    ap.add_argument('--modello', default='', help='nome esatto dichiarato dal servizio; per Gemini solo la famiglia, gemini '
                    '(docs/PARAMETRI.md, 2026-12-21)')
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
