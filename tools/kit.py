"""Werkzeug der Transaktions-Werkbank.

Aufruf (immer isoliert):
    python -I tools/kit.py sync   [--root PFAD]
    python -I tools/kit.py pruefe [--root PFAD] [--bis P1|P2|P3|P4|P5|P6] [--ohne-laeufe]

sync   schreibt den Hausregeln-Block aus werkbank/CLAUDE.md in jede SKILL.md und
       erzeugt je Skill die Kopie playbook-muster.md ohne FUTURA-HINWEIS-Block.
pruefe fuehrt alle Kit-Pruefungen aus. Exit 0 = keine Fehler. Dateien von Paketen
       nach --bis (Standard P3) werden als Hinweis "nicht gebaut" gemeldet.
       Mit --ohne-laeufe gelten fehlende Protokolle tests/laeufe/lauf-01..08.md (etwa
       vor oder waehrend einer Wiederholung) nur als Hinweis, nicht als Fehler. Die
       archivierten ersten Protokolle liegen unter tests/laeufe/archiv/.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

BLOCK_BEGIN = "<!-- HAUSREGELN:BEGIN -->"
BLOCK_END = "<!-- HAUSREGELN:END -->"
FUTURA_BEGIN = "<!-- FUTURA-HINWEIS:BEGIN -->"
FUTURA_END = "<!-- FUTURA-HINWEIS:END -->"

MAX_SKILL_BYTES = 8 * 1024
MAX_BLOCK_BYTES = 2560
MAX_DESCRIPTION = 1000
MAX_NAME = 64

SKILLS: dict[str, str] = {
    "nda-triage": "P2",
    "eckpunkte-pruefung": "P2",
    "dd-anforderungsliste": "P2",
    "dd-red-flag-bericht": "P3",
    "garantie-abgleich": "P3",
    "signing-closing-checkliste": "P3",
}

# Kennungen (I7), die ein Skill im Text fuehren muss.
SKILL_IDS: dict[str, list[str]] = {
    "dd-red-flag-bericht": ["RF-"],
    "garantie-abgleich": ["GA-", "OF-", "RF-"],
    "signing-closing-checkliste": ["BD-", "RF-"],
}

# Pflichtbestandteile je SKILL.md.
SKILL_PFLICHT = ["Schritt 0", "PRÜFVERMERK ·", "Weil", "Vor Verwendung:", "[Modellwissen – prüfen]"]

PACKAGE_ORDER = ["P1", "P2", "P3", "P4", "P5", "P6"]

LAUF_DATEIEN = [f"tests/laeufe/lauf-{n:02d}.md" for n in range(1, 9)]

# Fachbegriffe, die im Glossar stehen muessen, sobald ein Skill sie verwendet (Paket P6).
GLOSSAR_PFLICHT = [
    "Standstill",
    "Exklusivität",
    "Abwerbeverbot",
    "Kontrollwechselklausel",
    "Offenlegung",
    "Garantie",
    "Freistellung",
    "Vollzugsbedingung",
    "Fusionskontrolle",
    "Investitionsprüfung",
    "Betriebsübergang",
    "Gesellschafterliste",
]

STATIC_FILES: dict[str, list[str]] = {
    "P1": [
        ".claude-plugin/marketplace.json",
        "werkbank/.claude-plugin/plugin.json",
        "werkbank/CLAUDE.md",
        "werkbank/playbook/muster-playbook.md",
        "README.md",
        "LICENSE",
        "NOTICE",
        "tools/kit.py",
        "tools/test_kit.py",
        "tests/vorpruefung.md",
    ],
    "P4": [
        "tests/rubrik.md",
        "tests/erwartung.md",
        "tests/laufanleitung.md",
        "tests/faelle/playbook-test.md",
        "pruefbericht.md",
        "tools/md_zu_pdf.py",
    ]
    + [f"tests/faelle/f{n}.md" for n in range(1, 7)]
    + [f"tests/faelle/g{n}.md" for n in range(1, 3)]
    + LAUF_DATEIEN,
    "P6": ["GLOSSAR.md"],
}

# I3: In diesen Dateien (Muster) darf weder Futura noch Calendly vorkommen.
FUTURA_FREI_MUSTER = [
    "werkbank/CLAUDE.md",
    "werkbank/skills/*/SKILL.md",
    "werkbank/skills/*/playbook-muster.md",
    "tests/faelle/*.md",
    "tests/laeufe/*.md",
    "tests/laeufe/archiv/*.md",
    "tests/rubrik.md",
    "tests/erwartung.md",
    "tests/laufanleitung.md",
    "tests/vorpruefung.md",
]
FUTURA_WORTE = re.compile(r"futura|calendly", re.IGNORECASE)

# Dateien, in denen Ausrufezeichen ausgeschlossen sind.
OHNE_AUSRUFEZEICHEN = [
    "werkbank/CLAUDE.md",
    "werkbank/skills/*/SKILL.md",
    "werkbank/skills/*/playbook-muster.md",
    "werkbank/playbook/muster-playbook.md",
    "README.md",
    "tests/faelle/*.md",
    "tests/rubrik.md",
    "tests/erwartung.md",
    "tests/laufanleitung.md",
    "GLOSSAR.md",
    "pruefbericht.md",
]


@dataclass
class Ergebnis:
    fehler: list[str] = field(default_factory=list)
    hinweise: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.fehler


# ---------------------------------------------------------------- Datei-Ein/Ausgabe

def lese(pfad: Path) -> tuple[str, str]:
    """Liest UTF-8 ohne Zeilenenden-Umwandlung; liefert (Text mit \\n, Zeilenende)."""
    roh = pfad.read_bytes().decode("utf-8")
    if roh.startswith("﻿"):
        roh = roh[1:]
    eol = "\r\n" if "\r\n" in roh else "\n"
    return roh.replace("\r\n", "\n"), eol


def schreibe(pfad: Path, text: str, eol: str = "\n") -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_bytes(text.replace("\n", eol).encode("utf-8"))


# ---------------------------------------------------------------- Bausteine

_BLOCK_RE = re.compile(re.escape(BLOCK_BEGIN) + r"\n(.*?)\n" + re.escape(BLOCK_END), re.DOTALL)
_FUTURA_RE = re.compile(
    r"\n*" + re.escape(FUTURA_BEGIN) + r".*?" + re.escape(FUTURA_END) + r"\n*", re.DOTALL
)


def extrahiere_block(text: str) -> str | None:
    m = _BLOCK_RE.search(text)
    return m.group(1) if m else None


def setze_block(text: str, block: str) -> str | None:
    """Ersetzt den Block; liefert None, wenn die Marker fehlen. Leere Marker sind erlaubt."""
    if _BLOCK_RE.search(text):
        return _BLOCK_RE.sub(lambda _m: f"{BLOCK_BEGIN}\n{block}\n{BLOCK_END}", text, count=1)
    leer = f"{BLOCK_BEGIN}\n{BLOCK_END}"
    if leer in text:
        return text.replace(leer, f"{BLOCK_BEGIN}\n{block}\n{BLOCK_END}", 1)
    return None


def ohne_futura_hinweis(text: str) -> str:
    return _FUTURA_RE.sub("\n", text)


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    """Einfacher Frontmatter-Parser (Zeilen `schluessel: wert`). Liefert (Felder, Rest)."""
    if not text.startswith("---\n"):
        return None, text
    ende = text.find("\n---\n", 4)
    if ende == -1:
        return None, text
    felder: dict[str, str] = {}
    for zeile in text[4:ende].split("\n"):
        if not zeile.strip():
            continue
        if ":" not in zeile:
            felder[zeile.strip()] = ""
            continue
        schluessel, wert = zeile.split(":", 1)
        wert = wert.strip()
        if len(wert) >= 2 and wert[0] == wert[-1] == '"':
            wert = wert[1:-1]
        felder[schluessel.strip()] = wert
    return felder, text[ende + 5 :]


def skill_dirs(root: Path) -> list[Path]:
    basis = root / "werkbank" / "skills"
    if not basis.is_dir():
        return []
    return sorted(p for p in basis.iterdir() if p.is_dir())


def ohne_codebloecke(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def ohne_html_kommentare(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def treffer(root: Path, muster: list[str]) -> list[Path]:
    gefunden: set[Path] = set()
    for m in muster:
        for p in root.glob(m):
            if p.is_file():
                gefunden.add(p)
    return sorted(gefunden)


def rel(root: Path, p: Path) -> str:
    return p.relative_to(root).as_posix()


# ---------------------------------------------------------------- sync

def sync(root: Path) -> Ergebnis:
    erg = Ergebnis()
    claude = root / "werkbank" / "CLAUDE.md"
    muster = root / "werkbank" / "playbook" / "muster-playbook.md"
    if not claude.is_file():
        erg.fehler.append("werkbank/CLAUDE.md fehlt")
        return erg
    block = extrahiere_block(lese(claude)[0])
    if block is None:
        erg.fehler.append("werkbank/CLAUDE.md: Hausregeln-Marker fehlen")
        return erg
    kopie_text = None
    if muster.is_file():
        kopie_text = ohne_futura_hinweis(lese(muster)[0])
    else:
        erg.fehler.append("werkbank/playbook/muster-playbook.md fehlt")

    for d in skill_dirs(root):
        datei = d / "SKILL.md"
        if datei.is_file():
            text, eol = lese(datei)
            neu = setze_block(text, block)
            if neu is None:
                erg.fehler.append(f"{rel(root, datei)}: Hausregeln-Marker fehlen")
            elif neu != text:
                schreibe(datei, neu, eol)
                erg.hinweise.append(f"aktualisiert: {rel(root, datei)}")
        else:
            erg.fehler.append(f"{rel(root, d)}: SKILL.md fehlt")
        if kopie_text is not None:
            ziel = d / "playbook-muster.md"
            alt = lese(ziel)[0] if ziel.is_file() else None
            if alt != kopie_text:
                schreibe(ziel, kopie_text)
                erg.hinweise.append(f"aktualisiert: {rel(root, ziel)}")
    return erg


# ---------------------------------------------------------------- pruefe

def _erforderlich(bis: str) -> tuple[list[str], list[str]]:
    """Liefert (Pflichtdateien bis Paket `bis`, Dateien spaeterer Pakete)."""
    grenze = PACKAGE_ORDER.index(bis)
    pflicht: list[str] = []
    spaeter: list[str] = []
    pakete: dict[str, list[str]] = {p: list(STATIC_FILES.get(p, [])) for p in PACKAGE_ORDER}
    for name, paket in SKILLS.items():
        pakete[paket].append(f"werkbank/skills/{name}/SKILL.md")
        pakete[paket].append(f"werkbank/skills/{name}/playbook-muster.md")
    for p in PACKAGE_ORDER:
        (pflicht if PACKAGE_ORDER.index(p) <= grenze else spaeter).extend(pakete[p])
    return pflicht, spaeter


def pruefe(root: Path, bis: str = "P3", ohne_laeufe: bool = False) -> Ergebnis:
    erg = Ergebnis()
    pflicht, spaeter = _erforderlich(bis)
    if ohne_laeufe:
        # Protokolle entstehen erst durch den Testlauf; bis dahin nur Hinweis.
        laeufe = set(LAUF_DATEIEN)
        spaeter = spaeter + [f for f in pflicht if f in laeufe]
        erg.hinweise.append("Lauf-Protokolle nur als Hinweis gewertet (--ohne-laeufe): vor Gate G1 nachholen")
        pflicht = [f for f in pflicht if f not in laeufe]

    # 1. Dateiliste
    for f in pflicht:
        if not (root / f).is_file():
            erg.fehler.append(f"Datei fehlt: {f}")
    for f in spaeter:
        if not (root / f).is_file():
            erg.hinweise.append(f"nicht gebaut (Paket nach {bis} oder Lauf-Protokoll): {f}" if f in LAUF_DATEIEN else f"nicht gebaut (Paket nach {bis}): {f}")

    # 2. JSON-Manifeste
    _pruefe_manifeste(root, erg)

    # 3. Hausregeln-Block
    claude = root / "werkbank" / "CLAUDE.md"
    block: str | None = None
    if claude.is_file():
        block = extrahiere_block(lese(claude)[0])
        if block is None:
            erg.fehler.append("werkbank/CLAUDE.md: Hausregeln-Marker fehlen")
        else:
            if len(block.encode("utf-8")) > MAX_BLOCK_BYTES:
                erg.fehler.append(
                    f"werkbank/CLAUDE.md: Block {len(block.encode('utf-8'))} Bytes > {MAX_BLOCK_BYTES}"
                )
            nummern = {int(n) for n in re.findall(r"^H(\d+) ", block, flags=re.MULTILINE)}
            fehlend = set(range(1, 11)) - nummern
            if fehlend:
                erg.fehler.append(
                    "werkbank/CLAUDE.md: Regeln fehlen: " + ", ".join(f"H{n}" for n in sorted(fehlend))
                )

    # 4. Skills
    muster = root / "werkbank" / "playbook" / "muster-playbook.md"
    kopie_soll = ohne_futura_hinweis(lese(muster)[0]) if muster.is_file() else None
    for d in skill_dirs(root):
        _pruefe_skill(root, d, block, kopie_soll, erg)

    # 5. Futura-Grenze (I3)
    _pruefe_futura(root, erg)

    # 6. Ausrufezeichen
    for p in treffer(root, OHNE_AUSRUFEZEICHEN):
        text = ohne_html_kommentare(lese(p)[0])
        if "!" in text:
            erg.fehler.append(f"{rel(root, p)}: Ausrufezeichen")

    # 7. Verweise
    _pruefe_verweise(root, set(spaeter), erg)

    # 8. Test-Playbook und Glossar
    _pruefe_testplaybook(root, erg)
    _pruefe_mustervermerk(root, erg)
    _pruefe_glossar(root, erg)
    return erg


def _pruefe_testplaybook(root: Path, erg: Ergebnis) -> None:
    p = root / "tests" / "faelle" / "playbook-test.md"
    if not p.is_file():
        return
    text = lese(p)[0]
    if not text.startswith("Status: ausgefüllt\n"):
        erg.fehler.append("tests/faelle/playbook-test.md: erste Zeile muss `Status: ausgefüllt` lauten")
    nummern = {int(n) for n in re.findall(r"^\| (\d+) \|", text, flags=re.MULTILINE)}
    fehlend = set(range(1, 23)) - nummern
    if fehlend:
        erg.fehler.append(
            "tests/faelle/playbook-test.md: Positionen fehlen: " + ", ".join(str(n) for n in sorted(fehlend))
        )
    if "MUSTERWERT" in text:
        erg.fehler.append("tests/faelle/playbook-test.md: enthält MUSTERWERT")
    # E5: Zahlenwerte des Test-Playbooks muessen sich von den Musterwerten unterscheiden.
    muster = root / "werkbank" / "playbook" / "muster-playbook.md"
    if muster.is_file():
        test_pos = _playbook_positionen(text)
        muster_pos = _playbook_positionen(lese(muster)[0])
        for nr in sorted(set(test_pos) & set(muster_pos)):
            gemeinsam = _zahlen(test_pos[nr]) & _zahlen(muster_pos[nr])
            if gemeinsam:
                erg.fehler.append(
                    f"tests/faelle/playbook-test.md: Nr. {nr} hat Zahlenwert wie das Muster-Playbook: "
                    + ", ".join(sorted(gemeinsam))
                )


_POSITION_RE = re.compile(r"^\| (\d+) \| [^|]*\| ([^|]*) \|", re.MULTILINE)
_ZAHL_RE = re.compile(r"\d[\d.,]*\d|\d")


def _playbook_positionen(text: str) -> dict[int, str]:
    return {int(nr): pos for nr, pos in _POSITION_RE.findall(text)}


def _zahlen(position: str) -> set[str]:
    return set(_ZAHL_RE.findall(position))


_BEISPIELBEFUND_RE = re.compile(r"Ziff\. \d|\d+ (?:Monat|Jahr|Tag)|\d+ %|\d+\.\d{3} Euro")


def _pruefe_mustervermerk(root: Path, erg: Ergebnis) -> None:
    """H1: Der Pruefvermerk-Muster in werkbank/CLAUDE.md und README.md hat nur Platzhalter."""
    for datei, marker in (("werkbank/CLAUDE.md", "## Prüfvermerk-Muster"), ("README.md", "## 6. Der Prüfvermerk")):
        p = root / datei
        if not p.is_file():
            continue
        text = lese(p)[0]
        if marker not in text:
            continue
        abschnitt = text.split(marker, 1)[1]
        abschnitt = re.split(r"\n## ", abschnitt, maxsplit=1)[0]
        treffer_ = _BEISPIELBEFUND_RE.findall(abschnitt)
        if treffer_:
            erg.fehler.append(f"{datei}: Prüfvermerk-Muster enthält ausgefüllten Beispielbefund: {treffer_[0]}")


def _pruefe_glossar(root: Path, erg: Ergebnis) -> None:
    g = root / "GLOSSAR.md"
    if not g.is_file():
        return
    glossar = lese(g)[0]
    quellen = [p for p in skill_dirs(root) if (p / "SKILL.md").is_file()]
    skilltext = "\n".join(lese(p / "SKILL.md")[0] for p in quellen)
    claude = root / "werkbank" / "CLAUDE.md"
    if claude.is_file():
        skilltext += "\n" + lese(claude)[0]
    offen = sum(
        1
        for zeile in glossar.split("\n")
        if zeile.startswith("|") and not zeile.startswith("|---") and not zeile.startswith("| Begriff")
        and zeile.count("|") >= 6 and zeile.rstrip().endswith("| |")
    )
    if offen:
        erg.hinweise.append(f"GLOSSAR.md: {offen} Zeilen ohne Datum in der Spalte „geprüft von Sherwin“")
    for begriff in GLOSSAR_PFLICHT:
        if begriff in skilltext and begriff not in glossar:
            erg.fehler.append(f"GLOSSAR.md: Begriff ohne Eintrag: {begriff}")
    for zeile in glossar.split("\n"):
        if re.search(r"§|Art\. \d|AWV", zeile) and zeile.startswith("|") and "[Modellwissen – prüfen]" not in zeile:
            if "Gegenliste" in zeile or zeile.startswith("| Statt"):
                continue
            erg.fehler.append(f"GLOSSAR.md: Fundstelle ohne Kennzeichnung [Modellwissen – prüfen]: {zeile[:60]}")


def _pruefe_manifeste(root: Path, erg: Ergebnis) -> None:
    for f in (".claude-plugin/marketplace.json", "werkbank/.claude-plugin/plugin.json"):
        p = root / f
        if not p.is_file():
            continue
        try:
            daten = json.loads(lese(p)[0])
        except json.JSONDecodeError as e:
            erg.fehler.append(f"{f}: JSON nicht lesbar ({e})")
            continue
        if not isinstance(daten, dict):
            erg.fehler.append(f"{f}: Wurzel ist kein Objekt")
            continue
        if f.endswith("marketplace.json"):
            for key in ("name", "owner", "plugins"):
                if key not in daten:
                    erg.fehler.append(f"{f}: Feld fehlt: {key}")
            plugins = daten.get("plugins")
            if isinstance(plugins, list) and plugins:
                eintrag = plugins[0]
                for key in ("name", "source"):
                    if not isinstance(eintrag, dict) or key not in eintrag:
                        erg.fehler.append(f"{f}: plugins[0].{key} fehlt")
                if isinstance(eintrag, dict) and isinstance(eintrag.get("source"), str):
                    if not (root / eintrag["source"]).is_dir():
                        erg.fehler.append(f"{f}: source {eintrag['source']} ist kein Ordner")
            else:
                erg.fehler.append(f"{f}: plugins leer")
        else:
            for key in ("name", "version", "description"):
                if not daten.get(key):
                    erg.fehler.append(f"{f}: Feld fehlt: {key}")


def _pruefe_skill(
    root: Path, d: Path, block: str | None, kopie_soll: str | None, erg: Ergebnis
) -> None:
    name = d.name
    datei = d / "SKILL.md"
    if not datei.is_file():
        erg.fehler.append(f"{rel(root, d)}: SKILL.md fehlt")
        return
    pfad = rel(root, datei)
    text, _ = lese(datei)
    groesse = len(text.encode("utf-8"))
    if groesse > MAX_SKILL_BYTES:
        erg.fehler.append(f"{pfad}: {groesse} Bytes > {MAX_SKILL_BYTES}")

    felder, _rest = parse_frontmatter(text)
    if felder is None:
        erg.fehler.append(f"{pfad}: Frontmatter fehlt oder ist nicht geschlossen")
    else:
        extra = set(felder) - {"name", "description"}
        if extra:
            erg.fehler.append(f"{pfad}: unzulässige Frontmatter-Felder: {', '.join(sorted(extra))}")
        fname = felder.get("name", "")
        if fname != name:
            erg.fehler.append(f"{pfad}: name '{fname}' != Ordner '{name}'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fname or "x_") or len(fname) > MAX_NAME:
            erg.fehler.append(f"{pfad}: name ungültig (ASCII, Kleinbuchstaben, Bindestriche, ≤ {MAX_NAME})")
        desc = felder.get("description", "")
        if not desc:
            erg.fehler.append(f"{pfad}: description fehlt")
        elif len(desc) > MAX_DESCRIPTION:
            erg.fehler.append(f"{pfad}: description {len(desc)} Zeichen > {MAX_DESCRIPTION}")

    # Block-Gleichheit
    if block is not None:
        eigener = extrahiere_block(text)
        if eigener is None:
            erg.fehler.append(f"{pfad}: Hausregeln-Marker fehlen")
        elif eigener != block:
            erg.fehler.append(f"{pfad}: Hausregeln-Block weicht von werkbank/CLAUDE.md ab (sync ausführen)")

    # Pflichtbestandteile und Kennungen
    for teil in SKILL_PFLICHT:
        if teil not in text:
            erg.fehler.append(f"{pfad}: Pflichtbestandteil fehlt: {teil}")
    for kennung in SKILL_IDS.get(name, []):
        if kennung not in text:
            erg.fehler.append(f"{pfad}: Kennung fehlt: {kennung}")

    # Kopie
    kopie = d / "playbook-muster.md"
    if kopie.is_file() and kopie_soll is not None:
        if lese(kopie)[0] != kopie_soll:
            erg.fehler.append(f"{rel(root, kopie)}: weicht vom Sync-Ergebnis ab (sync ausführen)")


def _pruefe_futura(root: Path, erg: Ergebnis) -> None:
    for p in treffer(root, FUTURA_FREI_MUSTER):
        if FUTURA_WORTE.search(lese(p)[0]):
            erg.fehler.append(f"{rel(root, p)}: Futura-/Calendly-Erwähnung außerhalb der erlaubten Dateien (I3)")
    muster = root / "werkbank" / "playbook" / "muster-playbook.md"
    if muster.is_file():
        rest = ohne_futura_hinweis(lese(muster)[0])
        if FUTURA_WORTE.search(rest):
            erg.fehler.append("werkbank/playbook/muster-playbook.md: Erwähnung außerhalb FUTURA-HINWEIS (I3)")
        if FUTURA_BEGIN not in lese(muster)[0] or FUTURA_END not in lese(muster)[0]:
            erg.fehler.append("werkbank/playbook/muster-playbook.md: FUTURA-HINWEIS-Marker fehlen")


_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def _pruefe_verweise(root: Path, spaeter: set[str], erg: Ergebnis) -> None:
    for p in sorted(root.rglob("*.md")):
        if any(teil in {".git", "node_modules"} for teil in p.parts):
            continue
        text = ohne_codebloecke(lese(p)[0])
        for ziel in _LINK_RE.findall(text):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", ziel) or ziel.startswith("#"):
                continue
            pfad_teil = ziel.split("#", 1)[0]
            if not pfad_teil:
                continue
            aufgeloest = (p.parent / pfad_teil).resolve()
            if aufgeloest.exists():
                continue
            try:
                relativ = aufgeloest.relative_to(root.resolve()).as_posix()
            except ValueError:
                erg.fehler.append(f"{rel(root, p)}: Verweis außerhalb des Kits: {ziel}")
                continue
            if relativ in spaeter:
                erg.hinweise.append(f"{rel(root, p)}: Verweis auf noch nicht gebaute Datei: {ziel}")
            else:
                erg.fehler.append(f"{rel(root, p)}: Verweis nicht auflösbar: {ziel}")


# ---------------------------------------------------------------- CLI

def _ausgabe(erg: Ergebnis) -> int:
    for h in erg.hinweise:
        print(f"HINWEIS  {h}")
    for f in erg.fehler:
        print(f"FEHLER   {f}")
    if erg.ok:
        print("OK: keine Fehler")
        return 0
    print(f"{len(erg.fehler)} Fehler")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kit.py", description="Werkzeug der Transaktions-Werkbank")
    sub = parser.add_subparsers(dest="befehl", required=True)
    standard = Path(__file__).resolve().parent.parent
    p_sync = sub.add_parser("sync", help="Hausregeln-Block und Playbook-Kopien erzeugen")
    p_sync.add_argument("--root", type=Path, default=standard)
    p_pruefe = sub.add_parser("pruefe", help="alle Kit-Prüfungen")
    p_pruefe.add_argument("--root", type=Path, default=standard)
    p_pruefe.add_argument("--bis", choices=PACKAGE_ORDER, default="P3")
    p_pruefe.add_argument(
        "--ohne-laeufe",
        action="store_true",
        help="fehlende Lauf-Protokolle tests/laeufe/lauf-01..08.md nur als Hinweis melden",
    )
    args = parser.parse_args(argv)

    if args.befehl == "sync":
        return _ausgabe(sync(args.root.resolve()))
    return _ausgabe(pruefe(args.root.resolve(), args.bis, args.ohne_laeufe))


if __name__ == "__main__":
    raise SystemExit(main())
