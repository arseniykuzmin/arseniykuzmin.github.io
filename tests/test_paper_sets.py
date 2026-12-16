"""The last Highlights card counts exactly the papers that have no card."""

from __future__ import annotations

import unittest

from cvsite.builder import initial_conferences_sorted, load_json, papers_beyond


def paper(anchor: str, venue: str, year: str) -> dict:
    return {"anchor_id": anchor, "venue_abbr": venue, "badge_hue": len(venue), "year": year}


class PaperSetsTest(unittest.TestCase):
    def test_counts_the_rest_by_venue(self) -> None:
        papers = [
            paper("a", "JNM", "2009"),
            paper("b", "JNM", "2015"),
            paper("c", "NF", "2012"),
            paper("d", "PoP", "2026"),
        ]
        more = papers_beyond([{"pub": papers[3]}], papers)
        self.assertEqual((more["count"], more["first_year"], more["last_year"]), (3, 2009, 2015))
        self.assertEqual(more["venues"], [{"abbr": "JNM", "hue": 3, "count": 2}])
        self.assertEqual(more["other_venues"], 1)

    def test_no_card_when_every_paper_is_a_highlight(self) -> None:
        papers = [paper("a", "JNM", "2009")]
        self.assertEqual(papers_beyond([{"pub": papers[0]}], papers), {"count": 0})

    def test_author_names_have_no_raw_latex(self) -> None:
        for pub in load_json("publications.json"):
            self.assertNotRegex(pub["authors"], r"[\\{}]", pub["title"])

    def test_conference_authors_are_separated(self) -> None:
        for conf in load_json("conferences.json"):
            self.assertNotRegex(conf["authors"], r",\S|  ", conf["title"])

    def test_conferences_go_newest_first_within_a_year(self) -> None:
        dates = ["2018", "17-22 June 2018", "29 November - 2 December 2018", "3-6 December 2018", "28-29 June 2018"]
        conferences = [{"conference": {"year": "2018", "date": text}} for text in dates]
        ordered = [item["conference"]["date"] for item in initial_conferences_sorted(conferences)]
        self.assertEqual(ordered, [dates[3], dates[2], dates[4], dates[1], dates[0]])

    def test_student_presentations_name_the_student_first(self) -> None:
        for conf in load_json("conferences.json"):
            if conf.get("student"):
                names = conf["authors"].split(", ")
                self.assertIn("A. Kuzmin", names[1:], conf["title"])

    def test_conference_scope_is_one_the_page_can_show(self) -> None:
        for conf in load_json("conferences.json"):
            self.assertIn(conf.get("scope", "international"), ("international", "domestic"), conf["title"])


if __name__ == "__main__":
    unittest.main()
