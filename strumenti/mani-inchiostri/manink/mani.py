"""Distinzione delle mani: descrittori di scrittura per riga o regione.

Descrittori (indipendenti dal testo, adatti al confronto fra scriventi):
  - hinge (Bulacu & Schomaker 2007): istogramma congiunto delle direzioni dei due
    rami del contorno in ogni punto -> curvatura e modulo del tratto;
  - direzioni del contorno (istogramma a 12 classi);
  - inclinazione (slant) dominante;
  - spessore del tratto (media, variabilità) relativo al corpo della riga;
  - proporzioni: corpo (x-height) / altezza riga, densità d'inchiostro, ampiezza delle
    componenti connesse (legature: scrittura più o meno corsiva).
"""
from __future__ import annotations

import cv2
import numpy as np
from skimage.morphology import skeletonize

N_DIR = 12
PASSO_HINGE = 5


def _contorni(m: np.ndarray):
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    return [c[:, 0, :].astype(np.float32) for c in cs if len(c) >= 2 * PASSO_HINGE + 2]


def hinge(m: np.ndarray, n: int = N_DIR, passo: int = PASSO_HINGE):
    """Restituisce (hinge [n*(n-1)/2], direzioni [n]) normalizzati."""
    H = np.zeros((n, n))
    Dh = np.zeros(n)
    for c in _contorni(m):
        avanti = np.roll(c, -passo, axis=0) - c
        indietro = np.roll(c, passo, axis=0) - c
        a1 = np.arctan2(-avanti[:, 1], avanti[:, 0]) % (2 * np.pi)
        a2 = np.arctan2(-indietro[:, 1], indietro[:, 0]) % (2 * np.pi)
        q1 = (a1 / (2 * np.pi) * n).astype(int) % n
        q2 = (a2 / (2 * np.pi) * n).astype(int) % n
        np.add.at(H, (np.minimum(q1, q2), np.maximum(q1, q2)), 1)
        np.add.at(Dh, (a1 / np.pi * n / 2).astype(int) % n, 1)  # direzione su [0, π)
    iu = np.triu_indices(n, 1)
    h = H[iu]
    return h / max(h.sum(), 1), Dh / max(Dh.sum(), 1)


def inclinazione(m: np.ndarray) -> float:
    """Angolo (gradi, + = verso destra) che rende massima la nitidezza del profilo
    verticale dopo deformazione di taglio: stima classica dello slant."""
    h, w = m.shape
    img = m.astype(np.float32)
    migliore, val = 0.0, -1
    for ang in range(-45, 46, 3):
        t = np.tan(np.radians(ang))
        M = np.float32([[1, t, -t * h / 2], [0, 1, 0]])
        s = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_NEAREST)
        p = s.sum(0)
        v = float((p ** 2).sum())
        if v > val:
            migliore, val = float(ang), v
    return migliore


def corpo(m: np.ndarray) -> tuple[float, float]:
    """(altezza corpo / altezza riga, posizione relativa del corpo) dal profilo orizzontale."""
    p = m.sum(1).astype(np.float32)
    if p.max() == 0:
        return 0.0, 0.5
    righe = np.where(p >= 0.5 * p.max())[0]
    estese = np.where(p > 0)[0]
    alt = max(1, estese[-1] - estese[0] + 1)
    return (righe[-1] - righe[0] + 1) / alt, ((righe[0] + righe[-1]) / 2 - estese[0]) / alt


def spessore(m: np.ndarray, alt_corpo: float) -> tuple[float, float]:
    sk = skeletonize(m)
    if sk.sum() == 0:
        return 0.0, 0.0
    d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3)[sk] * 2
    base = max(alt_corpo, 1.0)
    return float(d.mean() / base), float(d.std() / max(d.mean(), 1e-6))


def componenti(m: np.ndarray, alt_corpo: float) -> tuple[float, float]:
    n, _, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    if n <= 1:
        return 0.0, 0.0
    larg = st[1:, cv2.CC_STAT_WIDTH].astype(np.float32)
    larg = larg[st[1:, cv2.CC_STAT_AREA] > 3]
    if larg.size == 0:
        return 0.0, 0.0
    base = max(alt_corpo, 1.0)
    return float(np.median(larg) / base), float(np.percentile(larg, 90) / base)


NOMI_SCALARI = ["inclinazione", "corpo_rel", "corpo_pos", "spessore_rel", "spessore_var",
                "densita", "comp_larg_med", "comp_larg_p90"]


def descrittori(m: np.ndarray) -> dict:
    """Descrittori di una regione binaria (True = inchiostro)."""
    m = m.astype(bool)
    ys, xs = np.where(m)
    if len(ys) < 50:
        return {}
    m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h_, d_ = hinge(m)
    cr, cp = corpo(m)
    alt_corpo = cr * m.shape[0]
    sp, spv = spessore(m, alt_corpo)
    cm, c90 = componenti(m, alt_corpo)
    return {
        "hinge": h_, "direzioni": d_,
        "scalari": np.array([inclinazione(m) / 45, cr, cp, sp, spv,
                             float(m.mean()), cm, c90], np.float64),
    }


def vettore(desc: dict, peso_hinge: float = 1.0, peso_dir: float = 0.5, peso_sc: float = 1.0) -> np.ndarray:
    """Concatena i descrittori; gli istogrammi in radice (distanza di Hellinger)."""
    return np.concatenate([peso_hinge * np.sqrt(desc["hinge"]),
                           peso_dir * np.sqrt(desc["direzioni"]),
                           peso_sc * desc["scalari"]])


def standardizza(X: np.ndarray, n_ist: int) -> np.ndarray:
    """Standardizza solo la parte scalare (gli istogrammi restano su scala Hellinger),
    e la scala in modo che il suo peso sia comparabile a quello degli istogrammi."""
    X = X.copy()
    sc = X[:, n_ist:]
    mu, sd = sc.mean(0), sc.std(0)
    sd[sd < 1e-9] = 1
    X[:, n_ist:] = (sc - mu) / sd * 0.15
    return X


def raggruppa_mani(X: np.ndarray, n_mani: int | None = None, k_max: int = 4):
    """Clustering agglomerativo (Ward). Se n_mani non è dato, lo sceglie col
    coefficiente di silhouette, ma accetta >1 mano solo se la separazione è netta."""
    from sklearn.cluster import AgglomerativeClustering
    from sklearn.metrics import silhouette_score
    n = len(X)
    if n < 2:
        return np.zeros(n, int), 0.0
    if n_mani:
        lab = AgglomerativeClustering(n_clusters=min(n_mani, n), linkage="ward").fit_predict(X)
        sil = silhouette_score(X, lab) if 1 < len(set(lab)) < n else 0.0
        return lab, float(sil)
    migliore, sil_max = np.zeros(n, int), 0.0
    for k in range(2, min(k_max, n - 1) + 1):
        lab = AgglomerativeClustering(n_clusters=k, linkage="ward").fit_predict(X)
        if min(np.bincount(lab)) < 2:
            continue
        s = silhouette_score(X, lab)
        if s > sil_max:
            migliore, sil_max = lab, s
    if sil_max < 0.25:   # separazione debole: si dichiara una sola mano
        return np.zeros(n, int), float(sil_max)
    return migliore, float(sil_max)


def confidenze(X: np.ndarray, lab: np.ndarray) -> np.ndarray:
    """Margine relativo fra il centroide assegnato e il più vicino degli altri (0..1)."""
    k = lab.max() + 1
    if k < 2:
        return np.ones(len(X))
    C = np.stack([X[lab == i].mean(0) for i in range(k)])
    D = np.linalg.norm(X[:, None, :] - C[None], axis=2)
    proprio = D[np.arange(len(X)), lab]
    D[np.arange(len(X)), lab] = np.inf
    altro = D.min(1)
    return np.clip((altro - proprio) / np.maximum(altro, 1e-9), 0, 1)


class Riferimenti:
    """Classificatore a centroidi su campioni di mano già attribuiti dall'editore."""

    def __init__(self):
        self.nomi: list[str] = []
        self.centri: list[np.ndarray] = []
        self.X: np.ndarray | None = None

    def addestra(self, campioni: dict[str, list[np.ndarray]]):
        self.nomi = sorted(campioni)
        tutti = np.concatenate([np.stack(campioni[n]) for n in self.nomi])
        self.mu = tutti.mean(0)
        self.sd = tutti.std(0) + 1e-6
        self.centri = [((np.stack(campioni[n]) - self.mu) / self.sd).mean(0) for n in self.nomi]
        # raggio tipico di ciascuna mano: oltre, la riga è "non attribuita"
        self.raggi = [float(np.percentile(np.linalg.norm((np.stack(campioni[n]) - self.mu) / self.sd - c, axis=1), 90))
                      if len(campioni[n]) > 1 else np.inf for n, c in zip(self.nomi, self.centri)]
        return self

    def attribuisci(self, x: np.ndarray):
        z = (x - self.mu) / self.sd
        d = np.array([np.linalg.norm(z - c) for c in self.centri])
        o = np.argsort(d)
        i = int(o[0])
        conf = 1.0 if len(d) == 1 else float(np.clip((d[o[1]] - d[i]) / d[o[1]], 0, 1))
        fuori = d[i] > 1.5 * self.raggi[i]
        return (None if fuori else self.nomi[i]), conf, float(d[i])
