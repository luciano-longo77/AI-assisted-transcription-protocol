"""genera_md.py: l'uguale del Prompt A v1.9.

  python3 -m unittest tests/test_genera_md.py
"""
import glob, json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

gm = script('genera_md')


class Costruito(unittest.TestCase):

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        for d in ('norma', 'carte/T1'):
            os.makedirs(os.path.join(self.dir, d))
        json.dump({}, open(os.path.join(self.dir, 'norma', 'abbreviazioni.json'), 'w'))
        json.dump({'ordine': ['001r', '001v'], 'pb': {'001r': '1r', '001v': '1v'}, 'divisioni': []},
                  open(os.path.join(self.dir, 'norma', 'T1-struttura.json'), 'w'))
        open(os.path.join(self.dir, 'norma', 'T1-md-testa.md'), 'w').write('## Testo\n\n')
        open(os.path.join(self.dir, 'carte', 'T1', '001r.txt'), 'w').write(
            'con gran=\ndissime uirtu, nel\ntempo do=\n<richiamo: man=>\n')
        open(os.path.join(self.dir, 'carte', 'T1', '001v.txt'), 'w').write('domandaro\n')
        self.md = gm.genera(self.dir, 'T1')

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_parola_spezzata_con_uguale(self):
        self.assertIn('con gran=/dissime uirtu', self.md)
        self.assertNotIn('gran/dissime', self.md)

    def test_riga_intera_con_spazi(self):
        self.assertIn('uirtu, nel / tempo', self.md)

    def test_fine_carta_uguale_senza_barra(self):
        self.assertIn('tempo do= *<richiamo: man=>* // **(c. 1v)** domandaro', self.md)


class Repository(unittest.TestCase):

    def test_un_uguale_barra_per_ogni_parola_spezzata_dentro_la_carta(self):
        attese = 0
        for p in glob.glob(os.path.join(RADICE, 'carte', 'A31', '*.txt')):
            r = [x.rstrip('\n') for x in open(p, encoding='utf-8')
                 if x.strip() and not x.startswith('<richiamo:')]
            attese += sum(1 for x in r[:-1] if x.endswith('='))
        md = gm.genera(RADICE, 'A31')
        corpo = md.split('## Testo', 1)[1]
        corpo = corpo.split('\n', 1)[1]
        self.assertEqual(corpo.count('=/'), attese)
        self.assertNotRegex(corpo, r'[^\s=/]/[^\s/(]')    # nessuna barra attaccata senza uguale


if __name__ == '__main__':
    unittest.main()
