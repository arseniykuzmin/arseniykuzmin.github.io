"""Bug scan of 2026-12-13, findings 10 and 11: every paper a project names exists, a link to a place on the same
page keeps its page (each page has <base href="/">), and the picture sizes on file name pictures that exist."""

import json
import unittest
from pathlib import Path

from cvsite.builder import Words, build_project_container_html, page_anchors, project_publication_dois

ROOT = Path(__file__).resolve().parents[1]


class LinksAndImages(unittest.TestCase):
    def test_every_paper_a_project_names_is_in_the_list(self):
        dois = {p.get("doi", "").strip().lower() for p in json.loads((ROOT / "data/publications.json").read_text("utf-8"))}
        for project in json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8")):
            for doi in project_publication_dois(project):
                self.assertIn(doi.strip().lower(), dois, f"{project['slug']} names {doi}")

    def test_a_link_to_a_place_on_the_page_keeps_the_page(self):
        self.assertEqual(
            page_anchors('<a href="#gallery">x</a> <a href=\'#a\'>y</a> <a href="/x#b">z</a>', "projects/p/"),
            '<a href="projects/p/#gallery">x</a> <a href=\'projects/p/#a\'>y</a> <a href="/x#b">z</a>',
        )
        for project in json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8")):
            for lang in ("en", "ru"):
                html = build_project_container_html(project["slug"], project, {}, None, Words(lang))[0]
                self.assertNotRegex(str(html), r"""href=["']#""", f"{project['slug']} ({lang})")

    def test_the_sizes_on_file_are_of_pictures_that_exist(self):
        sizes = json.loads((ROOT / "data/image-sizes.json").read_text(encoding="utf-8"))
        for name in sizes:
            self.assertTrue((ROOT / name).is_file(), name)


if __name__ == "__main__":
    unittest.main()
