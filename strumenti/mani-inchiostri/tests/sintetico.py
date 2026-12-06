"""Generatore di pagine sintetiche con mani e inchiostri noti (verità di base)."""
from __future__ import annotations

import cv2
import numpy as np

TESTI = ["nacque questa venerabil madre nella citta", "di palermo in giorno di vennerdi alli",
         "festa di santa restituta suo padre si chiamo", "luigi riggio e fu di nobil sangue come",
         "anche la madre che si chiamaua giouanna", "nel battesimo si chiamo giulia e fu alleuata",
         "nel tempo della sua fanciullezza con gran", "cura del timor di dio e si uedeua sin da"]

BRUNO = (78, 52, 30)      # RGB, tipo ferrogallico
NERO = (28, 26, 30)
ROSSO = (170, 40, 30)

MANI = {
    "A": dict(font=cv2.FONT_HERSHEY_SIMPLEX, scala=1.05, spessore=2, taglio=0.0),
    "B": dict(font=cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, scala=1.25, spessore=3, taglio=0.35),
}


def carta(h=1400, w=1100, seme=0):
    rng = np.random.default_rng(seme)
    base = np.array([228, 214, 180], np.float32)            # carta ingiallita
    gy = np.linspace(1.0, 0.85, h)[:, None, None]           # luce non uniforme
    gx = np.linspace(0.92, 1.0, w)[None, :, None]
    img = base * gy * gx + rng.normal(0, 4, (h, w, 3))
    return img


def scrivi(img, testo, x, y, mano, colore, seme=0):
    p = MANI[mano]
    h, w = img.shape[:2]
    strato = np.zeros((h, w), np.uint8)
    cv2.putText(strato, testo, (x, y), p["font"], p["scala"], 255, p["spessore"], cv2.LINE_AA)
    if p["taglio"]:
        M = np.float32([[1, -p["taglio"], p["taglio"] * y], [0, 1, 0]])
        strato = cv2.warpAffine(strato, M, (w, h))
    a = (strato.astype(np.float32) / 255)[..., None]
    rng = np.random.default_rng(seme)
    col = np.array(colore, np.float32) * (1 + rng.normal(0, 0.05, (h, w, 1)))  # carico variabile
    img[:] = img * (1 - a) + col * a


def pagina(schema, seme=0, aggiunte=()):
    """schema: lista di (mano, colore) per riga; aggiunte: (riga, testo, colore) interlineari."""
    img = carta(seme=seme)
    for i, (mano, col) in enumerate(schema):
        scrivi(img, TESTI[i % len(TESTI)], 60, 120 + i * 90, mano, col, seme + i)
    for riga, testo, col in aggiunte:
        scrivi(img, testo, 650, 120 + riga * 90 - 45, "A", col, seme + 99)
    img = cv2.GaussianBlur(img, (0, 0), 0.6)
    return np.clip(img, 0, 255).astype(np.uint8)


def salva(percorso, rgb):
    cv2.imwrite(percorso, cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
