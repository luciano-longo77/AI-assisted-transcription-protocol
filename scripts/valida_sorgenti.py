#!/usr/bin/env python3
"""Controlla le sorgenti prima che i generatori ci lavorino sopra.

I generatori leggono carte/, norma/ e decisioni/ e si fidano: un uguale in mezzo
a una riga, un richiamo fuori posto, una barra rimasta da una bozza non li ferma,
e il primo a vederli e il TEI generato male. Questo controllo sta a monte.

  python3 scripts/valida_sorgenti.py A31

Esce 1 se trova un errore, 0 se trova solo avvisi.
"""
import argparse, glob, hashlib, importlib.util, json, os, re, sys, unicodedata

NOME = re.compile(r'^(\d{3}[rv]|frontespizio|guardia\d*|[a-z]+)$')
INVISIBILI = {'\t': 'tabulazione', ' ': 'spazio insecabile', '​': 'spazio a larghezza nulla',
              '﻿': 'marca di ordine dei byte', ' ': 'separatore di riga'}

class Esito:
    def __init__(self):
        self.errori, self.avvisi = [], []

    def errore(self, dove, che):
        self.errori.append((dove, che))

    def avviso(self, dove, che):
        self.avvisi.append((dove, che))

# ---------------------------------------------------------------- carte
def carta(p, e, ultima):
    nome = os.path.basename(p)[:-4]
    testo = open(p, encoding='utf-8').read()
    dove = f'carte/{nome}'
    if not NOME.match(nome):
        e.errore(dove, 'il nome non e ne una segnatura NNNr/NNNv ne un nome dichiarato')
    if not testo.strip():
        e.errore(dove, 'file vuoto')
        return
    if not testo.endswith('\n'):
        e.avviso(dove, 'il file non finisce con un a capo')
    for ch, come in INVISIBILI.items():
        if ch in testo:
            e.errore(dove, f'contiene {come}')
    for segno in ('—', '–'):
        if segno in testo:
            e.avviso(dove, f'contiene la lineetta {segno}, che il manoscritto non porta')

    righe = testo.split('\n')
    if righe and righe[-1] == '':
        righe.pop()
    piene = [(i, r) for i, r in enumerate(righe, 1) if r.strip()]
    vuote = [i for i, r in enumerate(righe, 1) if not r.strip()]
    if vuote:
        e.avviso(dove, f'righe vuote: {vuote}; i generatori le saltano')

    for i, r in piene:
        if r != r.strip():
            e.errore(dove, f'r. {i}: spazi all inizio o alla fine della riga')
        if '/' in r:
            e.errore(dove, f'r. {i}: contiene una barra: notazione della bozza, non della sorgente')
        # nel richiamo l uguale sta in fondo alla forma vergata, cioe prima della
        # uncinata di chiusura: la si toglie prima di cercare l uguale fuori posto
        nucleo = r[:-1] if r.startswith('<richiamo:') and r.endswith('>') else r
        if re.search(r'=.', nucleo):
            e.errore(dove, f'r. {i}: uguale fuori da fine riga: {r.strip()[-20:]!r}')
        if re.search(r'\*\*|^#{1,6} |`', r):
            e.avviso(dove, f'r. {i}: marcatura markdown')
        if re.search(r'//\s*\(c\.', r):
            e.errore(dove, f'r. {i}: marcatore di carta della bozza dentro la sorgente')

    richiami = [i for i, r in piene if r.startswith('<richiamo:')]
    for i, r in piene:
        if '<richiamo:' in r and not r.startswith('<richiamo:'):
            e.errore(dove, f'r. {i}: il richiamo non e da solo sulla sua riga')
    if len(richiami) > 1:
        e.errore(dove, f'piu di un richiamo: righe {richiami}')
    if richiami:
        if richiami[0] != piene[-1][0]:
            e.errore(dove, f'il richiamo e alla r. {richiami[0]} e non in ultima posizione')
        if not re.fullmatch(r'<richiamo:\s*\S.*>', piene[-1][1]):
            e.errore(dove, f'richiamo malformato: {piene[-1][1]!r}')
    elif not ultima:
        e.avviso(dove, 'nessun richiamo: verifica che la carta non ne porti')
    return len(piene)

# ---------------------------------------------------------------- norma
def struttura(radice, T, e, righe_per_carta):
    p = os.path.join(radice, 'norma', f'{T}-struttura.json')
    if not os.path.exists(p):
        e.errore('norma', f'manca {T}-struttura.json')
        return
    st = json.load(open(p, encoding='utf-8'))
    dove = f'norma/{T}-struttura.json'
    for campo in ('ordine', 'pb', 'blocchi'):
        if campo not in st:
            e.errore(dove, f'manca il campo {campo}')
    ordine = st.get('ordine', [])
    sul_disco = {os.path.basename(x)[:-4] for x in glob.glob(os.path.join(radice, 'carte', T, '*.txt'))}
    for c in ordine:
        if c not in sul_disco:
            e.errore(dove, f'ordine nomina {c}, che non esiste in carte/{T}/')
    for c in sorted(sul_disco - set(ordine)):
        e.errore(dove, f'carte/{T}/{c}.txt non compare in ordine: non verra generato')
    for c in ordine:
        if c not in st.get('pb', {}):
            e.errore(dove, f'{c} non ha una segnatura in pb')
        if c not in st.get('blocchi', {}):
            e.errore(dove, f'{c} non ha blocchi')
            continue
        n = righe_per_carta.get(c, 0)
        for inizio, tipo in st['blocchi'][c].get('blocchi', []):
            if inizio >= n:
                e.errore(dove, f'{c}: blocco {tipo} comincia alla riga {inizio}, '
                               f'ma la carta ha {n} righe')
    segnature = set(st.get('pb', {}).values())
    for d in st.get('divisioni', []):
        if d.get('prima_di') not in segnature:
            e.errore(dove, f'divisione {d.get("tipo")}: prima_di {d.get("prima_di")!r} '
                           f'non e una segnatura di pb')
    for s in st.get('chiudi_prima_di', {}):
        if s not in segnature:
            e.errore(dove, f'chiudi_prima_di: {s!r} non e una segnatura di pb')
    for par in st.get('paragrafi', []):
        c = par.get('carta')
        if c not in ordine:
            e.errore(dove, f'paragrafo {par.get("n")}: carta {c!r} non e in ordine')
        elif par.get('parola', 0) >= righe_per_carta.get(c, 0) * 20:
            e.avviso(dove, f'paragrafo {par.get("n")}: parola {par.get("parola")} '
                           f'sembra fuori dalla carta {c}')
    return st

def lessico(radice, T, e):
    p = os.path.join(radice, 'norma', f'{T}-lessico.json')
    if not os.path.exists(p):
        e.avviso('norma', f'manca {T}-lessico.json: il livello B non si puo generare')
        return
    lex = json.load(open(p, encoding='utf-8'))
    dove = f'norma/{T}-lessico.json'
    for campo in ('abbreviazioni', 'minuscole', 'maiuscole', 'ambigue', 'nomi'):
        if campo not in lex:
            e.errore(dove, f'manca il campo {campo}')
    doppi = set(lex.get('minuscole', [])) & set(lex.get('maiuscole', []))
    if doppi:
        e.errore(dove, f'tipi presenti fra le minuscole e fra le maiuscole: {sorted(doppi)}; '
                       f'un tipo ambiguo va in ambigue')
    for k, v in lex.get('abbreviazioni', {}).items():
        if not v:
            e.errore(dove, f'abbreviazione {k!r} senza soluzione')

# Ogni intestazione dichiara il livello del file che genera. Due intestazioni
# scambiate fra loro passerebbero ogni altro controllo, perche sono entrambe
# ben formate e della stessa lunghezza: il livello e l unico segno che le separa.
LIVELLO_ATTESO = {
    '{T}-teiHeader.xml': ('diplomatica', '<!--CORPO-->'),
    '{T}-teiHeader-B.xml': ('interpretativa', '<!--CORPO-->'),
    '{T}-md-testa.md': ('diplomatica', None),
    '{T}-md-testa-B.md': ('interpretativa', None),
}

def intestazioni(radice, T, e):
    for modello, (livello, segnaposto) in LIVELLO_ATTESO.items():
        nome = modello.format(T=T)
        p = os.path.join(radice, 'norma', nome)
        if not os.path.exists(p):
            e.avviso('norma', f'manca {nome}')
            continue
        t = open(p, encoding='utf-8').read()
        dove = f'norma/{nome}'
        if segnaposto and t.count(segnaposto) != 1:
            e.errore(dove, f'il segnaposto {segnaposto} manca o e ripetuto')
        altro = 'interpretativa' if livello == 'diplomatica' else 'diplomatica'
        testa = t[:400].lower()
        if altro in testa and livello not in testa:
            e.errore(dove, f'dichiara il livello {altro} ma e l intestazione del livello '
                           f'{livello}: due intestazioni scambiate')
        elif livello not in testa:
            e.avviso(dove, f'non dichiara in apertura il livello {livello}')

REGIME = ('id', 'data', 'decisione', 'motivazione')

def decisioni(radice, T, e, ordine):
    """decisioni/<T>/<carta>.json: una decisione o una lista. Nota genetica (riga,
    dopo_parola, nota) o decisione di lettura (riga, parola, forma, reg).
    decisioni/<T>/regime.json: le decisioni che valgono per tutto il testimone."""
    for p in sorted(glob.glob(os.path.join(radice, 'decisioni', T, '*.json'))):
        nome = os.path.basename(p)[:-5]
        dove = f'decisioni/{T}/{nome}.json'
        voci = json.load(open(p, encoding='utf-8'))
        voci = voci if isinstance(voci, list) else [voci]
        if nome == 'regime':
            visti = set()
            for d in voci:
                mancano = [c for c in REGIME if not d.get(c)]
                if mancano:
                    e.errore(dove, f'decisione di regime senza i campi {", ".join(mancano)}')
                if d.get('id') in visti:
                    e.errore(dove, f'identificativo ripetuto: {d.get("id")}')
                if 'vale_da' in d and d['vale_da'] not in ordine:
                    e.errore(dove, f'{d.get("id")}: vale_da {d["vale_da"]!r} non e una carta in ordine')
                if 'sigla' in d and not (isinstance(d['sigla'], list)
                                         and all(isinstance(x, str) and x for x in d['sigla'])):
                    e.errore(dove, f'{d.get("id")}: sigla deve essere una lista di forme')
                if ('sigla' in d) != ('vale_da' in d):
                    e.errore(dove, f'{d.get("id")}: sigla e vale_da vanno insieme')
                visti.add(d.get('id'))
            continue
        if nome not in ordine:
            e.errore(dove, f'{nome} non e una carta in ordine')
        f = os.path.join(radice, 'carte', T, f'{nome}.txt')
        righe = open(f, encoding='utf-8').read().split('\n') if os.path.exists(f) else []
        ancore = set()
        for d in voci:
            if 'reg' not in d:                         # nota genetica
                for campo in ('riga', 'dopo_parola'):
                    if campo not in d:
                        e.errore(dove, f'manca il campo {campo}')
                continue
            mancano = [c for c in ('riga', 'parola', 'forma', 'reg') if c not in d]
            if mancano:                                # decisione di lettura
                e.errore(dove, f'decisione di lettura senza i campi {", ".join(mancano)}')
                continue
            if len(d['reg'].split()) != 1 or '=' in d['reg']:
                e.errore(dove, f'la lezione {d["reg"]!r} non e una parola sola')
            if (d['riga'], d['parola']) in ancore:
                e.errore(dove, f'riga {d["riga"]}, parola {d["parola"]}: due decisioni sullo stesso luogo')
            ancore.add((d['riga'], d['parola']))
            i, k = d['riga'] - 1, d['parola'] - 1
            pz = righe[i].split() if 0 <= i < len(righe) else []
            trovata = pz[k] if 0 <= k < len(pz) else None
            if trovata != d['forma']:
                e.errore(dove, f'riga {d["riga"]}, parola {d["parola"]}: attesa {d["forma"]!r}, '
                               f'trovata {trovata!r}')

# ---------------------------------------------------------------- livello B
NON_DELEGABILE = re.compile(r'NON\s+DELEGABILE')

def motore(radice):
    sp = importlib.util.spec_from_file_location('nz', os.path.join(radice, 'scripts', 'normalizza.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

def marcatori_B(testo):
    """Le carte che il B validato dichiara, nell ordine: (frontespizio) e (c. Nr)."""
    return [m.group(1) or m.group(2) for m in
            re.finditer(r'\*\*\((frontespizio)\)\*\*|/ \*\*\(c\. (\d+[rv])\)\*\*', testo)]

def livello_B(radice, T, e, st):
    """Il B validato e la sorgente da cui il lessico impara: va controllato come una sorgente.

    Copre tutte le carte di `ordine` e nell ordine; non porta casi NON DELEGABILE
    non sciolti; il motore, con le decisioni di lettura, lo riproduce parola per
    parola e segno per segno. Le passate lasciate
    nella cartella senza provenienza sono segnalate.
    """
    cartella = os.path.join(radice, 'carte', T, 'livello-B')
    dove_c = f'carte/{T}/livello-B'
    if not os.path.isdir(cartella):
        e.avviso(dove_c, 'cartella assente: il livello B validato non e controllato')
        return
    validati = sorted(glob.glob(os.path.join(cartella, 'B-validato*.md')))
    if not validati:
        e.errore(dove_c, 'nessun B validato (B-validato*.md): il lessico non ha sorgente')
        return
    if len(validati) > 1:
        e.errore(dove_c, 'piu di un B validato: ' + ', '.join(os.path.basename(v) for v in validati))
        return
    p = validati[0]
    dove = f'{dove_c}/{os.path.basename(p)}'
    testo = open(p, encoding='utf-8').read()

    ordine, pb = st.get('ordine', []), st.get('pb', {})
    attese = [pb.get(c, c) for c in ordine]
    trovate = marcatori_B(testo)
    for c, s in zip(ordine, attese):
        if s not in trovate:
            e.errore(dove, f'manca la carta {c} ({s}): il B validato non copre tutto ordine')
    for s in trovate:
        if s not in attese:
            e.errore(dove, f'marcatore ({s}) che non corrisponde a nessuna carta di ordine')
    doppie = sorted({s for s in trovate if trovate.count(s) > 1})
    if doppie:
        e.errore(dove, f'carte dichiarate piu volte: {doppie}')
    elif set(trovate) == set(attese) and trovate != attese:
        e.errore(dove, 'le carte non sono nell ordine di ordine')

    for i, r in enumerate(testo.split('\n'), 1):
        if NON_DELEGABILE.search(r):
            e.errore(dove, f'r. {i}: caso NON DELEGABILE non sciolto')

    # le passate cieche hanno provenienza quando una bozza identica, byte per byte,
    # e registrata in bozze/<T>/livello-B/; la collazionata e un prodotto di lavoro
    # dell editore, non una passata, e non ne richiede
    registrate = set()
    for j in glob.glob(os.path.join(radice, 'bozze', T, 'livello-B', '**', '*.json'), recursive=True):
        registrate.add(json.load(open(j, encoding='utf-8')).get('sha256'))
    for t in sorted(glob.glob(os.path.join(cartella, '*.txt'))):
        if os.path.basename(t).startswith('collazionata'):
            continue
        sha = hashlib.sha256(open(t, encoding='utf-8').read().encode('utf-8')).hexdigest()
        if sha not in registrate:
            e.avviso(f'{dove_c}/{os.path.basename(t)}', 'passata senza provenienza: '
                     'registrala con registra_bozza.py --livello B')

    if not os.path.exists(os.path.join(radice, 'norma', f'{T}-lessico.json')):
        return
    if set(trovate) != set(attese):
        e.avviso(dove, 'confronto col motore non eseguito: la copertura e incompleta')
        return
    try:
        _, atteso, uguali, residuo, _, ciechi = motore(radice).confronta_validato(T, radice, p)
    except SystemExit as x:
        e.errore(dove, f'il motore non si avvia: {x}')
        return
    # l edizione deve coincidere con il testo convalidato parola per parola e
    # segno per segno: ogni luogo che la norma non decide e una decisione di
    # lettura in decisioni/<T>/, e una differenza qui ferma la generazione
    cieco = {(o, r) for o, r, _ in ciechi}
    for o, r in residuo:
        if (o, r) in cieco:
            e.errore(dove, f'errore cieco del motore: reso {o!r}, atteso {r!r}')
        else:
            e.errore(dove, f'il motore diverge dal testo convalidato: reso {o!r}, '
                     f'atteso {r!r}: registra una decisione di lettura')

def main():
    ap = argparse.ArgumentParser(description='controlla le sorgenti prima dei generatori')
    ap.add_argument('testimone')
    ap.add_argument('--radice', default='.')
    ar = ap.parse_args()
    e = Esito()

    file = sorted(glob.glob(os.path.join(ar.radice, 'carte', ar.testimone, '*.txt')))
    if not file:
        sys.exit(f'nessuna carta in carte/{ar.testimone}/')
    righe_per_carta = {}
    for i, p in enumerate(file):
        n = carta(p, e, i == len(file) - 1)
        righe_per_carta[os.path.basename(p)[:-4]] = n or 0

    st = struttura(ar.radice, ar.testimone, e, righe_per_carta) or {}
    lessico(ar.radice, ar.testimone, e)
    intestazioni(ar.radice, ar.testimone, e)
    decisioni(ar.radice, ar.testimone, e, st.get('ordine', []))
    livello_B(ar.radice, ar.testimone, e, st)

    for dove, che in e.avvisi:
        print(f'  avviso · {dove}: {che}')
    for dove, che in e.errori:
        print(f'  ERRORE · {dove}: {che}', file=sys.stderr)
    print(f'{len(file)} carte, {sum(righe_per_carta.values())} righe · '
          f'{len(e.errori)} errori, {len(e.avvisi)} avvisi')
    sys.exit(1 if e.errori else 0)

if __name__ == '__main__':
    main()
