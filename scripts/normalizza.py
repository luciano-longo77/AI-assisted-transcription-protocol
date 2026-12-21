#!/usr/bin/env python3
"""Normalizzazione del livello B: applica le nove classi N1-N9 della Nota al testo.

Due modi:
  --impara   costruisce norma/<sigla>-lessico.json dal confronto fra la sorgente
             e un livello B gia validato dall'editore (una volta sola, per testimone)
  default    applica le classi alla sorgente e segnala i luoghi che non sa decidere

Le classi stanno qui perche valgono per la lingua e per l'epoca. Il lessico del
testimone sta in norma/, perche non si trasferisce da un manoscritto all'altro:
e il risultato della prova in cieco sull'unita 7, dove nessuno scostamento fu
corretto dal lessico del lotto 1 e il 48% cadde invece in una classe d'allerta.
"""
import argparse, difflib, glob, json, os, re, sys

VOC = 'aeiouàèéìòóùAEIOUÀÈÉÌÒÓÙ'
PUNT = '.,;:!?«»"()[]'

def nudo(p):
    return p.strip(PUNT + "'’")

def coda(p):
    n = nudo(p)
    i = p.find(n) if n else len(p)
    return p[:i], p[i + len(n):]

# ---------------------------------------------------------------- N1
def n1_abbreviazioni(p, lex, allerta):
    """Il segno di abbreviazione (punto, due punti) appartiene all'abbreviazione,
    non alla frase: si consuma con essa, altrimenti apre un periodo che non c'e."""
    m = re.match(r"^([«\"(\[]*)(.+?)([,;!?»\")\]]*)$", p)
    if not m:
        return p
    pre, corpo, post = m.groups()
    sol = lex['abbreviazioni'].get(corpo)
    if sol is not None:
        return pre + sol + post                        # il punto era dell'abbreviazione
    tronco = corpo.rstrip('.:')
    sol = lex['abbreviazioni'].get(tronco)
    if sol is not None:
        return pre + sol + corpo[len(tronco):] + post  # il punto e della frase
    if '¯' in corpo:
        return pre + corpo.replace('¯', 'n') + post
    if re.fullmatch(r"[A-Z][a-z]*[.:]|[A-Za-z]+\.[a-z]+|\d+°|[^\W\d_]*¯[^\W\d_]*", corpo):
        allerta.append(('N1', corpo, 'abbreviazione non in lessico'))
    return p

# ---------------------------------------------------------------- N2
def n2_uv(p, lex, allerta):
    pre, post = coda(p)
    n = nudo(p)
    if not n:
        return p
    if n.lower() in lex['u_vocalica']:
        return p
    s = list(n)
    for i, c in enumerate(s):
        if c not in 'uU':
            continue
        prec = s[i - 1] if i else ''
        succ = s[i + 1] if i + 1 < len(s) else ''
        if prec and prec.lower() in 'qg':   # qu, gu non si toccano
            continue
        if succ and succ in VOC:
            s[i] = 'v' if c == 'u' else 'V'
        elif i == 0 and succ and succ not in VOC:
            pass
    for i, c in enumerate(s):
        # vv e una geminata: la prima v non e vocalica benche seguita da consonante
        if c in 'vV' and s[i + 1:i + 2] and s[i + 1] in 'vV':
            continue
        if c in 'vV' and (i + 1 >= len(s) or s[i + 1] not in VOC):
            s[i] = 'u' if c == 'v' else 'U'
    out = ''.join(s).replace('j', 'i').replace('J', 'I')
    if out != n and n.lower() not in lex['forme_viste']:
        allerta.append(('N2', n, f'u/v non attestata, proposta {out}'))
    return pre + out + post

# ---------------------------------------------------------------- N3
H_SALVE = {'ho', 'hai', 'ha', 'hanno', 'hò', 'hà'}

def n3_h(p, lex, allerta):
    pre, post = coda(p)
    n = nudo(p)
    if not n or n.lower() in lex['latino']:
        return p
    parti = re.split(r"(['’])", n)
    for k, t in enumerate(parti):
        if t and t[0] in 'hH' and t.lower() not in H_SALVE and len(t) > 1 and t[1] in VOC:
            parti[k] = t[1:] if t[0] == 'h' else t[1].upper() + t[2:]
    return pre + ''.join(parti) + post

# ---------------------------------------------------------------- N4
NESSI = [(r'ttioni$', 'zioni'), (r'ttione$', 'zione'), (r'tioni$', 'zioni'),
         (r'tione$', 'zione'), (r'tij$', 'zi'), (r'tio$', 'zio'), (r'tia$', 'zia'),
         (r'ttio$', 'zio')]

def n4_nessi(p, lex, allerta):
    pre, post = coda(p)
    n = nudo(p)
    if not n or n.lower() in lex['latino']:
        return p
    o = n
    for pat, sub in NESSI:
        if re.search(pat, n):
            n = re.sub(pat, sub, n)
            break
    n = re.sub(r'(?<=[aeiou])x(?=[aeiou])', 's', n)
    n = re.sub(r'^([Cc])h(?=[rRaAoOuU])', r'\1', n)
    n = re.sub(r'(?<=[a-z])ch(?=[raou])', 'c', n)
    if n != o and o.lower() not in lex['forme_viste']:
        allerta.append(('N4', o, f'nesso non attestato, proposta {n}'))
    return pre + n + post

# ---------------------------------------------------------------- N5
def n5_et(parole, i, lex, allerta):
    p = parole[i]
    if nudo(p).lower() != 'et':
        return p
    j = i + 1
    while j < len(parole) and parole[j] == CONF:
        j += 1
    seg = nudo(libera(parole[j])) if j < len(parole) else ''
    maiuscola = nudo(p)[0].isupper()
    e = 'ed' if seg[:1] in VOC else 'e'
    return p.replace(nudo(p), e.capitalize() if maiuscola else e)

# ---------------------------------------------------------------- N6
def n6_accenti(p, lex, allerta):
    pre, post = coda(p)
    n = nudo(p)
    if not n:
        return p
    fisse = lex['monosillabi']
    if n.lower() in fisse:
        sol = fisse[n.lower()]
        allerta.append(('N6', n, f'monosillabo accentato, risolto in {sol}'))
        return pre + (sol.capitalize() if n[0].isupper() else sol) + post
    for a, b in lex['accenti'].items():
        if n.lower() == a:
            return pre + (b.capitalize() if n[0].isupper() else b) + post
    if re.search(r"['’]$", pre + n) and n.lower() in lex['apostrofo']:
        return pre + lex['apostrofo'][n.lower()] + post
    return p

# ---------------------------------------------------------------- N8
def n8_maiuscole(p, lex, allerta, inizio):
    pre, post = coda(p)
    n = nudo(p)
    if not n:
        return p
    k = n.lower()
    if k in lex['ambigue']:
        allerta.append(('N8', n, 'maiuscola ambigua nel testimone: decide l\'editore'))
        return p
    if inizio:
        return pre + n[0].upper() + n[1:] + post
    if k in lex['minuscole']:
        return pre + n.lower() + post
    if k in lex['maiuscole']:
        return pre + n[0].upper() + n[1:] + post
    if n[0].isupper() and not n.isupper():
        allerta.append(('N8', n, 'maiuscola non classificata'))
    return p

# ---------------------------------------------------------------- motore
CONF = '§C§'                                       # confine di carta, interno al motore

# Una decisione di lettura dell'editore entra nel motore gia decisa: la parola si
# porta in un alfabeto privato (piano 15 di Unicode, nessuna lettera e nessun segno
# per le espressioni regolari), le classi non la vedono, e alla fine torna com'era.
PRIVATO = 0xF0000

def proteggi(parola):
    return ''.join(chr(PRIVATO + ord(c)) for c in parola)

def libera(testo):
    return re.sub('[\U000F0000-\U000FFFFD]', lambda m: chr(ord(m.group()) - PRIVATO), testo)

def protetta(p):
    return bool(p) and all(PRIVATO <= ord(c) <= 0xFFFFD for c in p)

def fisso(p):
    """Il confine di carta e la parola decisa dall'editore non passano per le classi."""
    return p == CONF or protetta(p)


def varco(chiave):
    """Una espressione del lessico vale anche se un confine di carta la attraversa."""
    ponte = r'\s+(?:' + CONF + r'\s+)?'
    return ponte.join(re.escape(t) for t in chiave.split())


def ricuci(trovato, nome):
    """Riporta il nome alla sua forma canonica lasciando dove sta il confine di carta."""
    parti = nome.split()
    fuori, i = [], 0
    for pezzo in re.split(r'(\s+' + CONF + r'\s+)', trovato):
        if pezzo.strip() == CONF:
            fuori.append(pezzo)
            continue
        n = len(pezzo.split())
        fuori.append(' '.join(parti[i:i + n]))
        i += n
    return ''.join(fuori)


def ricuci_espressione(trovato, resa):
    """La resa di una espressione al posto del tratto trovato, senza perdere il confine
    di carta che lo attraversa: ogni pezzo prende tante parole quante ne aveva, l'ultimo
    il resto; la parola ricomposta sta nella carta in cui comincia."""
    parti = resa.split()
    pezzi = re.split(r'(\s+' + CONF + r'\s+)', trovato)
    fuori, i = [], 0
    for k, pezzo in enumerate(pezzi):
        if pezzo.strip() == CONF:
            fuori.append(pezzo)
            continue
        n = len(parti) - i if k == len(pezzi) - 1 else min(len(pezzo.split()), len(parti) - i)
        fuori.append(' '.join(parti[i:i + n]))
        i += n
    return ''.join(fuori)


def normalizza(testo, lex):
    allerta = []
    for a, b in lex['espressioni'].items():
        if re.search(varco(a), testo):
            testo = re.sub(varco(a), lambda m, b=b: ricuci_espressione(m.group(0), b), testo)
            allerta.append(('N7', a, f'sostituzione letterale dal lessico: {b}'))
    for a, b in lex['forme'].items():
        if re.search(r'\b' + re.escape(a) + r'\b', testo):
            testo = re.sub(r'\b' + re.escape(a) + r'\b', b, testo)
    for a in lex.get('forme_ambigue', []):
        if re.search(r'\b' + re.escape(a) + r'\b', testo):
            allerta.append(('N6', a, 'forma resa in piu modi nel testo validato: decide l editore'))
    parole = testo.split()
    fuori = []
    for i, p in enumerate(parole):
        if fisso(p):
            fuori.append(p)
            continue
        p = n1_abbreviazioni(p, lex, allerta)
        p = n2_uv(p, lex, allerta)
        p = n3_h(p, lex, allerta)
        p = n4_nessi(p, lex, allerta)
        fuori.append(p)
    fuori = [p if fisso(p) else n5_et(fuori, i, lex, allerta) for i, p in enumerate(fuori)]
    fuori = [p if fisso(p) else n6_accenti(p, lex, allerta) for p in fuori]
    for i, p in enumerate(fuori):                              # N9
        if ':' in p and not p.endswith(':'):
            continue
        if p.endswith(':'):
            allerta.append(('N9', p, 'due punti: pausa media da sciogliere'))
    inizio = True
    finale = []
    for p in fuori:
        if p == CONF:
            finale.append(p)
            continue
        finale.append(p if protetta(p) else n8_maiuscole(p, lex, allerta, inizio))
        inizio = bool(re.search(r'[.!?»]$', libera(p)))
    reso = ' '.join(finale)
    for nome in lex['nomi']:                       # denominazioni individuate
        reso = re.sub(varco(nome), lambda m, n=nome: ricuci(m.group(0), n), reso, flags=re.I)
    return libera(reso), [(c, libera(f), m) for c, f, m in allerta]

# ---------------------------------------------------------------- lessico
VUOTO = {'testimone': '', 'abbreviazioni': {}, 'espressioni': {}, 'forme': {},
         'u_vocalica': [], 'minuscole': [], 'maiuscole': [], 'latino': [],
         'monosillabi': {}, 'accenti': {}, 'apostrofo': {}, 'forme_viste': [],
         'nomi': [], 'ambigue': [], 'forme_ambigue': []}

SEME = {
    'monosillabi': {'fù': 'fu', 'à': 'a', 'dà': 'da', 'nè': 'ne', 'ò': 'o',
                    'sù': 'su', 'quì': 'qui', 'frà': 'fra', 'giù': 'giu'},
    'accenti': {'perche': 'perché', 'poiche': 'poiché', 'benche': 'benché',
                'accioche': 'acciocché', 'affinche': 'affinché', 'finche': 'finché',
                'quì': 'qui'},
    'apostrofo': {},
    'latino': ['etiam', 'instituto', 'infancia', 'concurso', 'oratio', 'pater',
               'honoratissime', 'deo', 'gratias', 'ad', 'in', 'cum'],
}

def carica_lessico(sigla, radice):
    p = os.path.join(radice, 'norma', f'{sigla}-lessico.json')
    if not os.path.exists(p):
        sys.exit(f'manca {p}: costruiscilo prima con --impara')
    lex = json.load(open(p, encoding='utf-8'))
    for k, v in VUOTO.items():
        lex.setdefault(k, v)
    for k in ('u_vocalica', 'minuscole', 'maiuscole', 'latino', 'forme_viste', 'ambigue'):
        lex[k] = set(lex[k])
    return lex

# ---------------------------------------------------------------- sorgente
def carica_letture(sigla, radice):
    """{carta: [decisione]}: le decisioni di lettura dell'editore, in decisioni/<T>/.

    Una decisione di lettura e ancorata come una nota (riga del manoscritto e
    parola nella riga, contate da 1) e porta la forma attestata e la lezione del
    livello B: vale per quel luogo solo, dove il lessico varrebbe per ogni
    occorrenza. Le decisioni senza `reg` sono note genetiche e qui non contano."""
    fuori = {}
    for p in sorted(glob.glob(os.path.join(radice, 'decisioni', sigla, '*.json'))):
        d = json.load(open(p, encoding='utf-8'))
        for x in (d if isinstance(d, list) else [d]):
            if 'reg' in x:
                fuori.setdefault(os.path.basename(p)[:-5], []).append(x)
    return fuori

def applica_letture(righe, letture, carta=''):
    """Le righe della carta, come nel file, con le decisioni di lettura applicate:
    la parola decisa entra protetta (proteggi), e il motore la restituisce intatta.

    Le ancore si leggono tutte sulle righe originali, cosi che piu decisioni sulla
    stessa riga non si spostino a vicenda. Una parola spezzata a fine riga si ancora
    alla sua prima parte, uguale compreso (`Vergi=`): la lezione prende il posto
    della parola intera, e la continuazione in testa alla riga seguente cade."""
    toks = [r.split() for r in righe]
    toccate = set()
    for d in letture:
        i, k = d['riga'] - 1, d['parola'] - 1
        pz = toks[i] if 0 <= i < len(toks) else []
        trovata = pz[k] if 0 <= k < len(pz) else None
        if trovata != d['forma']:
            raise SystemExit(f'decisioni/{carta}: riga {d["riga"]}, parola {d["parola"]}: '
                             f'attesa {d["forma"]!r}, trovata {trovata!r}')
        pz[k] = proteggi(d['reg'])
        toccate.add(i)
        if d['forma'].endswith('=') and k == len(pz) - 1:
            j = next((j for j in range(i + 1, len(toks)) if toks[j]
                      and not righe[j].lstrip().startswith('<richiamo:')), None)
            if j is None:
                raise SystemExit(f'decisioni/{carta}: riga {d["riga"]}: la parola prosegue '
                                 f'sulla carta seguente, e una decisione non la attraversa')
            toks[j] = toks[j][1:]
            toccate.add(j)
    return [' '.join(toks[i]) if i in toccate else r for i, r in enumerate(righe)]

def leggi_carte(sigla, radice, letture=False):
    """{carta: testo}. Con letture=True il testo porta le decisioni di lettura
    dell'editore, protette: e il testo da dare a normalizza(), non piu quello
    attestato; libera() lo rende leggibile."""
    st = json.load(open(os.path.join(radice, 'norma', f'{sigla}-struttura.json'), encoding='utf-8'))
    dec = carica_letture(sigla, radice) if letture else {}
    fuori = {}
    for c in st['ordine']:
        righe = [r.rstrip('\n') for r in
                 open(os.path.join(radice, 'carte', sigla, f'{c}.txt'), encoding='utf-8')]
        righe = applica_letture(righe, dec.get(c, []), c)
        righe = [r.strip() for r in righe]
        righe = [r for r in righe if r and not r.startswith('<richiamo:')]
        t = ''
        for r in righe:
            t = t[:-1] + r if t.endswith('=') else (t + ' ' + r).strip()
        fuori[c] = t
    return st['ordine'], fuori

def testo_B(percorso):
    b = open(percorso, encoding='utf-8').read()
    if '## Testo' in b:
        b = b.split('## Testo', 1)[1].split('\n', 1)[1]
    b = re.sub(r'\*\*\(frontespizio\)\*\*|/ \*\*\(c\. \d+[rv]\)\*\*', ' ', b)
    b = re.sub(r'^\*\*\d+\.\*\* ?', '', b, flags=re.M).replace('*', '')
    return re.sub(r'\s+([,;:.!?])', r'\1', ' '.join(b.split()))

# ---------------------------------------------------------------- impara
def impara(sigla, radice, percorso_B):
    ordine, carte = leggi_carte(sigla, radice, letture=True)
    a = libera(' '.join(carte[c] for c in ordine)).split()
    b = testo_B(percorso_B).split()
    lex = dict(VUOTO, testimone=sigla)
    for k, v in SEME.items():
        lex[k] = dict(v) if isinstance(v, dict) else list(v)
    for k in ('u_vocalica', 'minuscole', 'maiuscole', 'latino', 'forme_viste'):
        lex[k] = set(lex[k]) if k != 'latino' else set(SEME['latino'])
    for w in b:                                    # dove B tiene la u, li la u e vocalica
        n = nudo(w).lower()
        if re.search(r'(?<![qg])u[aeiou]', n):
            lex['u_vocalica'].add(n)
    salta = inizio_periodo(b)
    lex['nomi'] = nomi_propri(b)
    conto = {'N1': 0, 'N8': 0, 'forme': 0, 'espressioni': 0, 'regole': 0}
    resi = {}
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(j1, j2):
                q = nudo(b[k])
                if q:
                    resi.setdefault(q, set()).add(q)
                n = nudo(b[k])
                if n and n[0].isupper() and not n.isupper() and k not in salta:
                    lex['maiuscole'].add(n.lower())
            continue
        o, r = list(a[i1:i2]), list(b[j1:j2])
        testa_j, coda_j = j1, j2
        if len(o) != len(r):                           # riduci il blocco ai suoi termini minimi
            while o and r and spiegabile(o[0], r[0], lex):
                classifica(o.pop(0), r.pop(0), lex, conto, testa_j in salta, resi)
                testa_j += 1
            while len(o) > 1 and len(r) > 1 and spiegabile(o[-1], r[-1], lex):
                coda_j -= 1
                classifica(o.pop(), r.pop(), lex, conto, coda_j in salta, resi)
        if not o and not r:
            continue
        if len(o) == len(r):
            for k, (x, y) in enumerate(zip(o, r)):
                classifica(x, y, lex, conto, (testa_j + k) in salta, resi)
        else:
            lex['espressioni'][' '.join(o)] = ' '.join(r)
            conto['espressioni'] += 1
    # una forma che il testo validato rende in piu modi non e una forma: e un luogo
    # ambiguo, e applicarla a tappeto rovina le occorrenze in cui la resa e un altra
    incerte = sorted(k for k in lex['forme'] if len(resi.get(k, ())) > 1)
    for k in incerte:
        del lex['forme'][k]
        conto['forme'] -= 1
    lex['forme_ambigue'] = incerte
    lex['ambigue'] = sorted(lex['minuscole'] & lex['maiuscole'])
    lex['minuscole'] -= set(lex['ambigue'])
    lex['maiuscole'] -= set(lex['ambigue'])
    for k in ('u_vocalica', 'minuscole', 'maiuscole', 'latino', 'forme_viste'):
        lex[k] = sorted(lex[k])
    return lex, conto

def inizio_periodo(b):
    """La maiuscola di inizio periodo non e lessicale: non dice nulla sulla parola."""
    fuori = {0}
    for i in range(1, len(b)):
        if re.search(r'[.!?»]$', b[i - 1]):
            fuori.add(i)
    return fuori


def nomi_propri(b):
    """Denominazioni individuate di piu parole: la maiuscola vi cade sulla
    specificazione, non sul nome comune, e il nome comune da solo resta minuscolo."""
    salta = inizio_periodo(b)
    fuori, i = set(), 0
    while i < len(b):
        n = nudo(b[i])
        if n[:1].isupper() and not n.isupper() and i not in salta:
            gruppo = [n]
            j = i + 1
            while j < len(b):
                if j in salta:
                    break
                m = nudo(b[j])
                if m[:1].isupper() and not m.isupper():
                    gruppo.append(m)
                elif m.lower() in ('di', 'del', 'della', 'dell', "dell'", 'de', "de'") and j + 1 < len(b) \
                        and nudo(b[j + 1])[:1].isupper():
                    gruppo.append(m)
                else:
                    break
                if b[j] != nudo(b[j]):
                    j += 1
                    break
                j += 1
            if len(gruppo) > 1:
                fuori.add(' '.join(gruppo))
            i = j
        else:
            i += 1
    return sorted(fuori)


def spiegabile(x, y, lex):
    """Vero se una classe, o il lessico gia noto, rende conto da sola di questa coppia:
    serve a non accorpare in una espressione cio che le regole sanno fare."""
    nx, ny = nudo(x), nudo(y)
    if not nx or not ny:
        return False
    if nx.lower() == ny.lower():
        return True
    if x.strip(',;!?»\"()[]') in lex['abbreviazioni'] or nx in lex['abbreviazioni']:
        return True
    prova, _ = normalizza(nx, dict(lex, minuscole=set(), maiuscole=set(), espressioni={}))
    return prova.lower() == ny.lower()


def classifica(x, y, lex, conto, in_testa=False, resi=None):
    nx, ny = nudo(x), nudo(y)
    if resi is not None and nx and ny:
        resi.setdefault(nx, set()).add(ny)
    pieno = x.strip(',;!?»\"()[]')                   # il segno di abbreviazione resta
    if not nx or not ny:
        return
    if nx != ny and nx.lower() == ny.lower():
        if ny[0].islower():
            lex['minuscole'].add(ny.lower())
        elif not in_testa:
            lex['maiuscole'].add(ny.lower())
        conto['N8'] += 1
        return
    interna = re.fullmatch(r"[A-Za-z]+\.[a-z]+|\d+°|[^\W\d_]*¯[^\W\d_]*", nx)
    segno = pieno != nx and pieno.rstrip('.:') == nx
    if interna or (segno and len(nx) < len(ny)):
        lex['abbreviazioni'][nx if interna else pieno] = ny
        conto['N1'] += 1
        if ny[0].isupper():
            lex['maiuscole'].add(ny.lower())
        else:
            lex['minuscole'].add(ny.lower())
        return
    prova, _ = normalizza(nx, dict(lex, minuscole=set(), maiuscole=set()))
    if prova.lower() == ny.lower():
        lex['forme_viste'].add(nx.lower())
        conto['regole'] += 1
    else:
        lex['forme'][nx] = ny
        conto['forme'] += 1
    if ny[0].isupper() and not ny.isupper() and not in_testa:
        lex['maiuscole'].add(ny.lower())
    elif nx[0].isupper() and ny[0].islower():
        lex['minuscole'].add(ny.lower())

# ---------------------------------------------------------------- main
# ---------------------------------------------------------------- confronto
def confronto(reso, atteso, segnalate):
    """Il testo generato contro il B validato, parola per parola.

    Ogni luogo in cui differiscono e dichiarato (punteggiatura N9, maiuscola N8,
    o forma segnalata all editore) oppure cieco: un errore che il motore fa
    senza dirlo. Restituisce (reso, atteso, uguali, residuo, visti, ciechi).
    """
    sm = difflib.SequenceMatcher(None, reso, atteso, autojunk=False)
    uguali = sum(i2 - i1 for op, i1, i2, _, _ in sm.get_opcodes() if op == 'equal')
    residuo = [(' '.join(reso[i1:i2]), ' '.join(atteso[j1:j2]))
               for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
    visti, ciechi = [], []
    for o, r in residuo:
        so, sr = nudo(o), nudo(r)
        spoglio = (re.sub(r'[^\w\s]', '', o).lower(), re.sub(r'[^\w\s]', '', r).lower())
        if so == sr and o != r:
            visti.append((o, r, 'N9'))             # sola punteggiatura
        elif so.lower() == sr.lower():
            visti.append((o, r, 'N8'))             # sola maiuscola
        elif spoglio[0] == spoglio[1]:
            visti.append((o, r, 'N9+N8'))          # segno nuovo, e la maiuscola che ne segue
        elif any(nudo(w).lower() in segnalate for w in o.split()):
            visti.append((o, r, 'segnalato'))
        else:
            ciechi.append((o, r, ''))
    return reso, atteso, uguali, residuo, visti, ciechi

def confronta_validato(sigla, radice, percorso_B):
    """Rigenera tutto il livello B dalle carte e lo confronta col B validato."""
    lex = carica_lessico(sigla, radice)
    ordine, carte = leggi_carte(sigla, radice, letture=True)
    intero, allerta = normalizza((' ' + CONF + ' ').join(carte[c] for c in ordine), lex)
    reso = ' '.join(t.strip() for t in intero.split(CONF)).split()
    segnalate = {forma.lower() for _, forma, _ in allerta}
    segnalate |= {w.lower() for _, forma, _ in allerta for w in forma.split()}
    return confronto(reso, testo_B(percorso_B).split(), segnalate)

def main():
    ap = argparse.ArgumentParser(description='normalizzazione del livello B (classi N1-N9)')
    ap.add_argument('sigla')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--impara', metavar='B_VALIDATO')
    ap.add_argument('--confronta', metavar='B_VALIDATO')
    ap.add_argument('--carta')
    ap.add_argument('--scrivi', metavar='DIR')
    ar = ap.parse_args()

    if ar.impara:
        lex, conto = impara(ar.sigla, ar.radice, ar.impara)
        p = os.path.join(ar.radice, 'norma', f'{ar.sigla}-lessico.json')
        json.dump(lex, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        print(f'lessico scritto in {p}')
        print(f"  abbreviazioni {len(lex['abbreviazioni'])} · forme {len(lex['forme'])} "
              f"· espressioni {len(lex['espressioni'])} · nomi {len(lex['nomi'])}")
        print(f"  minuscole {len(lex['minuscole'])} · maiuscole {len(lex['maiuscole'])} "
              f"· u vocalica {len(lex['u_vocalica'])} · ambigue {len(lex['ambigue'])}")
        if lex['forme_ambigue']:
            print(f"  forme rese in piu modi, lasciate all editore: "
                  f"{', '.join(lex['forme_ambigue'])}")
        print(f"  scostamenti spiegati dalle regole: {conto['regole']}, "
              f"dal lessico: {conto['forme'] + conto['espressioni'] + conto['N1'] + conto['N8']}")
        return

    lex = carica_lessico(ar.sigla, ar.radice)
    ordine, carte = leggi_carte(ar.sigla, ar.radice, letture=True)
    intero, allerta = normalizza((' ' + CONF + ' ').join(carte[c] for c in ordine), lex)
    pezzi = [t.strip() for t in intero.split(CONF)]
    tutte = [(c, t) for c, t in zip(ordine, pezzi) if not ar.carta or c == ar.carta]
    if ar.scrivi:
        os.makedirs(ar.scrivi, exist_ok=True)
        for c, testo in tutte:
            open(os.path.join(ar.scrivi, f'{c}.txt'), 'w', encoding='utf-8').write(testo + '\n')

    segnalate = {forma.lower() for _, forma, _ in allerta}
    segnalate |= {w.lower() for _, forma, _ in allerta for w in forma.split()}

    if ar.confronta:
        reso, atteso, uguali, residuo, visti, ciechi = confronto(
            ' '.join(t for _, t in tutte).split(), testo_B(ar.confronta).split(), segnalate)
        print(f'parole rese {len(reso)} · attese {len(atteso)} · coincidono {uguali} '
              f'({100 * uguali / len(atteso):.1f}%)')
        da_classe = {}
        for _, _, k in visti:
            da_classe[k] = da_classe.get(k, 0) + 1
        print(f'luoghi residui {len(residuo)}: {len(visti)} dichiarati '
              f'({", ".join(f"{k} {v}" for k, v in sorted(da_classe.items()))}), '
              f'{len(ciechi)} errori ciechi')
        for o, r, p in visti:
            print(f'  [{p:9s}] reso {o!r:30s} atteso {r!r}')
        for o, r, _ in ciechi:
            print(f'  [CIECO    ] reso {o!r:30s} atteso {r!r}')
    else:
        if not ar.scrivi:
            for c, testo in tutte:
                print(f'=== {c} ===\n{testo}\n')
        print(f'luoghi segnalati: {len(allerta)}', file=sys.stderr)
        for cl, forma, perche in allerta:
            print(f'  {cl} · {forma} · {perche}', file=sys.stderr)

if __name__ == '__main__':
    main()
