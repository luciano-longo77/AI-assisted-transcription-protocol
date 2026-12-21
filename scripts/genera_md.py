#!/usr/bin/env python3
"""Genera la trascrizione diplomatica in markdown dalle stesse sorgenti del TEI.

Sorgenti:  carte/<T>/*.txt · norma/abbreviazioni.json · norma/<T>-struttura.json
           decisioni/<T>/regime.json (R1: da quale carta il siglum resta)
           norma/<T>-md-testa.md  (regime, legenda, indice: prosa dell'editore)

Convenzioni rese qui, quelle del Prompt A v1.9: ' / ' separa le righe; '=/'
quando la parola prosegue nella riga seguente, cosi che l'informazione stia
nell'uguale e non nella spaziatura; a fine carta l'uguale resta e la barra no,
perche il confine e la doppia barra; '//' separa le carte; il richiamo si rende
'*<richiamo: X>*'; le abbreviazioni si sciolgono fra tonde, tranne il siglum
nelle carte in cui vale la decisione di regime R1. Un paragrafo per div di
primo livello.
"""
import json, os, re, sys

def sigla_conservati(src, T, ordine):
    """{carta: sigla che restano nella forma vergata}: la decisione di regime che
    dichiara `sigla` e `vale_da` li conserva da quella carta in poi."""
    p = f'{src}/decisioni/{T}/regime.json'
    fuori = {c: set() for c in ordine}
    if not os.path.exists(p):
        return fuori
    for d in json.load(open(p, encoding='utf-8')):
        if d.get('sigla') and d.get('vale_da') in ordine:
            for c in ordine[ordine.index(d['vale_da']):]:
                fuori[c] |= set(d['sigla'])
    return fuori

def tondo(expan):
    e = re.sub(r'<ex>(.*?)</ex>', r'(\1)', expan)
    return re.sub(r'<hi>(.*?)</hi>', r'(\1)', e)

def genera(src, T):
    ab_raw = json.load(open(f'{src}/norma/abbreviazioni.json', encoding='utf-8'))
    st = json.load(open(f'{src}/norma/{T}-struttura.json', encoding='utf-8'))
    ab = {re.sub(r'<am>(.*?)</am>', r'\1', k): tondo(v['expan']) for k, v in ab_raw.items()}
    ab = dict(sorted(ab.items(), key=lambda x: -len(x[0])))
    testa = open(f'{src}/norma/{T}-md-testa.md', encoding='utf-8').read()
    resta = sigla_conservati(src, T, st['ordine'])

    # un paragrafo per ogni div di primo livello: si apre quando non ce n'e altro aperto
    apre = {}
    for d in st['divisioni']:
        apre.setdefault(d['prima_di'], []).append(d['tipo'])
    chiude = st.get('chiudi_prima_di', {})

    paragrafi, corrente, aperti = [], [], []
    for nome in st['ordine']:
        pb = st['pb'][nome]
        for c in chiude.get(pb, []):
            while aperti and aperti.pop() != c: pass
        for t in apre.get(pb, []):
            if not aperti and corrente:
                paragrafi.append(corrente); corrente = []
            aperti.append(t)
        righe = open(f'{src}/carte/{T}/{nome}.txt', encoding='utf-8').read().split('\n')
        if righe and righe[-1] == '': righe.pop()
        rich = None
        if righe and righe[-1].startswith('<richiamo:'):
            rich = righe.pop()[10:-1].strip()
        pezzi = ''
        for i, r in enumerate(righe):
            for k, v in ab.items():
                if k not in resta[nome]: r = r.replace(k, v)
            ultima = i == len(righe) - 1
            if r.endswith('='):
                pezzi += r + ('' if ultima else '/')
            else:
                pezzi += r + ('' if ultima else ' / ')
        # 'c.' solo davanti a una segnatura di carta (12r, 3v); le carte
        # preliminari portano il proprio nome
        etichetta = f'c. {pb}' if re.fullmatch(r'\d+[rv]', pb) else pb
        blocco = f'**({etichetta})** {pezzi}'
        if rich: blocco += f' *<richiamo: {rich}>*'
        corrente.append(blocco)
    if corrente: paragrafi.append(corrente)

    fuori = []
    for i, p in enumerate(paragrafi):
        testo = ' // '.join(p)
        if i < len(paragrafi) - 1: testo += ' // '
        fuori.append(testo)
    return testa + '\n\n'.join(fuori) + '\n'

if __name__ == '__main__':
    src, T, dest = sys.argv[1], sys.argv[2], sys.argv[3]
    open(dest, 'w', encoding='utf-8').write(genera(src, T))
    print(f'scritto {dest}')
