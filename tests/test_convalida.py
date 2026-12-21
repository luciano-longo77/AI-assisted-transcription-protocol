"""Il foglio di convalida e il ritorno delle scelte nei csv del lotto.

  python3 -m unittest tests/test_convalida.py

Su un testimone costruito: prepara un punto per chiave (LUOGO, TIPO_ERRORE,
CORREZIONE_UMANA), precompilato, con in testa i punti da verificare (dubbi, classi
interpretative, campione riproducibile dal seme delle classi meccaniche) e gli altri
accettati in blocco; applica si ferma senza scrivere se un punto è senza conferma o
senza modalità, se una classe è fuori vocabolario, se il foglio non copre gli ID dei
csv, o se un punto accettato in blocco porta una scelta diversa dal precompilato;
con il foglio completo riporta le scelte e la modalità riga per riga, ed è
idempotente. Sul repository, dopo la convalida: 156 punti distinti, i 35 punti da
verificare nell'ordine dichiarato, e i csv che riportano il foglio compilato.
"""
import argparse, csv, os, shutil, tempfile, unittest

import openpyxl

from aiuti import RADICE, script

convalida = script('convalida')

CAMPI = ['ID_ERRORE', 'LIVELLO', 'TESTIMONE', 'SEGMENTO', 'LUOGO', 'N_INTERVENTI',
         'TIPO_ERRORE', 'FORMA_AI', 'CORREZIONE_UMANA', 'AZIONE_UMANA',
         'DECISIONE_EDITORIALE', 'ESITO', 'MODELLO', 'NOTE']


def riga(i, luogo, tipo, forma, corr, modello='Claude', passata=1):
    return {'ID_ERRORE': i, 'LIVELLO': 'A', 'TESTIMONE': 'T', 'SEGMENTO': 'cc. 1r-1v',
            'LUOGO': luogo, 'N_INTERVENTI': '1', 'TIPO_ERRORE': tipo, 'FORMA_AI': forma,
            'CORREZIONE_UMANA': corr, 'AZIONE_UMANA': 'correzione',
            'DECISIONE_EDITORIALE': '', 'ESITO': '', 'MODELLO': modello,
            'NOTE': f'classe proposta dal confronto; m, passata {passata}'}


class Convalida(unittest.TestCase):

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, 'data'))
        os.makedirs(os.path.join(self.dir, 'log', 'T', 'storico'))
        with open(os.path.join(self.dir, 'data', 'LISTE.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f)
            w.writerow(['LIVELLO', 'TIPO_ERRORE', 'AZIONE_UMANA', 'ESITO', 'MODELLO'])
            for t, a in (('confusione_grafica', 'correzione'), ('omissione_testo', 'scioglimento'),
                         ('unione_separazione_errata', ''), ('grafia_errata', ''),
                         ('accentazione_errata', ''), ('punteggiatura_errata', ''),
                         ('maiuscola_minuscola_errata', '')):
                w.writerow(['A', t, a, '', ''])
        self.scrivi('img001.csv', [
            riga('A-001', 'c. 1r, r. 1', 'confusione_grafica', 'fu', 'su'),
            riga('A-002', 'c. 1r, r. 1', 'confusione_grafica', 'fu', 'su', 'Gemini', 2),
            riga('A-003', 'c. 1r, r. 2', 'omissione_testo', "d'altre", 'di altre')])
        self.scrivi('img002.csv', [
            riga('A-004', 'c. 1v, r. 1', 'grafia_errata', 'cosi', 'così'),
            riga('A-005', 'c. 1v, r. 2', 'accentazione_errata', 'e', 'è'),
            riga('A-006', 'c. 1v, r. 3', 'punteggiatura_errata', 'a', 'a,'),
            riga('A-007', 'c. 1v, r. 4', 'maiuscola_minuscola_errata', 'dio', 'Dio')])
        # lo storico non entra nel foglio
        self.scrivi('storico/LOG_ERRORI.csv', [riga('A-000', 'c. 1r, r. 9', 'grafia_errata', 'a', 'b')])
        # quattro punti meccanici, due nel campione
        self.ar = argparse.Namespace(radice=self.dir, testimone='T', lotto='lotto-x', forza=False,
                                     seme=7, campione=2)
        self.foglio = os.path.join(self.dir, 'log', 'T', 'convalida-lotto-x.xlsx')

    def tearDown(self):
        shutil.rmtree(self.dir)

    def scrivi(self, nome, righe):
        with open(os.path.join(self.dir, 'log', 'T', nome), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=CAMPI, lineterminator='\n')
            w.writeheader()
            w.writerows(righe)

    def leggi(self, nome):
        with open(os.path.join(self.dir, 'log', 'T', nome), encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f))

    def testi(self):
        return {n: open(os.path.join(self.dir, 'log', 'T', n), 'rb').read()
                for n in ('img001.csv', 'img002.csv')}

    def righe_foglio(self):
        ws = openpyxl.load_workbook(self.foglio)['CONVALIDA']
        r = list(ws.iter_rows(values_only=True))
        return [dict(zip(r[0], x)) for x in r[1:]]

    def punto(self, id_errore):
        """Il PUNTO che raccoglie un ID."""
        return next(r['PUNTO'] for r in self.righe_foglio() if id_errore in r['ID_ERRORE'].split())

    def compila(self, scelte):
        """scelte: {ID_ERRORE: {colonna: valore}}, sul punto che raccoglie quell'ID."""
        wb = openpyxl.load_workbook(self.foglio)
        ws = wb['CONVALIDA']
        c = {v: i for i, v in enumerate(next(ws.iter_rows(max_row=1, values_only=True)))}
        for r in ws.iter_rows(min_row=2):
            for i, valori in scelte.items():
                if i in r[c['ID_ERRORE']].value.split():
                    for col, v in valori.items():
                        r[c[col]].value = v
        wb.save(self.foglio)

    def bloccati(self):
        return [r['ID_ERRORE'].split()[0] for r in self.righe_foglio()
                if r['MODALITA'] == convalida.BLOCCO]

    def test_prepara(self):
        convalida.prepara(self.ar)
        r = self.righe_foglio()
        self.assertEqual(len(r), 6, 'sei punti: A-001 e A-002 sono lo stesso punto')
        self.assertEqual([x['PUNTO'] for x in r], [f'P-00{i}' for i in range(1, 7)])
        # in testa il dubbio, poi la classe interpretativa, poi il campione, poi il blocco
        self.assertEqual((r[0]['ID_ERRORE'], r[0]['MOTIVO'][:12]), ('A-003', 'caso dubbio:'))
        self.assertEqual((r[1]['ID_ERRORE'], r[1]['MOTIVO']), ('A-004', 'classe interpretativa'))
        self.assertEqual([x['MODALITA'] for x in r], [convalida.VERIFICATO] * 4 + [convalida.BLOCCO] * 2)
        self.assertTrue(all('seme 7' in x['MOTIVO'] for x in r[2:4]))
        self.assertTrue(all(x['CLASSE_PROPOSTA'] in convalida.MECCANICHE for x in r[2:]))
        # precompilato
        self.assertTrue(all(x['CLASSE_CONFERMATA'] == x['CLASSE_PROPOSTA'] for x in r))
        self.assertTrue(all(x['NON_DELEGABILE'] == convalida.NO for x in r))
        self.assertNotIn('A-000', ' '.join(x['ID_ERRORE'] for x in r))
        metodo = dict(x for x in openpyxl.load_workbook(self.foglio)['METODO'].iter_rows(values_only=True)
                      if x[0])
        self.assertEqual((metodo['seme del campione'], metodo['da verificare in tutto']), (7, 4))
        with self.assertRaises(SystemExit):
            convalida.prepara(self.ar)     # non sovrascrive le scelte

    def test_campione_riproducibile(self):
        convalida.prepara(self.ar)
        primo = self.bloccati()
        self.ar.forza = True
        convalida.prepara(self.ar)
        self.assertEqual(self.bloccati(), primo, 'stesso seme, stesso campione')
        self.ar.campione = 0
        convalida.prepara(self.ar)
        self.assertEqual(len(self.bloccati()), 4)

    def fallisce_senza_scrivere(self, scelte):
        convalida.prepara(self.ar)
        prima = self.testi()
        self.compila(scelte)
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)
        self.assertEqual(self.testi(), prima)

    def test_senza_conferma(self):
        self.fallisce_senza_scrivere({'A-004': {'CLASSE_CONFERMATA': None}})

    def test_classe_fuori_vocabolario(self):
        self.fallisce_senza_scrivere({'A-003': {'CLASSE_CONFERMATA': 'elisione'}})

    def test_non_delegabile_obbligatorio(self):
        self.fallisce_senza_scrivere({'A-003': {'NON_DELEGABILE': None}})

    def test_modalita_obbligatoria(self):
        self.fallisce_senza_scrivere({'A-003': {'MODALITA': None}})

    def test_scelta_diversa_in_un_punto_accettato_in_blocco(self):
        convalida.prepara(self.ar)
        b = self.bloccati()[0]
        prima = self.testi()
        for diversa in ({'CLASSE_CONFERMATA': 'grafia_errata'}, {'NON_DELEGABILE': convalida.SI}):
            convalida.prepara(argparse.Namespace(**{**vars(self.ar), 'forza': True}))
            self.compila({b: diversa})
            with self.assertRaises(SystemExit):
                convalida.applica(self.ar)
            self.assertEqual(self.testi(), prima)
        self.compila({b: {'MODALITA': convalida.VERIFICATO}})
        convalida.applica(self.ar)      # dichiarato verificato: passa

    def test_foglio_che_non_copre_i_csv(self):
        convalida.prepara(self.ar)
        righe = self.leggi('img002.csv')
        righe.append(riga('A-008', 'c. 1v, r. 5', 'grafia_errata', 'e', 'è'))
        self.scrivi('img002.csv', righe)
        prima = self.testi()
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)
        self.assertEqual(self.testi(), prima)

    def test_applica(self):
        convalida.prepara(self.ar)
        self.compila({'A-003': {'CLASSE_CONFERMATA': 'unione_separazione_errata',
                                'DECISIONE_EDITORIALE': "elisione sciolta: d'altre"},
                      'A-004': {'NON_DELEGABILE': convalida.SI}})
        b = self.bloccati()[0]
        convalida.applica(self.ar)
        tutte = {r['ID_ERRORE']: r for r in self.leggi('img001.csv') + self.leggi('img002.csv')}
        self.assertEqual(sorted(tutte), [f'A-00{i}' for i in range(1, 8)])
        a3, a4 = tutte['A-003'], tutte['A-004']
        self.assertEqual(a3['TIPO_ERRORE'], 'unione_separazione_errata')
        self.assertEqual(a3['DECISIONE_EDITORIALE'], "elisione sciolta: d'altre")
        self.assertTrue(a3['NOTE'].startswith("classe corretta dall'editore (P-001; verificato "
                                              "dall'editore; proposta omissione_testo); m, passata 1"))
        self.assertTrue(a4['NOTE'].startswith("classe confermata dall'editore (P-002; verificato "
                                              "dall'editore); m, passata 1"))
        self.assertIn('; accettato in blocco)', tutte[b]['NOTE'])
        self.assertEqual([tutte[i]['ESITO'] for i in sorted(tutte)],
                         ['', '', '', 'non_delegabile', '', '', ''])
        self.assertEqual(tutte['A-001']['FORMA_AI'], 'fu')     # i campi del confronto non si toccano
        dopo = self.testi()
        convalida.applica(self.ar)                              # idempotente
        self.assertEqual(self.testi(), dopo)
        # l'ESITO di M4 resta dopo un nuovo applica; il non_delegabile tolto si svuota
        righe = self.leggi('img001.csv')
        righe[0]['ESITO'] = 'ricorrente'
        self.scrivi('img001.csv', righe)
        self.compila({'A-004': {'NON_DELEGABILE': convalida.NO}})
        convalida.applica(self.ar)
        tutte = {r['ID_ERRORE']: r for r in self.leggi('img001.csv') + self.leggi('img002.csv')}
        self.assertEqual((tutte['A-001']['ESITO'], tutte['A-004']['ESITO']), ('ricorrente', ''))
        dopo = self.testi()
        self.assertEqual(self.testi(), dopo)
        convalida.applica(self.ar, solo_verifica=True)


class LivelloB(unittest.TestCase):
    """Il foglio B lavora sulle sole righe B; le righe A dello stesso log restano."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, 'data'))
        os.makedirs(os.path.join(self.dir, 'log', 'T'))
        with open(os.path.join(self.dir, 'data', 'LISTE.csv'), 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f)
            w.writerow(['LIVELLO', 'TIPO_ERRORE', 'AZIONE_UMANA', 'ESITO', 'MODELLO'])
            for t, a in (('accentazione_errata', 'correzione'), ('punteggiatura_errata', 'normalizzazione'),
                         ('grafia_errata', '')):
                w.writerow(['A', t, a, '', ''])
        a = riga('A-001', 'c. 1r, r. 1', 'grafia_errata', 'cosi', 'così')
        b = [riga('B-001', 'c. 1r, p. 4', 'accentazione_errata', 'ritirò', 'ritiro'),
             riga('B-002', 'c. 1r, p. 4', 'accentazione_errata', 'ritirò', 'ritiro', 'Gemini', 1),
             riga('B-003', 'c. 1r, p. 9', 'punteggiatura_errata', 'casa,', 'casa')]
        for r in b:
            r['LIVELLO'] = 'B'
        for nome, righe in (('img001.csv', [a]), ('B-lotto-x.csv', b)):
            with open(os.path.join(self.dir, 'log', 'T', nome), 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=CAMPI, lineterminator='\n')
                w.writeheader()
                w.writerows(righe)
        self.ar = argparse.Namespace(radice=self.dir, testimone='T', lotto='lotto-x', forza=False,
                                     seme=1, campione=0, livello='B')

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_foglio_B(self):
        convalida.prepara(self.ar)
        p = os.path.join(self.dir, 'log', 'T', 'convalida-lotto-x-B.xlsx')
        ws = openpyxl.load_workbook(p)['CONVALIDA']
        r = [dict(zip(next(ws.iter_rows(max_row=1, values_only=True)), x))
             for x in ws.iter_rows(min_row=2, values_only=True)]
        self.assertEqual([x['ID_ERRORE'] for x in r], ['B-001 B-002', 'B-003'])
        self.assertTrue(r[0]['MOTIVO'].startswith('caso dubbio: Claude e Gemini concordano'))
        self.assertEqual([x['MODALITA'] for x in r], [convalida.VERIFICATO, convalida.BLOCCO])
        a_prima = open(os.path.join(self.dir, 'log', 'T', 'img001.csv'), 'rb').read()
        convalida.applica(self.ar)
        convalida.applica(self.ar, solo_verifica=True)
        self.assertEqual(open(os.path.join(self.dir, 'log', 'T', 'img001.csv'), 'rb').read(), a_prima)
        with open(os.path.join(self.dir, 'log', 'T', 'B-lotto-x.csv'), encoding='utf-8') as f:
            note = [x['NOTE'] for x in csv.DictReader(f)]
        self.assertTrue(note[0].startswith("classe confermata dall'editore (P-001; verificato"))

    def test_al_livello_A_nessun_dubbio_di_concordanza(self):
        self.assertEqual(convalida.dubbio('accentazione_errata', 'ritiro', ['ritirò'], 'A',
                                          ['Claude', 'Gemini']), '')


class Repository(unittest.TestCase):
    """Il lotto 2 dopo la convalida: il foglio compilato è la fonte, i csv lo riportano."""

    def setUp(self):
        self.foglio = os.path.join(RADICE, 'log', 'A31', 'convalida-lotto-2.xlsx')
        if not os.path.exists(self.foglio):
            self.skipTest('foglio di convalida del lotto 2 assente')

    def test_punti_del_lotto_2(self):
        P = convalida.punti(RADICE, 'A31')
        self.assertEqual(len(P), 156)
        self.assertEqual(sum(len(v) for v in P.values()), 245)

    def test_eccezioni_del_lotto_2(self):
        """4 dubbi in testa, 21 interpretativi, 10 di campione con il seme dichiarato."""
        r = convalida.leggi_foglio(RADICE, 'A31', 'lotto-2')
        self.assertEqual(len(r), 156)
        motivi = [x['MOTIVO'].split(':')[0].split(' (')[0] for x in r if x['MOTIVO']]
        self.assertEqual(motivi, ['caso dubbio'] * 4 + ['classe interpretativa'] * 21
                         + ['campione casuale delle classi meccaniche'] * 10)
        self.assertEqual([x['CORREZIONE_UMANA'] for x in r[:4]],
                         ['li quali', 'si accostaro', 'di altre', 'cortesemente si accostaro'])
        self.assertTrue(all(f'seme {convalida.SEME}' in x['MOTIVO'] for x in r[25:35]))
        self.assertTrue(all(x['MODALITA'] == convalida.VERIFICATO for x in r[:35]))

    def test_foglio_B_del_lotto_2(self):
        """Il foglio B, ancora da compilare, sul testo B validato fino a c. 10r: 70 punti,
        15 da verificare, un solo dubbio in testa (1555. Sotto, c. 9v)."""
        if not os.path.exists(os.path.join(RADICE, 'log', 'A31', 'convalida-lotto-2-B.xlsx')):
            self.skipTest('foglio B del lotto 2 assente')
        r = convalida.leggi_foglio(RADICE, 'A31', 'lotto-2', 'B')
        self.assertEqual(len(r), len(convalida.punti(RADICE, 'A31', 'B')))
        self.assertEqual(sum(x['MODALITA'] == convalida.VERIFICATO for x in r), 15)
        self.assertTrue(r[0]['MOTIVO'].startswith('caso dubbio'))
        self.assertEqual(r[0]['CORREZIONE_UMANA'], '1555. Sotto')
        self.assertFalse(r[1]['MOTIVO'].startswith('caso dubbio'))

    def test_csv_portano_il_foglio(self):
        per_id, errori, _ = convalida.scelte(RADICE, 'A31', 'lotto-2')
        self.assertEqual(errori, [])
        for f in convalida.file_lotto(RADICE, 'A31'):
            for r in convalida.leggi(f)[1]:
                if r['LIVELLO'] != 'A':
                    continue
                self.assertEqual(convalida.riga_convalidata(r, per_id[r['ID_ERRORE']]), r,
                                 f'{r["ID_ERRORE"]}: il csv non porta la scelta del foglio')


if __name__ == '__main__':
    unittest.main()
