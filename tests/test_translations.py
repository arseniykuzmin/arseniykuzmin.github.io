"""The Russian, Japanese and (for fun, unindexed) Irish versions: data/i18n/<lang>.json and projects/<slug>/index.<lang>.md.

A translation may leave things out (the page falls back to English), but what it gives must fit the English:
the same keys, placeholders, pictures, links and rows.
"""

import json
import re
import unittest
from pathlib import Path

from cvsite.builder import (
    LANGS,
    PLURAL_FORMS,
    Words,
    deep_merge,
    lang_file,
    localize_links,
    parse_front_matter,
    plural_category,
    render_ctx,
)

ROOT = Path(__file__).resolve().parents[1]
TRANSLATED = [lang for lang in LANGS if lang != "en"]
PLACEHOLDER = re.compile(r"\{(\w+)\}")


def load(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def forms(value) -> list[str]:
    return list(value.values()) if isinstance(value, dict) else [value]


class InterfaceWords(unittest.TestCase):
    def test_every_word_is_one_english_has_with_the_same_placeholders(self):
        english = load("i18n/en.json")["ui"]
        for lang in TRANSLATED:
            for key, value in lang_file(lang).get("ui", {}).items():
                self.assertIn(key, english, f"{lang}: {key}")
                if isinstance(value, dict):
                    allowed = set(PLURAL_FORMS.get(lang, ("one", "other")))
                    self.assertLessEqual(set(value), allowed, f"{lang}: {key}")
                for form in forms(value):
                    self.assertEqual(
                        set(PLACEHOLDER.findall(form)), set(PLACEHOLDER.findall(english[key])), f"{lang}: {key}"
                    )

    def test_russian_counts_agree_with_the_number(self):
        self.assertEqual([plural_category(n, "ru") for n in (1, 2, 5, 11, 12, 21, 22, 51, 52, 111)],
                         ["one", "few", "many", "many", "many", "one", "few", "one", "few", "many"])
        words = Words("ru")
        self.assertEqual(words("projects_count", n=16), "16 проектов")
        self.assertEqual(words("conf_count", n=52), "52 доклада")

    def test_irish_counts_agree_with_the_number(self):
        self.assertEqual([plural_category(n, "ga") for n in (0, 1, 2, 3, 6, 7, 10, 11, 16, 20, 102)],
                         ["other", "one", "two", "few", "few", "many", "many", "other", "other", "other", "other"])

    def test_a_placeholder_without_a_value_waits_for_the_page_script(self):
        self.assertEqual(Words("en")("projects_of", n=16), "{shown} of 16 projects")


class TranslatedData(unittest.TestCase):
    def test_it_lays_over_the_english_data(self):
        about, projects = load("about.json"), {p["slug"] for p in load("projects.json")}
        places = {p["key"] for p in load("project-places.json")}
        papers = {h["doi"] for h in load("paper-highlights.json")}
        for lang in TRANSLATED:
            over = lang_file(lang)
            merged = deep_merge(about, over.get("about", {}))  # raises if a list lost or gained an item
            self.assertEqual(len(merged["experience"]), len(about["experience"]))
            self.assertLessEqual(set(over.get("projects", {})), projects, lang)
            self.assertLessEqual(set(over.get("places", {})), places, lang)
            self.assertLessEqual(set(over.get("highlights", {})), papers, lang)

    def test_landing_links_keep_their_projects(self):
        english = [re.findall(r"\]\(([a-z0-9-]+)\)", c["text"]) for c in load("about.json")["landing"]["cards"]]
        for lang in TRANSLATED:
            cards = lang_file(lang).get("about", {}).get("landing", {}).get("cards", [])
            for card, slugs in zip(cards, english, strict=False):
                self.assertEqual(re.findall(r"\]\(([a-z0-9-]+)\)", card.get("text", "")), slugs, lang)

    def test_one_employer_keeps_one_name(self):
        english = [job["short"] for job in load("about.json")["experience"]]
        for lang in TRANSLATED:
            jobs = lang_file(lang).get("about", {}).get("experience", [])
            names: dict[str, set] = {}
            for short, job in zip(english, jobs, strict=False):
                names.setdefault(short, set()).add(job.get("short", short))
            for short, translated in names.items():
                self.assertEqual(len(translated), 1, f"{lang}: {short} -> {translated}")


def page_shape(path: Path) -> dict:
    meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
    return {
        "keys": sorted(meta),
        "gallery": [item.get("src") for item in meta.get("gallery") or []],
        "links": [item.get("url") for item in meta.get("links") or []],
        "rows": {name: [p["src"] for p in row["pictures"]] for name, row in (meta.get("rows") or {}).items()},
        "films": {
            name: [film["src"], film["poster"], (film.get("wide") or {}).get("src"), (film.get("wide") or {}).get("poster")]
            for name, film in (meta.get("films") or {}).items()
        },
        "hero": meta.get("hero"),
        "named rows": re.findall(r"\[\[([a-z0-9-]+)\]\]", body),
        "link targets": sorted(re.findall(r"\]\(([^)\s]+)", body) + re.findall(r"href=['\"]([^'\"]+)", body)),
        "math": body.count("$"),
        "more": body.count("<!--more-->"),
    }


class TranslatedPages(unittest.TestCase):
    def test_a_translation_has_the_english_pictures_links_and_rows(self):
        for english in (ROOT / "projects").glob("*/index.md"):
            for lang in TRANSLATED:
                page = english.with_name(f"index.{lang}.md")
                if page.is_file():
                    self.assertEqual(page_shape(page), page_shape(english), page)


class UnindexedLanguage(unittest.TestCase):
    def test_irish_is_in_every_menu_but_not_offered_to_search_engines(self):
        for lang in ("en", "ru", "ja"):
            ctx = render_ctx("cv.html", words=Words(lang))
            listed = {language["code"]: language for language in ctx["languages"]}
            self.assertEqual(list(listed), ["en", "ru", "ja", "ga"], lang)
            self.assertTrue(listed["ga"].get("noindex"), lang)
            self.assertFalse(any(listed[code].get("noindex") for code in ("en", "ru", "ja")), lang)
            self.assertFalse(ctx["noindex"], lang)

    def test_the_irish_pages_name_themselves_and_ask_not_to_be_indexed(self):
        ctx = render_ctx("cv.html", words=Words("ga"))
        self.assertTrue(ctx["noindex"])
        self.assertEqual([language["code"] for language in ctx["languages"] if language["current"]], ["ga"])


class LanguagePick(unittest.TestCase):
    """The English address opens the visitor's language; an address that names its language never does."""

    def test_only_an_english_page_looks_for_the_visitors_language(self):
        self.assertIsNotNone(render_ctx("cv.html", words=Words("en"))["language_pick"])
        for lang in ("ru", "ja", "ga"):
            self.assertIsNone(render_ctx("cv.html", words=Words(lang))["language_pick"], lang)

    def test_it_leads_to_the_same_page_and_never_sends_anyone_to_irish_unasked(self):
        pick = render_ctx("projects/pihti-setup/", words=Words("en"))["language_pick"]
        self.assertEqual(pick["pages"], {
            "en": "/projects/pihti-setup/", "ru": "/ru/projects/pihti-setup/",
            "ja": "/ja/projects/pihti-setup/", "ga": "/ga/projects/pihti-setup/",
        })
        self.assertEqual(pick["offered"], ["en", "ru", "ja"])


class Links(unittest.TestCase):
    def test_a_translated_page_links_to_pages_in_its_language(self):
        html = (
            '<a href="projects.html#x"><a href="/projects/pihti-setup/#a"><a href="index.html">'
            '<a href="/cv.html" hreflang="en"><a href="data/ArseniyKuzmin.bib"><a href="/projects/pihti-setup/a.png">'
            '<a href="https://doi.org/1"><link href="styles/styles.css">'
        )
        self.assertEqual(
            localize_links(html, "ja"),
            '<a href="/ja/projects.html#x"><a href="/ja/projects/pihti-setup/#a"><a href="/ja/index.html">'
            '<a href="/cv.html" hreflang="en"><a href="data/ArseniyKuzmin.bib"><a href="/projects/pihti-setup/a.png">'
            '<a href="https://doi.org/1"><link href="styles/styles.css">',
        )
        self.assertEqual(localize_links(html, "en"), html)

    def test_find_on_a_project_opens_the_projects_page_in_its_language(self):
        form = '<form class="rail-box" action="projects.html" method="get" role="search">'
        self.assertIn('action="/ru/projects.html"', localize_links(form, "ru"))
        self.assertEqual(localize_links(form, "en"), form)


if __name__ == "__main__":
    unittest.main()
