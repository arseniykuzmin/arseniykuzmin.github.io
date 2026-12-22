"""Compare data/mypapers.bib with data/publications.json; with --add, append the papers only the BibTeX file has.

The JSON is never rewritten from the BibTeX file: it carries fields of its own. See cvsite/bibsync.py.
Run from anywhere: ~/.venvs/cvsite/Scripts/python.exe scripts/bib2json.py [--add]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cvsite.bibsync import main  # noqa: E402

raise SystemExit(main())
