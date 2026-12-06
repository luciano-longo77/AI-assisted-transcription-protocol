"""Uscite per l'editore: sovrapposizioni, strati per inchiostro, CSV, proposte TEI."""
from __future__ import annotations

import csv
import os
from collections import Counter, defaultdict
from xml.sax.saxutils import escape

import cv2
import numpy as np

# colori di falsa tinta ben distinguibili (anche per daltonici: palette Okabe-Ito)
PALETTE = [(0, 114, 178), (213, 94, 0), (0, 158, 115), (204, 121, 167),
           (230, 159, 0), (86, 180, 233), (240, 228, 66), (0, 0, 0)]


def _bgr(rgb):
    return tuple(int(c) for c in rgb[::-1])


def _salva(percorso, rgb_u8):
    cv2.imwrite(percorso, cv2.cvtColor(rgb_u8, cv2.COLOR_RGB2BGR))


def _legenda(img, voci, x=10, y=10):
    s = max(1, img.shape[1] // 1500)
    for i, (testo, col) in enumerate(voci):
        yy = y + i * 28 * s
        cv2.rectangle(img, (x, yy), (x + 20 * s, yy + 20 * s), col, -1)
        cv2.putText(img, testo, (x + 28 * s, yy + 16 * s), cv2.FONT_HERSHEY_SIMPLEX, 0.6 * s,
                    (0, 0, 0), 2 * s, cv2.LINE_AA)


def sovrapposizioni(ris: dict, cartella: str):
    ink = ris["inchiostri"]
    seg_per_pag = defaultdict(list)
    for s in ris["segmenti"]:
        seg_per_pag[s.immagine].append(s)
    mani_ids = sorted({s.mano for s in ris["segmenti"] if s.mano})
    for p in ris["pagine"]:
        base = os.path.splitext(p.nome)[0]
        chiaro = (np.clip(p.norm, 0, 1) * 255).astype(np.uint8)
        # 1. inchiostri in falsa tinta su pagina attenuata
        ov = (255 - (255 - chiaro) * 0.25).astype(np.uint8)
        for i, d in enumerate(ink):
            ov[p.etichette == i] = PALETTE[i % len(PALETTE)]
        _legenda(ov, [(f"{d.id} {d.nome} ({d.quota:.0%})", PALETTE[i % len(PALETTE)]) for i, d in enumerate(ink)])
        _salva(os.path.join(cartella, f"{base}_inchiostri.png"), ov)
        # 2. uno strato per inchiostro: solo quei tratti, nel loro colore reale
        for i, d in enumerate(ink):
            if (p.etichette == i).sum() == 0:
                continue
            strato = np.full_like(chiaro, 255)
            strato[p.etichette == i] = chiaro[p.etichette == i]
            _salva(os.path.join(cartella, f"{base}_strato_{d.id}.png"), strato)
        # 3. mani: riquadri per segmento
        om = chiaro.copy()
        for s in seg_per_pag[p.nome]:
            if not s.mano:
                continue
            j = mani_ids.index(s.mano)
            col = PALETTE[j % len(PALETTE)]
            x0, y0, x1, y1 = s.box
            spess = 3 if s.parte == 0 else 2
            cv2.rectangle(om, (x0 - 2, y0 - 2), (x1 + 2, y1 + 2), col, spess)
            et = f"r{s.riga}{'.' + str(s.parte) if s.parte else ''} {s.mano} {s.confidenza_mano:.2f}"
            cv2.putText(om, et, (max(0, x0 - 2), max(12, y0 - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                        col, 1, cv2.LINE_AA)
        _legenda(om, [(m, PALETTE[j % len(PALETTE)]) for j, m in enumerate(mani_ids)])
        _salva(os.path.join(cartella, f"{base}_mani.png"), om)


CAMPI = ["immagine", "riga", "parte", "x0", "y0", "x1", "y1", "pixel", "inchiostro",
         "nome_inchiostro", "composizione", "mano", "confidenza_mano", "cambio_mano", "note",
         "DECISIONE_EDITORE"]


def csv_segmenti(ris: dict, percorso: str):
    nomi = {d.id: d.nome for d in ris["inchiostri"]}
    with open(percorso, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CAMPI)
        for s in ris["segmenti"]:
            w.writerow([s.immagine, s.riga, s.parte, *s.box, s.pixel, s.inchiostro, nomi[s.inchiostro],
                        "; ".join(f"{k}={v}" for k, v in s.composizione.items()), s.mano or "",
                        s.confidenza_mano, int(s.cambio_mano), " | ".join(s.note), ""])


def proposte_tei(ris: dict, percorso: str):
    """Frammento TEI da rivedere: handDesc con un handNote per mano e i punti
    candidati per handShift. Non è codifica definitiva: è un promemoria per l'editore."""
    nomi = {d.id: d for d in ris["inchiostri"]}
    per_mano = defaultdict(Counter)
    for s in ris["segmenti"]:
        if s.mano:
            per_mano[s.mano][s.inchiostro] += s.pixel
    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<!-- PROPOSTE AUTOMATICHE (manink) da validare: nulla qui è una decisione editoriale. -->',
         '<TEI xmlns="http://www.tei-c.org/ns/1.0"><teiHeader><fileDesc><titleStmt><title>Proposte manink</title>'
         '</titleStmt><publicationStmt><p>uso interno</p></publicationStmt><sourceDesc>',
         '<msDesc><msIdentifier><idno>da compilare</idno></msIdentifier><physDesc>',
         f'<handDesc hands="{len(per_mano)}">']
    for mano, cnt in sorted(per_mano.items()):
        tot = sum(cnt.values())
        dom = cnt.most_common(1)[0][0]
        usi = ", ".join(f"{nomi[k].nome} {v / tot:.0%}" for k, v in cnt.most_common())
        L.append(f'  <handNote xml:id="{escape(mano)}" medium="{escape(nomi[dom].nome)}">'
                 f'<p>Mano proposta {escape(mano)}; inchiostri: {escape(usi)}.</p></handNote>')
    L.append('</handDesc>')
    L.append('<decoDesc><p>Inchiostri distinti (colore su riproduzione, ΔE2000 fra centri: vedi analisi.json):</p><list>')
    for d in ris["inchiostri"]:
        L.append(f'  <item xml:id="{d.id}">{escape(d.nome)} — L*a*b* {d.lab}, {d.rgb_hex}, {d.quota:.0%} dei tratti</item>')
    L.append('</list></decoDesc></physDesc></msDesc></sourceDesc></fileDesc></teiHeader><text><body>')
    L.append('<!-- Punti candidati: cambio di mano nel testo principale, o tratti in altro inchiostro dentro la riga -->')
    L.append('<list type="candidati">')
    for s in ris["segmenti"]:
        if s.cambio_mano:
            L.append(f'  <item>{escape(s.immagine)} r. {s.riga}: '
                     f'&lt;handShift new="#{escape(s.mano)}" medium="{escape(nomi[s.inchiostro].nome)}"/&gt; '
                     f'(confidenza {s.confidenza_mano:.2f})</item>')
        elif s.parte or s.riga.endswith("+"):
            L.append(f'  <item>{escape(s.immagine)} r. {s.riga}: tratti in {s.inchiostro} '
                     f'({escape(nomi[s.inchiostro].nome)}), box {s.box} — &lt;add&gt;/&lt;subst&gt;/&lt;handShift&gt;?</item>')
    L.append('</list></body></text></TEI>')
    with open(percorso, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
