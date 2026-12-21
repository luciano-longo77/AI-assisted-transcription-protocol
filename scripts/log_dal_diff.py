#!/usr/bin/env python3
"""Ricava le righe di log dal confronto fra le bozze registrate e la sorgente validata.

Il log smette di essere compilato e diventa prodotto: ogni scostamento fra cio
che la fonte ha scritto e cio che l'editore ha accolto e una riga, con il suo
luogo. All'editore restano i tre campi che nessun confronto puo dedurre, la
norma che emerge, l'esito nella finestra, e la conferma della classe.

  python3 scripts/log_dal_diff.py A31 014 --scrivi log/A31/img014.csv
  python3 scripts/log_dal_diff.py A31 lotto-2 --livello B --da 22 --scrivi log/A31/B-lotto-2.csv

Al livello B le passate sono registrate per tratto in bozze/<T>/livello-B/<tratto>/
e il riferimento e il B validato, carte/<T>/livello-B/B-validato*.md, letto sulle
facciate della provenienza. Il B non ha righe: LUOGO da la carta e la posizione
della parola nella carta del riferimento (c. 6r, p. 37). I segnali
⟦NON DELEGABILE⟧ delle passate non sono testo e cadono prima del confronto.

I campi sono i quattordici di schema/data-dictionary.md.
"""
import argparse, csv, difflib, glob, json, os, re, sys, unicodedata

CAMPI = ['ID_ERRORE', 'LIVELLO', 'TESTIMONE', 'SEGMENTO', 'LUOGO', 'N_INTERVENTI',
         'TIPO_ERRORE', 'FORMA_AI', 'CORREZIONE_UMANA', 'AZIONE_UMANA',
         'DECISIONE_EDITORIALE', 'ESITO', 'MODELLO', 'NOTE']
PUNT = '.,;:!?«»"()[]'

def nudo(p):
    return p.strip(PUNT + "'’")

def senza_accenti(p):
    return ''.join(c for c in unicodedata.normalize('NFD', p) if not unicodedata.combining(c))

# ---------------------------------------------------------------- sorgente
def righe_validate(radice, testimone, facciata):
    """Le righe della carta validata, richiamo compreso: LUOGO le conta cosi."""
    p = os.path.join(radice, 'carte', testimone, f'{facciata}.txt')
    return [r.rstrip('\n').strip() for r in open(p, encoding='utf-8') if r.strip()]

def token_validati(radice, testimone, facciate):
    """[(parola, carta, riga)] con la riga in cui la parola comincia."""
    fuori = []
    for f in facciate:
        sospeso, riga_sospesa = '', 0
        for i, r in enumerate(righe_validate(radice, testimone, f), 1):
            if r.startswith('<richiamo:'):
                # la parola spezzata a fine carta precede il richiamo, come sulla carta
                if sospeso:
                    fuori.append((sospeso, f, riga_sospesa))
                    sospeso = ''
                fuori.append((compatta_richiamo(r), f, i))
                continue
            pezzi = r.split()
            if not pezzi:
                continue
            if sospeso:
                pezzi[0] = sospeso + pezzi[0]
                sospeso = ''
            else:
                riga_sospesa = i
            if r.endswith('='):
                sospeso = pezzi[-1].rstrip('=')
                pezzi = pezzi[:-1]
            for k, w in enumerate(pezzi):
                fuori.append((w, f, riga_sospesa if k == 0 else i))
            if not sospeso:
                riga_sospesa = i
        if sospeso:
            fuori.append((sospeso, f, riga_sospesa))
    return fuori

# ---------------------------------------------------------------- bozza
def compatta_richiamo(t):
    """Il richiamo e un token solo da tutte e due le parti, altrimenti sembra diverso."""
    return re.sub(r'<richiamo:\s*([^>]*?)\s*>', lambda m: '<richiamo:' + m.group(1) + '>', t)


def token_bozza(testo):
    """Dalla notazione del Prompt A al flusso di parole: =/ ricompone, / e // cadono."""
    t = compatta_richiamo(testo)
    t = re.sub(r'//\s*\(c\.\s*[^)]*\)', ' ', t)
    t = re.sub(r'\s*=\s*/\s*', '=', t)          # parola spezzata: si ricompone
    t = re.sub(r'(?<=\w)=(?=\w)', '', t)
    t = re.sub(r'(<richiamo:[^>]*>)', r' \1 ', t)  # il richiamo e un token a se
    t = t.replace('/', ' ')
    # a fine carta la parola spezzata resta con l'uguale e senza seguito: e la
    # stessa parola che la sorgente registra senza segno
    return [w[:-1] if w.endswith('=') and len(w) > 1 and not w.startswith('<richiamo:') else w
            for w in t.split()]

# ---------------------------------------------------------------- livello B
MARCA_B = re.compile(r'\*\*\(frontespizio\)\*\*|/ \*\*\(c\. (\d+[rv])\)\*\*')

def carta_da_pb(n):
    return n if n == 'frontespizio' else f'{int(n[:-1]):03d}{n[-1]}'

def pulisci_B(t):
    t = re.sub(r'⟦[^⟧]*⟧', ' ', t)
    t = re.sub(r'^\*\*\d+\.\*\* ?', '', t, flags=re.M).replace('*', '')
    return re.sub(r'\s+([,;:.!?])', r'\1', ' '.join(t.split()))

def token_B_validato(percorso, facciate):
    """[(parola, carta, posizione nella carta)] del B validato, sulle facciate date."""
    testo = open(percorso, encoding='utf-8').read()
    if '## Testo' in testo:
        testo = testo.split('## Testo', 1)[1].split('\n', 1)[1]
    pezzi, fuori = [], []
    ultimo, carta = 0, None
    for m in MARCA_B.finditer(testo):
        pezzi.append((carta, testo[ultimo:m.start()]))
        carta = carta_da_pb(m.group(1) or 'frontespizio')
        ultimo = m.end()
    pezzi.append((carta, testo[ultimo:]))
    for carta, t in pezzi:
        if carta in facciate:
            fuori += [(w, carta, k) for k, w in enumerate(pulisci_B(t).split(), 1)]
    return fuori

def token_bozza_B(testo):
    """Dalla notazione del Prompt B al flusso di parole: / (c. Nr) e i segnali cadono."""
    return pulisci_B(re.sub(r'/\s*\(c\.\s*[^)]*\)', ' ', testo)).split()

def classe_B(forma, accolta):
    """Le classi del livello A, con la direzione della normalizzazione: al livello B
    u/v, h etimologica e -tio/-zio si normalizzano, e il torto puo stare dai due lati.
    Un segno spostato fra due parole e punteggiatura (N9), anche quando si porta
    dietro la maiuscola che ne segue (N9+N8)."""
    spoglia = lambda t: re.sub(r'[^\w\s]', '', t).split()
    if forma.strip() and accolta.strip() and forma != accolta \
            and [w.lower() for w in spoglia(forma)] == [w.lower() for w in spoglia(accolta)] \
            and len(forma.split()) == len(accolta.split()) > 1:
        return 'punteggiatura_errata', 'normalizzazione'
    tipo, azione = classe(forma, accolta)
    if tipo == 'normalizzazione_indebita':
        fa, fb = senza_accenti(nudo(forma)).lower(), senza_accenti(nudo(accolta)).lower()
        moderna = fb.count('v') > fa.count('v') or fb.count('h') < fa.count('h') \
            or fb.count('zi') > fa.count('zi')
        return ('normalizzazione_mancata', 'normalizzazione') if moderna \
            else ('normalizzazione_indebita', 'conservazione')
    if tipo in ('accentazione_errata', 'maiuscola_minuscola_errata', 'punteggiatura_errata',
                'unione_separazione_errata'):
        return tipo, 'normalizzazione'
    return tipo, azione

def luogo_B(validati, i):
    _, carta, k = validati[min(i, len(validati) - 1)]
    return f'c. {carta.lstrip("0")}, p. {k}'

# ---------------------------------------------------------------- classi
def classe(forma, accolta):
    a, b = nudo(forma), nudo(accolta)
    if not forma.strip():
        return 'omissione_testo', 'correzione'
    if not accolta.strip():
        return 'duplicazione_testo', 'correzione'
    na, nb = len(forma.split()), len(accolta.split())
    if na != nb:
        unite = re.sub(r'\s+', '', senza_accenti(a).lower()) == \
            re.sub(r'\s+', '', senza_accenti(b).lower())
        if unite and abs(na - nb) == 1:
            return 'unione_separazione_errata', 'correzione'
        return ('omissione_testo' if nb > na else 'duplicazione_testo'), 'correzione'
    if a == b and forma != accolta:
        return 'punteggiatura_errata', 'correzione'
    if a.lower() == b.lower():
        return 'maiuscola_minuscola_errata', 'correzione'
    if senza_accenti(a).lower() == senza_accenti(b).lower():
        return 'accentazione_errata', 'correzione'
    if re.search(r'[()]', forma):
        return 'scioglimento_abbreviazione_errato', 'scioglimento'
    if re.search(r'[()]', accolta):
        return 'scioglimento_abbreviazione_mancato', 'scioglimento'   # dal lotto 2 la contrazione si scioglie
    sa, sb = senza_accenti(a).lower(), senza_accenti(b).lower()
    if sa.replace('v', 'u') == sb.replace('v', 'u') or sa.replace('h', '') == sb.replace('h', '') \
            or re.sub(r'ti(?=[oa])', 'zi', sa) == re.sub(r'ti(?=[oa])', 'zi', sb):
        return 'normalizzazione_indebita', 'conservazione'   # R8: al livello A non si normalizza
    if abs(len(sa) - len(sb)) <= 1 and sum(x != y for x, y in zip(sa, sb)) <= 1:
        return 'confusione_grafica', 'correzione'
    return 'grafia_errata', 'correzione'

# ---------------------------------------------------------------- confronto
def scostamenti(bozza, validati):
    """[(indice_validato, forma_ai, forma_accolta)] per ogni tratto che diverge."""
    b = bozza
    v = [w for w, _, _ in validati]
    fuori = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, b, v, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        fuori.append((j1 if j2 > j1 else max(j1 - 1, 0),
                      ' '.join(b[i1:i2]), ' '.join(v[j1:j2])))
    return fuori

def segmento(facciate):
    return 'cc. ' + '-'.join(f.lstrip('0') for f in facciate) if len(facciate) > 1 \
        else 'c. ' + facciate[0].lstrip('0')

def luogo(validati, i):
    _, carta, riga = validati[min(i, len(validati) - 1)]
    return f'c. {carta.lstrip("0")}, r. {riga}'

def main():
    ap = argparse.ArgumentParser(description='il log dal confronto fra bozze e sorgente')
    ap.add_argument('testimone')
    ap.add_argument('immagine', help='unita (014) al livello A, tratto (lotto-2) al livello B')
    ap.add_argument('--livello', choices=['A', 'B'], default='A')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--segnatura', default='', help='segnatura per il campo TESTIMONE')
    ap.add_argument('--da', type=int, default=1, help='primo numero di ID_ERRORE')
    ap.add_argument('--scrivi')
    ar = ap.parse_args()

    B = ar.livello == 'B'
    cartella = os.path.join(ar.radice, 'bozze', ar.testimone,
                            *(('livello-B', ar.immagine) if B else (f'img{ar.immagine}',)))
    metadati = sorted(glob.glob(os.path.join(cartella, '*.json')))
    if not metadati:
        sys.exit(f'nessuna bozza registrata in {cartella}')
    if B:
        validato = glob.glob(os.path.join(ar.radice, 'carte', ar.testimone, 'livello-B', 'B-validato*.md'))
        if len(validato) != 1:
            sys.exit('serve un solo B validato in carte/<T>/livello-B/')

    righe, per_luogo = [], {}
    n = ar.da
    facciate = []
    for m in metadati:
        meta = json.load(open(m, encoding='utf-8'))
        facciate = meta['facciate'] or facciate
        testo = open(m[:-5] + '.txt', encoding='utf-8').read()
        if B:
            validati = token_B_validato(validato[0], facciate)
            bozza, dove, cl = token_bozza_B(testo), luogo_B, classe_B
            seg = segmento([facciate[0], facciate[-1]])
        else:
            validati = token_validati(ar.radice, ar.testimone, facciate)
            bozza, dove, cl = token_bozza(testo), luogo, classe
            seg = segmento(facciate)
        fonte = f"{meta['fonte']}-{meta['passata']}"
        for i, forma, accolta in scostamenti(bozza, validati):
            tipo, azione = cl(forma, accolta)
            chiave = (dove(validati, i), tipo, accolta)
            per_luogo.setdefault(chiave, []).append(fonte)
            righe.append({
                'ID_ERRORE': '', 'LIVELLO': ar.livello,
                'TESTIMONE': ar.segnatura or ar.testimone,
                'SEGMENTO': seg,
                'LUOGO': dove(validati, i), 'N_INTERVENTI': 1,
                'TIPO_ERRORE': tipo, 'FORMA_AI': forma, 'CORREZIONE_UMANA': accolta,
                'AZIONE_UMANA': azione, 'DECISIONE_EDITORIALE': '', 'ESITO': '',
                'MODELLO': meta['fonte'].capitalize(),
                'NOTE': f"classe proposta dal confronto; {meta['modello']}, passata {meta['passata']}",
                '_chiave': chiave, '_fonte': fonte,
            })

    for r in righe:
        chiave, mia = r.pop('_chiave'), r.pop('_fonte')
        altre = [f for f in per_luogo[chiave] if f != mia]
        if altre:
            r['NOTE'] += f"; stesso punto anche in {', '.join(sorted(set(altre)))}"
        r['ID_ERRORE'] = f'{ar.livello}-{n:03d}'
        n += 1
    righe = [{k: r[k] for k in CAMPI} for r in righe]

    distinti = len(per_luogo)
    print(f'{len(righe)} eventi su {len(metadati)} bozze · {distinti} punti distinti '
          f'· {len(righe) - distinti} ripetizioni fra fonti', file=sys.stderr)
    for cl in sorted({r['TIPO_ERRORE'] for r in righe}):
        print(f"  {cl}: {sum(1 for r in righe if r['TIPO_ERRORE'] == cl)}", file=sys.stderr)

    if ar.scrivi:
        dest = os.path.join(ar.radice, ar.scrivi)
        os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
        uscita = open(dest, 'w', encoding='utf-8', newline='')
    else:
        uscita = sys.stdout
    w = csv.DictWriter(uscita, fieldnames=CAMPI, lineterminator='\n')
    w.writeheader()
    w.writerows(righe)
    if ar.scrivi:
        uscita.close()
        print(f'scritto {ar.scrivi}', file=sys.stderr)

if __name__ == '__main__':
    main()
