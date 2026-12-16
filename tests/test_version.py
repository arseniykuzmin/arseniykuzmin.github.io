"""The version is one number in every place it is written, or this fails.

Run with: python -m unittest discover tests
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from cvsite import __version__

REPO = Path(__file__).resolve().parents[1]
CHANGELOG = REPO / ".agents" / "CHANGELOG.md"


class VersionTest(unittest.TestCase):
    def test_package_matches_pyproject(self) -> None:
        text = (REPO / "pyproject.toml").read_text(encoding="utf-8")
        declared = re.search(r'^version = "([^"]+)"', text, re.MULTILINE)
        self.assertIsNotNone(declared, "no version in pyproject.toml")
        self.assertEqual(__version__, declared.group(1))

    @unittest.skipUnless(CHANGELOG.is_file(), "the changelog is kept out of the public repo")
    def test_package_matches_newest_changelog_heading(self) -> None:
        versions = re.findall(r"^## (\d+\.\d+\.\d+)\b", CHANGELOG.read_text(encoding="utf-8"), re.MULTILINE)
        self.assertTrue(versions, "no version headings in the changelog")
        self.assertEqual(__version__, versions[0])


if __name__ == "__main__":
    unittest.main()
