#!/usr/bin/env python3
"""Dalla bozza collazionata ai file di sorgente, una carta per file.

E l ultimo anello che restava a mano. La bozza arriva nella notazione del
Prompt A, con la barra per il cambio di riga, l uguale davanti alla barra dove
la parola prosegue, la doppia barra con la segnatura per il cambio di carta e il
richiamo fra uncinate. La sorgente vuole invece una riga per ogni riga del
manoscritto, l uguale a fine riga e il richiamo come ultima riga.

  python3 scripts/bozza_a_carta.py A31 collazionata.txt
  python3 scripts/bozza_a_carta.py A31 collazionata.txt --prova    senza scrivere

Scrive anche le voci nuove in norma/<T>-struttura.json: ordine, pb e un blocco
p per ciascuna carta. Le divisioni e i paragrafi restano all editore, perche
dicono dove comincia un capitolo e dove un paragrafo, e non si deducono dal testo.
"""
import argparse, json, os, re, sys

def segnatura_file(sigla):
    m = re.fullmatch(r'(\d+)([rv])', sigla)
    return f'{int(m.group(1)):03d}{m.group(2)}' if m else sigla

def spezza(testo):
    """[(sigla, [righe], richiamo)] dalla bozza in notazione Prompt A."""
    pezzi = re.split(r'//\s*\(c\.\s*([^)]*)\)', testo)
    if len(pezzi) < 3:
        sys.exit('nessun marcatore // (c. ...) nella bozza: non si sa a quale carta appartiene')
    if pezzi[0].strip():
        sys.exit(f'testo prima del primo marcatore di carta: {pezzi[0].strip()[:60]!r}')
    fuori = []
    for i in range(1, len(pezzi), 2):
        sigla, corpo = pezzi[i].strip(), pezzi[i + 1]
        rich = None
        m = re.search(r'<richiamo:\s*(.*?)\s*>', corpo)
        if m:
            rich = m.group(1)
            corpo = corpo[:m.start()] + corpo[m.end():]
        righe = []
        for r in re.split(r'/', corpo):
            r = r.strip()
            if r:
                righe.append(r)
        # l uguale sta attaccato alla barra: dopo lo spezzamento resta a fine riga
        righe = [r for r in righe if r]
        fuori.append((sigla, righe, rich))
    return fuori

def controlla(sigla, righe, rich, e):
    if not righe:
        e.append(f'c. {sigla}: nessuna riga')
    for i, r in enumerate(righe, 1):
        if '=' in r[:-1]:
            e.append(f'c. {sigla} r. {i}: uguale fuori da fine riga: {r[:40]!r}')
        if re.search(r'<richiamo:', r):
            e.append(f'c. {sigla} r. {i}: richiamo in mezzo al testo')
    if righe and righe[-1].endswith('=') and not rich:
        e.append(f'c. {sigla}: l ultima riga e spezzata ma non c e richiamo')

def main():
    ap = argparse.ArgumentParser(description='dalla bozza collazionata ai file di sorgente')
    ap.add_argument('testimone')
    ap.add_argument('bozza')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--prova', action='store_true', help='mostra e non scrive')
    ap.add_argument('--forza', action='store_true', help='sovrascrive carte gia esistenti')
    ap.add_argument('--senza-struttura', action='store_true')
    ar = ap.parse_args()

    carte = spezza(open(ar.bozza, encoding='utf-8').read())
    errori = []
    for sigla, righe, rich in carte:
        controlla(sigla, righe, rich, errori)
    for x in errori:
        print(f'  ERRORE · {x}', file=sys.stderr)
    if errori:
        sys.exit('la bozza non e convertibile cosi: correggila e rilancia')

    dove = os.path.join(ar.radice, 'carte', ar.testimone)
    esistenti = []
    for sigla, righe, rich in carte:
        nome = segnatura_file(sigla)
        p = os.path.join(dove, f'{nome}.txt')
        if os.path.exists(p) and not ar.forza:
            esistenti.append(f'{nome}.txt')
        n = len(righe) + (1 if rich else 0)
        spezzate = sum(1 for r in righe if r.endswith('='))
        print(f'  c. {sigla:>6s} -> {nome}.txt · {n} righe · {spezzate} spezzate · '
              f'richiamo {rich!r}' if rich else
              f'  c. {sigla:>6s} -> {nome}.txt · {n} righe · {spezzate} spezzate · senza richiamo')
    if esistenti:
        sys.exit(f'esistono gia: {", ".join(esistenti)}. Una carta validata non si riscrive '
                 f'per sbaglio: usa --forza se e proprio quello che vuoi.')
    if ar.prova:
        print('prova: non ho scritto niente')
        return

    os.makedirs(dove, exist_ok=True)
    scritte = []
    for sigla, righe, rich in carte:
        nome = segnatura_file(sigla)
        corpo = list(righe) + ([f'<richiamo: {rich}>'] if rich else [])
        open(os.path.join(dove, f'{nome}.txt'), 'w', encoding='utf-8').write('\n'.join(corpo) + '\n')
        scritte.append(nome)
    print(f'scritte {len(scritte)} carte in carte/{ar.testimone}/')

    if ar.senza_struttura:
        return
    p = os.path.join(ar.radice, 'norma', f'{ar.testimone}-struttura.json')
    st = json.load(open(p, encoding='utf-8'))
    nuove = 0
    for (sigla, righe, rich), nome in zip(carte, scritte):
        if nome in st['ordine']:
            continue
        st['ordine'].append(nome)
        st['pb'][nome] = sigla
        st['blocchi'][nome] = {'blocchi': [[0, 'p']], 'divisioni': [], 'richiamo': rich}
        nuove += 1
    json.dump(st, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{nuove} carte aggiunte a norma/{ar.testimone}-struttura.json, con un blocco p ciascuna')
    print('divisioni e paragrafi restano a te: dicono dove comincia un capitolo e dove '
          'un paragrafo, e dal testo non si deducono')

if __name__ == '__main__':
    main()
