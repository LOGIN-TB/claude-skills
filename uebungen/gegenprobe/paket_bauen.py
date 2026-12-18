"""Baut das Download-Paket gegenprobe-uebung.zip für ein GitHub-Release.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python3 uebungen/gegenprobe/paket_bauen.py dist/gegenprobe-uebung.zip
"""
from __future__ import annotations

from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
UEBUNG = ROOT / "uebungen" / "gegenprobe"
SKILLS = ["zielklar", "pruefstand", "pruefen", "nachlese"]
REPO = "https://github.com/LOGIN-TB/claude-skills/tree/main/uebungen/gegenprobe"


def start_text() -> str:
    """README des Übungsordners, angepasst an das entpackte Paket ohne Repo drumherum."""
    text = (UEBUNG / "README.md").read_text(encoding="utf-8")
    ersetzungen = {
        "Das Praxisheft mit allen zehn Tipps, der Übung und den Skills im Detail: [`claude-code-gegenprobe.pdf`](claude-code-gegenprobe.pdf). Alles zusammen zum Herunterladen: [`gegenprobe-uebung.zip`](https://github.com/LOGIN-TB/claude-skills/releases/download/gegenprobe-v1.0.0/gegenprobe-uebung.zip).":
            "Das Praxisheft mit allen zehn Tipps, der Übung und den Skills im Detail: `claude-code-gegenprobe.pdf`. "
            "Neueste Fassung: " + REPO,
        "1. ZIP herunterladen und entpacken, `Vergleich.html` im Browser öffnen.":
            "1. `Vergleich.html` im Browser öffnen, ein Doppelklick genügt.",
        "Dann im entpackten Übungsordner `claude` starten":
            "Dann in diesem Ordner `claude` starten",
        "Ohne Plugin: Die Ordner unter [`skills/`](../../skills/) einzeln":
            "Ohne Plugin: Die Ordner unter `skills/` in diesem Paket einzeln",
    }
    for alt, neu in ersetzungen.items():
        if alt not in text:
            raise SystemExit(f"README hat sich geändert, Ersetzung passt nicht mehr: {alt[:50]}")
        text = text.replace(alt, neu)
    return text


def baue(ziel: Path) -> None:
    ziel.parent.mkdir(parents=True, exist_ok=True)
    stempel = (2026, 12, 18, 12, 0, 0)

    def eintrag(zf: zipfile.ZipFile, name: str, daten: bytes) -> None:
        info = zipfile.ZipInfo("gegenprobe-uebung/" + name, date_time=stempel)
        info.external_attr = 0o644 << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        zf.writestr(info, daten)

    with zipfile.ZipFile(ziel, "w") as zf:
        for datei in ["Vergleich.html", "Vergleich-v2.html", "PRUEFUNG.md", "Vorlage.md", "claude-code-gegenprobe.pdf"]:
            eintrag(zf, datei, (UEBUNG / datei).read_bytes())
        eintrag(zf, "START.md", start_text().encode("utf-8"))
        for skill in SKILLS:
            eintrag(zf, f"skills/{skill}/SKILL.md", (ROOT / "skills" / skill / "SKILL.md").read_bytes())
        eintrag(zf, "LICENSE", (ROOT / "LICENSE").read_bytes())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    baue(Path(sys.argv[1]))
