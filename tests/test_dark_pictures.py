"""Every project picture and paper card has a twin for the dark theme, of the same size, or this fails."""

from __future__ import annotations

import json
import unittest

from PIL import Image

from cvsite.builder import ROOT, dark_twin, md_to_html_fragment, themed_img


class DarkPicturesTest(unittest.TestCase):
    def test_every_project_picture_has_a_twin(self) -> None:
        projects = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))
        for project in projects:
            with self.subTest(project=project["slug"]):
                light = ROOT / project["imageUrl"].lstrip("/")
                dark = dark_twin(light)
                self.assertIsNotNone(dark, f"draw {light.stem}-dark{light.suffix}")
                with Image.open(light) as a, Image.open(dark) as b:
                    self.assertEqual(a.size, b.size)

    def test_every_paper_card_has_both_shapes_and_twins(self) -> None:
        cards = json.loads((ROOT / "data" / "paper-highlights.json").read_text(encoding="utf-8"))
        for card in cards:
            wide = ROOT / card["image"].lstrip("/")
            tall = wide.with_name(f"{wide.stem}-tall{wide.suffix}")
            for light in (wide, tall):
                with self.subTest(picture=light.name):
                    self.assertTrue(light.is_file())
                    dark = dark_twin(light)
                    self.assertIsNotNone(dark, f"draw the dark twin of {light.name}")
                    with Image.open(light) as a, Image.open(dark) as b:
                        self.assertEqual(a.size, b.size)

    def test_tall_layout_finds_its_twin(self) -> None:
        twin = dark_twin(ROOT / "img" / "papers" / "jnm2011-glow-discharge-tall.jpg")
        self.assertIsNotNone(twin)
        self.assertEqual(twin.name, "jnm2011-glow-discharge-dark-tall.jpg")

    def test_a_pair_is_lazy_and_a_single_picture_is_unchanged(self) -> None:
        self.assertEqual(themed_img("a.jpg", None, 'alt=""'), '<img src="a.jpg" alt="">')
        pair = themed_img("a.jpg", "a-dark.jpg", 'alt=""')
        self.assertEqual(pair.count('loading="lazy"'), 2)
        self.assertIn('class="theme-dark" src="a-dark.jpg"', pair)

    def test_a_picture_in_the_text_brings_its_twin(self) -> None:
        src = "/projects/carbon-impurity-flow-lhd/line-of-sight.jpg"
        html = md_to_html_fragment(f'![alt]({src} "Caption")', {})
        self.assertEqual(html.count("<img"), 2)
        self.assertEqual(html.count('class="theme-light"'), 1)
        self.assertIn("line-of-sight-dark.jpg", html)
        self.assertEqual(html.count("<figcaption>"), 1)


if __name__ == "__main__":
    unittest.main()
