"""The BibTeX file and the JSON the site is built from must agree on their papers and flags, and adding papers
from the BibTeX file must never touch the JSON's own entries (bug scan of 2026-12-13, finding 3)."""

import json
import unittest

from cvsite.bibsync import BIB, PUBLICATIONS, as_publication, compare, parse_bibtex

EXTRA = """@Article{new_2027_paper,
  author      = {A. Kuzmin and B. Someone},
  title       = {{A} new paper},
  journal     = {Nuclear Fusion},
  year        = {2027},
  doi         = {10.0000/new.2027},
  keywords    = {first, corresponding}
}
"""


class BibSync(unittest.TestCase):
    def test_the_bibtex_file_and_the_json_agree(self):
        found = compare(BIB.read_text(encoding="utf-8"), json.loads(PUBLICATIONS.read_text(encoding="utf-8")))
        self.assertEqual(found["only_bib"], [])
        self.assertEqual(found["only_json"], [])
        self.assertEqual(found["flags"], [], "run scripts/bib2json.py and set the flags alike in both files")

    def test_a_new_paper_is_found_and_existing_entries_stay_as_they_are(self):
        publications = json.loads(PUBLICATIONS.read_text(encoding="utf-8"))
        before = json.dumps(publications)
        found = compare(BIB.read_text(encoding="utf-8") + "\n" + EXTRA, publications)
        self.assertEqual([key for _kind, key, _fields in found["only_bib"]], ["new_2027_paper"])
        self.assertEqual(json.dumps(publications), before)
        kind, _key, fields = found["only_bib"][0]
        paper = as_publication(kind, fields)
        self.assertEqual((paper["title"], paper["doi"], paper["venue"]), ("{A} new paper", "10.0000/new.2027", "Nuclear Fusion"))

    def test_every_entry_parses_with_its_fields(self):
        for kind, key, fields in parse_bibtex(BIB.read_text(encoding="utf-8")):
            self.assertTrue(fields.get("title") and fields.get("year"), key)


if __name__ == "__main__":
    unittest.main()
