"""Unit-Tests für kit.py. Testdaten liegen ausschließlich in tempfile-Ordnern."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit  # noqa: E402

BLOCK = "## Hausregeln\n" + "\n".join(f"H{n} Regel {n}." for n in range(1, 11))

CLAUDE = f"Zweck.\n\n{kit.BLOCK_BEGIN}\n{BLOCK}\n{kit.BLOCK_END}\n\n## Schreibweise\nText.\n"

MUSTER = (
    "Status: Muster\n\n# Muster\n\nText.\n\n"
    f"{kit.FUTURA_BEGIN}\n## FUTURA-HINWEIS\nFutura Intelligence.\n{kit.FUTURA_END}\n"
)

SKILL_TEXT = (
    "---\nname: {name}\ndescription: \"Kurzbeschreibung. Einsatz: Test.\"\n---\n\n# {name}\n\n"
    f"{kit.BLOCK_BEGIN}\n{kit.BLOCK_END}\n\n"
    "Schritt 0 Playbook. Weil. [Modellwissen – prüfen]\n"
    "PRÜFVERMERK · Test · Entwurf\nVor Verwendung: prüfen.\nRF-001 GA-01 OF-01 BD-01\n"
)

PLAYBOOK_TEST = "Status: ausgefüllt\nRolle: Käuferseite\n\n| Nr | Gebiet | Position | Muss/Soll | Quelle |\n|---|---|---|---|---|\n" + "".join(
    f"| {n} | G | P | Soll | Q |\n" for n in range(1, 23)
)


def baue(root: Path) -> None:
    (root / "werkbank" / "playbook").mkdir(parents=True)
    (root / "werkbank" / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin").mkdir(parents=True)
    (root / "werkbank" / "CLAUDE.md").write_bytes(CLAUDE.encode("utf-8"))
    (root / "werkbank" / "playbook" / "muster-playbook.md").write_bytes(MUSTER.encode("utf-8"))
    (root / ".claude-plugin" / "marketplace.json").write_text(
        json.dumps({"name": "x", "owner": {"name": "o"}, "plugins": [{"name": "werkbank", "source": "./werkbank"}]}),
        encoding="utf-8",
    )
    (root / "werkbank" / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "werkbank", "version": "0.1.0", "description": "d"}), encoding="utf-8"
    )
    for name in kit.SKILLS:
        d = root / "werkbank" / "skills" / name
        d.mkdir(parents=True)
        (d / "SKILL.md").write_bytes(SKILL_TEXT.format(name=name).encode("utf-8"))


class KitTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        baue(self.root)

    def fehler(self, **kw: str) -> list[str]:
        return kit.pruefe(self.root, kw.get("bis", "P3")).fehler

    def skill_pfad(self, name: str = "nda-triage") -> Path:
        return self.root / "werkbank" / "skills" / name / "SKILL.md"

    def test_sync_setzt_block_und_kopie(self) -> None:
        erg = kit.sync(self.root)
        self.assertTrue(erg.ok, erg.fehler)
        text = self.skill_pfad().read_text(encoding="utf-8")
        self.assertEqual(kit.extrahiere_block(text), BLOCK)
        kopie = (self.root / "werkbank" / "skills" / "nda-triage" / "playbook-muster.md").read_text(encoding="utf-8")
        self.assertNotIn("Futura", kopie)
        self.assertNotIn("FUTURA-HINWEIS", kopie)
        self.assertTrue(kopie.endswith("Text.\n"))

    def test_sync_idempotent(self) -> None:
        kit.sync(self.root)
        vorher = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        zweiter = kit.sync(self.root)
        nachher = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(vorher, nachher)
        self.assertEqual(zweiter.hinweise, [])

    def test_sync_erhaelt_crlf(self) -> None:
        p = self.skill_pfad()
        p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))
        kit.sync(self.root)
        roh = p.read_bytes()
        self.assertIn(b"\r\n", roh)
        self.assertNotIn(b"\r\r", roh)
        self.assertEqual(roh.count(b"\n"), roh.count(b"\r\n"))

    def test_pruefe_ok_nach_sync(self) -> None:
        kit.sync(self.root)
        erg = kit.pruefe(self.root, "P2")
        fehler = [f for f in erg.fehler if not f.startswith("Datei fehlt")]
        self.assertEqual(fehler, [])

    def test_block_abweichung_wird_erkannt(self) -> None:
        kit.sync(self.root)
        p = self.skill_pfad()
        p.write_text(p.read_text(encoding="utf-8").replace("H3 Regel 3.", "H3 Regel anders."), encoding="utf-8")
        self.assertTrue(any("Hausregeln-Block weicht" in f for f in self.fehler()))

    def test_futura_verstoss_wird_erkannt(self) -> None:
        kit.sync(self.root)
        p = self.skill_pfad()
        p.write_text(p.read_text(encoding="utf-8") + "\nSiehe Calendly.\n", encoding="utf-8")
        self.assertTrue(any("I3" in f for f in self.fehler()))

    def test_futura_im_muster_ausserhalb_hinweis(self) -> None:
        m = self.root / "werkbank" / "playbook" / "muster-playbook.md"
        m.write_text(MUSTER.replace("Text.\n\n<!--", "Text Futura.\n\n<!--", 1), encoding="utf-8")
        self.assertTrue(any("außerhalb FUTURA-HINWEIS" in f for f in self.fehler()))

    def test_frontmatter_fehler(self) -> None:
        p = self.skill_pfad()
        text = p.read_text(encoding="utf-8")
        p.write_text(text.replace("name: nda-triage", "name: falsch\nmodel: x"), encoding="utf-8")
        fehler = self.fehler()
        self.assertTrue(any("unzulässige Frontmatter-Felder" in f for f in fehler))
        self.assertTrue(any("!= Ordner" in f for f in fehler))

    def test_description_zu_lang(self) -> None:
        p = self.skill_pfad()
        text = p.read_text(encoding="utf-8").replace("Kurzbeschreibung.", "x" * 1001)
        p.write_text(text, encoding="utf-8")
        self.assertTrue(any("description" in f and "Zeichen >" in f for f in self.fehler()))

    def test_frontmatter_fehlt(self) -> None:
        p = self.skill_pfad()
        p.write_text("# ohne\n", encoding="utf-8")
        self.assertTrue(any("Frontmatter fehlt" in f for f in self.fehler()))

    def test_skill_zu_gross(self) -> None:
        p = self.skill_pfad()
        p.write_text(p.read_text(encoding="utf-8") + "a" * 9000, encoding="utf-8")
        self.assertTrue(any("Bytes >" in f for f in self.fehler()))

    def test_ausrufezeichen(self) -> None:
        kit.sync(self.root)
        p = self.skill_pfad()
        p.write_text(p.read_text(encoding="utf-8") + "Achtung!\n", encoding="utf-8")
        self.assertTrue(any("Ausrufezeichen" in f for f in self.fehler()))

    def test_json_defekt(self) -> None:
        (self.root / "werkbank" / ".claude-plugin" / "plugin.json").write_text("{", encoding="utf-8")
        self.assertTrue(any("JSON nicht lesbar" in f for f in self.fehler()))

    def test_verweis_nicht_aufloesbar_und_spaeter(self) -> None:
        (self.root / "README.md").write_text("[a](fehlt.md) [b](pruefbericht.md)\n", encoding="utf-8")
        erg = kit.pruefe(self.root, "P3")
        self.assertTrue(any("fehlt.md" in f for f in erg.fehler))
        self.assertFalse(any("pruefbericht.md" in f for f in erg.fehler if "Verweis" in f))
        self.assertTrue(any("pruefbericht.md" in h for h in erg.hinweise))

    def test_fehlende_kennung(self) -> None:
        p = self.skill_pfad("garantie-abgleich")
        p.write_text(p.read_text(encoding="utf-8").replace("GA-01", "XX"), encoding="utf-8")
        self.assertTrue(any("Kennung fehlt: GA-" in f for f in self.fehler()))

    def test_block_regeln_unvollstaendig(self) -> None:
        c = self.root / "werkbank" / "CLAUDE.md"
        c.write_text(CLAUDE.replace("H10 Regel 10.", "Zehn."), encoding="utf-8")
        self.assertTrue(any("H10" in f for f in self.fehler()))

    def test_parse_frontmatter(self) -> None:
        felder, rest = kit.parse_frontmatter('---\nname: a\ndescription: "b: c"\n---\nRest\n')
        self.assertEqual(felder, {"name": "a", "description": "b: c"})
        self.assertEqual(rest, "Rest\n")
        self.assertIsNone(kit.parse_frontmatter("kein frontmatter")[0])

    def test_ohne_laeufe_macht_protokolle_zum_hinweis(self) -> None:
        kit.sync(self.root)
        streng = kit.pruefe(self.root, "P6")
        locker = kit.pruefe(self.root, "P6", ohne_laeufe=True)
        for n in range(1, 9):
            datei = f"tests/laeufe/lauf-{n:02d}.md"
            self.assertIn(f"Datei fehlt: {datei}", streng.fehler)
            self.assertNotIn(f"Datei fehlt: {datei}", locker.fehler)
            self.assertTrue(any(datei in h for h in locker.hinweise))
        # andere fehlende Dateien bleiben Fehler
        self.assertIn("Datei fehlt: tests/rubrik.md", locker.fehler)
        self.assertIn("Datei fehlt: GLOSSAR.md", locker.fehler)

    def test_ohne_laeufe_ohne_weitere_fehler_ist_ok(self) -> None:
        kit.sync(self.root)
        for f in kit.STATIC_FILES["P1"] + kit.STATIC_FILES["P4"] + kit.STATIC_FILES["P6"]:
            if f in kit.LAUF_DATEIEN:
                continue
            pfad = self.root / f
            if not pfad.exists():
                pfad.parent.mkdir(parents=True, exist_ok=True)
                pfad.write_text("Inhalt.\n", encoding="utf-8")
        (self.root / "tests" / "faelle" / "playbook-test.md").write_text(PLAYBOOK_TEST, encoding="utf-8")
        for name in kit.SKILLS:
            (self.root / "werkbank" / "skills" / name / "playbook-muster.md").write_bytes(
                kit.ohne_futura_hinweis(MUSTER).encode("utf-8")
            )
        erg = kit.pruefe(self.root, "P6", ohne_laeufe=True)
        self.assertEqual(erg.fehler, [])
        self.assertNotEqual(kit.pruefe(self.root, "P6").fehler, [])

    def test_testplaybook_pruefung(self) -> None:
        p = self.root / "tests" / "faelle" / "playbook-test.md"
        p.parent.mkdir(parents=True)
        p.write_text(PLAYBOOK_TEST.replace("Status: ausgefüllt", "Status: Muster", 1), encoding="utf-8")
        self.assertTrue(any("Status: ausgefüllt" in f for f in self.fehler()))
        p.write_text(PLAYBOOK_TEST.replace("| 7 |", "| x |"), encoding="utf-8")
        self.assertTrue(any("Positionen fehlen: 7" in f for f in self.fehler()))
        p.write_text(PLAYBOOK_TEST + "| MUSTERWERT |\n", encoding="utf-8")
        self.assertTrue(any("MUSTERWERT" in f for f in self.fehler()))
        p.write_text(PLAYBOOK_TEST, encoding="utf-8")
        self.assertFalse(any("playbook-test" in f for f in self.fehler()))

    def test_glossar_pflichtbegriffe(self) -> None:
        kit.sync(self.root)
        p = self.skill_pfad()
        p.write_text(p.read_text(encoding="utf-8") + "\nStandstill und Abwerbeverbot.\n", encoding="utf-8")
        (self.root / "GLOSSAR.md").write_text("| Standstill | x | 1 | – | |\n", encoding="utf-8")
        fehler = self.fehler()
        self.assertTrue(any("Begriff ohne Eintrag: Abwerbeverbot" in f for f in fehler))
        self.assertFalse(any("Begriff ohne Eintrag: Standstill" in f for f in fehler))
        self.assertFalse(any("Begriff ohne Eintrag: Garantie" in f for f in fehler))

    def test_glossar_fundstelle_ohne_kennzeichnung(self) -> None:
        kit.sync(self.root)
        (self.root / "GLOSSAR.md").write_text(
            "| A | x | 1 | § 15 GmbHG | |\n| B | x | 1 | § 16 GmbHG [Modellwissen – prüfen] | |\n",
            encoding="utf-8",
        )
        fehler = [f for f in self.fehler() if "Kennzeichnung" in f]
        self.assertEqual(len(fehler), 1)
        self.assertIn("§ 15", fehler[0])

    def test_futura_in_neuen_testdateien(self) -> None:
        for name in ("erwartung.md", "laufanleitung.md", "rubrik.md"):
            (self.root / "tests").mkdir(exist_ok=True)
            (self.root / "tests" / name).write_text("Siehe Futura.\n", encoding="utf-8")
        fehler = [f for f in self.fehler() if "I3" in f]
        self.assertEqual(len(fehler), 3)

    def test_testplaybook_zahlen_gleich_muster(self) -> None:
        muster = self.root / "werkbank" / "playbook" / "muster-playbook.md"
        muster.write_text(
            "Status: Muster\n\n| Nr | Gebiet | Position | Muss/Soll | Quelle |\n|---|---|---|---|---|\n"
            "| 5 | NDA | MUSTERWERT – ersetzen: höchstens 12 Monate | Soll | Q |\n"
            "| 14 | Haftung | MUSTERWERT – ersetzen: 30 % des Kaufpreises | Soll | Q |\n"
            f"{kit.FUTURA_BEGIN}\nx\n{kit.FUTURA_END}\n",
            encoding="utf-8",
        )
        p = self.root / "tests" / "faelle" / "playbook-test.md"
        p.parent.mkdir(parents=True)
        gleich = PLAYBOOK_TEST.replace("| 5 | G | P |", "| 5 | G | höchstens 12 Monate |")
        p.write_text(gleich, encoding="utf-8")
        self.assertTrue(any("Nr. 5 hat Zahlenwert wie das Muster" in f for f in self.fehler()))
        abweichend = PLAYBOOK_TEST.replace("| 5 | G | P |", "| 5 | G | höchstens 9 Monate |").replace(
            "| 14 | G | P |", "| 14 | G | mindestens 25 % |"
        )
        p.write_text(abweichend, encoding="utf-8")
        self.assertFalse(any("Zahlenwert" in f for f in self.fehler()))

    def test_mustervermerk_nur_platzhalter(self) -> None:
        c = self.root / "werkbank" / "CLAUDE.md"
        text = c.read_text(encoding="utf-8")
        c.write_text(
            text + "\n## Prüfvermerk-Muster\n1. Thema, Ziff. 7.2 [Dokument S. 4]\n   Befund: 24 Monate.\n",
            encoding="utf-8",
        )
        self.assertTrue(any("ausgefüllten Beispielbefund" in f for f in self.fehler()))
        c.write_text(
            text + "\n## Prüfvermerk-Muster\n1. <Thema>, Ziff. <Ziff.> [Dokument S. <n>]\n   Befund: <Befund>, <Dauer>.\n",
            encoding="utf-8",
        )
        self.assertFalse(any("Beispielbefund" in f for f in self.fehler()))

    def test_glossar_zeilen_ohne_datum_sind_hinweis(self) -> None:
        kit.sync(self.root)
        (self.root / "GLOSSAR.md").write_text(
            "| Begriff | E | S | F | geprüft von Sherwin |\n|---|---|---|---|---|\n"
            "| A | x | 1 | – | |\n| B | x | 1 | – | 01.12.2026 |\n",
            encoding="utf-8",
        )
        erg = kit.pruefe(self.root, "P3")
        self.assertTrue(any("1 Zeilen ohne Datum" in h for h in erg.hinweise))
        self.assertFalse(any("GLOSSAR" in f and "Datum" in f for f in erg.fehler))

    def test_futura_im_archivprotokoll(self) -> None:
        archiv = self.root / "tests" / "laeufe" / "archiv"
        archiv.mkdir(parents=True)
        (archiv / "lauf-01-v1.md").write_text("Siehe Futura.\n", encoding="utf-8")
        self.assertTrue(any("archiv" in f and "I3" in f for f in self.fehler()))

    def test_kein_befehl_pruefe_web(self) -> None:
        with self.assertRaises(SystemExit):
            with contextlib.redirect_stderr(io.StringIO()):
                kit.main(["pruefe-web", "x"])


if __name__ == "__main__":
    unittest.main()
