"""The link picture of the Conferences page shows the years and countries of the list, or this fails."""

from __future__ import annotations

import json
import unittest
from collections import Counter

from PIL import Image

from cvsite.builder import ROOT


class SharePictureTest(unittest.TestCase):
    def test_conferences_picture_matches_the_list(self) -> None:
        entries = json.loads((ROOT / "data" / "conferences.json").read_text(encoding="utf-8"))
        own = [entry["conference"] for entry in entries if not entry.get("student")]
        years = [int(conf["year"]) for conf in own]
        in_person = [conf["location"] for conf in own if "online" not in conf["location"]]
        countries = Counter(place.split(",")[-1].strip() for place in in_person)
        with Image.open(ROOT / "img" / "share" / "conferences.jpg") as im:
            drawn = json.loads(im.info["comment"])
        hint = "data/conferences.json changed: draw the picture again with share-conferences.py"
        self.assertEqual(drawn["years"], [min(years), max(years)], hint)
        self.assertEqual(drawn["countries"], dict(countries), hint)


if __name__ == "__main__":
    unittest.main()
