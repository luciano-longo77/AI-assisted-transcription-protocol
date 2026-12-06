"""Pre-elaborazione: fondo carta, normalizzazione, maschera dell'inchiostro, righe."""
from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np
from skimage.filters import threshold_sauvola


def carica(percorso: str, lato_max: int = 3000) -> np.ndarray:
    """Legge l'immagine in RGB float [0,1]; riduce se il lato maggiore supera lato_max."""
    bgr = cv2.imread(percorso, cv2.IMREAD_COLOR)
    if bgr is None:
        raise FileNotFoundError(percorso)
    h, w = bgr.shape[:2]
    s = lato_max / max(h, w)
    if s < 1:
        bgr = cv2.resize(bgr, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0


def stima_fondo(rgb: np.ndarray) -> np.ndarray:
    """Colore locale della carta: chiusura morfologica (cancella i tratti) + sfocatura.

    Il nucleo deve superare lo spessore del tratto; lo si lega alla dimensione pagina.
    """
    h, w = rgb.shape[:2]
    k = max(15, (min(h, w) // 40) | 1)
    nucleo = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    fondo = cv2.morphologyEx(rgb, cv2.MORPH_CLOSE, nucleo)
    fondo = cv2.GaussianBlur(fondo, (0, 0), k / 2)
    return np.clip(fondo, 1e-3, 1.0)


def normalizza(rgb: np.ndarray, fondo: np.ndarray) -> np.ndarray:
    """Riflettanza relativa alla carta (flat-field): toglie ingiallimento e luce non uniforme.

    La carta diventa ~bianca, l'inchiostro conserva il proprio rapporto cromatico con essa.
    """
    return np.clip(rgb / fondo, 0.0, 1.0)


def maschera_inchiostro(norm: np.ndarray, finestra: int = 0, k: float = 0.2) -> np.ndarray:
    """Maschera binaria dei pixel d'inchiostro (Sauvola sull'oscurità + soglia di contrasto)."""
    grigio = cv2.cvtColor((norm * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    h, w = grigio.shape
    if not finestra:
        finestra = max(25, (min(h, w) // 30) | 1)
    soglia = threshold_sauvola(grigio, window_size=finestra, k=k)
    m = (grigio < soglia) & (grigio < 0.85)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    # scarta le macchie minuscole (rumore, grana della carta)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    area_min = max(4, int(h * w * 2e-6))
    tieni = np.zeros(n, bool)
    tieni[1:] = st[1:, cv2.CC_STAT_AREA] >= area_min
    return tieni[lab]


def nucleo_tratti(maschera: np.ndarray) -> np.ndarray:
    """Pixel interni del tratto (lontani dal bordo): colore non mescolato alla carta."""
    dist = cv2.distanceTransform(maschera.astype(np.uint8), cv2.DIST_L2, 3)
    nucleo = dist >= 1.5
    if nucleo.sum() < 0.15 * max(1, maschera.sum()):
        nucleo = dist >= 1.0
    return nucleo


@dataclass
class Riga:
    indice: int
    y0: int
    y1: int
    x0: int
    x1: int
    etichetta: str = ""            # numero di riga ("4") o interlinea ("3+" = fra r. 3 e r. 4)
    interlineare: bool = False

    @property
    def box(self):
        return (self.x0, self.y0, self.x1, self.y1)


def trova_righe(maschera: np.ndarray, altezza_min: int = 0) -> list[Riga]:
    """Righe di scrittura dal profilo di proiezione orizzontale.

    Adatto a pagine a piena giustezza con righe quasi orizzontali; per pagine con
    marginalia o colonne passare le regioni a mano (vedi --regioni).
    """
    h, w = maschera.shape
    prof = maschera.sum(axis=1).astype(np.float32)
    if prof.max() == 0:
        return []
    liscio = cv2.GaussianBlur(prof.reshape(-1, 1), (1, 0), sigmaX=1, sigmaY=max(1.0, h / 400)).ravel()
    attivo = liscio > 0.08 * np.percentile(liscio[liscio > 0], 90)
    if not altezza_min:
        altezza_min = max(5, h // 200)
    righe, y = [], 0
    while y < h:
        if attivo[y]:
            y0 = y
            while y < h and attivo[y]:
                y += 1
            if y - y0 >= altezza_min:
                cols = np.where(maschera[y0:y].any(axis=0))[0]
                if cols.size and cols[-1] - cols[0] > 3 * (y - y0):
                    righe.append(Riga(len(righe), y0, y, int(cols[0]), int(cols[-1]) + 1))
        y += 1
    return numera(righe)


def numera(righe: list[Riga]) -> list[Riga]:
    """Numera le righe di testo; una banda stretta fra due righe a passo regolare
    (distanza dai vicini < 0,7 del passo mediano) è marcata come interlineare."""
    if len(righe) >= 3:
        c = np.array([(r.y0 + r.y1) / 2 for r in righe])
        passo = np.median(np.diff(c))
        for i in range(1, len(righe) - 1):
            if c[i] - c[i - 1] < 0.7 * passo and c[i + 1] - c[i] < 0.7 * passo \
                    and c[i + 1] - c[i - 1] < 1.4 * passo:
                righe[i].interlineare = True
    n = 0
    for i, r in enumerate(righe):
        r.indice = i
        if r.interlineare:
            r.etichetta = f"{n}+"
        else:
            n += 1
            r.etichetta = str(n)
    return righe


def regioni_da_json(regioni: list[dict]) -> list[Riga]:
    """Regioni fornite dall'editore: [{"x0":..,"y0":..,"x1":..,"y1":..}, ...]."""
    out = [Riga(i, int(r["y0"]), int(r["y1"]), int(r["x0"]), int(r["x1"]),
                str(r.get("etichetta", i + 1)), bool(r.get("interlineare", False))) for i, r in enumerate(regioni)]
    return out
