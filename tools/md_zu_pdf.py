"""Wandelt eine Markdown-Datei in ein PDF (nur Standardbibliothek, Edge im Headless-Modus).

Aufruf (immer isoliert):
    python -I tools/md_zu_pdf.py pruefbericht.md [--ausgabe pruefbericht.pdf] [--edge PFAD]

Unterstützt werden Überschriften, Absätze, Listen, Tabellen, Codeblöcke, Fettdruck,
Kursivschrift, Inline-Code und Links. Ausgabe-Standard: gleicher Name mit Endung .pdf.
Findet sich kein Edge, endet das Programm mit Exit 2 und einer Meldung; dann die
erzeugte HTML-Datei (--nur-html) im Browser öffnen und als PDF drucken.
"""

from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EDGE_KANDIDATEN = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #111; }
h1 { font-size: 20pt; margin: 0 0 8pt; }
h2 { font-size: 14pt; margin: 16pt 0 6pt; border-bottom: 1px solid #999; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #888; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #eee; }
pre { background: #f4f4f4; border: 1px solid #ccc; padding: 6pt; white-space: pre-wrap; font-size: 9pt; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f4f4f4; }
pre code { background: none; }
ul, ol { margin: 4pt 0 8pt 18pt; padding: 0; }
"""


# ---------------------------------------------------------------- Markdown nach HTML

_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
_CODE = re.compile(r"`([^`]+)`")
_FETT = re.compile(r"\*\*(.+?)\*\*")
_KURSIV = re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])")
_AUTOLINK = re.compile(r"(?<![\"'(>=])(https?://[^\s<)]+)")


def inline(text: str) -> str:
    """Wandelt Inline-Auszeichnungen; zuerst Code (geschützt), dann maskiert und gewandelt."""
    teile: list[str] = []

    def schuetze(m: re.Match[str]) -> str:
        teile.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(teile) - 1}\x00"

    roh = _CODE.sub(schuetze, text)
    roh = html.escape(roh, quote=False)
    roh = _LINK.sub(
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>', roh
    )
    roh = _AUTOLINK.sub(lambda m: f'<a href="{m.group(1)}">{m.group(1)}</a>', roh)
    roh = _FETT.sub(r"<strong>\1</strong>", roh)
    roh = _KURSIV.sub(r"<em>\1</em>", roh)
    return re.sub(r"\x00(\d+)\x00", lambda m: teile[int(m.group(1))], roh)


def _ist_tabellenzeile(zeile: str) -> bool:
    s = zeile.strip()
    return s.startswith("|") and s.endswith("|") and len(s) > 1


def _zellen(zeile: str) -> list[str]:
    s = zeile.strip().strip("|")
    return [z.strip() for z in s.split("|")]


def _ist_trenner(zeile: str) -> bool:
    return _ist_tabellenzeile(zeile) and all(re.fullmatch(r":?-{3,}:?", z) for z in _zellen(zeile))


def md_zu_html(md: str, titel: str = "Dokument") -> str:
    zeilen = md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    aus: list[str] = []
    i = 0
    n = len(zeilen)
    while i < n:
        zeile = zeilen[i]
        if not zeile.strip():
            i += 1
            continue
        fence = re.match(r"^(`{3,}|~{3,})", zeile)
        if fence:
            marke = fence.group(1)
            i += 1
            block: list[str] = []
            while i < n and not (zeilen[i].startswith(marke) and zeilen[i].strip() == marke):
                block.append(zeilen[i])
                i += 1
            i += 1
            aus.append("<pre><code>" + html.escape("\n".join(block)) + "</code></pre>")
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", zeile)
        if m:
            stufe = len(m.group(1))
            aus.append(f"<h{stufe}>{inline(m.group(2).strip())}</h{stufe}>")
            i += 1
            continue
        if _ist_tabellenzeile(zeile) and i + 1 < n and _ist_trenner(zeilen[i + 1]):
            kopf = _zellen(zeile)
            i += 2
            reihen: list[list[str]] = []
            while i < n and _ist_tabellenzeile(zeilen[i]):
                reihen.append(_zellen(zeilen[i]))
                i += 1
            t = ["<table><thead><tr>" + "".join(f"<th>{inline(z)}</th>" for z in kopf) + "</tr></thead><tbody>"]
            for r in reihen:
                r = (r + [""] * len(kopf))[: len(kopf)]
                t.append("<tr>" + "".join(f"<td>{inline(z)}</td>" for z in r) + "</tr>")
            t.append("</tbody></table>")
            aus.append("".join(t))
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", zeile)
        if m:
            geordnet = m.group(2)[0].isdigit()
            tag = "ol" if geordnet else "ul"
            eintraege: list[str] = []
            while i < n:
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", zeilen[i])
                if mm and mm.group(2)[0].isdigit() == geordnet:
                    eintraege.append(mm.group(3))
                    i += 1
                elif zeilen[i].startswith("  ") and zeilen[i].strip() and eintraege:
                    eintraege[-1] += " " + zeilen[i].strip()
                    i += 1
                else:
                    break
            aus.append(f"<{tag}>" + "".join(f"<li>{inline(e)}</li>" for e in eintraege) + f"</{tag}>")
            continue
        absatz = [zeile.strip()]
        i += 1
        while i < n and zeilen[i].strip() and not re.match(r"^(#{1,6}\s|`{3,}|~{3,}|\s*([-*]|\d+\.)\s|\|)", zeilen[i]):
            absatz.append(zeilen[i].strip())
            i += 1
        aus.append("<p>" + inline(" ".join(absatz)) + "</p>")
    return (
        '<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8">'
        f"<title>{html.escape(titel)}</title><style>{CSS}</style></head><body>\n"
        + "\n".join(aus)
        + "\n</body></html>\n"
    )


# ---------------------------------------------------------------- Edge

def finde_edge(vorgabe: str | None = None) -> str | None:
    if vorgabe:
        return vorgabe if Path(vorgabe).is_file() else None
    for k in EDGE_KANDIDATEN:
        if Path(k).is_file():
            return k
    return shutil.which("msedge") or shutil.which("msedge.exe")


def erzeuge_pdf(html_pfad: Path, pdf_pfad: Path, edge: str) -> int:
    pdf_pfad = pdf_pfad.resolve()
    pdf_pfad.parent.mkdir(parents=True, exist_ok=True)
    if pdf_pfad.exists():
        pdf_pfad.unlink()
    with tempfile.TemporaryDirectory() as profil:
        befehl = [
            edge,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            f"--user-data-dir={profil}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_pfad}",
            html_pfad.resolve().as_uri(),
        ]
        try:
            lauf = subprocess.run(befehl, capture_output=True, timeout=120, check=False)
        except (OSError, subprocess.TimeoutExpired) as e:
            print(f"Edge konnte nicht ausgeführt werden: {e}", file=sys.stderr)
            return 3
    for _ in range(20):
        if pdf_pfad.is_file() and pdf_pfad.stat().st_size > 0:
            break
        time.sleep(0.5)
    if not pdf_pfad.is_file() or pdf_pfad.stat().st_size == 0:
        print(f"Edge lieferte kein PDF (Exit {lauf.returncode}).", file=sys.stderr)
        return 3
    return 0


def zaehle_seiten(pdf_pfad: Path) -> int:
    """Zählt Seitenobjekte grob über den PDF-Text (ausreichend für eine Plausibilitätsprüfung)."""
    roh = pdf_pfad.read_bytes()
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", roh))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="md_zu_pdf.py", description="Markdown in PDF wandeln (Edge headless)")
    parser.add_argument("eingabe", type=Path)
    parser.add_argument("--ausgabe", type=Path, default=None)
    parser.add_argument("--edge", default=None, help="Pfad zu msedge.exe")
    parser.add_argument("--nur-html", action="store_true", help="nur HTML neben die Eingabe schreiben")
    args = parser.parse_args(argv)

    if not args.eingabe.is_file():
        print(f"Eingabe nicht gefunden: {args.eingabe}", file=sys.stderr)
        return 1
    md = args.eingabe.read_bytes().decode("utf-8-sig")
    seite = md_zu_html(md, args.eingabe.stem)

    if args.nur_html:
        ziel = args.eingabe.with_suffix(".html")
        ziel.write_bytes(seite.encode("utf-8"))
        print(f"HTML geschrieben: {ziel}")
        return 0

    edge = finde_edge(args.edge)
    if edge is None:
        print(
            "Edge (msedge.exe) nicht gefunden. Mit --nur-html die HTML-Datei erzeugen und im Browser "
            "als PDF drucken.",
            file=sys.stderr,
        )
        return 2
    pdf = args.ausgabe or args.eingabe.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        html_pfad = Path(tmp) / (args.eingabe.stem + ".html")
        html_pfad.write_bytes(seite.encode("utf-8"))
        code = erzeuge_pdf(html_pfad, pdf, edge)
    if code != 0:
        return code
    print(f"PDF geschrieben: {pdf} ({pdf.stat().st_size} Bytes, {zaehle_seiten(pdf)} Seiten)")
    return 0


if __name__ == "__main__":
    os.environ.setdefault("PYTHONUTF8", "1")
    raise SystemExit(main())
