import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from arquivo_culinaria.core import archive, completeness, demo_records, demo_text, grafico_svg, parse_records, validate
from arquivo_culinaria.web import PAGINA_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


def keys_of(lang):
    start = PAGINA_HTML.index(f"{lang}:{{") + len(lang) + 2
    block = PAGINA_HTML[start:PAGINA_HTML.index("\n}", start)]
    return set(re.findall(r'^\s*"([^"]+)":', block, re.M))


class TestArchive(unittest.TestCase):
    def test_demo_archive(self):
        a = archive(demo_records())
        self.assertEqual(a["total"], 6)
        self.assertEqual(a["duplicates"], ["RC-005"])
        self.assertGreater(a["average_completeness"], 80)
        decades = {d["decade"]: d["count"] for d in a["decades"]}
        self.assertEqual(decades["1970s"], 3)

    def test_completeness_and_validation(self):
        score, missing = completeness({"id": "X", "title": "T"})
        self.assertEqual(score, 25.0)
        self.assertIn("region", missing)
        self.assertIn("missing id", validate({}))
        self.assertIn("year out of range", validate({"id": "X", "title": "T", "year": 1200}))

    def test_parse_example(self):
        with open(os.path.join(ROOT, "exemplo", "registros.json"), encoding="utf-8") as fh:
            self.assertEqual(len(parse_records(fh.read())), 6)
        with self.assertRaises(ValueError):
            parse_records("[]")

    def test_demo_and_chart_deterministic(self):
        self.assertEqual(demo_text(), demo_text())
        self.assertIn("Culinary Archive", demo_text())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1362", grafico_svg())

    def test_page_trilingual_equal_keys(self):
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1362-lang"):
            self.assertIn(marker, PAGINA_HTML)
        en, pt, es = keys_of("en"), keys_of("pt"), keys_of("es")
        self.assertGreaterEqual(len(en), 12)
        self.assertEqual(en, pt)
        self.assertEqual(en, es)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text, f"{name} missing {link}")


if __name__ == "__main__":
    unittest.main()
