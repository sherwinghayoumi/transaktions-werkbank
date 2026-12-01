"""Unit-Tests für md_zu_pdf.py (ohne Edge; Testdaten nur in tempfile-Ordnern)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md_zu_pdf  # noqa: E402


class HtmlTest(unittest.TestCase):
    def test_ueberschrift_absatz_umlaute(self) -> None:
        h = md_zu_html("# Prüfbericht\n\nÄußerst *ruhig* und **klar**.\n")
        self.assertIn("<h1>Prüfbericht</h1>", h)
        self.assertIn("<p>Äußerst <em>ruhig</em> und <strong>klar</strong>.</p>", h)
        self.assertIn('charset="utf-8"', h)

    def test_liste_geordnet_und_ungeordnet(self) -> None:
        h = md_zu_html("- a\n- b\n\n1. eins\n2. zwei\n")
        self.assertIn("<ul><li>a</li><li>b</li></ul>", h)
        self.assertIn("<ol><li>eins</li><li>zwei</li></ol>", h)

    def test_tabelle(self) -> None:
        h = md_zu_html("| A | B |\n|---|---|\n| 1 | 2 |\n| 3 |\n")
        self.assertIn("<th>A</th><th>B</th>", h)
        self.assertIn("<td>1</td><td>2</td>", h)
        self.assertIn("<td>3</td><td></td>", h)

    def test_codeblock_wird_maskiert(self) -> None:
        h = md_zu_html("```\n<b>x</b> & `y`\n```\n")
        self.assertIn("&lt;b&gt;x&lt;/b&gt; &amp; `y`", h)
        self.assertNotIn("<b>", h)

    def test_vierfacher_zaun_umschliesst_dreifachen(self) -> None:
        h = md_zu_html("````\n```\ninnen\n```\n````\n\nDanach.\n")
        self.assertIn("```\ninnen\n```", h.replace("&#x27;", "'"))
        self.assertIn("<p>Danach.</p>", h)

    def test_inline_code_und_links(self) -> None:
        h = md_zu_html("Siehe `a*b*` und [Glossar](GLOSSAR.md) sowie https://example.org/x.\n")
        self.assertIn("<code>a*b*</code>", h)
        self.assertIn('<a href="GLOSSAR.md">Glossar</a>', h)
        self.assertIn('<a href="https://example.org/x.">', h.replace("x.\"", "x.\""))

    def test_html_im_text_wird_maskiert(self) -> None:
        h = md_zu_html("Text <script>alert(1)</script>\n")
        self.assertNotIn("<script>", h)
        self.assertIn("&lt;script&gt;", h)

    def test_zeilenenden_crlf(self) -> None:
        h = md_zu_html("# T\r\n\r\nA\r\nB\r\n")
        self.assertIn("<p>A B</p>", h)

    def test_seitenzaehlung(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "x.pdf"
            p.write_bytes(b"%PDF-1.4 /Type /Pages /Type /Page /Type/Page /Type /Pages")
            self.assertEqual(md_zu_pdf.zaehle_seiten(p), 2)

    def test_edge_vorgabe_unbekannt(self) -> None:
        self.assertIsNone(md_zu_pdf.finde_edge("Z:/gibt/es/nicht/msedge.exe"))

    def test_main_nur_html(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            eingabe = Path(tmp) / "b.md"
            eingabe.write_bytes("# Ü\n".encode("utf-8"))
            self.assertEqual(md_zu_pdf.main([str(eingabe), "--nur-html"]), 0)
            self.assertIn("<h1>Ü</h1>", (Path(tmp) / "b.html").read_text(encoding="utf-8"))

    def test_main_eingabe_fehlt(self) -> None:
        self.assertEqual(md_zu_pdf.main(["Z:/gibt/es/nicht.md"]), 1)


md_zu_html = md_zu_pdf.md_zu_html


if __name__ == "__main__":
    unittest.main()
