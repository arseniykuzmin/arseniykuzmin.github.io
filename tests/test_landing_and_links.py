"""The landing page names projects and papers by slug and DOI; a typing mistake there breaks a link."""

import json
import re
import unittest
from pathlib import Path

from cvsite.builder import linked_text

ROOT = Path(__file__).resolve().parents[1]


def load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


class LandingPage(unittest.TestCase):
    def setUp(self):
        self.landing = load("about.json")["landing"]
        self.slugs = {p["slug"] for p in load("projects.json")}

    def test_every_named_project_exists(self):
        named = {self.landing["feature"]["project"]}
        named |= {item["project"] for item in self.landing["cards"] + self.landing["tools"]}
        for card in self.landing["cards"]:
            named |= set(re.findall(r"\]\(([a-z0-9-]+)\)", card["text"]))
        self.assertLessEqual(named, self.slugs)

    def test_papers_have_a_drawing(self):
        drawn = {h["doi"] for h in load("paper-highlights.json")}
        self.assertLessEqual(set(self.landing["papers"]), drawn)

    def test_linked_text(self):
        self.assertIsNone(linked_text("plain words"))
        self.assertEqual(linked_text("a [b & c](d-e), f"), 'a <a href="projects/d-e/">b &amp; c</a>, f')


class DeadDoi(unittest.TestCase):
    def test_a_paper_with_a_dead_doi_has_another_way_in(self):
        for pub in load("publications.json"):
            if pub.get("doi_down"):
                self.assertTrue(pub.get("pdf_url"), pub["title"])


if __name__ == "__main__":
    unittest.main()
