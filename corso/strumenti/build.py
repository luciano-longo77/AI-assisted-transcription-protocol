#!/usr/bin/env python3
"""Genera corso/index.html dai file Markdown di corso/moduli/.

Uso, dalla radice del repository:
    python3 corso/strumenti/build.py

La pagina generata è un file unico: contiene il testo dei moduli, la libreria
marked per renderlo e gli strumenti (simulatore, calcolatore di CER). Funziona
aperta dal disco, su GitHub Pages e come artifact di Claude.

I link relativi dei moduli (../../docs/..., ../strumenti/...) funzionano su
GitHub; nella pagina vengono riscritti verso l'indirizzo del repository, così
restano validi ovunque la pagina sia pubblicata.
"""
import json
import pathlib
import re

REPO = "https://github.com/luciano-longo77/AI-assisted-transcription-protocol/blob/main/"
QUI = pathlib.Path(__file__).resolve().parent
CORSO = QUI.parent


def riscrivi_link(testo):
    def sost(m):
        dest = m.group(2)
        if dest.startswith("../../"):
            dest = REPO + dest[len("../../"):]
        elif dest.startswith("../"):
            dest = REPO + "corso/" + dest[len("../"):]
        return f"{m.group(1)}({dest})"
    return re.sub(r"(\]\s*)\(([^)\s]+)\)", sost, testo)


def leggi_modulo(percorso):
    testo = percorso.read_text(encoding="utf-8")
    titolo = re.search(r"^# (.+)$", testo, re.M).group(1).strip()
    durata = re.search(r"^\*\*Durata\*\*:\s*(.+)$", testo, re.M)
    durata = durata.group(1).split(",")[0].strip() if durata else ""
    return {"file": percorso.name, "title": titolo, "durata": durata, "md": riscrivi_link(testo)}


def main():
    moduli = [leggi_modulo(p) for p in sorted((CORSO / "moduli").glob("*.md"))]
    dati = json.dumps(moduli, ensure_ascii=False).replace("</", "<\\/")
    marked = (QUI / "vendor" / "marked.min.js").read_text(encoding="utf-8").replace("</script", "<\\/script")
    pagina = (QUI / "template.html").read_text(encoding="utf-8")
    pagina = pagina.replace("/*MARKED*/", marked, 1).replace("/*DATA*/", dati, 1)
    (CORSO / "index.html").write_text(pagina, encoding="utf-8")
    print(f"corso/index.html: {len(moduli)} moduli, {len(pagina) // 1024} KB")


if __name__ == "__main__":
    main()
