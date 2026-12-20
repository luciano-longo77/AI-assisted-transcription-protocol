"""registra_bozza.py: il livello B e il campo righe.

  python3 -m unittest tests/test_registra_bozza.py
"""
import glob, json, os, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

rb = script('registra_bozza')
SCRIPT = os.path.join(RADICE, 'scripts', 'registra_bozza.py')

B_BUONA = '/ (c. 5v) madre, sì ben la più che infra le donne / (c. 6r) fu illustrata da Dio.\n'


class Righe(unittest.TestCase):

    def test_le_righe_sono_del_manoscritto_non_del_file(self):
        a_capo = '// (c. 1r)\nuna riga /\nla seconda pa=/\nrola intera\n<richiamo: X>\n// (c. 1v)\naltra /\nultima\n'
        in_linea = '// (c. 1r) una riga / la seconda pa=/rola intera <richiamo: X> // (c. 1v) altra / ultima\n'
        self.assertEqual(rb.righe_ms(a_capo), 5)
        self.assertEqual(rb.righe_ms(in_linea), 5)

    def test_bozze_registrate_contro_le_carte(self):
        """Ogni bozza di un'unita validata rende tante righe quante la carta validata."""
        bozze = sorted(glob.glob(os.path.join(RADICE, 'bozze', 'A31', 'img*', '*.json')))
        if not bozze:
            self.skipTest('nessuna bozza registrata')
        provate = 0
        for j in bozze:
            ff = json.load(open(j, encoding='utf-8'))['facciate']
            carte = [os.path.join(RADICE, 'carte', 'A31', f'{f}.txt') for f in ff]
            if not all(os.path.exists(c) for c in carte):
                continue
            attese = sum(1 for c in carte for r in open(c, encoding='utf-8')
                         if r.strip() and not r.startswith('<richiamo:'))
            testo = open(j[:-5] + '.txt', encoding='utf-8').read()
            self.assertEqual(rb.righe_ms(testo), attese, j)
            provate += 1
        self.assertGreater(provate, 0)


class NotazioneB(unittest.TestCase):

    def fermi(self, testo):
        return rb.controlla(testo, 'B')[0]

    def test_passata_corretta(self):
        self.assertEqual(self.fermi(B_BUONA), [])

    def test_passate_reali(self):
        for p in sorted(glob.glob(os.path.join(RADICE, 'carte', 'A31', 'livello-B', '*.txt'))):
            self.assertEqual(self.fermi(open(p, encoding='utf-8').read()), [], p)

    def test_violazioni(self):
        casi = {
            'marcatore A': '// (c. 5v) madre, sì ben la più\n',
            'nessun marcatore': 'madre, sì ben la più\n',
            'uguale barra': '/ (c. 5v) ma=/dre, sì ben la più\n',
            'barra di riga': '/ (c. 5v) madre, sì / ben la più\n',
        }
        for nome, testo in casi.items():
            self.assertTrue(self.fermi(testo), nome)

    def test_una_bozza_A_non_passa_come_B(self):
        self.assertTrue(self.fermi('// (c. 1r) una riga / la seconda pa=/rola\n'))
        self.assertEqual(rb.controlla('// (c. 1r) una riga / la seconda pa=/rola\n', 'A')[0], [])


class Registrazione(unittest.TestCase):

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.file = os.path.join(self.dir, 'passata.txt')
        open(self.file, 'w', encoding='utf-8').write(B_BUONA.rstrip('\n'))   # senza a capo finale

    def tearDown(self):
        shutil.rmtree(self.dir)

    def esegui(self, *arg):
        return subprocess.run([sys.executable, SCRIPT, *arg], capture_output=True, text=True)

    def test_registra_e_verifica_il_livello_B(self):
        out = self.esegui('T1', 'lotto-2', 'claude', '1', self.file, '--livello', 'B',
                          '--radice', self.dir, '--modello', 'prova', '--facciate', '005v,006r')
        self.assertEqual(out.returncode, 0, out.stderr)
        base = os.path.join(self.dir, 'bozze', 'T1', 'livello-B', 'lotto-2', 'claude-1')
        meta = json.load(open(base + '.json', encoding='utf-8'))
        self.assertEqual(meta['livello'], 'B')
        self.assertEqual(meta['tratto'], 'lotto-2')
        self.assertEqual(meta['versione_prompt'], '2.5')
        self.assertEqual(meta['prompt'], 'prompts/prompt-B-interpretativa.md')
        self.assertIsNone(meta['righe'])
        self.assertEqual(meta['carte'], 2)
        # l'impronta e del file scritto, a capo finale compreso
        ver = self.esegui('--verifica', self.dir)
        self.assertEqual(ver.returncode, 0, ver.stderr)
        self.assertIn('1 bozze, tutte corrispondono', ver.stdout)

    def test_una_bozza_A_respinta_al_livello_B(self):
        open(self.file, 'w', encoding='utf-8').write('// (c. 1r) una riga / la seconda\n')
        out = self.esegui('T1', 'lotto-2', 'claude', '1', self.file, '--livello', 'B',
                          '--radice', self.dir)
        self.assertNotEqual(out.returncode, 0)
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'bozze')))


if __name__ == '__main__':
    unittest.main()
