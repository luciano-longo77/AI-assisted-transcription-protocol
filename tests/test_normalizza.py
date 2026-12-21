"""normalizza.py: i confini di carta e le decisioni di lettura dentro il motore.

  python3 -m unittest tests/test_normalizza.py
"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aiuti import RADICE, script

nz = script('normalizza')


def lessico(**voci):
    lex = {k: (set(v) if isinstance(v, list) else dict(v) if isinstance(v, dict) else v)
           for k, v in nz.VUOTO.items()}
    for k, v in voci.items():
        lex[k] = set(v) if isinstance(lex[k], set) else v
    return lex


class Confini(unittest.TestCase):
    """Una espressione del lessico che attraversa un confine di carta non lo cancella."""

    def test_espressione_sul_confine(self):
        lex = lessico(espressioni={'3° Vin cenzo,': 'terzo Vincenzo,'})
        testo = f'il 3° Vin {nz.CONF} cenzo, e il padre'
        reso, _ = nz.normalizza(testo, lex)
        self.assertEqual(reso.count(nz.CONF), 1)
        self.assertEqual([t.strip() for t in reso.split(nz.CONF)], ['Il terzo Vincenzo,', 'e il padre'])

    def test_espressione_che_aumenta_le_parole(self):
        reso = nz.ricuci_espressione(f'acciò {nz.CONF} che', 'acciò che dunque')
        self.assertEqual(reso.split(), ['acciò', nz.CONF, 'che', 'dunque'])

    def test_repository_una_carta_per_pezzo(self):
        """--carta e --scrivi tagliano il testo sui confini: ne servono tanti quante le carte."""
        ordine, carte = nz.leggi_carte('A31', RADICE, letture=True)
        lex = nz.carica_lessico('A31', RADICE)
        reso, _ = nz.normalizza((' ' + nz.CONF + ' ').join(carte[c] for c in ordine), lex)
        pezzi = [t.strip() for t in reso.split(nz.CONF)]
        self.assertEqual(len(pezzi), len(ordine))
        per_carta = dict(zip(ordine, pezzi))
        self.assertTrue(per_carta['008r'].startswith('resistendo fortemente'))
        self.assertTrue(per_carta['008v'].startswith("all'improviso"))


class LetturaProtetta(unittest.TestCase):
    """La parola decisa dall'editore esce dal motore com'e entrata."""

    def test_le_classi_non_la_toccano(self):
        lex = lessico(maiuscole=['santa'], forme={'Santa': 'Santa'})
        testo = f'la vergine {nz.proteggi("santa,")} e la Santa'
        reso, _ = nz.normalizza(testo, lex)
        self.assertEqual(reso, 'La vergine santa, e la Santa')

    def test_il_periodo_dopo_la_parola_decisa(self):
        """Il segno della parola decisa governa la maiuscola della parola seguente."""
        lex = lessico()
        reso, _ = nz.normalizza(f'madre {nz.proteggi("abbadessa,")} nel quale', lex)
        self.assertEqual(reso, 'Madre abbadessa, nel quale')
        reso, _ = nz.normalizza(f'madre {nz.proteggi("abbadessa.")} nel quale', lex)
        self.assertEqual(reso, 'Madre abbadessa. Nel quale')

    def test_andata_e_ritorno(self):
        for w in ('ritirò', "dall'arcivescovo", 'Sotto', '42,'):
            self.assertTrue(nz.protetta(nz.proteggi(w)))
            self.assertEqual(nz.libera(nz.proteggi(w)), w)


class LessicoFermo(unittest.TestCase):
    """Il lessico sta fermo per tutto il lotto: docs/PARAMETRI.md ne dichiara l impronta."""

    def test_impronta_dichiarata(self):
        import hashlib, re
        par = open(os.path.join(RADICE, 'docs', 'PARAMETRI.md'), encoding='utf-8').read()
        m = re.search(r'Il lessico sta fermo.*?sha256\s+`([0-9a-f]{64})`', par, re.S)
        self.assertIsNotNone(m, 'PARAMETRI.md non dichiara l impronta del lessico')
        lex = open(os.path.join(RADICE, 'norma', 'A31-lessico.json'), 'rb').read()
        self.assertEqual(hashlib.sha256(lex).hexdigest(), m.group(1),
                         'il lessico e cambiato a lotto aperto: si reimpara alla chiusura del lotto')


if __name__ == '__main__':
    unittest.main()
