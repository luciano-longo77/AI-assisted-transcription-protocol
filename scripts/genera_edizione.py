#!/usr/bin/env python3
"""Genera il TEI interpretativo (livello B) dalle sorgenti.

Sorgenti:  carte/<T>/*.txt          testo attestato, una riga per riga di manoscritto
           norma/<T>-lessico.json   lessico del testimone per le classi N1-N9
           norma/<T>-struttura.json divisioni, blocchi, paragrafi
           norma/<T>-teiHeader-B.xml  testa e coda

Il TEI non si modifica a mano: si modifica la sorgente e si rigenera. Dove una
classe cambia la forma, il file porta tutte e due le letture, cosi che il livello
diplomatico si ricavi da qui. I fenomeni genetici non compaiono: per la Nota al
testo il testo interpretativo porta una sola lezione e la stratificazione vive
in apparato.
"""
import difflib, importlib.util, json, os, re, sys

def motore(src):
    p = os.path.join(src, 'scripts', 'normalizza.py')
    sp = importlib.util.spec_from_file_location('normalizza', p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

def token_carta(percorso, letture=(), nz=None):
    """[(parola, riga)] con la riga in cui la parola comincia; = ricompone.
    Con le decisioni di lettura, la parola decisa al posto di quella attestata."""
    righe = [r.rstrip('\n') for r in open(percorso, encoding='utf-8')]
    if letture:
        righe = nz.applica_letture(righe, letture, os.path.basename(percorso)[:-4])
    righe = [r.strip() for r in righe]
    righe = [r for r in righe if r and not r.startswith('<richiamo:')]
    fuori, sospeso, riga_sospesa = [], '', 0
    for i, r in enumerate(righe):
        pezzi = r.split()
        if not pezzi:
            continue
        if sospeso:
            pezzi[0] = sospeso + pezzi[0]
            sospeso = ''
        else:
            riga_sospesa = i
        if r.endswith('='):
            sospeso = pezzi[-1][:-1] if pezzi[-1].endswith('=') else pezzi[-1]
            pezzi = pezzi[:-1]
        for k, w in enumerate(pezzi):
            fuori.append((w, riga_sospesa if k == 0 else i))
        if not sospeso:
            riga_sospesa = i
    if sospeso:
        # l ultima riga della carta finisce con l uguale: la parola prosegue sulla
        # carta seguente e qui nessuna riga la ricompone, percio il segno resta
        # attaccato, come nella sorgente
        fuori.append((sospeso + '=', riga_sospesa))
    return fuori

def gruppi(att, res, lex):
    """[(i1, i2, testo_reso)]: a ogni tratto di attestato il suo reso.

    Un tratto in cui i conti non tornano si taglia sulle espressioni del lessico,
    che sono la stessa fonte da cui il normalizzatore ha ricavato quelle unioni e
    separazioni: altrimenti due luoghi indipendenti finiscono in un gruppo solo e
    un confine di paragrafo che cada fra loro si perde."""
    chiavi = sorted(((k.split(), len(v.split())) for k, v in lex['espressioni'].items()),
                    key=lambda x: -len(x[0]))
    fuori = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, att, res, autojunk=False).get_opcodes():
        if i2 - i1 == j2 - j1:
            fuori += [(i, i + 1, res[j1 + k]) for k, i in enumerate(range(i1, i2))]
            continue
        if i2 == i1:
            continue
        i, j = i1, j1
        while i < i2:
            passo = next(((len(kt), n) for kt, n in chiavi if att[i:i + len(kt)] == kt), None)
            if passo and j + passo[1] <= j2:
                fuori.append((i, i + passo[0], ' '.join(res[j:j + passo[1]])))
                i += passo[0]; j += passo[1]
            elif i + 1 == i2:                          # l'ultimo si prende l'avanzo
                fuori.append((i, i2, ' '.join(res[j:j2])))
                i, j = i2, j2
            else:
                fuori.append((i, i + 1, res[j] if j < j2 else ''))
                i += 1; j += 1
    return fuori

def scelta(orig, reso, abbrev):
    """Il luogo normalizzato porta tutte e due le letture."""
    if orig == reso:
        return reso
    pre = re.match(r'^[«"(\[]*', orig).group()
    if orig[len(pre):] in abbrev:                      # il punto e dell'abbreviazione
        return f'{pre}<choice><abbr>{orig[len(pre):]}</abbr><expan>{reso}</expan></choice>'
    post = '' if ' ' in orig else re.search(r'[,;:.!?»")\]]*$', orig).group()
    o, r = orig[len(pre):len(orig) - len(post) or None], reso
    if post and r.endswith(post):
        r = r[:len(r) - len(post)]
    else:                       # segno diverso: resta dentro le due letture
        o, post = orig[len(pre):], ''
    if not o or not r:
        return f'<choice><orig>{orig}</orig><reg>{reso}</reg></choice>'
    coppia = ('abbr', 'expan') if o in abbrev else ('orig', 'reg')
    return f'{pre}<choice><{coppia[0]}>{o}</{coppia[0]}><{coppia[1]}>{r}</{coppia[1]}></choice>{post}'

def genera(src, T):
    st = json.load(open(f'{src}/norma/{T}-struttura.json', encoding='utf-8'))
    nz = motore(src)
    lex = nz.carica_lessico(T, src)
    testa, coda = open(f'{src}/norma/{T}-teiHeader-B.xml', encoding='utf-8').read().split('<!--CORPO-->')
    abbrev = set(lex['abbreviazioni'])

    carte = {c: token_carta(f'{src}/carte/{T}/{c}.txt') for c in st['ordine']}
    letture = nz.carica_letture(T, src)
    decise = {c: token_carta(f'{src}/carte/{T}/{c}.txt', letture.get(c, ()), nz)
              for c in st['ordine']}
    att, dove = [], []
    for c in st['ordine']:
        for k, (w, riga) in enumerate(carte[c]):
            att.append(w)
            dove.append((c, riga, k))
    testi = {c: ' '.join(w for w, _ in decise[c]) for c in st['ordine']}
    intero, _ = nz.normalizza((' ' + nz.CONF + ' ').join(testi[c] for c in st['ordine']), lex)
    res = [w for w in intero.split() if w != nz.CONF]

    apre_par = {(p['carta'], p['parola']): p['n'] for p in st['paragrafi']}
    blocco_di = {}
    for c in st['ordine']:
        bl = st['blocchi'][c]['blocchi']
        for i, (riga0, tipo) in enumerate(bl):
            fine = bl[i + 1][0] if i + 1 < len(bl) else 10 ** 6
            for k, (_, riga) in enumerate(carte[c]):
                if riga0 <= riga < fine:
                    blocco_di[(c, k)] = tipo

    fuori = [testa.rstrip('\n')]
    aperti, pezzi = [], []
    elemento = tipo_corrente = carta_vista = None

    def chiudi():
        nonlocal elemento, tipo_corrente, pezzi
        if elemento is not None and pezzi:
            tag = elemento.split(' ')[0]
            fuori.append(f'        <{elemento}>{" ".join(pezzi).strip()}</{tag}>')
        elemento, tipo_corrente, pezzi = None, None, []

    for i1, i2, reso in gruppi(att, res, lex):
        c, _, k = dove[i1]
        tipo = blocco_di.get((c, k), 'p')
        if tipo == 'ab':
            tipo = 'p'
        nuovo_par = apre_par.get((c, k))
        marca = ''

        if c != carta_vista:
            chiusure = st.get('chiudi_prima_di', {}).get(st['pb'][c], [])
            apre = [d for d in st['divisioni'] if d['prima_di'] == st['pb'][c]]
            if chiusure or apre:
                chiudi()
            for chiuso in chiusure:
                while aperti and aperti[-1] != chiuso:
                    fuori.append('      </div>'); aperti.pop()
                if aperti and aperti[-1] == chiuso:
                    fuori.append('      </div>'); aperti.pop()
            for d in apre:
                n = f' n="{d["n"]}"' if d['n'] else ''
                fuori.append(f'      <div type="{d["tipo"]}"{n}>')
                aperti.append(d['tipo'])
            marca = f'<pb n="{st["pb"][c]}"/>'
            carta_vista = c

        if tipo != tipo_corrente or nuovo_par:
            chiudi()
            tipo_corrente = tipo
            elemento = f'p n="{nuovo_par}"' if nuovo_par and tipo == 'p' else tipo

        if marca and not pezzi:                        # la carta apre l'elemento
            fuori.append(f'        {marca}')
            marca = ''

        testo = scelta(att[i1] if i2 - i1 == 1 else ' '.join(att[i1:i2]), reso, abbrev)
        if dove[i2 - 1][0] != c:                       # parola ricomposta a cavallo del confine
            seguente = dove[i2 - 1][0]
            testo += f'<pb n="{st["pb"][seguente]}"/>'
            carta_vista = seguente
        pezzi.append(marca + testo)

    chiudi()
    for _ in aperti:
        fuori.append('      </div>')
    fuori.append(coda.lstrip('\n').rstrip('\n'))
    return '\n'.join(fuori) + '\n'

if __name__ == '__main__':
    src, T, dest = sys.argv[1], sys.argv[2], sys.argv[3]
    open(dest, 'w', encoding='utf-8').write(genera(src, T))
    print(f'scritto {dest}')
