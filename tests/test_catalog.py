"""Check the two reading editions against catalog.json with the standard library."""

import json
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
REPO_LINK = re.compile(r"^\| \[[^\]]+\]\((https://github\.com/[^)]+)\)", re.MULTILINE)


class EmbeddedCatalog(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_catalog = False
        self.data_chunks = []
        self.table_projects = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "tr" and "data-project" in attributes:
            self.table_projects.append(attributes["data-project"])
        if tag == "script" and attributes.get("id") == "catalog-data":
            self.in_catalog = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_catalog = False

    def handle_data(self, data):
        if self.in_catalog:
            self.data_chunks.append(data)


class CatalogEditions(unittest.TestCase):
    def test_github_front_page(self):
        expected = {row["url"] for row in ROWS if row["frontPage"]}
        table_links = REPO_LINK.findall((ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(expected), 50)
        self.assertCountEqual(table_links, expected)

    def test_topic_index(self):
        urls = [row["url"] for row in ROWS]
        self.assertEqual(len(urls), len(set(urls)))
        topic_page = (ROOT / "INDEX.md").read_text(encoding="utf-8")
        self.assertEqual(set(REPO_LINK.findall(topic_page)), set(urls))
        self.assertTrue(all(row["summary"].strip() and row["section"].strip() for row in ROWS))

    def test_offline_data(self):
        page = EmbeddedCatalog()
        page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(json.loads("".join(page.data_chunks)), ROWS)
        self.assertCountEqual(page.table_projects, [row["name"] for row in ROWS])


if __name__ == "__main__":
    unittest.main()
