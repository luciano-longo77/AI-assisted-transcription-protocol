"""Pipeline: più immagini -> inchiostri comuni a tutto il lotto -> segmenti -> mani."""
from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field

import cv2
import numpy as np

from . import inchiostri as ink
from . import mani
from . import segmenta as seg


@dataclass
class Segmento:
    immagine: str
    riga: str                        # "4" = riga 4; "3+" = interlineo fra r. 3 e r. 4
    parte: int                       # 0 = testo della riga; 1.. = parti in altro inchiostro
    box: tuple[int, int, int, int]
    pixel: int
    inchiostro: str
    composizione: dict[str, float]   # quota di ciascun inchiostro nel segmento
    mano: str | None = None
    confidenza_mano: float = 0.0
    cambio_mano: bool = False
    note: list[str] = field(default_factory=list)


@dataclass
class Pagina:
    nome: str
    norm: np.ndarray
    maschera: np.ndarray
    nucleo: np.ndarray
    righe: list
    etichette: np.ndarray | None = None   # mappa inchiostro per pixel (-1 = carta)


def prepara(percorso: str, regioni: list[dict] | None = None, lato_max: int = 3000) -> Pagina:
    rgb = seg.carica(percorso, lato_max)
    norm = seg.normalizza(rgb, seg.stima_fondo(rgb))
    m = seg.maschera_inchiostro(norm)
    righe = seg.regioni_da_json(regioni) if regioni else seg.trova_righe(m)
    return Pagina(os.path.basename(percorso), norm, m, seg.nucleo_tratti(m), righe)


def _segmenti_pagina(p: Pagina, ids: list[str], quota_min: float = 0.12, px_min: int = 250):
    out = []
    for r in p.righe:
        x0, y0, x1, y1 = r.box
        m = p.maschera[y0:y1, x0:x1]
        et = p.etichette[y0:y1, x0:x1]
        n, cc = cv2.connectedComponents(m.astype(np.uint8), connectivity=8)
        if n <= 1:
            continue
        # inchiostro di maggioranza per componente connessa
        comp_ink = np.full(n, -1)
        for c in range(1, n):
            v = et[(cc == c) & (et >= 0)]
            if v.size:
                comp_ink[c] = np.bincount(v).argmax()
        mappa = comp_ink[cc]
        mappa[cc == 0] = -1
        tot = int((mappa >= 0).sum())
        if tot == 0:
            continue
        conte = np.bincount(mappa[mappa >= 0], minlength=len(ids))
        princ = int(conte.argmax())
        gruppi = [(princ, mappa >= 0)]       # parte 0: tutta la riga, inchiostro dominante
        for k in np.argsort(-conte):
            if k != princ and conte[k] >= px_min and conte[k] / tot >= quota_min:
                gruppi.append((int(k), mappa == k))
        for parte, (k, sel) in enumerate(gruppi):
            ys, xs = np.where(sel)
            v = et[sel & (et >= 0)]
            comp = np.bincount(v, minlength=len(ids)) / max(1, v.size)
            s = Segmento(p.nome, r.etichetta, parte,
                         (int(x0 + xs.min()), int(y0 + ys.min()), int(x0 + xs.max() + 1), int(y0 + ys.max() + 1)),
                         int(sel.sum()), ids[k], {ids[i]: round(float(q), 3) for i, q in enumerate(comp) if q >= 0.01})
            s._maschera = sel                # usato per i descrittori di mano, non serializzato
            if r.interlineare and parte == 0:
                s.note.append("banda interlineare: aggiunta?")
            if parte:
                s.note.append(f"tratti in {ids[k]} dentro la riga: aggiunta, correzione o altra mano?")
            out.append(s)
    return out


def analizza(percorsi: list[str], *, n_inchiostri: int | None = None, n_mani: int | None = None,
             riferimenti: dict[str, list[str]] | None = None, regioni: dict | None = None,
             soglia_fusione: float = 4.0, separabilita: float = 2.0, lato_max: int = 3000) -> dict:
    pagine = [prepara(pp, (regioni or {}).get(os.path.basename(pp)), lato_max) for pp in percorsi]

    # 1. inchiostri: un solo clustering su tutto il lotto -> id coerenti fra le carte
    stime = [ink.pixel_stima(p.norm, p.nucleo) for p in pagine]
    F = np.concatenate([s[0] for s in stime])
    if len(F) < 100:
        raise ValueError("Troppo poco inchiostro rilevato: controllare immagine e soglie.")
    lab = np.concatenate([s[1] for s in stime])
    od = np.concatenate([s[2] for s in stime])
    centri, et = ink.raggruppa(F, k_fisso=n_inchiostri, soglia_fusione=soglia_fusione,
                                 separabilita_min=separabilita)
    for p in pagine:
        p.etichette = np.full(p.maschera.shape, -1, int)
        p.etichette[p.maschera] = ink.assegna(ink.firma(ink.densita_ottica(p.norm[p.maschera])), centri)
    descr_ink = ink.descrivi(centri, F, lab, od, et)
    ids = [d.id for d in descr_ink]

    # 2. segmenti (riga x inchiostro)
    segmenti = []
    for p in pagine:
        segmenti += _segmenti_pagina(p, ids)

    # 3. mani
    validi, vett = [], []
    for s in segmenti:
        d = mani.descrittori(s._maschera)
        if d and s.pixel >= 150:
            validi.append(s)
            vett.append(mani.vettore(d))
        else:
            s.note.append("segmento troppo piccolo per attribuire la mano")
    info_mani = {"metodo": None, "silhouette": None}
    if vett:
        X = np.stack(vett)
        n_ist = len(mani.vettore(mani.descrittori(validi[0]._maschera))) - len(mani.NOMI_SCALARI)
        if riferimenti:
            clf = mani.Riferimenti().addestra(_campioni(riferimenti, lato_max))
            for s, x in zip(validi, X):
                nome, conf, _ = clf.attribuisci(x)
                s.mano, s.confidenza_mano = nome or "non attribuita", round(conf, 3)
            info_mani["metodo"] = "riferimenti (centroidi su campioni attribuiti dall'editore)"
        else:
            Xs = mani.standardizza(X, n_ist)
            lab, sil = mani.raggruppa_mani(Xs, n_mani)
            # rinumera per ordine di prima apparizione
            ordine = {v: i for i, v in enumerate(dict.fromkeys(lab))}
            lab = np.array([ordine[v] for v in lab])
            conf = mani.confidenze(Xs, lab)
            for s, l, c in zip(validi, lab, conf):
                s.mano, s.confidenza_mano = f"h{l + 1}", round(float(c), 3)
            info_mani = {"metodo": "clustering non supervisionato (Ward, silhouette)",
                         "silhouette": round(sil, 3)}
    # cambi di mano lungo la sequenza del testo principale (parte 0)
    prec = None
    for s in segmenti:
        if s.parte == 0 and s.mano and not s.riga.endswith("+"):
            if prec and s.mano != prec:
                s.cambio_mano = True
            prec = s.mano
    for s in segmenti:
        if s.mano and s.confidenza_mano < 0.15:
            s.note.append("attribuzione incerta: verificare sull'immagine")

    return {"pagine": pagine, "inchiostri": descr_ink, "delta": ink.matrice_delta(descr_ink), "distanze": ink.matrice_distanze(centri),
            "segmenti": segmenti, "mani": info_mani}


def _campioni(rif: dict[str, list[str]], lato_max: int) -> dict[str, list[np.ndarray]]:
    """rif: {nome_mano: [immagini di campione]}; ogni riga del campione è un esempio."""
    out = {}
    for nome, files in rif.items():
        vs = []
        for f in files:
            rgb = seg.carica(f, lato_max)
            m = seg.maschera_inchiostro(seg.normalizza(rgb, seg.stima_fondo(rgb)))
            righe = seg.trova_righe(m) or [seg.Riga(0, 0, m.shape[0], 0, m.shape[1], "1")]
            for r in righe:
                d = mani.descrittori(m[r.y0:r.y1, r.x0:r.x1])
                if d:
                    vs.append(mani.vettore(d))
        if vs:
            out[nome] = vs
    if not out:
        raise ValueError("Nessun campione di riferimento utilizzabile.")
    return out


def serializza(ris: dict) -> dict:
    return {
        "avvertenza": ("Ipotesi automatiche su riproduzione digitale RGB: il colore dipende da "
                       "ripresa, profilo colore e conservazione. Non identificano la natura "
                       "chimica dell'inchiostro né l'identità dello scrivente; vanno validate "
                       "dall'editore sull'immagine e, se possibile, sull'originale."),
        "inchiostri": [asdict(i) for i in ris["inchiostri"]],
        "delta_e2000": {"ids": [i.id for i in ris["inchiostri"]], "matrice": ris["delta"]},
        "distanza_firme_gradi": {"ids": [i.id for i in ris["inchiostri"]], "matrice": ris["distanze"]},
        "mani": ris["mani"],
        "segmenti": [{k: v for k, v in asdict(s).items()} for s in ris["segmenti"]],
    }


def salva_json(ris: dict, percorso: str):
    with open(percorso, "w", encoding="utf-8") as f:
        json.dump(serializza(ris), f, ensure_ascii=False, indent=2)
