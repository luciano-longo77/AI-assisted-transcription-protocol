#!/usr/bin/env python3
"""Guardie: applica al testo di una bozza ciò che il log ha già imparato.

Tre famiglie, con poteri diversi e dichiarati:
  sostituzioni  la forma non esiste nel testimone -> si corregge, e si registra
  intoccabili   forme proprie del testimone -> non si normalizzano mai
  allerte       classi in cui il modello non deve decidere -> si segnala e basta

Le allerte coprono i due casi su cui la collazione non produce segnale, perché
i modelli vi sbagliano nella stessa direzione: l'accento sul monosillabo e la
maiuscola dopo il punto fermo.
"""
import json, re, sys

TOK = r"[\w'()À-ſ]+"

def carica(p):
    return json.load(open(p, encoding='utf-8'))

def applica(testo, g):
    corretti = []
    def sub(m):
        t = m.group(0)
        if t in g['sostituzioni']:
            corretti.append((t, g['sostituzioni'][t]))
            return g['sostituzioni'][t]
        return t
    return re.sub(TOK, sub, testo), corretti

def allerta(testo, g):
    segn = []
    mono = set(g['monosillabi'])
    for n, riga in enumerate(testo.splitlines(), 1):
        tk = re.findall(TOK, riga)
        for i, t in enumerate(tk):
            if t.lower() in mono:
                segn.append((n, t, 'accento sul monosillabo'))
        for m in re.finditer(r'\.\s+(\w+)', riga):
            segn.append((n, m.group(1), 'maiuscola dopo punto fermo'))
    return segn

def main():
    g = carica(sys.argv[1])
    testo = open(sys.argv[2], encoding='utf-8').read()
    fuori, corretti = applica(testo, g)
    segn = allerta(testo, g)
    if len(sys.argv) > 3:
        open(sys.argv[3], 'w', encoding='utf-8').write(fuori)
    print(f"sostituzioni applicate : {len(corretti)}")
    for a, b in corretti:
        print(f"    {a} -> {b}")
    print(f"luoghi da guardare     : {len(segn)}")
    print(f"intoccabili dichiarati : {len(g['intoccabili'])}")

if __name__ == '__main__':
    main()
