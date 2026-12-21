"""log_dal_diff.py: parola spezzata a fine carta e scioglimento mancato.

  python3 -m unittest tests/test_log_dal_diff.py
"""
import os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import script

ld = script('log_dal_diff')


class FineCarta(unittest.TestCase):
    """La parola spezzata sull'ultima riga della carta, seguita dal richiamo."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, 'carte', 'T1'))
        open(os.path.join(self.dir, 'carte', 'T1', '007r.txt'), 'w', encoding='utf-8').write(
            'di uirtuosi costumi, do=\n<richiamo: man=>\n')
        open(os.path.join(self.dir, 'carte', 'T1', '007v.txt'), 'w', encoding='utf-8').write(
            'domandaro a Lei\n')
        self.validati = ld.token_validati(self.dir, 'T1', ['007r', '007v'])

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_ordine_della_sorgente(self):
        parole = [w for w, _, _ in self.validati]
        self.assertEqual(parole[:5], ['di', 'uirtuosi', 'costumi,', 'do', '<richiamo:man=>'])

    def test_bozze_senza_falsi_scostamenti(self):
        for bozza in ('// (c. 7r) di uirtuosi costumi, do=/ <richiamo: man=> // (c. 7v) domandaro a Lei',
                      '// (c. 7r)\ndi uirtuosi costumi, do=\n<richiamo: man=>\n// (c. 7v)\ndomandaro a Lei\n',
                      '// (c. 7r) di uirtuosi costumi, do= <richiamo: man=> // (c. 7v) domandaro a Lei'):
            self.assertEqual(ld.scostamenti(ld.token_bozza(bozza), self.validati), [], bozza)

    def test_uguale_dentro_la_riga_ricompone(self):
        self.assertEqual(ld.token_bozza('con gran=/dissime uirtu'), ['con', 'grandissime', 'uirtu'])


class Classi(unittest.TestCase):

    def test_scioglimento_mancato(self):
        self.assertEqual(ld.classe('P.ri', 'P(ad)ri'), ('scioglimento_abbreviazione_mancato', 'scioglimento'))

    def test_scioglimento_errato(self):
        self.assertEqual(ld.classe('S(an)', 'S.'), ('scioglimento_abbreviazione_errato', 'scioglimento'))

    def test_le_altre_classi_non_cambiano(self):
        self.assertEqual(ld.classe('perche', 'perché')[0], 'accentazione_errata')
        self.assertEqual(ld.classe('Madre', 'madre')[0], 'maiuscola_minuscola_errata')
        self.assertEqual(ld.classe('fare,', 'fare')[0], 'punteggiatura_errata')


if __name__ == '__main__':
    unittest.main()
