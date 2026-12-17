"""A project page names its picture rows in the text as [[name]]; a missing row or picture breaks the build.
Its translations (index.ru.md, index.ja.md) are checked the same way."""

import re
import unittest
from pathlib import Path

from cvsite.builder import parse_front_matter

ROOT = Path(__file__).resolve().parents[1]


class PictureRows(unittest.TestCase):
    def test_every_named_row_exists_and_its_pictures_too(self):
        for page in (ROOT / "projects").glob("*/index*.md"):
            meta, body = parse_front_matter(page.read_text(encoding="utf-8"))
            rows = meta.get("rows") or {}
            named = re.findall(r"^\[\[([a-z0-9-]+)\]\]$", body, re.M)
            self.assertLessEqual(set(named), set(rows), page)
            for name, row in rows.items():
                self.assertIn(name, named, f"{page}: row {name} is never shown")
                self.assertTrue(row.get("caption"), f"{page}: row {name} has no caption")
                for picture in row["pictures"]:
                    self.assertTrue((ROOT / picture["src"].lstrip("/")).is_file(), picture["src"])
                    self.assertTrue(picture.get("label"), picture["src"])


if __name__ == "__main__":
    unittest.main()
