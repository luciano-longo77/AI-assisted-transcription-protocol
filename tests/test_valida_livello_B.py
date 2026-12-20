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
            for d in ('carte', 'norma', 'scripts'):
                shutil.copytree(os.path.join(RADICE, d), os.path.join(tmp, d))
            p = os.path.join(tmp, 'carte', 'A31', 'livello-B', os.path.basename(VALIDATO))
            t = open(p, encoding='utf-8').read()
            self.assertIn('cappuccino', t)
            open(p, 'w', encoding='utf-8').write(t.replace('cappuccino', 'francescano', 1))
            self.assertTrue(any('errore cieco' in x for x in errori(tmp, 'A31')[0]))
        finally:
            shutil.rmtree(tmp)


if __name__ == '__main__':
    unittest.main()
