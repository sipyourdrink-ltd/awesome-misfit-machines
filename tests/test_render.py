"""Exercise the Pages renderer with a public catalog fixture."""

from copy import deepcopy
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class Directory(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.projects = []
        self.scripts = []
        self.images = []
        self.in_catalog = False
        self.catalog_text = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "tr" and "data-project" in attributes:
            self.projects.append(attributes["data-project"])
        if tag == "script":
            self.scripts.append(attributes)
            self.in_catalog = attributes.get("id") == "catalog-data"
        if tag == "img":
            self.images.append(attributes)

    def handle_data(self, data):
        if self.in_catalog:
            self.catalog_text.append(data)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_catalog = False


class RenderDirectory(unittest.TestCase):
    def setUp(self):
        self.baseline = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        self.automatic = {
            "name": "example/renderer-fixture",
            "url": "https://github.com/example/renderer-fixture",
            "topics": ["Architecture & Developer Tools"],
            "source": "GitHub Stars",
            "studio": False,
            "summary": 'Project description: </script><img src=x onerror="alert(1)"> & CATALOG_JSON',
            "section": "Build and test software",
            "frontPage": False,
            "automatic": True,
            "status": "Auto-added · metadata only",
        }

    def call_renderer(self, projects, destination, expect_ok=True):
        destination.mkdir()
        input_path = destination / "input.json"
        input_path.write_text(json.dumps(projects), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, ROOT / "tools/render.py", "--catalog", input_path,
             "--output", destination / "site", "--as-of", "2026-12-19"],
            capture_output=True, text=True, check=False,
        )
        if expect_ok:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((destination / "site/index.html").exists())
        return destination / "site"

    def test_current_and_automatic_rows_are_searchable_and_safe(self):
        projects = self.baseline + [self.automatic]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self.call_renderer(projects, root / "first")
            second = self.call_renderer(projects, root / "second")
            for filename in ("index.html", "catalog.json"):
                self.assertEqual((first / filename).read_bytes(), (second / filename).read_bytes())
            page = (first / "index.html").read_text(encoding="utf-8")
            self.assertIn(f"{len(projects)} projects", page)
            self.assertIn("1 automatic addition in this edition.", page)
            self.assertIn("Public sources checked 2026-12-19 (UTC).", page)
            self.assertIn('<option value="automatic">Automatic additions</option>', page)
            self.assertIn("Auto-added · metadata only · GitHub Stars", page)
            self.assertIn("&lt;/script&gt;&lt;img", page)
            self.assertNotIn("<img src=x", page)
            parsed = Directory()
            parsed.feed(page)
            self.assertEqual(len(parsed.scripts), 2)
            self.assertFalse(parsed.images)
            self.assertCountEqual(parsed.projects, [project["name"] for project in projects])
            self.assertEqual(json.loads("".join(parsed.catalog_text)), projects)
            self.assertEqual(json.loads((first / "catalog.json").read_text()), projects)
            self.assertGreaterEqual(sum(bool(project["frontPage"]) for project in projects), 50)

    def test_duplicate_and_noncanonical_repository_urls_are_rejected(self):
        bad_url = dict(self.automatic, url="javascript:alert(1)")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.call_renderer(self.baseline + [self.automatic, self.automatic], root / "duplicates", False)
            self.call_renderer(self.baseline + [bad_url], root / "unsafe-url", False)

    def test_automatic_rows_cannot_be_editorial_picks(self):
        auto_pick = deepcopy(self.automatic)
        auto_pick["frontPage"] = True
        with tempfile.TemporaryDirectory() as tmp:
            self.call_renderer(self.baseline + [auto_pick], Path(tmp) / "auto-pick", False)


if __name__ == "__main__":
    unittest.main()
