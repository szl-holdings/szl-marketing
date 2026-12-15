"""Offline contract checks for the static Marketing showcase."""
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FACTORY = "https://huggingface.co/spaces/SZLHOLDINGS/szl-marketing-1-1"


class LandingPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.page_type = None
        self.links = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.page_type = attrs.get("data-page-type")
        elif tag == "a":
            self.links.append(attrs.get("href"))

    def handle_data(self, data):
        self.text.append(data)


class MarketingContract(unittest.TestCase):
    def test_static_showcase_is_explicit(self):
        page = LandingPage()
        page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(page.page_type, "static")
        self.assertIn("Static marketing and brand showcase", " ".join(page.text))

    def test_factory_is_a_distinct_target(self):
        page = LandingPage()
        page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertIn(FACTORY, page.links)
        self.assertIn(FACTORY, (ROOT / "README.md").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
