"""genera.py: lo scioglimento fra tonde scritto nella carta (regime R1).

  python3 -m unittest tests/test_genera.py
"""
import os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

ge = script('genera')


class Sciolto(unittest.TestCase):

    def test_tonde_diventano_ex(self):
        self.assertEqual(ge.riga_tei('dei P(ad)ri Predicatori', {}),
                         'dei <expan>P<ex>ad</ex>ri</expan> Predicatori')

    def test_segno_fuori_dallo_scioglimento(self):
        self.assertEqual(ge.riga_tei('di Pal(er)mo, e', {}),
                         'di <expan>Pal<ex>er</ex>mo</expan>, e')

    def test_abbreviazione_del_lessico_intatta(self):
        ab = ge.piano({'P.re': {'expan': 'P<ex>ad</ex>re'}})
        self.assertEqual(ge.riga_tei('il P.re', ab),
                         'il <choice><abbr>P.re</abbr><expan>P<ex>ad</ex>re</expan></choice>')

    def test_nessuna_tonda_nel_corpo(self):
        """Nel TEI diplomatico generato le tonde delle carte sono tutte codificate."""
        x = open(os.path.join(RADICE, 'tei', 'A31_diplomatica.xml'), encoding='utf-8').read()
        corpo = x.split('<body>')[1].split('</body>')[0]
        corpo = re.sub(r'<note\b.*?</note>', '', corpo, flags=re.S)
        self.assertNotRegex(corpo, r'\w\(\w+\)')


if __name__ == '__main__':
    unittest.main()
