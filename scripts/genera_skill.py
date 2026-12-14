#!/usr/bin/env python3
"""Genera le skill dai prompt, invece di tenerne una copia.

  python3 scripts/genera_skill.py

Una skill e un prompt piu un'intestazione che dice quando usarlo. Finche la skill
e una copia del prompt, prima o poi dichiara una versione che non e la sua: e
successo, ed e il motivo per cui questo script esiste. Il corpo e il prompt
stesso, parola per parola; la versione e la segnatura del protocollo si leggono
dai file e non si scrivono a mano.

Le descrizioni stanno in skills/skill.json, con {versione} e {protocollo} al
posto dei numeri. Su Gemini si incolla nel Gem il corpo, cioe il file del prompt.
"""
import glob, json, os, re, sys, textwrap

def versione(testo):
    m = re.search(r'^\*\*Versione:\*\*\s*([\d.]+)', testo, re.M)
    if not m:
        sys.exit('il prompt non dichiara **Versione:**')
    return m.group(1)

def protocollo(radice):
    file = glob.glob(os.path.join(radice, 'protocollo', 'Protocollo_v*.md'))
    if not file:
        sys.exit('nessun Protocollo_vX.Y.md in protocollo/')
    return sorted(re.search(r'Protocollo_v([\d.]+)\.md', os.path.basename(f)).group(1)
                  for f in file)[-1]

def genera(radice='.'):
    conf = json.load(open(os.path.join(radice, 'skills', 'skill.json'), encoding='utf-8'))
    p = protocollo(radice)
    fuori = []
    for nome, dati in conf.items():
        corpo = open(os.path.join(radice, dati['prompt']), encoding='utf-8').read()
        v = versione(corpo)
        descrizione = dati['descrizione'].format(versione=v, protocollo=p)
        if len(descrizione) > 1024:
            sys.exit(f'{nome}: la descrizione supera i 1024 caratteri ({len(descrizione)})')
        # La descrizione contiene i due punti, e in YAML un ':' seguito da spazio
        # aprirebbe una mappa: va in un blocco ripiegato, non su una riga nuda.
        piegata = '\n'.join('  ' + r for r in textwrap.wrap(descrizione, 96))
        testa = ('---\n'
                 f'name: {nome}\n'
                 f'description: >-\n{piegata}\n'
                 '---\n\n'
                 f'<!-- Generato da scripts/genera_skill.py dal file {dati["prompt"]}.\n'
                 '     Non si modifica a mano: si modifica il prompt e si rigenera. -->\n\n')
        dove = os.path.join(radice, 'skills', nome)
        os.makedirs(dove, exist_ok=True)
        open(os.path.join(dove, 'SKILL.md'), 'w', encoding='utf-8').write(testa + corpo)
        fuori.append((nome, v, len(descrizione), corpo.count('\n') + 1))
    print(f'protocollo v{p}')
    for nome, v, d, r in fuori:
        print(f'  {nome}: versione {v} · descrizione {d} caratteri · corpo {r} righe')
    return fuori

if __name__ == '__main__':
    genera(sys.argv[1] if len(sys.argv) > 1 else '.')
