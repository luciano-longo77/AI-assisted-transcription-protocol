"""Il foglio di convalida e il ritorno delle scelte nei csv del lotto.

  python3 -m unittest tests/test_convalida.py

Su un testimone costruito: prepara un punto per chiave (LUOGO, TIPO_ERRORE,
CORREZIONE_UMANA) con i casi dubbi in testa; applica si ferma senza scrivere se un
punto è senza conferma, se una classe è fuori vocabolario o se il foglio non copre
gli ID dei csv; con il foglio completo riporta le scelte riga per riga, ed è
idempotente. Sul repository: 156 punti distinti, quattro dubbi.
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
                         ('unione_separazione_errata', ''), ('grafia_errata', '')):
                w.writerow(['A', t, a, '', ''])
        self.scrivi('img001.csv', [
            riga('A-001', 'c. 1r, r. 1', 'confusione_grafica', 'fu', 'su'),
            riga('A-002', 'c. 1r, r. 1', 'confusione_grafica', 'fu', 'su', 'Gemini', 2),
            riga('A-003', 'c. 1r, r. 2', 'omissione_testo', "d'altre", 'di altre')])
        self.scrivi('img002.csv', [riga('A-004', 'c. 1v, r. 1', 'grafia_errata', 'cosi', 'così')])
        # lo storico non entra nel foglio
        self.scrivi('storico/LOG_ERRORI.csv', [riga('A-000', 'c. 1r, r. 9', 'grafia_errata', 'a', 'b')])
        self.ar = argparse.Namespace(radice=self.dir, testimone='T', lotto='lotto-x', forza=False)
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

    def compila(self, scelte):
        """scelte: {PUNTO: (classe, decisione, non_delegabile)}"""
        wb = openpyxl.load_workbook(self.foglio)
        ws = wb['CONVALIDA']
        c = {v: i for i, v in enumerate(next(ws.iter_rows(max_row=1, values_only=True)))}
        for r in ws.iter_rows(min_row=2):
            if r[c['PUNTO']].value in scelte:
                cl, dec, nd = scelte[r[c['PUNTO']].value]
                r[c['CLASSE_CONFERMATA']].value = cl
                r[c['DECISIONE_EDITORIALE']].value = dec
                r[c['NON_DELEGABILE']].value = nd
        wb.save(self.foglio)

    def righe_foglio(self):
        ws = openpyxl.load_workbook(self.foglio)['CONVALIDA']
        return list(ws.iter_rows(values_only=True))

    def test_prepara(self):
        convalida.prepara(self.ar)
        r = self.righe_foglio()
        self.assertEqual(list(r[0]), convalida.COLONNE)
        self.assertEqual(len(r) - 1, 3, 'tre punti: A-001 e A-002 sono lo stesso punto')
        self.assertEqual(r[1][0], 'P-001')
        self.assertTrue(r[1][1], 'il caso dubbio (omissione con forma) va in testa')
        self.assertEqual(r[1][8], 'A-003')
        self.assertEqual((r[2][6], r[2][7], r[2][8]), ('Claude-1, Gemini-2', 2, 'A-001 A-002'))
        self.assertNotIn('A-000', ' '.join(str(x[8]) for x in r[1:]))
        with self.assertRaises(SystemExit):
            convalida.prepara(self.ar)     # non sovrascrive le scelte

    def test_senza_conferma_nessuna_scrittura(self):
        convalida.prepara(self.ar)
        prima = self.testi()
        self.compila({'P-001': ('unione_separazione_errata', '', 'no'),
                      'P-002': ('confusione_grafica', '', 'no')})       # P-003 manca
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)
        self.assertEqual(self.testi(), prima)

    def test_classe_fuori_vocabolario(self):
        convalida.prepara(self.ar)
        prima = self.testi()
        self.compila({'P-001': ('elisione', '', 'no'), 'P-002': ('confusione_grafica', '', 'no'),
                      'P-003': ('grafia_errata', '', 'no')})
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)
        self.assertEqual(self.testi(), prima)

    def test_non_delegabile_obbligatorio(self):
        convalida.prepara(self.ar)
        self.compila({'P-001': ('unione_separazione_errata', '', ''),
                      'P-002': ('confusione_grafica', '', 'no'), 'P-003': ('grafia_errata', '', 'no')})
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)

    def test_foglio_che_non_copre_i_csv(self):
        convalida.prepara(self.ar)
        self.compila({'P-001': ('unione_separazione_errata', '', 'no'),
                      'P-002': ('confusione_grafica', '', 'no'), 'P-003': ('grafia_errata', '', 'no')})
        righe = self.leggi('img002.csv')
        righe.append(riga('A-005', 'c. 1v, r. 2', 'grafia_errata', 'e', 'è'))
        self.scrivi('img002.csv', righe)
        prima = self.testi()
        with self.assertRaises(SystemExit):
            convalida.applica(self.ar)
        self.assertEqual(self.testi(), prima)

    def test_applica(self):
        convalida.prepara(self.ar)
        self.compila({'P-001': ('unione_separazione_errata', 'elisione sciolta: d\'altre', 'no'),
                      'P-002': ('confusione_grafica', '', 'no'),
                      'P-003': ('grafia_errata', 'accento da norma', 'sì')})
        convalida.applica(self.ar)
        a, b = self.leggi('img001.csv'), self.leggi('img002.csv')
        self.assertEqual([r['ID_ERRORE'] for r in a + b], ['A-001', 'A-002', 'A-003', 'A-004'])
        self.assertEqual([r['TIPO_ERRORE'] for r in a],
                         ['confusione_grafica', 'confusione_grafica', 'unione_separazione_errata'])
        self.assertEqual(a[2]['DECISIONE_EDITORIALE'], "elisione sciolta: d'altre")
        self.assertTrue(a[2]['NOTE'].startswith(
            "classe corretta dall'editore (P-001; proposta omissione_testo); m, passata 1"))
        self.assertTrue(a[0]['NOTE'].startswith("classe confermata dall'editore (P-002)"))
        self.assertEqual([r['ESITO'] for r in a + b], ['', '', '', 'non_delegabile'])
        self.assertEqual(a[0]['FORMA_AI'], 'fu')        # i campi del confronto non si toccano
        dopo = self.testi()
        convalida.applica(self.ar)                      # idempotente
        self.assertEqual(self.testi(), dopo)
        convalida.applica(self.ar, solo_verifica=True)


class Repository(unittest.TestCase):

    def test_punti_del_lotto_2(self):
        if not os.path.exists(os.path.join(RADICE, 'log', 'A31', 'img012.csv')):
            self.skipTest('log del lotto 2 assente')
        P = convalida.punti(RADICE, 'A31')
        self.assertEqual(len(P), 156)
        self.assertEqual(sum(len(v) for v in P.values()), 245)
        dubbi = sorted((k[0], k[2]) for k, ev in P.items()
                       if convalida.dubbio(k[1], k[2], [r['FORMA_AI'] for _, r in ev]))
        self.assertEqual(dubbi, [('c. 8v, r. 3', 'li quali'),
                                 ('c. 8v, r. 4', 'cortesemente si accostaro'),
                                 ('c. 8v, r. 4', 'si accostaro'),
                                 ('c. 9r, r. 8', 'di altre')])


if __name__ == '__main__':
    unittest.main()
