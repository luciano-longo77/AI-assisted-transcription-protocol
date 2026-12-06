import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))

from manink import analisi, inchiostri, rapporto  # noqa: E402
import sintetico as S  # noqa: E402


@pytest.fixture(scope="module")
def lotto(tmp_path_factory):
    d = tmp_path_factory.mktemp("pagine")
    # c1: mano A in bruno; c2: mano A (r.1-5) poi mano B (r.6-12), tutto in bruno,
    #     con un'aggiunta interlineare in rosso sopra la r.3
    p1 = [("A", S.BRUNO)] * 12
    p2 = [("A", S.BRUNO)] * 5 + [("B", S.BRUNO)] * 7
    S.salva(str(d / "c1.png"), S.pagina(p1, seme=1))
    S.salva(str(d / "c2.png"), S.pagina(p2, seme=2, aggiunte=[(2, "et sic", S.ROSSO)]))
    return d, p1 + p2


def test_nomi_tinte():
    assert inchiostri.nomina(25, 1, 1) == "nero"
    assert inchiostri.nomina(45, 40, 25) == "rosso"
    assert inchiostri.nomina(35, 8, 20).startswith("bruno")
    assert inchiostri.nomina(40, 5, -30) == "blu"


def test_inchiostri_e_mani(lotto, tmp_path):
    d, verita = lotto
    ris = analisi.analizza([str(d / "c1.png"), str(d / "c2.png")])
    nomi = [i.nome for i in ris["inchiostri"]]
    assert len(nomi) == 2, nomi
    assert nomi[0].startswith("bruno") and "rosso" in nomi[1]

    tutte = [s for s in ris["segmenti"] if s.parte == 0]
    princ = [s for s in tutte if not s.riga.endswith("+")]
    assert len(princ) == len(verita), len(princ)
    # tutte le righe principali in bruno (ink1)
    assert all(s.inchiostro == "ink1" for s in princ)
    # l'aggiunta rossa è riconosciuta come parte in altro inchiostro (o riga a sé) in c2
    inter = [s for s in tutte if s.riga.endswith("+")]
    assert [(s.immagine, s.riga, s.inchiostro) for s in inter] == [("c2.png", "2+", "ink2")]

    # mani: le righe A e B separate, indipendentemente dall'inchiostro
    vere = np.array([m for m, _ in verita])
    trovate = np.array([s.mano for s in princ])
    for m in set(trovate):
        sel = vere[trovate == m]
        assert (sel == sel[0]).mean() >= 0.9, (m, sel)
    assert len(set(trovate)) == 2
    cambi = [s for s in princ if s.cambio_mano]
    assert any(s.immagine == "c2.png" and s.riga == "6" for s in cambi)

    analisi.salva_json(ris, str(tmp_path / "a.json"))
    rapporto.csv_segmenti(ris, str(tmp_path / "s.csv"))
    rapporto.proposte_tei(ris, str(tmp_path / "t.xml"))
    rapporto.sovrapposizioni(ris, str(tmp_path))
    import xml.dom.minidom
    xml.dom.minidom.parse(str(tmp_path / "t.xml"))
    assert (tmp_path / "c2_inchiostri.png").exists()


def test_riferimenti(lotto, tmp_path):
    d, _ = lotto
    for m in "AB":
        (tmp_path / m).mkdir()
        S.salva(str(tmp_path / m / "camp.png"), S.pagina([(m, S.NERO)] * 6, seme=7))
    rif = {m: [str(tmp_path / m / "camp.png")] for m in "AB"}
    ris = analisi.analizza([str(d / "c2.png")], riferimenti=rif)
    princ = [s for s in ris["segmenti"] if s.parte == 0 and not s.riga.endswith("+")]
    att = [s.mano for s in princ]
    assert att[:5].count("A") >= 4 and att[5:].count("B") >= 6, att


def test_nessuna_divisione_spuria(lotto):
    """Una carta in una sola mano e un solo inchiostro non va spezzata."""
    d, _ = lotto
    ris = analisi.analizza([str(d / "c1.png")])
    assert len(ris["inchiostri"]) == 1
    assert {s.mano for s in ris["segmenti"] if s.mano} == {"h1"}
    assert not any(s.cambio_mano for s in ris["segmenti"])
