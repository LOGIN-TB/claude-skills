"""Paket- und Logikprüfungen für das Plugin gegenprobe und die zugehörige Übung."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ["zielklar", "pruefstand", "pruefen", "nachlese"]
UEBUNG = ROOT / "uebungen" / "gegenprobe"
NODE = shutil.which("node")


def frontmatter(name: str) -> dict[str, str]:
    text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert m, f"{name}: kein Frontmatter"
    felder = {}
    for zeile in m.group(1).splitlines():
        if zeile and not zeile.startswith(" ") and ":" in zeile:
            k, v = zeile.split(":", 1)
            felder[k.strip()] = v.strip().strip('"')
    return felder


class SkillPaketTests(unittest.TestCase):
    def test_frontmatter(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                f = frontmatter(name)
                self.assertEqual(f["name"], name)
                self.assertTrue(f["description"])
                self.assertLessEqual(len(f["description"]), 1024)
                self.assertEqual(f["disable-model-invocation"], "true")
                self.assertEqual(f["license"], "MIT")

    def test_pruefen_laeuft_ohne_vorgeschichte_und_aendert_nichts(self):
        f = frontmatter("pruefen")
        self.assertEqual(f["context"], "fork")
        for werkzeug in ("Edit", "Write", "NotebookEdit"):
            self.assertIn(werkzeug, f["disallowed-tools"].split())

    def test_zielklar_aendert_nichts(self):
        gesperrt = frontmatter("zielklar")["disallowed-tools"].split()
        for werkzeug in ("Edit", "Write", "Bash"):
            self.assertIn(werkzeug, gesperrt)

    def test_nachlese_laeuft_im_gespraech(self):
        # Die Nachlese braucht den Chatverlauf und darf deshalb nicht in einem Subagenten laufen.
        self.assertNotIn("context", frontmatter("nachlese"))

    def test_marketplace_eintrag(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        eintraege = [x for x in market["plugins"] if x["name"] == "gegenprobe"]
        self.assertEqual(len(eintraege), 1)
        self.assertEqual(eintraege[0]["skills"], [f"./skills/{n}" for n in SKILLS])
        self.assertEqual(eintraege[0]["source"], "./")
        self.assertIs(eintraege[0]["strict"], False)

    def test_download_paket(self):
        self.assertTrue((UEBUNG / "claude-code-gegenprobe.pdf").is_file())
        with tempfile.TemporaryDirectory(prefix="gegenprobe-test-") as ordner:
            paket = Path(ordner) / "gegenprobe-uebung.zip"
            subprocess.run([sys.executable, str(UEBUNG / "paket_bauen.py"), str(paket)], check=True)
            with zipfile.ZipFile(paket) as z:
                namen = set(z.namelist())
                start = z.read("gegenprobe-uebung/START.md").decode("utf-8")
        self.assertNotIn("../../", start)
        for datei in ("Vergleich.html", "Vergleich-v2.html", "PRUEFUNG.md", "Vorlage.md",
                      "START.md", "claude-code-gegenprobe.pdf"):
            self.assertIn(f"gegenprobe-uebung/{datei}", namen)
        for name in SKILLS:
            self.assertIn(f"gegenprobe-uebung/skills/{name}/SKILL.md", namen)


FAELLE = [
    # (Werte A-Einrichtung, A-Monat, B-Einrichtung, B-Monat), Monate, erwartetes Ergebnis
    (("600", "40", "0", "80"), 12, {"a": 108000, "b": 96000, "win": "B"}),
    (("600", "40", "0", "80"), 15, {"a": 120000, "b": 120000, "win": "gleich"}),
    (("600", "40", "0", "80"), 24, {"a": 156000, "b": 192000, "win": "A"}),
    (("600", "40", "0", ""), 24, None),
    (("600", "40", "0", "0"), 24, {"a": 156000, "b": 0, "win": "B"}),
    (("600", "40", "0", "80,5"), 12, {"a": 108000, "b": 96600, "win": "B"}),
    (("600", "40", "0", "1.000"), 12, None),
    (("600", "40", "0", "-5"), 12, None),
]


def rechne(datei: str) -> list:
    html = (UEBUNG / datei).read_text(encoding="utf-8")
    funktion = re.search(r'<script id="rechner">(.*?)</script>', html, re.S).group(1)
    skript = funktion + "\nconst faelle=" + json.dumps([[list(w), m] for w, m, _ in FAELLE]) + \
        ";\nconsole.log(JSON.stringify(faelle.map(([w,m])=>vergleich(w,m))));"
    lauf = subprocess.run([NODE, "-e", skript], capture_output=True, text=True, check=True)
    return json.loads(lauf.stdout)


@unittest.skipUnless(NODE, "node ist nicht installiert")
class RechnerTests(unittest.TestCase):
    def test_version_1_besteht_alle_faelle(self):
        for (werte, monate, soll), ist in zip(FAELLE, rechne("Vergleich.html")):
            with self.subTest(werte=werte, monate=monate):
                self.assertEqual(ist, soll)

    def test_version_2_hat_genau_den_null_fehler(self):
        ergebnisse = rechne("Vergleich-v2.html")
        for (werte, monate, soll), ist in zip(FAELLE, ergebnisse):
            with self.subTest(werte=werte, monate=monate):
                if werte[3] == "0":
                    # Absichtlicher Übungsfehler: 0 wird wie ein fehlender Wert behandelt.
                    self.assertIsNone(ist)
                    self.assertIsNotNone(soll)
                else:
                    self.assertEqual(ist, soll)


if __name__ == "__main__":
    unittest.main()
