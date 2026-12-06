"""Distinzione degli inchiostri per colore: firma di densità ottica + descrizione CIELAB."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from skimage.color import deltaE_ciede2000, rgb2lab
from sklearn.mixture import GaussianMixture

@dataclass
class Inchiostro:
    id: str
    lab: tuple[float, float, float]
    rgb_hex: str
    quota: float                     # frazione dei pixel d'inchiostro
    nome: str                        # etichetta descrittiva, NON identificazione chimica
    tinta_gradi: float
    croma: float
    dispersione: float = 0.0         # distanza media (gradi) delle firme dal centro
    firma_od: tuple[float, float] = (0.0, 0.0)
    note: list[str] = field(default_factory=list)


def _hex(rgb):
    r, g, b = (np.clip(np.asarray(rgb), 0, 1) * 255).round().astype(int)
    return f"#{r:02x}{g:02x}{b:02x}"


def nomina(L: float, a: float, b: float) -> str:
    """Nome descrittivo della tinta sulla riflettanza normalizzata alla carta.

    Le soglie sono empiriche e vanno tarate sul testimone (vedi README): servono a
    leggere il risultato, non a classificare la natura dell'inchiostro.
    """
    C = float(np.hypot(a, b))
    h = float(np.degrees(np.arctan2(b, a)) % 360)
    if C < 6:
        if L < 35:
            return "nero"
        return "grigio" if L < 65 else "grigio chiaro (sbiadito)"
    if (h >= 330 or h < 45) and C >= 18:
        return "rosso"
    if 200 <= h < 300 and C >= 8:
        return "blu" if L < 60 else "azzurro (sbiadito)"
    if 130 <= h < 200 and C >= 8:
        return "verde"
    if 45 <= h < 100:
        if L < 40:
            return "bruno scuro"
        return "bruno" if L < 65 else "bruno chiaro (sbiadito)"
    if 300 <= h < 330:
        return "violetto"
    if 100 <= h < 130:
        return "giallo-bruno"
    return "rossastro" if C >= 10 else "nero-bruno"


# --- spazio di separazione: direzione della densità ottica ------------------------
# Per un inchiostro traslucido (legge di Beer-Lambert) la densità ottica OD = -log R
# di ciascun canale cresce in proporzione al carico d'inchiostro: il VETTORE OD
# cambia lunghezza (tratto più o meno carico, bordo sfumato) ma non direzione.
# La direzione è quindi la "firma cromatica" dell'inchiostro, quasi indipendente
# da pressione e spessore (cfr. color deconvolution, Ruifrok & Johnston 2001).
_E1 = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)
_E2 = np.array([1.0, 1.0, -2.0]) / np.sqrt(6)
OD_MIN = 0.45          # somma minima di OD sui tre canali per usare un pixel nella stima


def densita_ottica(rgb_px: np.ndarray) -> np.ndarray:
    return -np.log(np.clip(rgb_px, 1 / 255, 1.0))


def firma(od: np.ndarray) -> np.ndarray:
    """Coordinate (gradi, circa) della direzione OD sul piano ortogonale al grigio."""
    u = od / np.maximum(np.linalg.norm(od, axis=1, keepdims=True), 1e-9)
    return np.degrees(np.stack([u @ _E1, u @ _E2], 1))


def pixel_stima(norm: np.ndarray, nucleo: np.ndarray):
    """(firma, Lab, OD totale) dei pixel interni ai tratti abbastanza carichi."""
    px = norm[nucleo]
    od = densita_ottica(px)
    sel = od.sum(1) >= OD_MIN
    if sel.sum() < 200:
        sel = od.sum(1) >= OD_MIN / 3
    lab = rgb2lab(px[sel].reshape(-1, 1, 3)).reshape(-1, 3)
    return firma(od[sel]), lab, od[sel].sum(1)


def raggruppa(F: np.ndarray, k_max: int = 6, soglia_fusione: float = 4.0,
              quota_min: float = 0.002, campione: int = 40000, seme: int = 0,
              k_fisso: int | None = None, separabilita_min: float = 2.0):
    """GMM sulla firma OD con k scelto per BIC, poi fusione dei gruppi la cui firma
    dista meno di soglia_fusione gradi, o che non sono separabili rispetto alla loro
    dispersione (distanza / dispersione congiunta < separabilita_min: il GMM tende a
    spezzare in due una nube allungata), e dei gruppi esigui (< quota_min dei pixel).

    Restituisce (centri_firma [k,2], etichette dei pixel F).
    """
    rng = np.random.default_rng(seme)
    X = F if len(F) <= campione else F[rng.choice(len(F), campione, replace=False)]
    ks = [k_fisso] if k_fisso else range(1, k_max + 1)
    migliore, bic_min = None, np.inf
    for k in ks:
        if len(X) < 10 * k:
            break
        g = GaussianMixture(k, covariance_type="full", random_state=seme, n_init=2).fit(X)
        bic = g.bic(X)
        if bic < bic_min:
            migliore, bic_min = g, bic
    et = migliore.predict(X)
    centri = np.array([np.median(X[et == i], axis=0) if (et == i).any() else migliore.means_[i]
                       for i in range(migliore.n_components)])
    quote = np.bincount(et, minlength=len(centri)) / len(et)

    gruppi = [[i] for i in range(len(centri))]

    def centro(g):
        return np.median(X[np.isin(et, g)], axis=0)

    def spread(g):
        sel = X[np.isin(et, g)]
        return float(np.sqrt(((sel - np.median(sel, axis=0)) ** 2).sum(1).mean()))

    while len(gruppi) > 1 and k_fisso is None:
        C = np.array([centro(g) for g in gruppi])
        S = np.array([spread(g) for g in gruppi])
        Q = np.array([quote[g].sum() for g in gruppi])
        D = np.linalg.norm(C[:, None] - C[None], axis=2)
        # separabilità: distanza fra i centri in unità di dispersione congiunta
        R = D / np.sqrt(S[:, None] ** 2 + S[None] ** 2 + 1e-9)
        np.fill_diagonal(D, np.inf)
        np.fill_diagonal(R, np.inf)
        piccolo = int(np.argmin(Q))
        if D.min() < soglia_fusione:
            i, j = np.unravel_index(np.argmin(D), D.shape)
        elif R.min() < separabilita_min:
            i, j = np.unravel_index(np.argmin(R), R.shape)
        elif Q[piccolo] < quota_min:
            i, j = piccolo, int(np.argmin(D[piccolo]))
        else:
            break
        gruppi[i] += gruppi[j]
        del gruppi[j]
    ordine = np.argsort([-quote[g].sum() for g in gruppi])
    finali = np.array([centro(gruppi[o]) for o in ordine])
    return finali, assegna(F, finali)


def assegna(F: np.ndarray, centri: np.ndarray) -> np.ndarray:
    if len(F) == 0:
        return np.zeros(0, int)
    return np.linalg.norm(F[:, None] - centri[None], axis=2).argmin(1)


def descrivi(centri: np.ndarray, F: np.ndarray, lab: np.ndarray, od: np.ndarray,
             et: np.ndarray) -> list[Inchiostro]:
    """Il colore riportato è quello del tratto a pieno carico (metà più densa dei pixel)."""
    from skimage.color import lab2rgb
    out = []
    n = max(1, len(et))
    for i, c in enumerate(centri):
        sel = et == i
        if sel.any():
            soglia = np.median(od[sel])
            L, a, b = map(float, np.median(lab[sel & (od >= soglia)], axis=0))
            disp = float(np.linalg.norm(F[sel] - c, axis=1).mean())
        else:
            L, a, b, disp = 50.0, 0.0, 0.0, 0.0
        out.append(Inchiostro(
            id=f"ink{i + 1}", lab=(round(L, 1), round(a, 1), round(b, 1)),
            rgb_hex=_hex(lab2rgb(np.array([[[L, a, b]]])).ravel()),
            quota=round(int(sel.sum()) / n, 4), nome=nomina(L, a, b),
            tinta_gradi=round(float(np.degrees(np.arctan2(b, a)) % 360), 1),
            croma=round(float(np.hypot(a, b)), 1), dispersione=round(disp, 2),
            firma_od=(round(float(c[0]), 2), round(float(c[1]), 2))))
    return out


def matrice_distanze(centri: np.ndarray) -> list[list[float]]:
    """Distanza fra le firme OD (gradi)."""
    return np.round(np.linalg.norm(centri[:, None] - centri[None], axis=2), 2).tolist()


def matrice_delta(inks: list[Inchiostro]) -> list[list[float]]:
    """ΔE2000 fra i colori a pieno carico."""
    C = np.array([i.lab for i in inks], float)
    return np.round(deltaE_ciede2000(C[:, None, :], C[None, :, :]), 1).tolist()
