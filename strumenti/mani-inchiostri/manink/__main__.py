"""Riga di comando.

    python -m manink IMMAGINI... -o risultati/ [--inchiostri K] [--mani N]
                     [--riferimenti DIR] [--regioni regioni.json]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

from . import analisi, rapporto


def main(argv=None):
    ap = argparse.ArgumentParser(prog="manink", description="Distingue inchiostri (colore) e mani (grafia) "
                                 "su riproduzioni digitali di manoscritti. Produce ipotesi da validare.")
    ap.add_argument("immagini", nargs="+", help="file immagine o cartelle (analizzati come un unico lotto)")
    ap.add_argument("-o", "--uscita", default="risultati_manink")
    ap.add_argument("--inchiostri", type=int, help="numero di inchiostri, se noto (default: stima automatica)")
    ap.add_argument("--mani", type=int, help="numero di mani, se noto (default: stima automatica)")
    ap.add_argument("--riferimenti", help="cartella con una sottocartella per mano (es. h1/, T3/) "
                    "contenente campioni già attribuiti: attiva l'attribuzione supervisionata")
    ap.add_argument("--regioni", help="JSON {nome_immagine: [{x0,y0,x1,y1}, ...]} per righe/regioni a mano")
    ap.add_argument("--fusione", type=float, default=4.0,
                    help="distanza fra firme cromatiche (gradi) sotto cui due gruppi sono lo stesso "
                         "inchiostro (default 4; abbassare per separare inchiostri molto simili)")
    ap.add_argument("--separabilita", type=float, default=2.0,
                    help="separazione minima fra due inchiostri in unità di dispersione (default 2)")
    ap.add_argument("--lato-max", type=int, default=3000, help="riduzione dell'immagine (lato maggiore, px)")
    a = ap.parse_args(argv)

    est = (".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp")
    files = []
    for x in a.immagini:
        if os.path.isdir(x):
            files += sorted(f for f in glob.glob(os.path.join(x, "*")) if f.lower().endswith(est))
        else:
            files.append(x)
    if not files:
        sys.exit("Nessuna immagine trovata.")

    rif = None
    if a.riferimenti:
        rif = {d: sorted(f for f in glob.glob(os.path.join(a.riferimenti, d, "*")) if f.lower().endswith(est))
               for d in sorted(os.listdir(a.riferimenti)) if os.path.isdir(os.path.join(a.riferimenti, d))}
        rif = {k: v for k, v in rif.items() if v}
    reg = json.load(open(a.regioni, encoding="utf-8")) if a.regioni else None

    ris = analisi.analizza(files, n_inchiostri=a.inchiostri, n_mani=a.mani, riferimenti=rif,
                           regioni=reg, soglia_fusione=a.fusione, separabilita=a.separabilita, lato_max=a.lato_max)
    os.makedirs(a.uscita, exist_ok=True)
    analisi.salva_json(ris, os.path.join(a.uscita, "analisi.json"))
    rapporto.csv_segmenti(ris, os.path.join(a.uscita, "segmenti.csv"))
    rapporto.proposte_tei(ris, os.path.join(a.uscita, "proposte_tei.xml"))
    rapporto.sovrapposizioni(ris, a.uscita)

    print(f"{len(files)} immagini, {len(ris['segmenti'])} segmenti")
    print("Inchiostri:")
    for d in ris["inchiostri"]:
        print(f"  {d.id}: {d.nome:<26} {d.rgb_hex}  L*a*b*={d.lab}  {d.quota:6.1%}")
    mani = sorted({s.mano for s in ris["segmenti"] if s.mano})
    print(f"Mani: {', '.join(mani) or '-'}  [{ris['mani']['metodo']}"
          + (f", silhouette {ris['mani']['silhouette']}" if ris['mani'].get('silhouette') is not None else "") + "]")
    cambi = [s for s in ris["segmenti"] if s.cambio_mano or s.parte or s.riga.endswith("+")]
    if cambi:
        print("Punti da verificare:")
        for s in cambi:
            tipo = ("cambio di mano" if s.cambio_mano else
                    f"interlineo in {s.inchiostro}" if s.riga.endswith("+") else f"tratti in {s.inchiostro}")
            print(f"  {s.immagine} r.{s.riga}: {tipo} ({s.mano}, conf. {s.confidenza_mano:.2f})")
    print(f"Risultati in {a.uscita}/")


if __name__ == "__main__":
    main()
