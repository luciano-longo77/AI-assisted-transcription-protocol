"""accuratezza.py: le carte di una bozza, anche quando la fonte non conosce la segnatura.

  python3 -m unittest tests/test_accuratezza.py
"""
import glob, json, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

ac = script('accuratezza')


class Segnatura(unittest.TestCase):

    def test_segnatura_nota(self):
        self.assertEqual(ac.bozza_per_carta('// (c. 5v) uno / due // (c. 6r) tre'),
                         {'5v': 'uno due', '6r': 'tre'})

    def test_segnatura_ignota_dal_json(self):
        """// (c. ?) prende, nell ordine, le facciate dichiarate nel .json."""
        self.assertEqual(ac.bozza_per_carta('// (c. ?) uno // (c. ?) tre', ['005v', '006r']),
                         {'5v': 'uno', '6r': 'tre'})

    def test_primo_marcatore_mancante(self):
        """Il testo prima del primo marcatore e la prima carta."""
        self.assertEqual(ac.bozza_per_carta('uno con=/tinua // (c. ?) tre', ['005v', '006r']),
                         {'5v': 'uno continua', '6r': 'tre'})

    def test_nota_e_ignota_insieme(self):
        self.assertEqual(ac.bozza_per_carta('// (c. ?) uno // (c. 5v) tre', ['005v', '006r']),
                         {'6r': 'uno', '5v': 'tre'})

    def test_lotto_2_tutte_le_passate(self):
        """Ogni passata del lotto 2 porta tutte le facciate che dichiara."""
        for m in glob.glob(os.path.join(RADICE, 'bozze', 'A31', 'img01[2-6]', '*.json')):
            meta = json.load(open(m, encoding='utf-8'))
            pezzi = ac.bozza_per_carta(open(m[:-5] + '.txt', encoding='utf-8').read(), meta['facciate'])
            for f in meta['facciate']:
                self.assertIn(ac.sigla_di(f), pezzi, f'{os.path.basename(m)}: manca c. {f}')


if __name__ == '__main__':
    unittest.main()
