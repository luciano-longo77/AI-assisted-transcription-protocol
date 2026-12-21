"""valida_sorgenti.py: il controllo di carte/<T>/livello-B/.

  python3 -m unittest tests/test_valida_livello_B.py
"""
import json, os, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

vs = script('valida_sorgenti')
VALIDATO = os.path.join(RADICE, 'carte', 'A31', 'livello-B', 'B-validato-20-facciate.md')

B = '## Testo\n\n**(frontespizio)** La Vita.\n\n/ **(c. 1r)** Nacque questa madre.\n'


def errori(radice, T='T1'):
    e = vs.Esito()
    st = json.load(open(os.path.join(radice, 'norma', f'{T}-struttura.json'), encoding='utf-8'))
    vs.livello_B(radice, T, e, st)
    return [che for _, che in e.errori], [che for _, che in e.avvisi]


class Costruito(unittest.TestCase):
    """Un testimone di due carte, senza lessico: si provano copertura e casi aperti."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, 'carte', 'T1', 'livello-B'))
        os.makedirs(os.path.join(self.dir, 'norma'))
        json.dump({'ordine': ['frontespizio', '001r'], 'pb': {'frontespizio': 'frontespizio', '001r': '1r'}},
                  open(os.path.join(self.dir, 'norma', 'T1-struttura.json'), 'w'))

    def tearDown(self):
        shutil.rmtree(self.dir)

    def scrivi(self, testo, nome='B-validato.md'):
        open(os.path.join(self.dir, 'carte', 'T1', 'livello-B', nome), 'w', encoding='utf-8').write(testo)

    def test_validato_completo(self):
        self.scrivi(B)
        self.assertEqual(errori(self.dir)[0], [])

    def test_carta_mancante(self):
        self.scrivi(B.replace('/ **(c. 1r)** ', ''))
        self.assertTrue(any('manca la carta 001r' in x for x in errori(self.dir)[0]))

    def test_carta_estranea(self):
        self.scrivi(B + '\n/ **(c. 9v)** altro.\n')
        self.assertTrue(any('(9v)' in x for x in errori(self.dir)[0]))

    def test_ordine_rovesciato(self):
        self.scrivi('## Testo\n\n/ **(c. 1r)** Nacque.\n\n**(frontespizio)** La Vita.\n')
        self.assertTrue(any('ordine' in x for x in errori(self.dir)[0]))

    def test_non_delegabile_non_sciolto(self):
        self.scrivi(B.replace('questa madre', 'questa ⟦NON DELEGABILE⟧ madre'))
        self.assertTrue(any('NON DELEGABILE' in x for x in errori(self.dir)[0]))

    def test_nessun_validato(self):
        self.assertTrue(errori(self.dir)[0])

    def test_due_validati(self):
        self.scrivi(B)
        self.scrivi(B, 'B-validato-bis.md')
        self.assertTrue(any('piu di un B validato' in x for x in errori(self.dir)[0]))

    def test_passata_senza_provenienza(self):
        self.scrivi(B)
        self.scrivi('/ (c. 1r) Nacque.\n', 'claude-1.txt')
        self.scrivi('/ (c. 1r) Nacque.\n', 'collazionata.txt')
        avvisi = errori(self.dir)[1]
        self.assertEqual(len(avvisi), 1)
        self.assertIn('passata senza provenienza', avvisi[0])


class DecisioniDiLettura(unittest.TestCase):
    """Una decisione di lettura in decisioni/<T>/: ancorata a riga e parola, vale per quel luogo solo."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        for d in ('carte/T1', 'decisioni/T1', 'norma'):
            os.makedirs(os.path.join(self.dir, d))
        json.dump({'ordine': ['001r']}, open(os.path.join(self.dir, 'norma', 'T1-struttura.json'), 'w'))
        open(os.path.join(self.dir, 'carte', 'T1', '001r.txt'), 'w', encoding='utf-8').write(
            'si ritiro in Camera\nil ritiro della madre\n<richiamo: altro>\n')
        self.nz = script('normalizza')

    def tearDown(self):
        shutil.rmtree(self.dir)

    def decidi(self, **d):
        json.dump(dict({'riga': 1, 'parola': 2, 'forma': 'ritiro', 'reg': 'ritirò', 'nota': 'n'}, **d),
                  open(os.path.join(self.dir, 'decisioni', 'T1', '001r.json'), 'w', encoding='utf-8'))

    def errori_decisioni(self):
        e = vs.Esito()
        vs.decisioni(self.dir, 'T1', e, ['001r'])
        return [che for _, che in e.errori]

    def test_vale_per_il_luogo_solo(self):
        self.decidi()
        _, deciso = self.nz.leggi_carte('T1', self.dir, letture=True)
        self.assertEqual(self.nz.libera(deciso['001r']), 'si ritirò in Camera il ritiro della madre')

    def test_attestato_intatto(self):
        self.decidi()
        _, attestato = self.nz.leggi_carte('T1', self.dir)
        self.assertEqual(attestato['001r'], 'si ritiro in Camera il ritiro della madre')

    def test_valida(self):
        self.decidi()
        self.assertEqual(self.errori_decisioni(), [])

    def test_forma_diversa(self):
        self.decidi(parola=3)
        self.assertTrue(any("trovata 'in'" in x for x in self.errori_decisioni()))
        with self.assertRaises(SystemExit):
            self.nz.leggi_carte('T1', self.dir, letture=True)

    def test_campi_mancanti(self):
        json.dump({'riga': 1, 'reg': 'ritirò'},
                  open(os.path.join(self.dir, 'decisioni', 'T1', '001r.json'), 'w', encoding='utf-8'))
        self.assertTrue(any('parola, forma' in x for x in self.errori_decisioni()))

    def test_nota_genetica_resta_nota(self):
        json.dump({'riga': 1, 'dopo_parola': 1, 'nota': 'n'},
                  open(os.path.join(self.dir, 'decisioni', 'T1', '001r.json'), 'w', encoding='utf-8'))
        self.assertEqual(self.errori_decisioni(), [])
        self.assertEqual(self.nz.carica_letture('T1', self.dir), {})

    def test_lista_di_decisioni_sulla_stessa_riga(self):
        json.dump([{'riga': 1, 'parola': 2, 'forma': 'ritiro', 'reg': 'ritirò', 'nota': 'n'},
                   {'riga': 1, 'parola': 4, 'forma': 'Camera', 'reg': 'camera,', 'nota': 'n'},
                   {'riga': 1, 'dopo_parola': 1, 'nota': 'genetica'}],
                  open(os.path.join(self.dir, 'decisioni', 'T1', '001r.json'), 'w', encoding='utf-8'))
        self.assertEqual(self.errori_decisioni(), [])
        _, deciso = self.nz.leggi_carte('T1', self.dir, letture=True)
        self.assertEqual(self.nz.libera(deciso['001r']), 'si ritirò in camera, il ritiro della madre')

    def test_due_decisioni_stesso_luogo(self):
        json.dump([{'riga': 1, 'parola': 2, 'forma': 'ritiro', 'reg': 'ritirò', 'nota': 'n'},
                   {'riga': 1, 'parola': 2, 'forma': 'ritiro', 'reg': 'ritiro,', 'nota': 'n'}],
                  open(os.path.join(self.dir, 'decisioni', 'T1', '001r.json'), 'w', encoding='utf-8'))
        self.assertTrue(any('stesso luogo' in x for x in self.errori_decisioni()))

    def test_parola_spezzata(self):
        """La decisione si ancora alla prima parte, uguale compreso; la continuazione cade."""
        open(os.path.join(self.dir, 'carte', 'T1', '001r.txt'), 'w', encoding='utf-8').write(
            'la santa Vergi=\nne e martire\n<richiamo: altro>\n')
        self.decidi(riga=1, parola=3, forma='Vergi=', reg='vergine')
        self.assertEqual(self.errori_decisioni(), [])
        _, deciso = self.nz.leggi_carte('T1', self.dir, letture=True)
        self.assertEqual(self.nz.libera(deciso['001r']), 'la santa vergine e martire')

    def test_lezione_con_uguale_rifiutata(self):
        self.decidi(reg='ritirò=')
        self.assertTrue(any('parola sola' in x for x in self.errori_decisioni()))

    def test_regime(self):
        p = os.path.join(self.dir, 'decisioni', 'T1', 'regime.json')
        voce = {'id': 'R1', 'data': '2026-12-21', 'decisione': 'd', 'motivazione': 'm'}
        json.dump([voce], open(p, 'w', encoding='utf-8'))
        self.assertEqual(self.errori_decisioni(), [])
        json.dump([voce, dict(voce, motivazione='')], open(p, 'w', encoding='utf-8'))
        err = self.errori_decisioni()
        self.assertTrue(any('motivazione' in x for x in err))
        self.assertTrue(any('ripetuto' in x for x in err))
        self.assertEqual(self.nz.carica_letture('T1', self.dir), {})

    def test_regime_vale_da_e_sigla(self):
        p = os.path.join(self.dir, 'decisioni', 'T1', 'regime.json')
        voce = {'id': 'R1', 'data': 'd', 'decisione': 'd', 'motivazione': 'm'}
        json.dump([dict(voce, vale_da='001r', sigla=['S.'])], open(p, 'w', encoding='utf-8'))
        self.assertEqual(self.errori_decisioni(), [])
        json.dump([dict(voce, vale_da='009z', sigla=['S.'])], open(p, 'w', encoding='utf-8'))
        self.assertTrue(any('non e una carta' in x for x in self.errori_decisioni()))
        json.dump([dict(voce, sigla=['S.'])], open(p, 'w', encoding='utf-8'))
        self.assertTrue(any('vanno insieme' in x for x in self.errori_decisioni()))


class Repository(unittest.TestCase):

    def test_A31_valido(self):
        out = subprocess.run([sys.executable, os.path.join(RADICE, 'scripts', 'valida_sorgenti.py'), 'A31',
                              '--radice', RADICE], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('0 errori', out.stdout)

    def test_errore_cieco_trovato(self):
        """Una parola cambiata nel B validato e un errore cieco del motore, e il controllo lo vede."""
        tmp = tempfile.mkdtemp()
        try:
            for d in ('carte', 'decisioni', 'norma', 'scripts'):
                shutil.copytree(os.path.join(RADICE, d), os.path.join(tmp, d))
            p = os.path.join(tmp, 'carte', 'A31', 'livello-B', os.path.basename(VALIDATO))
            t = open(p, encoding='utf-8').read()
            self.assertIn('cappuccino', t)
            open(p, 'w', encoding='utf-8').write(t.replace('cappuccino', 'francescano', 1))
            self.assertTrue(any('errore cieco' in x for x in errori(tmp, 'A31')[0]))
        finally:
            shutil.rmtree(tmp)


    def copia(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp)
        for d in ('carte', 'decisioni', 'norma', 'scripts'):
            shutil.copytree(os.path.join(RADICE, d), os.path.join(tmp, d))
        return tmp

    def test_un_segno_diverso_ferma(self):
        """Un segno solo di differenza fra motore e testo convalidato e un errore,
        anche quando e punteggiatura (N9), che prima passava come dichiarata."""
        tmp = self.copia()
        p = os.path.join(tmp, 'carte', 'A31', 'livello-B', os.path.basename(VALIDATO))
        t = open(p, encoding='utf-8').read()
        self.assertIn('Riata della', t)
        open(p, 'w', encoding='utf-8').write(t.replace('Riata della', 'Riata, della', 1))
        self.assertTrue(any('diverge dal testo convalidato' in x for x in errori(tmp, 'A31')[0]))

    def test_decisione_tolta_ferma(self):
        """Senza la decisione di lettura il motore torna alla sua resa, e il controllo lo vede."""
        tmp = self.copia()
        os.remove(os.path.join(tmp, 'decisioni', 'A31', '008r.json'))
        self.assertTrue(any("'ritiro'" in x for x in errori(tmp, 'A31')[0]))

    def test_edizione_coincide_col_validato(self):
        """L interpretativa generata e il testo convalidato: stesse parole, stessi segni."""
        nz = script('normalizza')
        md = os.path.join(RADICE, 'data', 'trascrizioni', 'A31_interpretativa.md')
        self.assertEqual(nz.testo_B(md), nz.testo_B(VALIDATO))

    def test_ritiro_deciso_a_c_8r(self):
        """«ritirò» viene da decisioni/A31/008r.json, non dal lessico: il TEI porta le due letture."""
        lex = json.load(open(os.path.join(RADICE, 'norma', 'A31-lessico.json'), encoding='utf-8'))
        self.assertNotIn('ritiro', json.dumps(lex, ensure_ascii=False))
        tei = open(os.path.join(RADICE, 'tei', 'A31_interpretativa.xml'), encoding='utf-8').read()
        self.assertIn('<choice><orig>ritiro</orig><reg>ritirò</reg></choice>', tei)

    def test_orig_tiene_il_segno(self):
        """Dove la decisione cambia il segno (Giesù: diventa Giesù.), orig resta la sorgente."""
        tei = open(os.path.join(RADICE, 'tei', 'A31_interpretativa.xml'), encoding='utf-8').read()
        self.assertIn('<choice><orig>Giesù:</orig><reg>Giesù.</reg></choice>', tei)


if __name__ == '__main__':
    unittest.main()
