#!/usr/bin/env python3
"""Read-only navigation regression checks; no dependencies or network."""
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter
import unittest

EXPECTED = ["welcome","wudu","ghusl","salah","janazah","purity","nawafil","sawm","zakat","hajj","adaptations","hereafter","prophets","moresalah","duties","sects","sources","seerah","governance","family","iman","pillars","eid","quranstructure","ethics","rulings","dhikrduas"]
class Inventory(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.panels = []
        self.tabs = []
        self.active_panels = []
        self.active_tabs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "").split()
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "section" and "panel" in classes:
            self.panels.append(a.get("id"))
            if "active" in classes:
                self.active_panels.append(a.get("id"))
        if tag == "button" and a.get("data-tab"):
            self.tabs.append(a["data-tab"])
            if "active" in classes:
                self.active_tabs.append(a["data-tab"])

class NavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(__file__).resolve().parents[1]
        cls.html = (cls.root / "index.html").read_text(encoding="utf-8")
        cls.inv = Inventory()
        cls.inv.feed(cls.html)
    def test_original_sections_retained(self):
        self.assertEqual(len(EXPECTED), 27)
        self.assertTrue(set(EXPECTED).issubset(self.inv.panels))
    def test_unique_ids(self):
        self.assertEqual([k for k,v in Counter(self.inv.ids).items() if v>1], [])
    def test_tabs_match_panels(self):
        self.assertEqual(Counter(self.inv.tabs), Counter(self.inv.panels))
    def test_initial_active_state(self):
        self.assertEqual(len(self.inv.active_tabs), 1)
        self.assertEqual(self.inv.active_tabs, self.inv.active_panels)
    def test_quality_asset_exists(self):
        self.assertTrue((self.root / "assets/content-quality.js").is_file())
        self.assertIn('src="assets/content-quality.js"', self.html)

if __name__ == "__main__":
    unittest.main()
