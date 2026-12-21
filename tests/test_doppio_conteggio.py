"""Nessun intervento contato due volte fra lo storico e il lotto in misura.

  python3 -m unittest tests/test_doppio_conteggio.py

log/<T>/storico/ tiene il registro del lotto 1 e l'esecuzione dell'unità 7 sotto
Prompt A v1.7 (A-055…A-071, fuori misura per D3); log/<T>/img0xx.csv tengono il
lotto 2, log/<T>/B-lotto-N.csv il livello B del lotto. Il test fallisce se
metriche.py legge righe da storico/, se un ID del lotto 2 compare anche nello
storico, o se in log/A31/ c'è un csv con la colonna LIVELLO che non sia il log di
un'unità o del livello B di un lotto (metriche.py lo conterebbe come log).
"""
import csv, glob, os, re, shutil, tempfile, unittest

from aiuti import RADICE, script

metriche = script('metriche')


def ids(percorsi):
    fuori = []
    for p in percorsi:
        with open(p, encoding='utf-8', newline='') as f:
            r = csv.DictReader(f)
            if 'ID_ERRORE' in (r.fieldnames or []):
                fuori += [x['ID_ERRORE'] for x in r]
    return fuori


class TestimoneCostruito(unittest.TestCase):
    """Lo storico ha le stesse colonne del log: lo separa solo la cartella."""

    CAMPI = ['ID_ERRORE', 'LIVELLO', 'LUOGO', 'TIPO_ERRORE', 'CORREZIONE_UMANA']

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        d = os.path.join(self.dir, 'log', 'T')
        os.makedirs(os.path.join(d, 'storico'))
        self.scrivi(os.path.join(d, 'storico', 'LOG_ERRORI.csv'), 'S', 3)
        self.scrivi(os.path.join(d, 'img001.csv'), 'L', 2)

    def scrivi(self, p, prefisso, n):
        with open(p, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=self.CAMPI)
            w.writeheader()
            for i in range(n):
                w.writerow({'ID_ERRORE': f'{prefisso}-{i:03d}', 'LIVELLO': 'A',
                            'LUOGO': f'c. 1r, r. {i}', 'TIPO_ERRORE': 'confusione_grafica',
                            'CORREZIONE_UMANA': 'x'})

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_storico_non_letto(self):
        lette = [r['ID_ERRORE'] for r in metriche.leggi_log(self.dir, 'T')]
        self.assertEqual(lette, ['L-000', 'L-001'])

    def test_il_test_se_ne_accorgerebbe(self):
        """Un csv di storico spostato in alto verrebbe contato: è il caso da impedire."""
        shutil.copy(os.path.join(self.dir, 'log', 'T', 'storico', 'LOG_ERRORI.csv'),
                    os.path.join(self.dir, 'log', 'T', 'LOG_ERRORI.csv'))
        lette = [r['ID_ERRORE'] for r in metriche.leggi_log(self.dir, 'T')]
        self.assertTrue(any(i.startswith('S-') for i in lette))


class Repository(unittest.TestCase):

    T = 'A31'

    def setUp(self):
        self.base = os.path.join(RADICE, 'log', self.T)
        self.storico = sorted(glob.glob(os.path.join(self.base, 'storico', '*.csv')))
        self.lotto = sorted(glob.glob(os.path.join(self.base, 'img*.csv'))
                            + glob.glob(os.path.join(self.base, 'B-lotto-*.csv')))
        if not self.storico or not self.lotto:
            self.skipTest('storico o log del lotto assenti')

    def test_metriche_non_legge_lo_storico(self):
        lette = [r.get('ID_ERRORE', '') for r in metriche.leggi_log(RADICE, self.T)]
        comuni = set(lette) & set(ids(self.storico))
        self.assertFalse(comuni, f'metriche.py legge righe dello storico: {sorted(comuni)[:10]}')
        self.assertEqual(sorted(lette), sorted(ids(self.lotto)),
                         'metriche.py legge righe che non vengono dai log delle unità')

    def test_nessun_id_del_lotto_nello_storico(self):
        lotto = ids(self.lotto)
        self.assertEqual(len(lotto), len(set(lotto)), 'ID ripetuti nel log del lotto')
        comuni = set(lotto) & set(ids(self.storico))
        self.assertFalse(comuni, f'ID del lotto 2 anche nello storico: {sorted(comuni)[:10]}')

    def test_unita_7_fuori_misura(self):
        """D3: A-055…A-071 (unità 7 sotto v1.7) restano nello storico e fuori misura."""
        unita7 = {f'A-{n:03d}' for n in range(55, 72)}
        self.assertTrue(unita7 <= set(ids(self.storico)))
        self.assertFalse(unita7 & {r.get('ID_ERRORE', '') for r in metriche.leggi_log(RADICE, self.T)})

    def test_solo_log_di_unita_con_LIVELLO(self):
        for p in glob.glob(os.path.join(self.base, '*.csv')):
            with open(p, encoding='utf-8', newline='') as f:
                campi = csv.DictReader(f).fieldnames or []
            if 'LIVELLO' in campi:
                self.assertRegex(os.path.basename(p), r'^(img\d{3}|B-lotto-\d+)\.csv$',
                                 f'{p}: csv con LIVELLO che metriche.py leggerebbe come log')


if __name__ == '__main__':
    unittest.main()
