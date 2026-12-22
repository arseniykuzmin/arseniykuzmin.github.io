"""Keep data/mypapers.bib and data/publications.json in step.

The JSON is the site's own copy of the paper list and is never rewritten from the BibTeX file: it carries fields
the BibTeX file has not got (arXiv ids, PDF and HTML links, corrigenda, translated titles) and corrections made for
the site. `python scripts/bib2json.py` only reports what differs; with `--add` it appends the papers that are in
the BibTeX file and not yet in the JSON, in the JSON's own shape, and leaves every existing entry as it is.

The flags must agree in both files: "featured" in `aknotes`, and "first", "corresponding", "noreview" and
"japanese" in `keywords`.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BIB = ROOT / "data" / "mypapers.bib"
PUBLICATIONS = ROOT / "data" / "publications.json"

FLAGS = ("featured", "first", "corresponding", "noreview", "japanese")


def parse_bibtex(text: str) -> list[tuple[str, str, dict[str, str]]]:
    """Each entry as (kind, key, fields); a field keeps its raw value, braces and all, without the comma."""
    entries = []
    for kind, key, body in re.findall(r"(?ms)^@(\w+)\{([^,]+),\r?\n(.*?)^\}", text):
        fields: list[list[str]] = []
        depth = 0
        for line in body.splitlines():
            start = re.match(r"\s*([\w-]+)\s*=\s*", line) if depth == 0 else None
            if start:
                fields.append([start.group(1).lower(), line[start.end() :]])
            elif fields:
                fields[-1][1] += " " + line.strip()
            depth += line.count("{") - line.count("}")
        entries.append((kind, key, {name: value.strip().rstrip(",") for name, value in fields}))
    return entries


def plain(value: str) -> str:
    """A raw BibTeX value as text: the outer braces or quotes gone, spaces collapsed."""
    value = value.strip()
    if len(value) > 1 and value[0] + value[-1] in ("{}", '""'):
        value = value[1:-1]
    return re.sub(r"\s+", " ", value).strip()


def flags(*texts: str) -> set[str]:
    words = {word.strip().lower() for text in texts for word in str(text or "").split(",")}
    return words & set(FLAGS)


def match_key(doi: str, title: str) -> str:
    doi = str(doi or "").strip().lower()
    return doi or "title:" + re.sub(r"[^a-z0-9]", "", str(title or "").lower())[:60]


def as_publication(kind: str, fields: dict[str, str]) -> dict:
    """A BibTeX entry in the JSON's shape, the fields the old converter wrote."""
    get = lambda name: plain(fields.get(name, ""))  # noqa: E731
    return {
        "type": kind.lower(),
        "authors": get("author"),
        "title": get("title"),
        "venue": get("journal") or get("booktitle"),
        "year": get("year") or get("date"),
        "note": get("note"),
        "issn": get("issn"),
        "doi": get("doi"),
        "url": get("url"),
        "volume": get("volume"),
        "pages": get("pages"),
        "abstract": get("abstract"),
        "language": get("language"),
        "aknotes": get("aknotes"),
        "keywords": get("keywords"),
    }


def compare(bib_text: str, publications: list[dict]) -> dict[str, list]:
    """What differs: papers only in the BibTeX file, papers only in the JSON, and papers whose flags differ."""
    bib = {}
    for kind, key, fields in parse_bibtex(bib_text):
        bib[match_key(plain(fields.get("doi", "")), plain(fields.get("title", "")))] = (kind, key, fields)
    seen = set()
    only_json, flag_diffs = [], []
    for pub in publications:
        key = match_key(pub.get("doi"), pub.get("title"))
        seen.add(key)
        if key not in bib:
            only_json.append(pub.get("doi") or pub.get("title"))
            continue
        fields = bib[key][2]
        in_bib = flags(plain(fields.get("aknotes", "")), plain(fields.get("keywords", "")))
        in_json = flags(pub.get("aknotes"), pub.get("keywords"))
        if in_bib != in_json:
            flag_diffs.append((pub.get("doi") or pub.get("title"), sorted(in_bib), sorted(in_json)))
    only_bib = [entry for key, entry in bib.items() if key not in seen]
    return {"only_bib": only_bib, "only_json": only_json, "flags": flag_diffs}


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if any(arg not in ("--add",) for arg in argv):
        print(__doc__)
        return 2
    publications = json.loads(PUBLICATIONS.read_text(encoding="utf-8"))
    found = compare(BIB.read_text(encoding="utf-8"), publications)
    for kind, key, fields in found["only_bib"]:
        print(f"only in the BibTeX file: {key} ({plain(fields.get('doi', '')) or plain(fields.get('title', ''))})")
    for name in found["only_json"]:
        print(f"only in the JSON: {name}")
    for name, in_bib, in_json in found["flags"]:
        print(f"flags differ: {name}: BibTeX {in_bib}, JSON {in_json}")
    if "--add" in argv and found["only_bib"]:
        publications.extend(as_publication(kind, fields) for kind, _key, fields in found["only_bib"])
        newline = "\r\n" if b"\r\n" in PUBLICATIONS.read_bytes() else "\n"
        text = json.dumps(publications, indent=2, ensure_ascii=False) + "\n"
        PUBLICATIONS.write_bytes(text.replace("\n", newline).encode("utf-8"))
        print(f"added {len(found['only_bib'])} to {PUBLICATIONS.name}; existing entries untouched")
        found["only_bib"] = []
    if not any(found.values()):
        print("The BibTeX file and the JSON agree.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
