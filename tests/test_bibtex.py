"""The BibTeX download holds every paper on the site, and none of the working tags."""

from __future__ import annotations

import re
import unittest

from cvsite.builder import DATA, load_json, public_bibtex


class PublicBibtexTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = public_bibtex((DATA / "mypapers.bib").read_text(encoding="utf-8"))

    def test_every_paper_is_in_it(self) -> None:
        papers = load_json("publications.json")
        self.assertEqual(len(re.findall(r"(?m)^@", self.text)), len(papers))
        self.assertIn(f": {len(papers)} publications,", self.text.splitlines()[0])
        for paper in papers:
            if paper.get("doi"):
                self.assertIn(paper["doi"].lower(), self.text.lower())

    def test_arxiv_numbers_match_the_page(self) -> None:
        for paper in load_json("publications.json"):
            if paper.get("arxiv"):
                entry = next(e for e in self.text.split("\n@") if paper["doi"].lower() in e.lower())
                self.assertIn(f"eprint = {{{paper['arxiv']}}}", entry)

    def test_working_tags_and_dates_stay_home(self) -> None:
        for private in ("aknotes", "MARK:", "Edit date", "noreview", "peerreview", "opturl", "abstracttex"):
            self.assertNotIn(private, self.text)

    def test_entries_are_whole_and_newest_first(self) -> None:
        entries = self.text.split("\n@")[1:]
        for entry in entries:
            self.assertEqual(entry.count("{"), entry.count("}"), entry[:60])
            for field in ("author", "title", "year"):
                self.assertRegex(entry, rf"(?m)^  {field} = \S")
        years = [int(re.search(r"(?m)^  year = \{?(\d{4})", entry).group(1)) for entry in entries]
        self.assertEqual(years, sorted(years, reverse=True))


if __name__ == "__main__":
    unittest.main()
