#!/usr/bin/env python3
"""La convalida umana del log prodotto dal confronto: un foglio per punto distinto.

  prepara   python3 scripts/convalida.py prepara A31 lotto-2
  applica   python3 scripts/convalida.py applica A31 lotto-2
  verifica  python3 scripts/convalida.py verifica A31 lotto-2

log_dal_diff.py scrive una riga per scostamento e propone la classe; all'editore
restano la conferma della classe, la decisione editoriale dove c'e una ragione, e
il caso non delegabile. Gli eventi ripetuti fra le fonti condividono il punto
(LUOGO, TIPO_ERRORE, CORREZIONE_UMANA, la stessa chiave con cui metriche.py
deduplica), e si convalidano una volta sola.

La convalida si fa per eccezioni. prepara precompila ogni punto con la classe
proposta e NON_DELEGABILE = no, e mette in testa, evidenziati, i punti che l'editore
verifica uno per uno (MODALITA «verificato dall'editore»):
  1. i casi dubbi, cioè omissioni e duplicazioni in cui la forma c'è;
  2. tutti i punti delle classi interpretative (INTERPRETATIVE);
  3. un campione casuale di --campione punti fra le classi meccaniche
     (MECCANICHE), estratto con il seme --seme, dichiarato nel foglio METODO.
Gli altri punti delle classi meccaniche sono «accettato in blocco». Una classe che
non sta in nessuno dei due elenchi va fra i punti da verificare.

prepara  scrive log/<T>/convalida-<lotto>.xlsx dai csv del lotto, log/<T>/*.csv:
         una riga per punto, i punti da verificare in testa, i tre campi
         CLASSE_CONFERMATA, DECISIONE_EDITORIALE e NON_DELEGABILE modificabili con
         AZIONE_UMANA. Non sovrascrive un foglio esistente senza --forza.
applica  riporta le scelte nei csv, riga per riga attraverso ID_ERRORE, e la
         modalità nella nota. Si ferma, senza scrivere niente, se un punto è senza
         conferma o senza modalità, se una classe o un'azione non sono nel
         vocabolario di data/LISTE.csv, se il foglio non copre esattamente gli ID
         dei csv, o se un punto accettato in blocco porta una scelta diversa dal
         precompilato (classe corretta o non delegabile): quel punto è stato
         verificato, e la modalità lo deve dire.
verifica controlla che i csv portino già le scelte del foglio.

Con --livello B lavora sulle sole righe B del log (log/<T>/B-<lotto>.csv) e sul
foglio convalida-<lotto>-B.xlsx; le righe dell'altro livello non si toccano. Al
livello B il riferimento è un testo ancora da validare: un punto in cui Claude e
Gemini concordano contro di esso è un caso dubbio, e va in testa.

ESITO: l'editore scrive solo non_delegabile; ricorrente e stabilizzato li assegna
il verdetto M4 alla misura del lotto (metriche.py --esito), e applica li lascia
come sono: rilanciato dopo la misura, non li cancella.

Il foglio è un .xlsx e non un csv: metriche.py legge come log ogni csv di
log/<T>/ che abbia la colonna LIVELLO.
"""
import argparse, csv, glob, os, random, re, sys

COLONNE = ['PUNTO', 'MODALITA', 'MOTIVO', 'SEGMENTO', 'LUOGO', 'CORREZIONE_UMANA', 'FORME_AI', 'FONTI',
           'N_EVENTI', 'ID_ERRORE', 'CLASSE_PROPOSTA', 'AZIONE_UMANA',
           'CLASSE_CONFERMATA', 'DECISIONE_EDITORIALE', 'NON_DELEGABILE']
DA_COMPILARE = ('CLASSE_CONFERMATA', 'DECISIONE_EDITORIALE', 'NON_DELEGABILE')
SI, NO = 'sì', 'no'
VERIFICATO, BLOCCO = "verificato dall'editore", 'accettato in blocco'
INTERPRETATIVE = ('omissione_testo', 'duplicazione_testo', 'scioglimento_abbreviazione_errato',
                  'scioglimento_abbreviazione_mancato', 'grafia_errata')
MECCANICHE = ('accentazione_errata', 'punteggiatura_errata', 'maiuscola_minuscola_errata',
              'confusione_grafica', 'unione_separazione_errata')
SEME, CAMPIONE = 20261221, 10

# ---------------------------------------------------------------- dati
def file_lotto(radice, T):
    """I csv del lotto in misura: gli stessi che legge metriche.py, non storico/."""
    fuori = []
    for p in sorted(glob.glob(os.path.join(radice, 'log', T, '*.csv'))):
        with open(p, encoding='utf-8', newline='') as f:
            if 'LIVELLO' in (csv.DictReader(f).fieldnames or []):
                fuori.append(p)
    return fuori

def leggi(p):
    with open(p, encoding='utf-8', newline='') as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)

def scrivi_csv(p, campi, righe):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi, lineterminator='\n')
        w.writeheader()
        w.writerows(righe)

def vocabolario(radice):
    p = os.path.join(radice, 'data', 'LISTE.csv')
    with open(p, encoding='utf-8-sig', newline='') as f:
        r = list(csv.DictReader(f))
    return ({x['TIPO_ERRORE'] for x in r if x['TIPO_ERRORE']},
            {x['AZIONE_UMANA'] for x in r if x['AZIONE_UMANA']})

def dubbio(tipo, correzione, forme, livello='A', modelli=()):
    """Le proposte che il confronto fa per un criterio troppo grosso e, al livello B,
    i punti in cui due modelli diversi concordano contro un riferimento non validato."""
    if tipo in ('omissione_testo', 'duplicazione_testo') and correzione.strip() \
            and any(f.strip() for f in forme):
        return ('classe proposta perché cambia il numero delle parole, ma la forma c\'è: '
                'elisione, separazione o grafia, da decidere')
    if livello == 'B' and {'Claude', 'Gemini'} <= set(modelli):
        return ('Claude e Gemini concordano contro il testo B di riferimento, che non è ancora '
                'validato: da decidere sul diplomatico prima della classe')
    return ''

def nome_foglio(lotto, livello='A'):
    return f'convalida-{lotto}.xlsx' if livello == 'A' else f'convalida-{lotto}-{livello}.xlsx'

def fonte(r):
    """Claude-1, Gemini-2, Primaria: il modello e la passata, dalla nota di log_dal_diff."""
    m = re.search(r'passata (\d+)', r['NOTE'])
    return r['MODELLO'] if r['MODELLO'] == 'Primaria' or not m else f"{r['MODELLO']}-{m.group(1)}"

def punti(radice, T, livello='A'):
    """{(LUOGO, TIPO_ERRORE, CORREZIONE_UMANA): [(file, riga), ...]} nell'ordine dei file,
    per le sole righe del livello dato."""
    out = {}
    for p in file_lotto(radice, T):
        _, righe = leggi(p)
        for r in righe:
            if r['LIVELLO'] != livello:
                continue
            k = (r['LUOGO'], r['TIPO_ERRORE'], r['CORREZIONE_UMANA'])
            out.setdefault(k, []).append((os.path.basename(p), r))
    return out

# ---------------------------------------------------------------- prepara
def prepara(ar):
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    livello = getattr(ar, 'livello', 'A')
    dest = os.path.join(ar.radice, 'log', ar.testimone, nome_foglio(ar.lotto, livello))
    if os.path.exists(dest) and not ar.forza:
        sys.exit(f'{dest} esiste: contiene le scelte dell\'editore e non si sovrascrive '
                 f'(--forza per rifarlo dal log)')
    tipi, azioni = vocabolario(ar.radice)
    P = punti(ar.radice, ar.testimone, livello)
    if not P:
        sys.exit(f'nessuna riga del livello {livello} nei csv di log/{ar.testimone}/')

    righe = []
    for (luogo, tipo, corr), ev in P.items():
        forme = [r['FORMA_AI'] for _, r in ev]
        viste = []
        for f in forme:
            if f not in viste:
                viste.append(f)
        fonti = sorted({fonte(r) for _, r in ev})
        azione = ev[0][1]['AZIONE_UMANA']
        righe.append({
            'DUBBIO': dubbio(tipo, corr, forme, livello, [r['MODELLO'] for _, r in ev]),
            'SEGMENTO': ev[0][1]['SEGMENTO'],
            'LUOGO': luogo, 'CORREZIONE_UMANA': corr, 'FORME_AI': ' | '.join(viste),
            'FONTI': ', '.join(fonti), 'N_EVENTI': len(ev),
            'ID_ERRORE': ' '.join(r['ID_ERRORE'] for _, r in ev),
            'CLASSE_PROPOSTA': tipo, 'AZIONE_UMANA': azione,
            'CLASSE_CONFERMATA': tipo, 'DECISIONE_EDITORIALE': '', 'NON_DELEGABILE': NO})
    righe = per_eccezioni(righe, ar.seme, ar.campione)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'CONVALIDA'
    ws.append(COLONNE)
    for r in righe:
        ws.append([r[c] for c in COLONNE])
    grassetto, giallo, verde = Font(bold=True), PatternFill('solid', fgColor='FFF2CC'), \
        PatternFill('solid', fgColor='E2EFDA')
    for c in ws[1]:
        c.font = grassetto
        if c.value in DA_COMPILARE or c.value in ('AZIONE_UMANA', 'MODALITA'):
            c.fill = verde
    arancio = PatternFill('solid', fgColor='F8CBAD')
    for riga, r in zip(ws.iter_rows(min_row=2), righe):
        if r['MODALITA'] == VERIFICATO:
            for c in riga:
                c.fill = arancio if r['DUBBIO'] else giallo
    larghezze = {'PUNTO': 8, 'MODALITA': 22, 'MOTIVO': 40, 'SEGMENTO': 12, 'LUOGO': 16, 'CORREZIONE_UMANA': 28,
                 'FORME_AI': 36, 'FONTI': 22, 'N_EVENTI': 9, 'ID_ERRORE': 24,
                 'CLASSE_PROPOSTA': 30, 'AZIONE_UMANA': 16, 'CLASSE_CONFERMATA': 30,
                 'DECISIONE_EDITORIALE': 40, 'NON_DELEGABILE': 15}
    for i, c in enumerate(COLONNE, 1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = larghezze[c]
    for riga in ws.iter_rows(min_row=2):
        for c in riga:
            c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'B2'

    # i vocabolari in un foglio a parte, e le colonne da compilare legate a quelli
    lv = wb.create_sheet('VOCABOLARI')
    lv.append(['TIPO_ERRORE', 'AZIONE_UMANA', 'NON_DELEGABILE', 'MODALITA'])
    t, a = sorted(tipi), sorted(azioni)
    for i in range(max(len(t), len(a), 2)):
        lv.append([t[i] if i < len(t) else None, a[i] if i < len(a) else None,
                   [SI, NO][i] if i < 2 else None, [VERIFICATO, BLOCCO][i] if i < 2 else None])
    n = len(righe) + 1
    for col, rif in (('CLASSE_CONFERMATA', f'VOCABOLARI!$A$2:$A${len(t) + 1}'),
                     ('AZIONE_UMANA', f'VOCABOLARI!$B$2:$B${len(a) + 1}'),
                     ('NON_DELEGABILE', 'VOCABOLARI!$C$2:$C$3'),
                     ('MODALITA', 'VOCABOLARI!$D$2:$D$3')):
        lettera = openpyxl.utils.get_column_letter(COLONNE.index(col) + 1)
        dv = DataValidation(type='list', formula1=f'={rif}', allow_blank=True)
        dv.add(f'{lettera}2:{lettera}{n}')
        ws.add_data_validation(dv)

    # il metodo, con il seme, nel foglio stesso
    conta = lambda f: sum(1 for r in righe if f(r))
    gruppi = [('casi dubbi', conta(lambda r: r['DUBBIO'])),
              ('classi interpretative', conta(lambda r: not r['DUBBIO'] and r['MODALITA'] == VERIFICATO
                                              and r['CLASSE_PROPOSTA'] not in MECCANICHE)),
              ('campione delle classi meccaniche', conta(lambda r: not r['DUBBIO'] and r['MODALITA'] == VERIFICATO
                                                         and r['CLASSE_PROPOSTA'] in MECCANICHE)),
              ('accettati in blocco', conta(lambda r: r['MODALITA'] == BLOCCO))]
    me = wb.create_sheet('METODO')
    for riga in (['convalida per eccezioni'], [],
                 ['seme del campione', ar.seme], ['punti del campione', ar.campione],
                 ['estrazione', 'random.Random(seme).sample sui punti delle classi meccaniche '
                                'non dubbi, nell\'ordine del log'],
                 ['classi interpretative', ', '.join(INTERPRETATIVE)],
                 ['classi meccaniche', ', '.join(MECCANICHE)], [],
                 ['gruppo', 'punti'], *[[g, k] for g, k in gruppi],
                 ['da verificare in tutto', conta(lambda r: r['MODALITA'] == VERIFICATO)],
                 ['punti in tutto', len(righe)]):
        me.append(riga)
    me.column_dimensions['A'].width = 34
    me.column_dimensions['B'].width = 90

    wb.save(dest)
    print(f'scritto {os.path.relpath(dest, ar.radice)}: {len(righe)} punti, '
          f'{sum(r["N_EVENTI"] for r in righe)} eventi; seme {ar.seme}')
    for g, k in gruppi:
        print(f'  {g}: {k}')
    print(f'  da verificare in tutto: {conta(lambda r: r["MODALITA"] == VERIFICATO)}')

def per_eccezioni(righe, seme, campione):
    """Ordina e marca i punti: dubbi, interpretativi, campione, poi il blocco."""
    dubbi = [r for r in righe if r['DUBBIO']]
    interp = [r for r in righe if not r['DUBBIO'] and r['CLASSE_PROPOSTA'] not in MECCANICHE]
    mecc = [r for r in righe if not r['DUBBIO'] and r['CLASSE_PROPOSTA'] in MECCANICHE]
    scelti = set(random.Random(seme).sample(range(len(mecc)), min(campione, len(mecc))))
    camp = [r for i, r in enumerate(mecc) if i in scelti]
    blocco = [r for i, r in enumerate(mecc) if i not in scelti]
    for r in dubbi:
        r['MOTIVO'] = 'caso dubbio: ' + r['DUBBIO']
    for r in interp:
        r['MOTIVO'] = ('classe interpretativa' if r['CLASSE_PROPOSTA'] in INTERPRETATIVE
                       else 'classe fuori dagli elenchi delle meccaniche e delle interpretative')
    for r in camp:
        r['MOTIVO'] = f'campione casuale delle classi meccaniche (seme {seme})'
    for r in blocco:
        r['MOTIVO'] = ''
    for r in dubbi + interp + camp:
        r['MODALITA'] = VERIFICATO
    for r in blocco:
        r['MODALITA'] = BLOCCO
    fuori = dubbi + interp + camp + blocco
    for i, r in enumerate(fuori, 1):
        r['PUNTO'] = f'P-{i:03d}'
    return fuori

# ---------------------------------------------------------------- applica
def leggi_foglio(radice, T, lotto, livello='A'):
    import openpyxl
    p = os.path.join(radice, 'log', T, nome_foglio(lotto, livello))
    if not os.path.exists(p):
        sys.exit(f'manca {p}: prima prepara')
    ws = openpyxl.load_workbook(p, data_only=True)['CONVALIDA']
    righe = list(ws.iter_rows(values_only=True))
    testa = [str(x) if x is not None else '' for x in righe[0]]
    if testa[:len(COLONNE)] != COLONNE:
        sys.exit(f'{p}: le colonne non sono quelle del foglio di convalida')
    fuori = []
    for r in righe[1:]:
        if not any(v not in (None, '') for v in r):
            continue
        fuori.append({c: ('' if v is None else str(v).strip()) for c, v in zip(COLONNE, r)})
    return fuori

def scelte(radice, T, lotto, livello='A'):
    """{ID_ERRORE: scelta} dal foglio, dopo tutti i controlli; errori come lista."""
    tipi, azioni = vocabolario(radice)
    foglio = leggi_foglio(radice, T, lotto, livello)
    errori, per_id = [], {}
    for r in foglio:
        p = r['PUNTO']
        if not r['CLASSE_CONFERMATA']:
            errori.append(f'{p} ({r["LUOGO"]}): classe non confermata')
        elif r['CLASSE_CONFERMATA'] not in tipi:
            errori.append(f'{p}: classe {r["CLASSE_CONFERMATA"]!r} fuori vocabolario')
        if r['AZIONE_UMANA'] not in azioni:
            errori.append(f'{p}: azione {r["AZIONE_UMANA"]!r} fuori vocabolario')
        nd = r['NON_DELEGABILE'].lower()
        if nd not in (SI, NO, 'si'):
            errori.append(f'{p} ({r["LUOGO"]}): NON_DELEGABILE deve essere {SI} o {NO}')
        if r['MODALITA'] not in (VERIFICATO, BLOCCO):
            errori.append(f'{p}: MODALITA deve essere «{VERIFICATO}» o «{BLOCCO}»')
        elif r['MODALITA'] == BLOCCO and (r['CLASSE_CONFERMATA'] != r['CLASSE_PROPOSTA']
                                          or nd in (SI, 'si')):
            errori.append(f'{p} ({r["LUOGO"]}): scelta diversa dal precompilato in un punto '
                          f'accettato in blocco: la modalità è «{VERIFICATO}»')
        for i in r['ID_ERRORE'].split():
            if i in per_id:
                errori.append(f'{i} sta in due punti: {per_id[i]["PUNTO"]} e {p}')
            per_id[i] = r
    ids_csv = set()
    for f in file_lotto(radice, T):
        ids_csv |= {r['ID_ERRORE'] for r in leggi(f)[1] if r['LIVELLO'] == livello}
    mancano, in_piu = sorted(ids_csv - set(per_id)), sorted(set(per_id) - ids_csv)
    if mancano:
        errori.append(f'eventi dei csv assenti dal foglio: {", ".join(mancano[:10])}'
                      f'{" ..." if len(mancano) > 10 else ""}')
    if in_piu:
        errori.append(f'ID del foglio assenti dai csv: {", ".join(in_piu[:10])}')
    return per_id, errori, foglio

def riga_convalidata(r, s):
    nuova = dict(r)
    nuova['TIPO_ERRORE'] = s['CLASSE_CONFERMATA']
    nuova['AZIONE_UMANA'] = s['AZIONE_UMANA']
    nuova['DECISIONE_EDITORIALE'] = s['DECISIONE_EDITORIALE']
    # non_delegabile lo decide l'editore; ricorrente e stabilizzato li scrive M4 e restano
    if s['NON_DELEGABILE'].lower() in (SI, 'si'):
        nuova['ESITO'] = 'non_delegabile'
    elif r['ESITO'] == 'non_delegabile':
        nuova['ESITO'] = ''
    nota = r['NOTE']
    origine = (f'classe confermata dall\'editore ({s["PUNTO"]}; {s["MODALITA"]})'
               if s['CLASSE_CONFERMATA'] == s['CLASSE_PROPOSTA']
               else f'classe corretta dall\'editore ({s["PUNTO"]}; {s["MODALITA"]}; '
                    f'proposta {s["CLASSE_PROPOSTA"]})')
    nota = re.sub(r"^(classe proposta dal confronto|classe (confermata|corretta) dall'editore \([^)]*\))",
                  origine, nota)
    nuova['NOTE'] = nota
    return nuova

def applica(ar, solo_verifica=False):
    livello = getattr(ar, 'livello', 'A')
    per_id, errori, foglio = scelte(ar.radice, ar.testimone, ar.lotto, livello)
    if errori:
        for e in errori:
            print(f'  {e}', file=sys.stderr)
        senza = sum(1 for r in foglio if not r['CLASSE_CONFERMATA'])
        sys.exit(f'{len(errori)} problemi, {senza} punti su {len(foglio)} senza conferma: '
                 f'nessun csv modificato')
    diversi, toccate = [], 0
    nuovi = {}
    for f in file_lotto(ar.radice, ar.testimone):
        campi, righe = leggi(f)
        out = [riga_convalidata(r, per_id[r['ID_ERRORE']]) if r['LIVELLO'] == livello else r
               for r in righe]
        if out != righe:
            diversi.append(os.path.basename(f))
        toccate += sum(1 for a, b in zip(righe, out) if a != b)
        nuovi[f] = (campi, out)
    if solo_verifica:
        if diversi:
            sys.exit(f'i csv non portano ancora le scelte del foglio: {", ".join(diversi)}')
        print(f'{len(foglio)} punti, {len(per_id)} eventi: i csv corrispondono al foglio')
        return
    for f, (campi, out) in nuovi.items():
        scrivi_csv(f, campi, out)
    nd = sum(1 for r in foglio if r['NON_DELEGABILE'].lower() in (SI, 'si'))
    corrette = sum(1 for r in foglio if r['CLASSE_CONFERMATA'] != r['CLASSE_PROPOSTA'])
    verificati = sum(1 for r in foglio if r['MODALITA'] == VERIFICATO)
    print(f'{len(foglio)} punti convalidati ({verificati} verificati dall\'editore, '
          f'{len(foglio) - verificati} accettati in blocco; '
          f'{corrette} classi corrette, {nd} non delegabili), '
          f'{toccate} righe aggiornate in {len(nuovi)} csv')

def main():
    ap = argparse.ArgumentParser(description='convalida umana del log del lotto')
    ap.add_argument('azione', choices=['prepara', 'applica', 'verifica'])
    ap.add_argument('testimone')
    ap.add_argument('lotto', help='es. lotto-2: da il nome al foglio')
    ap.add_argument('--radice', default='.')
    ap.add_argument('--forza', action='store_true')
    ap.add_argument('--livello', choices=['A', 'B'], default='A')
    ap.add_argument('--seme', type=int, default=SEME, help=f'seme del campione (predefinito {SEME})')
    ap.add_argument('--campione', type=int, default=CAMPIONE,
                    help=f'punti del campione delle classi meccaniche (predefinito {CAMPIONE})')
    ar = ap.parse_args()
    if ar.azione == 'prepara':
        prepara(ar)
    else:
        applica(ar, solo_verifica=ar.azione == 'verifica')

if __name__ == '__main__':
    main()
