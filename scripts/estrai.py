#!/usr/bin/env python3
"""Estrae le sorgenti dai file dell'edizione gia validati.
Si usa una volta sola, per la migrazione: dopo, le sorgenti sono l'originale."""
import re, json, sys, os

def main(tei_path, out):
    x = open(tei_path, encoding='utf-8').read()
    body = x.split('<body>')[1].split('</body>')[0]

    abbr = {}
    for m in re.finditer(r'<choice><abbr>(.*?)</abbr><expan>(.*?)</expan></choice>', body, re.S):
        e = re.sub(r'<ex>(.*?)</ex>', r'(\1)', m.group(2))
        abbr[m.group(1)] = re.sub(r'<hi>(.*?)</hi>', r'(\1)', e)

    note = []
    for m in re.finditer(r'<note type="genetica">(.*?)</note>', body, re.S):
        note.append(m.group(1))
    body = re.sub(r'<note\b.*?</note>', '\x00NOTA\x00', body, flags=re.S)

    pezzi = re.split(r'<pb n="([^"]+)"/>', body)
    testa = pezzi[0]
    carte = [(pezzi[i], pezzi[i+1]) for i in range(1, len(pezzi), 2)]

    divs = re.findall(r'<div type="([^"]+)"(?: n="([^"]+)")?>', testa + ''.join(c for _, c in carte))
    struttura = {'divisioni': [], 'blocchi': {}}
    os.makedirs(f'{out}/carte/A31', exist_ok=True)
    os.makedirs(f'{out}/norma', exist_ok=True)
    os.makedirs(f'{out}/decisioni/A31', exist_ok=True)

    inota = 0
    for n, blocco in carte:
        nome = '000front' if n == 'front' else re.sub(r'^(\d+)', lambda m: m.group(1).zfill(3), n)
        cat = re.search(r'<fw type="catch">(.*?)</fw>', blocco)
        b = re.sub(r'<fw\b[^>]*>.*?</fw>', '', blocco, flags=re.S)
        b = re.sub(r'<choice><abbr>(.*?)</abbr><expan>.*?</expan></choice>', r'\1', b, flags=re.S)
        # i confini di blocco diventano righe, e si registrano
        b = re.sub(r'<(head|p|ab)((?: [^>]*)?)>', lambda m: '\x01' + m.group(1) + m.group(2) + '\x01', b)
        b = b.replace('</head>', '\n').replace('</p>', '\n').replace('</ab>', '\n')
        b = b.replace('<lb break="no"/>', '=\n').replace('<lb/>', '\n')
        b = re.sub(r'<div type="([^"]+)"(?: n="([^"]+)")?>', lambda m: '\x02' + m.group(1) + '|' + (m.group(2) or '') + '\x02', b)
        b = re.sub(r'</div>', '', b)
        b = re.sub(r'<[^>]+>', '', b)

        righe, blocchi, divi = [], [], []
        for r in b.split('\n'):
            r = r.strip()
            while '\x02' in r:
                m = re.search(r'\x02([^\x02]*)\x02', r)
                divi.append((len(righe), m.group(1)))
                r = (r[:m.start()] + r[m.end():]).strip()
            while '\x01' in r:
                m = re.search(r'\x01([^\x01]*)\x01', r)
                blocchi.append((len(righe), m.group(1)))
                r = (r[:m.start()] + r[m.end():]).strip()
            if r:
                if '\x00NOTA\x00' in r:
                    prima = r.split('\x00NOTA\x00')[0]
                    r = r.replace('\x00NOTA\x00', '')
                    json.dump({'riga': len(righe)+1, 'dopo_parola': len(prima.split()), 'nota': note[inota]},
                              open(f'{out}/decisioni/A31/{nome}.json', 'w', encoding='utf-8'),
                              ensure_ascii=False, indent=1)
                    inota += 1
                righe.append(r.strip())
        struttura['blocchi'][nome] = {'blocchi': blocchi, 'divisioni': divi,
                                      'richiamo': cat.group(1) if cat else None}
        testo = '\n'.join(righe)
        if cat: testo += f'\n<richiamo: {cat.group(1)}>'
        open(f'{out}/carte/A31/{nome}.txt', 'w', encoding='utf-8').write(testo + '\n')

    struttura['ordine'] = [('000front' if n == 'front' else re.sub(r'^(\d+)', lambda m: m.group(1).zfill(3), n)) for n, _ in carte]
    struttura['pb'] = {('000front' if n == 'front' else re.sub(r'^(\d+)', lambda m: m.group(1).zfill(3), n)): n for n, _ in carte}
    json.dump(abbr, open(f'{out}/norma/abbreviazioni.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(struttura, open(f'{out}/norma/A31-struttura.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'carte: {len(carte)} · abbreviazioni: {len(abbr)} · note genetiche: {inota}')

main(sys.argv[1], sys.argv[2])
