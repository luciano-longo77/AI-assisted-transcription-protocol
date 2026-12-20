"""Il perimetro della misura: finestra e denominatore poggiano sulle stesse facciate.

  python3 -m unittest tests/test_metriche.py

Fallisce se il numero di facciate della finestra e l'insieme delle facciate su
cui si contano le parole non coincidono, sul repository e su un testimone
costruito apposta con un'unita senza carte validate.
"""
import importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
SCRIPT = os.path.join(RADICE, 'scripts', 'metriche.py')

spec = importlib.util.spec_from_file_location('metriche', SCRIPT)
metriche = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metriche)


def coincide(test, radice, testimone):
    """Facciate della finestra == facciate contate nel denominatore."""
    incluse, _ = metriche.perimetro(radice, testimone)
    facciate = [f for _, ff in incluse for f in ff]
    contate = []
    metriche.parole(radice, testimone, facciate, contate)
    test.assertEqual(len(facciate), len(contate),
                     'il numero di facciate e il perimetro delle parole divergono')
    test.assertEqual(facciate, contate)
    return incluse


class Perimetro(unittest.TestCase):

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        T = 'T1'
        os.makedirs(os.path.join(self.dir, 'carte', T))
        for f, testo in (('001v', 'una due tre\n'), ('002r', 'quattro cin=\nque\n<richiamo: sei>\n')):
            open(os.path.join(self.dir, 'carte', T, f'{f}.txt'), 'w', encoding='utf-8').write(testo)
        unita = {'img001': ['001v', '002r'],     # validata
                 'img002': ['002v', '003r'],     # bozze senza carte
                 'img003': ['002r', '009v']}     # validata a meta
        for img, ff in unita.items():
            d = os.path.join(self.dir, 'bozze', T, img)
            os.makedirs(d)
            json.dump({'facciate': ff}, open(os.path.join(d, 'claude-1.json'), 'w'))
        self.T = T

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_testimone_costruito(self):
        incluse = coincide(self, self.dir, self.T)
        self.assertEqual(incluse, [('001', ['001v', '002r'])])
        _, escluse = metriche.perimetro(self.dir, self.T)
        self.assertEqual(dict(escluse), {
            '002': 'bozze senza carte validate',
            '003': 'facciate senza carta validata: 009v'})
        self.assertEqual(metriche.parole(self.dir, self.T, ['001v', '002r']), 6)

    def test_facciata_senza_carta_non_conta_zero(self):
        with self.assertRaises(FileNotFoundError):
            metriche.parole(self.dir, self.T, ['001v', '002v'])

    def test_lo_script_dichiara_le_esclusioni(self):
        out = subprocess.run([sys.executable, SCRIPT, self.T, '--radice', self.dir],
                             capture_output=True, text=True)
        self.assertIn('unita 1 · facciate 2 · parole validate 6', out.stdout)
        self.assertIn('img002 esclusa: bozze senza carte validate', out.stdout)
        self.assertIn('img003 esclusa: facciate senza carta validata: 009v', out.stdout)

    def test_repository(self):
        if not os.path.isdir(os.path.join(RADICE, 'bozze', 'A31')):
            self.skipTest('nessuna bozza registrata per A31')
        coincide(self, RADICE, 'A31')


if __name__ == '__main__':
    unittest.main()
