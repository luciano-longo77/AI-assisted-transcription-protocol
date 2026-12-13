#!/usr/bin/env python3
"""Genera il testo interpretativo in markdown dallo stesso TEI che e gia generato.

Sorgenti:  le stesse di scripts/genera_edizione.py, piu
           norma/<T>-md-testa-B.md  (regime, convenzioni, indice: prosa dell'editore)

Non rinormalizza nulla: prende il TEI interpretativo prodotto da genera_edizione.py
e ne rende la lettura di superficie, cioe reg dentro choice. Le due serializzazioni
non possono divergere perche la seconda si ricava dalla prima.

Convenzioni rese qui: '/ **(c. Nr)**' per il cambio di carta, con il testo a
seguire; il cambio di riga non si riporta, perche il testo di lettura non ha le
righe della pagina; il richiamo non compare, perche al livello B cade sempre.
"""
import importlib.util, os, re, sys

def genera_tei(src, T):
    p = os.path.join(src, 'scripts', 'genera_edizione.py')
    sp = importlib.util.spec_from_file_location('ge', p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.genera(src, T)

def lettura(t):
    """Dentro choice resta reg, cioe la forma prescritta dalla Nota."""
    t = re.sub(r'<choice><(?:orig|abbr)>.*?</(?:orig|abbr)><(?:reg|expan)>(.*?)</(?:reg|expan)></choice>',
               r'\1', t, flags=re.S)
    return t

def etichetta(pb):
    return f'c. {pb}' if re.fullmatch(r'\d+[rv]', pb) else pb

def corpo(tei):
    """Scorre il corpo in ordine di documento: un pb che apre un blocco sta fuori
    dall elemento, uno che cade dentro un paragrafo sta dentro. Vanno visti tutti e due."""
    b = tei.split('<body>', 1)[1].rsplit('</body>', 1)[0]
    b = lettura(b)
    fuori, sospeso, primo = [], None, True

    def marca(pb, nonlocali=None):
        nonlocal primo
        segno = '' if primo else '/ '
        primo = False
        return f'{segno}**({etichetta(pb)})** '

    for m in re.finditer(r'<pb n="([^"]+)"/>|<(head|p|ab)(\s[^>]*)?>(.*?)</\2>', b, re.S):
        if m.group(1):
            sospeso = m.group(1)
            continue
        tag, attributi, testo = m.group(2), m.group(3) or '', m.group(4)
        testo = re.sub(r'<pb n="([^"]+)"/>\s*', lambda x: ' ' + marca(x.group(1)), testo)
        testo = ' '.join(re.sub(r'<[^>]+>', ' ', testo).split())
        testo = re.sub(r'\s+([,;:.!?])', r'\1', testo)
        testa = ''
        if sospeso is not None:                        # il marcatore sta fuori dal corsivo
            testa, sospeso = marca(sospeso), None
        n = re.search(r'n="(\d+)"', attributi)
        if tag == 'head' and 'rubrica' in attributi:
            fuori.append(f'{testa}*{testo}*')
        elif n:
            fuori.append(f'{testa}**{n.group(1)}.** {testo}')
        else:
            fuori.append(testa + testo)
    return fuori

def genera(src, T):
    testa = open(os.path.join(src, 'norma', f'{T}-md-testa-B.md'), encoding='utf-8').read()
    return testa + '\n\n'.join(corpo(genera_tei(src, T))) + '\n'

if __name__ == '__main__':
    src, T, dest = sys.argv[1], sys.argv[2], sys.argv[3]
    open(dest, 'w', encoding='utf-8').write(genera(src, T))
    print(f'scritto {dest}')
