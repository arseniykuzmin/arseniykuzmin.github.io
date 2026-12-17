"""The link picture of the Conferences page shows the list's years and international meetings, or this fails."""

from __future__ import annotations

import json
import unittest
from collections import Counter

from PIL import Image

from cvsite.builder import ROOT


class SharePictureTest(unittest.TestCase):
    def test_conferences_picture_matches_the_list(self) -> None:
        entries = json.loads((ROOT / "data" / "conferences.json").read_text(encoding="utf-8"))
        own = [entry for entry in entries if not entry.get("student")]
        years = [int(entry["conference"]["year"]) for entry in own]
        places = [entry["conference"]["location"] for entry in own if entry.get("scope") != "domestic"]
        countries = Counter(place.split(",")[-1].strip() for place in places if "online" not in place)
        with Image.open(ROOT / "img" / "share" / "conferences.jpg") as im:
            drawn = json.loads(im.info["comment"])
        hint = "data/conferences.json changed: draw the picture again with share-conferences.py"
        self.assertEqual(drawn["years"], [min(years), max(years)], hint)
        self.assertEqual(drawn["countries"], dict(countries), hint)


if __name__ == "__main__":
    unittest.main()
