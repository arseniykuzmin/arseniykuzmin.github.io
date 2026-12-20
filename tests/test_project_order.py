"""A place's hand-set order leads its group; the rest keep the newest-first sort."""

from __future__ import annotations

import unittest
from unittest import mock

from cvsite import builder


def project(slug: str, period: str) -> dict:
    return {"slug": slug, "place": "lab", "period": period}


class ProjectOrderTest(unittest.TestCase):
    def group(self, places: list[dict]) -> list[str]:
        projects = [
            project("newest", "2026–present"),
            project("device", "2019–present"),
            project("lasers", "2021–present"),
            project("finished", "2020–2022"),
        ]
        with mock.patch.object(builder, "project_period_text", lambda p: p["period"]):
            groups = builder.group_projects(projects, places)
        return [p["slug"] for p in groups[0]["projects"]]

    def test_newest_first_without_an_order(self) -> None:
        self.assertEqual(self.group([{"key": "lab"}]), ["newest", "lasers", "device", "finished"])

    def test_hand_set_order_leads(self) -> None:
        places = [{"key": "lab", "order": ["device", "lasers"]}]
        self.assertEqual(self.group(places), ["device", "lasers", "newest", "finished"])

    def test_kyoto_starts_with_pihti(self) -> None:
        places = builder.load_json("project-places.json")
        kyoto = next(p for p in places if p["key"] == "kyoto")
        slugs = {p["slug"] for p in builder.load_json("projects.json")}
        self.assertEqual(kyoto["order"][0], "pihti-setup")
        self.assertTrue(set(kyoto["order"]) <= slugs)


if __name__ == "__main__":
    unittest.main()
