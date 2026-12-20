"""A project page names its picture rows and films in the text as [[name]]; a missing row, film or picture breaks
the build. Its translations (index.ru.md, index.ja.md, index.ga.md) are checked the same way."""

import re
import unittest
from pathlib import Path

from cvsite.builder import FILM_LICENCES, Words, film_figure, film_video, parse_front_matter

ROOT = Path(__file__).resolve().parents[1]


class PictureRows(unittest.TestCase):
    def test_every_named_row_exists_and_its_pictures_too(self):
        for page in (ROOT / "projects").glob("*/index*.md"):
            meta, body = parse_front_matter(page.read_text(encoding="utf-8"))
            rows, films = meta.get("rows") or {}, meta.get("films") or {}
            named = re.findall(r"^\[\[([a-z0-9-]+)\]\]$", body, re.M)
            self.assertLessEqual(set(named), set(rows) | set(films), page)
            self.assertFalse(set(rows) & set(films), page)
            for name, row in rows.items():
                self.assertIn(name, named, f"{page}: row {name} is never shown")
                self.assertTrue(row.get("caption"), f"{page}: row {name} has no caption")
                for picture in row["pictures"]:
                    self.assertTrue((ROOT / picture["src"].lstrip("/")).is_file(), picture["src"])
                    self.assertTrue(picture.get("label"), picture["src"])
            for name, film in films.items():
                self.assertIn(name, named, f"{page}: film {name} is never shown")
                self.assertTrue(film.get("caption") and film.get("alt"), f"{page}: film {name} needs a caption and alt")
                for cut in (film, film.get("wide") or {}):
                    for key in ("src", "poster") if cut else ():
                        self.assertTrue((ROOT / cut[key].lstrip("/")).is_file(), cut[key])

    def test_a_licensed_film_names_its_licence_in_the_pages_language(self):
        for page in (ROOT / "projects").glob("*/index*.md"):
            lang = page.suffixes[0][1:] if len(page.suffixes) > 1 else "en"
            films = parse_front_matter(page.read_text(encoding="utf-8"))[0].get("films") or {}
            for name, film in films.items():
                html = film_figure(film, {}, Words(lang))
                if not film.get("licence"):
                    self.assertNotIn('rel="license"', html, f"{page}: {name}")
                    continue
                self.assertIn(film["licence"], FILM_LICENCES, f"{page}: {name}")
                deed = FILM_LICENCES[film["licence"]][1] + ("" if lang == "en" else f"deed.{lang}")
                self.assertIn(f'<a href="{deed}" rel="license">', html, f"{page}: {name}")

    def test_a_film_offers_every_sharper_copy_kept_beside_it(self):
        for page in (ROOT / "projects").glob("*/index.md"):
            films = parse_front_matter(page.read_text(encoding="utf-8"))[0].get("films") or {}
            for film in films.values():
                for cut in (film, film.get("wide") or {}):
                    if not cut:
                        continue
                    src = Path(cut["src"])
                    copies = [p for p in (ROOT / src.parent.as_posix().lstrip("/")).glob(f"{src.stem}-*.mp4")
                              if p.stem[len(src.stem) + 1 :].isdigit()]
                    tag = film_video(cut["src"], cut["poster"], "alt", {}, "film")
                    srcset = re.search(r'data-srcset="([^"]*)"', tag)
                    self.assertEqual(bool(copies), bool(srcset), cut["src"])
                    for copy in copies:
                        side = int(copy.stem.rsplit("-", 1)[1])
                        self.assertRegex(srcset.group(1), rf"/{re.escape(copy.name)} \d+w", cut["src"])
                        width = int(re.search(rf"/{re.escape(copy.name)} (\d+)w", srcset.group(1)).group(1))
                        self.assertIn(side, (width, round(width * 9 / 16)), f"{copy.name}: {width}w")


if __name__ == "__main__":
    unittest.main()
