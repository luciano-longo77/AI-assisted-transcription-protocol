"""Il perimetro della misura: finestra e denominatore poggiano sulle stesse facciate.

  python3 -m unittest tests/test_metriche.py

Fallisce se il numero di facciate della finestra e l'insieme delle facciate su
cui si contano le parole non coincidono, sul repository e su un testimone
costruito apposta con un'unita senza carte validate.
"""
import csv, importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest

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



class M4PerModello(unittest.TestCase):
    """M4 per classe e per modello, e la scrittura di ESITO riga per riga."""

    CAMPI = ['ID_ERRORE', 'LIVELLO', 'SEGMENTO', 'LUOGO', 'N_INTERVENTI', 'TIPO_ERRORE',
             'CORREZIONE_UMANA', 'ESITO', 'MODELLO']

    def riga(self, i, seg, luogo, tipo, corr, modello, esito=''):
        return dict(zip(self.CAMPI, [i, 'A', seg, luogo, '1', tipo, corr, esito, modello]))

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.righe = [
            # accentazione: stessa correzione in due unita per Claude -> sistematica per Claude
            self.riga('A-1', 'cc. 1r-1v', 'c. 1r, r. 1', 'accentazione_errata', 'più', 'Claude'),
            self.riga('A-2', 'cc. 2r-2v', 'c. 2r, r. 1', 'accentazione_errata', 'più', 'Claude'),
            # per Gemini un solo punto, sotto soglia su 1000 parole
            self.riga('A-3', 'cc. 1r-1v', 'c. 1r, r. 1', 'accentazione_errata', 'più', 'Gemini'),
            self.riga('A-4', 'cc. 1r-1v', 'c. 1r, r. 2', 'grafia_errata', 'così', 'Gemini',
                      'non_delegabile'),
            self.riga('A-5', 'cc. 9r-9v', 'c. 9r, r. 1', 'grafia_errata', 'così', 'Gemini')]
        self.p = os.path.join(self.dir, 'img001.csv')
        with open(self.p, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=self.CAMPI, lineterminator='\n')
            w.writeheader()
            w.writerows(self.righe)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def per_modello(self, piena=True):
        A = self.righe[:4]       # A-5 sta fuori dai segmenti misurati
        return {m: metriche.verdetti([r for r in A if r['MODELLO'] == m], 1000, piena)
                for m in ('Claude', 'Gemini')}

    def test_verdetto_per_modello(self):
        v = self.per_modello()
        self.assertEqual(v['Claude']['accentazione_errata'][3], 'ricorrente (intervento sistematico)')
        self.assertEqual(v['Gemini']['accentazione_errata'][3], 'stabilizzato')
        # tutte le fonti insieme: stesso punto, un intervento, e la classe resta sistematica
        tot = metriche.verdetti(self.righe[:4], 1000, True)
        self.assertEqual(tot['accentazione_errata'][1], 2)
        self.assertTrue(tot['accentazione_errata'][3].startswith('ricorrente'))

    def test_finestra_incompleta(self):
        v = self.per_modello(piena=False)
        self.assertEqual(v['Gemini']['accentazione_errata'][3], 'finestra incompleta')

    def test_theta_dichiarato(self):
        v = metriche.verdetti(self.righe[2:3], 1000, True, theta=0.5)
        self.assertEqual(v['accentazione_errata'][3], 'ricorrente')

    def test_scrivi_esito(self):
        n = metriche.scrivi_esito([self.p], {'cc. 1r-1v', 'cc. 2r-2v'}, self.per_modello())
        with open(self.p, encoding='utf-8', newline='') as f:
            e = {r['ID_ERRORE']: r['ESITO'] for r in csv.DictReader(f)}
        self.assertEqual(e, {'A-1': 'ricorrente', 'A-2': 'ricorrente', 'A-3': 'stabilizzato',
                             'A-4': 'non_delegabile', 'A-5': ''})
        self.assertEqual(n, 3)
        self.assertEqual(metriche.scrivi_esito([self.p], {'cc. 1r-1v', 'cc. 2r-2v'},
                                               self.per_modello()), 0)

    def test_decisione_dell_editore_resta(self):
        with open(self.p, encoding='utf-8', newline='') as f:
            righe = list(csv.DictReader(f))
        righe[2]['ESITO'] = 'ricorrente'
        campi = self.CAMPI + ['NOTE']
        for r in righe:
            r['NOTE'] = ''
        righe[2]['NOTE'] = "verdetto M4: stabilizzato; decisione dell'editore: ricorrente, causa unica"
        with open(self.p, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=campi, lineterminator='\n')
            w.writeheader()
            w.writerows(righe)
        metriche.scrivi_esito([self.p], {'cc. 1r-1v', 'cc. 2r-2v'}, self.per_modello())
        with open(self.p, encoding='utf-8', newline='') as f:
            e = {r['ID_ERRORE']: r['ESITO'] for r in csv.DictReader(f)}
        self.assertEqual(e['A-3'], 'ricorrente', 'il verdetto mutato dall editore non si riscrive')
        self.assertEqual(e['A-1'], 'ricorrente')

    def test_scioglimento_del_lotto_2(self):
        """Le quattro righe di scioglimento_abbreviazione_mancato: ricorrente per decisione."""
        if not os.path.exists(os.path.join(RADICE, 'log', 'A31', 'img012.csv')):
            self.skipTest('log del lotto 2 assente')
        r = [x for x in metriche.leggi_log(RADICE, 'A31')
             if x['TIPO_ERRORE'] == 'scioglimento_abbreviazione_mancato']
        self.assertEqual(sorted(x['ID_ERRORE'] for x in r), ['A-251', 'A-260', 'A-312', 'A-313'])
        for x in r:
            self.assertEqual(x['ESITO'], 'ricorrente')
            self.assertIn("verdetto M4: stabilizzato; decisione dell'editore: ricorrente, causa unica "
                          "(regola dello scioglimento introdotta nel lotto 2)", x['NOTE'])

    def test_esito_del_lotto_2(self):
        """Ogni riga A misurata porta il verdetto della sua classe per il suo modello."""
        if not os.path.exists(os.path.join(RADICE, 'log', 'A31', 'img012.csv')):
            self.skipTest('log del lotto 2 assente')
        incluse, _ = metriche.perimetro(RADICE, 'A31')
        facciate = [f for _, ff in incluse for f in ff]
        n = metriche.parole(RADICE, 'A31', facciate)
        dentro = {metriche.segmento(ff) for _, ff in incluse}
        A = [r for r in metriche.leggi_log(RADICE, 'A31') if r['LIVELLO'] == 'A' and r['SEGMENTO'] in dentro]
        piena = len(facciate) >= metriche.FINESTRA
        for r in A:
            if r['ESITO'] == 'non_delegabile' or metriche.DECISA_DALL_EDITORE in r['NOTE']:
                continue
            v = metriche.verdetti([x for x in A if x['MODELLO'] == r['MODELLO']], n, piena)
            self.assertEqual(r['ESITO'], metriche.voce(v[r['TIPO_ERRORE']][3]), r['ID_ERRORE'])



class LivelloBPassate(unittest.TestCase):
    """Le passate cieche del livello B: unita dalla carta del LUOGO, denominatore dal B validato."""

    U = [('001', ['001r', '001v']), ('002', ['002r', '002v'])]

    def riga(self, i, luogo, tipo, corr, modello):
        return {'ID_ERRORE': i, 'LIVELLO': 'B', 'SEGMENTO': 'cc. 1r-9v', 'LUOGO': luogo,
                'N_INTERVENTI': '1', 'TIPO_ERRORE': tipo, 'CORREZIONE_UMANA': corr,
                'ESITO': '', 'MODELLO': modello, 'NOTE': ''}

    def test_carta_del_luogo(self):
        self.assertEqual(metriche.carta_del_luogo('c. 5v, p. 78'), '005v')
        self.assertEqual(metriche.carta_del_luogo('c. 10r, p. 2'), '010r')
        self.assertIsNone(metriche.carta_del_luogo('cc. 5v-6r'))

    def test_unita_dalla_carta_e_sistematico(self):
        righe = [self.riga('B-1', 'c. 1r, p. 3', 'punteggiatura_errata', 'dire', 'Claude'),
                 self.riga('B-2', 'c. 2v, p. 9', 'punteggiatura_errata', 'dire', 'Claude'),
                 self.riga('B-3', 'c. 9r, p. 1', 'punteggiatura_errata', 'dire', 'Claude')]
        B = metriche.righe_B(righe, self.U)
        self.assertEqual([r['SEGMENTO'] for r in B], ['cc. 1r-1v', 'cc. 2r-2v'])
        v = metriche.verdetti(B, 1000, True)
        self.assertEqual(v['punteggiatura_errata'][3], 'ricorrente (intervento sistematico)')

    def test_parole_del_B_validato(self):
        d = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(d, 'carte', 'T1', 'livello-B'))
            open(os.path.join(d, 'carte', 'T1', 'livello-B', 'B-validato.md'), 'w', encoding='utf-8').write(
                '# T\n\n## Testo\n\n**(frontespizio)** La Vita.\n\n**1.** Nacque / **(c. 1r)** questa '
                'madre santa / **(c. 1v)** in Palermo.\n')
            self.assertEqual(metriche.parole_B(d, 'T1', ['001r', '001v']), 5)
            self.assertEqual(metriche.parole_B(d, 'T1', ['frontespizio']), 3)
        finally:
            shutil.rmtree(d)

    def test_esito_del_livello_B_del_lotto_2(self):
        """Ogni riga B misurata porta il verdetto della sua classe per il suo modello."""
        if not os.path.exists(os.path.join(RADICE, 'log', 'A31', 'B-lotto-2.csv')):
            self.skipTest('log B del lotto 2 assente')
        incluse, _ = metriche.perimetro(RADICE, 'A31')
        facciate = [f for _, ff in incluse for f in ff]
        B = metriche.righe_B(metriche.leggi_log(RADICE, 'A31'), incluse)
        n = metriche.parole_B(RADICE, 'A31', facciate)
        self.assertEqual((len(B), n), (118, 1010))
        for r in B:
            v = metriche.verdetti([x for x in B if x['MODELLO'] == r['MODELLO']], n, True)
            self.assertEqual(r['ESITO'], metriche.voce(v[r['TIPO_ERRORE']][3]), r['ID_ERRORE'])


if __name__ == '__main__':
    unittest.main()
