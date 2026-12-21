#!/usr/bin/env python3
"""Genera il TEI diplomatico dalle sorgenti.
Sorgenti:  carte/<T>/*.txt · norma/abbreviazioni.json · norma/<T>-struttura.json
           decisioni/<T>/*.json · norma/<T>-teiHeader.xml (testa e coda, prosa)
Il siglum che la decisione di regime R1 conserva si codifica abbr senza expan.
Il TEI non si modifica a mano: si modifica la sorgente e si rigenera."""
import importlib.util, json, re, sys, os, glob

_sp = importlib.util.spec_from_file_location(
    'genera_md', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'genera_md.py'))
_gm = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(_gm)

def carica(src, T):
    ab = json.load(open(f'{src}/norma/abbreviazioni.json', encoding='utf-8'))
    st = json.load(open(f'{src}/norma/{T}-struttura.json', encoding='utf-8'))
    dec = {}
    for p in glob.glob(f'{src}/decisioni/{T}/*.json'):
        if os.path.basename(p) != 'regime.json':
            dec[os.path.basename(p)[:-5]] = json.load(open(p, encoding='utf-8'))
    return ab, st, dec

def piano(ab):
    """chiave di ricerca nel testo attestato -> markup completo"""
    out = {}
    for k, v in ab.items():
        chiave = re.sub(r'<am>(.*?)</am>', r'\1', k)
        out[chiave] = f'<choice><abbr>{k}</abbr><expan>{v["expan"]}</expan></choice>'
    return dict(sorted(out.items(), key=lambda x: -len(x[0])))

# lo scioglimento fra tonde scritto nella carta (regime R1, dal lotto 2): la forma
# vergata non e nelle carte, percio il luogo porta expan senza abbr
SCIOLTO = re.compile(r"(?<![\w<>/])(\w*)\((\w+)\)(\w*)")

def riga_tei(r, ab, resta=()):
    for chiave, markup in ab.items():
        r = r.replace(chiave, f'<abbr>{chiave}</abbr>' if chiave in resta else markup)
    return SCIOLTO.sub(lambda m: f'<expan>{m.group(1)}<ex>{m.group(2)}</ex>{m.group(3)}</expan>', r)

def genera(src, T, nome_pb):
    ab_raw, st, dec = carica(src, T)
    ab = piano(ab_raw)
    resta = _gm.sigla_conservati(src, T, st['ordine'])
    testa, coda = open(f'{src}/norma/{T}-teiHeader.xml', encoding='utf-8').read().split('<!--CORPO-->')
    fuori = [testa.rstrip('\n')]
    aperti = []
    for nome in st['ordine']:
        f = f'{src}/carte/{T}/{nome}.txt'
        pb = st['pb'][nome]
        for chiuso in st.get('chiudi_prima_di', {}).get(pb, []):
            while aperti and aperti[-1] != chiuso:
                fuori.append('      </div>'); aperti.pop()
            if aperti and aperti[-1] == chiuso:
                fuori.append('      </div>'); aperti.pop()
        for d in st['divisioni']:
            if d['prima_di'] == pb:
                n = f' n="{d["n"]}"' if d['n'] else ''
                fuori.append(f'      <div type="{d["tipo"]}"{n}>')
                aperti.append(d['tipo'])
        fuori.append(f'        <pb n="{pb}"/>')
        righe = open(f, encoding='utf-8').read().split('\n')
        rich = None
        if righe and righe[-1] == '': righe.pop()
        if righe and righe[-1].startswith('<richiamo:'):
            rich = righe.pop()[10:-1].strip()
        blocchi = st['blocchi'][nome]['blocchi']
        for i, (inizio, tipo) in enumerate(blocchi):
            fine = blocchi[i+1][0] if i+1 < len(blocchi) else len(righe)
            pezzi = []
            for j in range(inizio, fine):
                r = riga_tei(righe[j], ab, resta[nome])
                d = dec.get(nome)
                voci = d if isinstance(d, list) else [d] if d else []
                note = sorted((x for x in voci if 'dopo_parola' in x and x['riga'] == j+1),
                              key=lambda x: -x['dopo_parola'])
                for d in note:                     # da destra, cosi le ancore non si spostano
                    k = d['dopo_parola']
                    pz = r.split(' ')
                    nota = f'<note type="genetica">{d["nota"]}</note>'
                    r = ' '.join(pz[:k]) + nota + (' ' + ' '.join(pz[k:]) if pz[k:] else '')
                sep = '<lb break="no"/>' if r.endswith('=') else '<lb/>'
                pezzi.append((r[:-1] if r.endswith('=') else r, sep))
            corpo = ''.join(t + (s if k < len(pezzi)-1 else '') for k, (t, s) in enumerate(pezzi))
            tag = tipo.split(' ')[0]
            fuori.append(f'        <{tipo}>{corpo}</{tag}>')
        if rich:
            fuori.append(f'        <fw type="catch">{rich}</fw>')
    for _ in aperti:
        fuori.append('      </div>')
    fuori.append(coda.lstrip('\n').rstrip('\n'))
    return '\n'.join(fuori) + '\n'

if __name__ == '__main__':
    src, T, dest = sys.argv[1], sys.argv[2], sys.argv[3]
    open(dest, 'w', encoding='utf-8').write(genera(src, T, None))
    print(f'scritto {dest}')
