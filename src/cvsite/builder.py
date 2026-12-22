#!/usr/bin/env python3
"""
Static site generator: render dist/* from Jinja2 templates + JSON/Markdown data.
"""
from __future__ import annotations

import copy
import html
import json
import re
import shutil
import time
from calendar import month_name
from collections import Counter
from datetime import date
from pathlib import Path

import markdown
import yaml
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup
from PIL import Image, ImageOps

from .bibsync import parse_bibtex

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"
DATA = ROOT / "data"
TEMPLATES = ROOT / "templates"
PROJECTS_SRC = ROOT / "projects"
STATIC = ROOT / "static"
GENERATED_ASSETS = "generated"
SITE_URL = "https://arseniykuzmin.github.io"
MIRROR_URL = "https://queezz.github.io"
STATIC_DIRS = ("img", "styles", "static")
ROOT_STATIC_FILES = (".nojekyll",)
SCRIPT_FILES = ("project_detail_ui.js", "scroltotop.js")
ASSET_VERSION = str(int(time.time()))
I18N = DATA / "i18n"
DEFAULT_LANG = "en"
# Every page is built in each language: English at the root, the others under /ru/, /ja/ and /ga/.
# A "noindex" language is in the language menu but not in the hreflang and og:locale links, and its pages
# ask search engines not to index them: Irish is there for fun, half translated. An icon takes the
# globe's place on that language's own pages.
LANGS = {
    "en": {"short": "EN", "name": "English", "locale": "en_US"},
    "ru": {"short": "RU", "name": "Русский", "locale": "ru_RU"},
    "ja": {"short": "日本語", "name": "日本語", "locale": "ja_JP"},
    "ga": {"short": "GA", "name": "Gaeilge", "locale": "ga_IE", "noindex": True, "icon": "☘️"},
}
# The forms a counted word takes in each language, as CLDR names them; a language not listed has one and other.
PLURAL_FORMS = {
    "ru": ("one", "few", "many"),
    "ja": ("other",),
    "ga": ("one", "two", "few", "many", "other"),
}
# Words the page scripts need, handed to them as window.UI_TEXT.
JS_WORDS = (
    "copied", "theme_light", "theme_dark", "done", "close", "play", "pause",
    "lightbox_label", "lightbox_prev", "lightbox_next", "film_quality", "film_auto",
    "pubs_open_doi", "pubs_patent", "pubs_read_online", "pubs_corrigendum", "pubs_corresponding", "pubs_enlarged_figure",
)

VENUE_ABBR = {
    "Atoms": "Atoms",
    "arXiv": "arXiv",
    "arXive": "arXiv",
    "Bulletin of the Russian Academy of Sciences: Physics": "RuAcadPhys",
    "Fusion Engineering and Design": "FED",
    "Journal of Nuclear Materials": "JNM",
    "Journal of Physics: Conference Series": "JPConf",
    "Journal of Plasma and Fusion Research": "JPFR",
    "Journal of Plasma Fusion Research": "JPFR",
    "Journal of Quantitative Spectroscopy and Radiative Transfer": "JQSRT",
    "Journal of Surface Investigation. X-ray, Synchrotron and Neutron Techniques": "RuSurface",
    "Journal of Surface Investigation. X-ray, Synchrotron and Neutron Techniques volume": "RuSurface",
    "Journal of Surface Investigation: X-ray, Synchrotron and Neutron Techniques": "RuSurface",
    "Nuclear Materials and Energy": "NME",
    "Physics of Plasmas": "PoP",
    "Physics of Plasma": "PoP",
    "Plasma and Fusion Research": "PFR",
    "Plasma and Fusion Research: Letters": "PFR",
    "Plasma and Fusion Research: Rapid Communications": "PFR",
    "Plasma and Fusion Research: Regular Articles": "PFR",
    "Plasma Physics and Controlled Fusion": "PPCF",
    "Problems of Atomic Science and Technology, Ser. Thermonuclear Fusion": "VANT",
    "Review of Scientific Instruments": "RSI",
    "Russian Patent": "RussPat",
    "Vacuum": "Vacuum",
}


def load_json(name: str):
    with open(DATA / name, encoding="utf-8") as f:
        return json.load(f)


def lang_file(lang: str) -> dict:
    """The translation of the site's words into one language: {} for English and for a language not yet begun."""
    path = I18N / f"{lang}.json"
    if lang == DEFAULT_LANG or not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def deep_merge(base, over):
    """The English data with a translation laid over it. Dicts merge by key, lists item by item."""
    if isinstance(base, dict) and isinstance(over, dict):
        return {**base, **{key: deep_merge(base[key], value) if key in base else value for key, value in over.items()}}
    if isinstance(base, list) and isinstance(over, list) and any(isinstance(item, dict) for item in base):
        if len(base) != len(over):
            raise ValueError(f"a translated list has {len(over)} items where the English one has {len(base)}")
        return [deep_merge(b, o) for b, o in zip(base, over, strict=True)]
    return over


def plural_category(n: int | None, lang: str) -> str:
    """Which form of a counted word to use (PLURAL_FORMS): Russian has one, few and many; Irish one, two,
    few (3-6), many (7-10) and other; English one and other."""
    if n is None:
        return "other"
    if lang == "ru":
        if n % 10 == 1 and n % 100 != 11:
            return "one"
        return "few" if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else "many"
    if lang == "ga":
        return {1: "one", 2: "two"}.get(n) or ("few" if 3 <= n <= 6 else "many" if 7 <= n <= 10 else "other")
    return "one" if n == 1 and lang == "en" else "other"


class Words:
    """The interface words of one language, with the English one for any the translation lacks.

    words("projects_count", n=16) picks the form for 16 and fills in {n}; a {placeholder} with no value given
    stays as it is, for the page script to fill.
    """

    def __init__(self, lang: str) -> None:
        self.lang = lang
        self.strings = {**load_json("i18n/en.json")["ui"], **(lang_file(lang).get("ui") or {})}

    def __call__(self, key: str, n: int | None = None, **values) -> str:
        text = self.strings[key]
        if isinstance(text, dict):
            text = text.get(plural_category(n, self.lang)) or text.get("other") or text.get("many") or ""
        if n is not None:
            values["n"] = n
        return re.sub(r"\{(\w+)\}", lambda m: str(values[m[1]]) if m[1] in values else m[0], text)


def lang_prefix(lang: str) -> str:
    return "" if lang == DEFAULT_LANG else f"{lang}/"


PAGE_HREF_RE = re.compile(
    r"""(\b(?:href|action)=)(["'])/?((?:index|cv|projects|publications|conferences)\.html|projects/[a-z0-9-]+/)((?:[?#][^"']*)?)\2"""
)


def localize_links(text: str, lang: str) -> str:
    """Point a translated page's links to pages at the same language's pages. A link that names its language
    (hreflang, as in the language switch) is left alone, and so is every link to a file. A form that opens a
    page (Find on a project) follows the same rule."""
    if lang == DEFAULT_LANG:
        return text

    def tag(match: re.Match) -> str:
        if "hreflang=" in match[0]:
            return match[0]
        return PAGE_HREF_RE.sub(lambda m: f"{m[1]}{m[2]}/{lang}/{m[3]}{m[4]}{m[2]}", match[0])

    return re.sub(r"<(?:a|form)\b[^>]*>", tag, text)


def badge_hue(text: str) -> int:
    total = sum(ord(ch) for ch in str(text))
    return 20 + (total % 300)


def venue_code(name: str | None) -> str:
    if not name:
        return "Work"
    full = str(name).strip()
    base = full.split(":", 1)[0].strip()
    return VENUE_ABBR.get(full) or VENUE_ABBR.get(base) or acronym(full, max_len=10)


def acronym(text: str, max_len: int = 8) -> str:
    words = re.findall(r"[A-Za-z0-9]+", str(text))
    if not words:
        return "Work"
    caps = "".join(w[0].upper() for w in words if w[:1].isalpha())
    if len(caps) >= 2:
        return caps[:max_len]
    return "".join(words[:2])[:max_len] or "Work"


def anchor_token(text: str, fallback: str = "item") -> str:
    token = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return token or fallback


def publication_anchor_base(pub: dict) -> str:
    key = str(pub.get("doi") or pub.get("title") or "").strip()
    return "paper-" + anchor_token(key, fallback="publication")


MONTHS = list(month_name)


def conference_code(conference: dict) -> str:
    explicit = str(conference.get("conf") or "").strip()
    if explicit:
        return explicit
    name = str(conference.get("name") or "").strip()
    matches = re.findall(r"\(([^()]+)\)", name)
    if matches:
        code = matches[-1]
        code = re.sub(r"\b(?:19|20)\d{2}\b", "", code).strip(" -/")
        if code:
            ordinal = re.search(r"\b(\d+)(?:st|nd|rd|th)\b", name, re.I)
            if code.upper() == "PSI" and ordinal:
                return f"PSI-{ordinal.group(1)}"
            return code
    return acronym(name, max_len=12)


def enrich_publications(publications: list[dict]) -> list[dict]:
    out = []
    seen_anchors: dict[str, int] = {}
    for pub in publications:
        item = dict(pub)
        code = venue_code(item.get("venue"))
        item["venue_abbr"] = code
        item["badge_hue"] = badge_hue(code)
        if str(item.get("venue") or "").strip() == "Russian Patent" and item.get("url"):
            item["patent_url"] = item["url"]
        marker_text = " ".join(str(item.get(key) or "") for key in ("aknotes", "keywords")).lower()
        item["is_corresponding"] = "corresponding" in marker_text
        base = publication_anchor_base(item)
        seen_anchors[base] = seen_anchors.get(base, 0) + 1
        item["anchor_id"] = base if seen_anchors[base] == 1 else f"{base}-{seen_anchors[base]}"
        out.append(item)
    return out


def publication_doi_key(doi: str | None) -> str:
    return str(doi or "").strip().lower()


def project_publication_dois(project: dict) -> list[str]:
    values = []
    for key in ("publicationDoi", "publicationDois", "relatedPublicationDois"):
        raw = project.get(key)
        if not raw:
            continue
        if isinstance(raw, str):
            values.append(raw)
        elif isinstance(raw, list):
            values.extend(str(item) for item in raw if item)
    return values


def enrich_projects(projects: list[dict], publications: list[dict]) -> list[dict]:
    publications_by_doi: dict[str, dict] = {}
    for pub in publications:
        key = publication_doi_key(pub.get("doi"))
        if key and key not in publications_by_doi:
            publications_by_doi[key] = pub

    out = []
    for project in projects:
        item = dict(project)
        label_overrides = item.get("relatedPublicationLabels") or {}
        note_overrides = item.get("relatedPublicationNotes") or {}
        related = []
        seen: set[str] = set()
        for doi in project_publication_dois(item):
            key = publication_doi_key(doi)
            if not key or key in seen:
                continue
            seen.add(key)
            pub = publications_by_doi.get(key)
            if not pub:
                print(f"warning: project {item.get('slug') or item.get('title')} names {doi}, not in publications.json")
                continue
            default_label = " ".join(
                part for part in (str(pub.get("venue_abbr") or "Paper"), str(pub.get("year") or "")) if part
            )
            label = label_overrides.get(key) or label_overrides.get(str(doi)) or default_label
            note = note_overrides.get(key) or note_overrides.get(str(doi)) or ""
            related.append(
                {
                    "href": f"publications.html#{pub['anchor_id']}",
                    "short_label": label,
                    "note": note,
                    "title": pub.get("title") or label,
                    "doi": pub.get("doi") or doi,
                }
            )
        item["related_papers"] = related
        out.append(item)
    return out


def enrich_conferences(conferences: list[dict]) -> list[dict]:
    out = []
    for conf in conferences:
        item = dict(conf)
        c = dict(item.get("conference") or {})
        code = conference_code(c)
        c["abbr"] = code
        c["badge_hue"] = badge_hue(code)
        item["conference"] = c
        item.setdefault("scope", "international")
        item.setdefault("student", False)
        out.append(item)
    return out


def esc_attr(s) -> str:
    return html.escape(str(s), quote=True)


def esc_text(s) -> str:
    return html.escape(str(s), quote=False)


def site_asset_url(url) -> str:
    if not url:
        return url
    u = str(url).strip()
    if re.match(r"^(?:https?:|data:|/)", u, re.I):
        return u
    return "/" + u.lstrip("/")


def page_url(path: str) -> str:
    if not path:
        return SITE_URL + "/"
    return SITE_URL + "/" + path.lstrip("/")


def mirror_url(path: str) -> str:
    if not path:
        return MIRROR_URL + "/"
    return MIRROR_URL + "/" + path.lstrip("/")


def asset_url(path: str) -> str:
    return f"{path}?v={ASSET_VERSION}"


def generated_asset_url(path: str) -> str:
    return asset_url(f"{GENERATED_ASSETS}/{path}")


def render_ctx(path: str = "", nav_active: str | None = None, words: Words | None = None) -> dict:
    words = words or Words(DEFAULT_LANG)
    lang = words.lang
    here = lang_prefix(lang) + path
    # The English address opens a visitor's own language (partials/language_pick.html): any language they picked in
    # the menu, or one the browser asks for, except those kept from search engines.
    language_pick = {
        "pages": {code: "/" + lang_prefix(code) + path for code in LANGS},
        "offered": [code for code, info in LANGS.items() if not info.get("noindex")],
    }
    return {
        "base_href": "/",
        "site_url": SITE_URL,
        "mirror_url": MIRROR_URL,
        "canonical_url": page_url(here),
        "alternate_url": mirror_url(here),
        "nav_active": nav_active,
        "page_path": here,
        "lang": lang,
        "locale": LANGS[lang]["locale"],
        "noindex": LANGS[lang].get("noindex", False),
        "language_pick": language_pick if lang == DEFAULT_LANG else None,
        "t": words,
        "ui_js": {key: words(key) for key in JS_WORDS},
        "languages": [
            {
                **info,
                "code": code,
                "href": "/" + lang_prefix(code) + path,
                "url": page_url(lang_prefix(code) + path),
                "current": code == lang,
            }
            for code, info in LANGS.items()
        ],
    }


def size_attr_dict(sizes: dict, src: str) -> dict:
    if not src:
        return {}
    key = str(src).lstrip("/")
    info = sizes.get(key)
    if info:
        return {"width": str(info["width"]), "height": str(info["height"])}
    path = source_path_for_site_asset(key)
    if not path:
        return {}
    try:
        with Image.open(path) as image:
            width, height = ImageOps.exif_transpose(image).size
    except OSError:  # a vector file has no size in pixels
        return {}
    return {"width": str(width), "height": str(height)}


def source_path_for_site_asset(src: str) -> Path | None:
    if not src:
        return None
    clean = str(src).split("?", 1)[0].lstrip("/")
    path = ROOT / clean
    if not path.is_file():
        return None
    return path


def dark_twin(src: Path) -> Path | None:
    """The picture for the dark theme, if one was drawn: x.jpg -> x-dark.jpg, x-tall.jpg -> x-dark-tall.jpg."""
    stem = src.stem.removesuffix("-tall")
    twin = src.with_name(f"{stem}-dark{src.stem[len(stem):]}{src.suffix}")
    return twin if twin.is_file() else None


def themed_img(light: str, dark: str | None, attrs: str, loading: str = "") -> str:
    """One <img>, or a light and a dark one. The stylesheet hides the one that does not fit the theme, and
    a hidden lazy image is never fetched, so a pair is always lazy."""
    if not dark:
        return f'<img src="{esc_attr(light)}" {attrs}{loading}>'
    return "".join(
        f'<img class="theme-{theme}" src="{esc_attr(src)}" {attrs} loading="lazy">'
        for theme, src in (("light", light), ("dark", dark))
    )


def fit_size(width: int, height: int, max_width: int, max_height: int | None = None) -> tuple[int, int]:
    max_height = max_height or max_width
    scale = min(max_width / width, max_height / height, 1)
    return max(1, round(width * scale)), max(1, round(height * scale))


def image_has_alpha(im: Image.Image) -> bool:
    return im.mode in {"RGBA", "LA"} or (im.mode == "P" and "transparency" in im.info)


# Each language's pages ask for the same pictures: they are made once per build. main() empties these.
_optimized: dict[tuple, dict | None] = {}
_web_copies: dict[tuple, dict | None] = {}
_shared: dict[str, dict] = {}


def save_optimized_image(
    src: Path, rel_out: str, max_width: int, quality: int = 78, max_height: int | None = None
) -> dict | None:
    key = (str(src), rel_out, max_width, quality, max_height)
    if key not in _optimized:
        _optimized[key] = _save_optimized_image(src, rel_out, max_width, quality, max_height)
    return _optimized[key]


def _save_optimized_image(
    src: Path, rel_out: str, max_width: int, quality: int = 78, max_height: int | None = None
) -> dict | None:
    dst = DIST / GENERATED_ASSETS / rel_out
    dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        with Image.open(src) as im:
            has_alpha = image_has_alpha(im)
            im = im.convert("RGBA" if has_alpha else "RGB")
            width, height = im.size
            out_w, out_h = fit_size(width, height, max_width, max_height)
            if (out_w, out_h) != im.size:
                im = im.resize((out_w, out_h), Image.Resampling.LANCZOS)
            save_kwargs = {"quality": quality, "method": 6}
            im.save(dst, "WEBP", **save_kwargs)
            return {
                "src": f"{GENERATED_ASSETS}/{rel_out}",
                "url": generated_asset_url(rel_out),
                "width": out_w,
                "height": out_h,
            }
    except OSError as exc:
        print(f"Skipping optimized image for {src}: {exc}")
        return None


def web_copy(src: Path | None, max_width: int) -> dict | None:
    """A light copy of a big picture on a project page; a small one stays as it is."""
    if src is None or src.stat().st_size < 120_000:
        return None
    key = (str(src), max_width)
    if key not in _web_copies:
        _web_copies[key] = _web_copy(src, max_width)
    return _web_copies[key]


def _web_copy(src: Path, max_width: int) -> dict | None:
    copied = save_optimized_image(src, f"pages/{src.relative_to(ROOT).as_posix()}.webp", max_width, quality=84)
    if copied and (DIST / copied["src"]).stat().st_size >= src.stat().st_size:
        (DIST / copied["src"]).unlink()
        return None
    return copied


def gallery_img(src: str, path: Path | None, attrs: str) -> str:
    """The picture in a gallery: a light copy, with the full one for the enlarged view."""
    light = web_copy(path, max_width=1000)
    if not light:
        return f'<img src="{esc_attr(src)}" {attrs}>'
    return f'<img src="{esc_attr(light["url"])}" data-full="{esc_attr(src)}" {attrs}>'


def picture_row(spec: dict, sizes: dict, words: Words | None = None) -> str:
    """Pictures side by side under one caption, named in the text as [[name]].

    With `play` they show one place at different times: the page's script stacks them and adds a slider
    (project_detail_ui.js). Without the script they stay a row.
    """
    words = words or Words(DEFAULT_LANG)
    play = spec.get("play")
    shots = []
    for item in spec["pictures"]:
        src, label = site_asset_url(item["src"]), str(item["label"])
        size = "".join(f' {k}="{esc_attr(v)}"' for k, v in size_attr_dict(sizes, src).items())
        path = source_path_for_site_asset(item["src"])
        img = gallery_img(src, path, f'alt="{esc_attr(label) if play else ""}" decoding="async" loading="lazy"{size}')
        if not play:
            img = f'<button class="thumb" type="button" aria-label="{esc_attr(words("enlarge_named", label=label))}">{img}</button>'
        shots.append(f'<figure class="shot">{img}<figcaption>{esc_text(label)}</figcaption></figure>')
    caption = f'<figcaption class="picture-row-caption">{esc_text(spec["caption"])}</figcaption>'
    play_attr = f' data-play="{esc_attr(play)}"' if play else ""
    return (
        f'<figure class="picture-row picture-row--{len(shots)}"{play_attr}>'
        f'<div class="picture-row-set">{"".join(shots)}</div>{caption}</figure>'
    )


def film_rungs(src: str, size: dict) -> str:
    """Sharper copies kept beside a film, x-1080.mp4 for x.mp4 (the number is the short side), as a data-srcset
    of widths in pixels. The page's script offers them as the film's quality buttons; on "Auto" it loads the
    smallest copy that is sharp in the player, before any of it is fetched, and a sharper one in full screen."""
    path = source_path_for_site_asset(src)
    if not path or not size:
        return ""
    width, height = int(size["width"]), int(size["height"])
    folder = src.rsplit("/", 1)[0]
    rungs = [(width, src)]
    for twin in sorted(path.parent.glob(f"{path.stem}-*{path.suffix}")):
        side = twin.stem[len(path.stem) + 1 :]
        if side.isdigit():
            rungs.append((width * int(side) // min(width, height), f"{folder}/{twin.name}"))
    if len(rungs) == 1:
        return ""
    return f' data-srcset="{esc_attr(", ".join(f"{url} {w}w" for w, url in sorted(rungs)))}"'


def film_video(src: str, poster: str, alt: str, sizes: dict, cls: str) -> str:
    src, poster = site_asset_url(src), site_asset_url(poster)
    dims = size_attr_dict(sizes, poster)
    size = "".join(f' {k}="{esc_attr(v)}"' for k, v in dims.items())
    return (
        f'<video class="{cls}" src="{esc_attr(src)}" poster="{esc_attr(poster)}"{size}{film_rungs(src, dims)}'
        f' aria-label="{esc_attr(alt)}" controls muted loop playsinline preload="none" data-film></video>'
    )


#: Licences a film may name with `licence:`, and the deed each links to; a translated page links the deed in its
#: own language.
FILM_LICENCES = {"cc-by-4.0": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")}


def film_licence(spec: dict, words: Words) -> str:
    """The note under a film the owner has licensed (its file carries the same licence in its tags)."""
    key = spec.get("licence")
    if not key:
        return ""
    name, deed = FILM_LICENCES[key]
    if words.lang != DEFAULT_LANG:
        deed += f"deed.{words.lang}"
    link = f'<a href="{esc_attr(deed)}" rel="license">{esc_text(name)}</a>'
    return f'<span class="film-licence">{esc_text(words("film_licence")).replace("{licence}", link)}</span>'


def film_figure(spec: dict, sizes: dict, words: Words | None = None) -> str:
    """A short silent film, named in the text as [[name]] like a picture row.

    The film is tall, for phones. With a `wide:` cut (its own src and poster) a desktop shows that one instead;
    the stylesheet hides the other, and a hidden film loads nothing but its poster. Each cut may keep sharper
    copies beside it (film_rungs). The page's script plays the film in view and stops it when it leaves
    (project_detail_ui.js); a reader who wants no motion, or has no script, gets the poster and the player's own
    controls. With `licence:` the caption ends with a note of it (film_licence).
    """
    words = words or Words(DEFAULT_LANG)
    alt = spec["alt"].strip()
    videos = film_video(spec["src"], spec["poster"], alt, sizes, "film-tall")
    wide = spec.get("wide")
    if wide:
        videos += film_video(wide["src"], wide["poster"], alt, sizes, "film-wide")
    return (
        f'<figure class="film{" film-two" if wide else ""}">{videos}'
        f'<figcaption>{esc_text(spec["caption"].strip())}{film_licence(spec, words)}</figcaption></figure>'
    )


def build_about_media() -> dict:
    src = source_path_for_site_asset("static/kaa.png")
    if not src:
        return {}
    optimized = save_optimized_image(src, "about/kaa-480.webp", max_width=480, max_height=700, quality=82)
    return optimized or {}


def build_project_card_media(projects: list[dict]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for project in projects:
        slug = project.get("slug")
        src = source_path_for_site_asset(project.get("imageUrl", ""))
        if not slug or not src:
            continue
        optimized = save_optimized_image(src, f"project-cards/{slug}.webp", max_width=960, quality=84)
        if optimized:
            twin = dark_twin(src)
            if twin:
                optimized["dark"] = save_optimized_image(
                    twin, f"project-cards/{slug}-dark.webp", max_width=960, quality=84
                )
            out[str(slug)] = optimized
    return out


PERIOD_RE = re.compile(r"((?:19|20)\d{2})(?:\s*[–-]\s*((?:19|20)\d{2}|present))?", re.I)


def parse_period(text) -> tuple[int, int | None] | None:
    """'2019–present' -> (2019, None); '2013–2017 (...)' -> (2013, 2017); '2011' -> (2011, 2011)."""
    match = PERIOD_RE.search(str(text or ""))
    if not match:
        return None
    start = int(match.group(1))
    end = match.group(2)
    if not end:
        return start, start
    return start, None if end.lower() == "present" else int(end)


def project_period_text(project: dict) -> str:
    path = PROJECTS_SRC / str(project.get("slug")) / "index.md"
    front_matter = parse_front_matter(path.read_text(encoding="utf-8"))[0] if path.is_file() else {}
    return str(front_matter.get("period") or project.get("period") or "")


def group_projects(projects: list[dict], places: list[dict], words: Words | None = None) -> list[dict]:
    """Group projects by place (in data/project-places.json order), newest first within each.

    A place's "order" list of slugs, when it has one, leads its group in that order.
    The rest follow: ongoing projects first, newest start first; finished ones by end year,
    then start year. Projects with no period keep their data order at the end of their group.
    """
    words = words or Words(DEFAULT_LANG)
    groups = {place["key"]: {**place, "projects": []} for place in places}
    hand_set = {slug: rank for place in places for rank, slug in enumerate(place.get("order", []))}
    other = {"key": "other", "label": words("other_work"), "years": "", "projects": []}
    for index, project in enumerate(projects):
        item = dict(project)
        period = parse_period(project_period_text(project))
        if period:
            start, end = period
            item["period_short"] = f"{start}–{words('present')}" if end is None else (f"{start}" if end == start else f"{start}–{end}")
            item["first_year"], item["last_year"] = start, end or date.today().year
            item["_sort"] = (0 if end is None else 1, -(end or start), -start, index)
        else:
            item["period_short"] = ""
            item["_sort"] = (2, 0, 0, index)
        rank = hand_set.get(project.get("slug"))
        item["_sort"] = (0, rank) if rank is not None else (1, *item["_sort"])
        groups.get(project.get("place"), other)["projects"].append(item)
    ordered = list(groups.values()) + [other]
    for group in ordered:
        group["projects"].sort(key=lambda p: p["_sort"])
    return [group for group in ordered if group["projects"]]


def build_paper_highlights(highlights: list[dict], publications: list[dict], projects: list[dict]) -> list[dict]:
    """Join data/paper-highlights.json to its papers and projects, and make card-sized WebP copies."""
    pubs_by_doi = {publication_doi_key(p.get("doi")): p for p in publications if p.get("doi")}
    projects_by_slug = {p.get("slug"): p for p in projects}
    out = []
    for entry in highlights:
        pub = pubs_by_doi.get(publication_doi_key(entry.get("doi")))
        if not pub:
            print(f"Skipping highlight: no publication with DOI {entry.get('doi')}")
            continue
        item = dict(entry)
        item["pub"] = pub
        project = projects_by_slug.get(entry.get("project"))
        item["project_title"] = project.get("title", "") if project else ""
        item["image"] = site_asset_url(entry.get("image", ""))
        item["media"] = item["full"] = item["tall_media"] = item["tall_full"] = {}
        src = source_path_for_site_asset(entry.get("image", ""))
        if src:
            # Card and enlarged copies of the side-by-side layout, plus a stacked
            # "-tall" layout for phones when local/paper-highlights made one.
            rel = f"paper-highlights/{src.stem}"
            item["media"] = save_optimized_image(src, f"{rel}.webp", max_width=960, quality=82) or {}
            item["full"] = save_optimized_image(src, f"{rel}-full.webp", max_width=1600, quality=86) or {}
            twin = dark_twin(src)
            if twin:
                item["dark_media"] = save_optimized_image(twin, f"{rel}-dark.webp", max_width=960, quality=82)
                item["dark_full"] = save_optimized_image(twin, f"{rel}-dark-full.webp", max_width=1600, quality=86)
            tall = src.with_name(f"{src.stem}-tall{src.suffix}")
            if tall.is_file():
                item["tall_media"] = (
                    save_optimized_image(tall, f"{rel}-tall.webp", max_width=720, max_height=1100, quality=82) or {}
                )
                item["tall_full"] = (
                    save_optimized_image(tall, f"{rel}-tall-full.webp", max_width=1000, max_height=1500, quality=86)
                    or {}
                )
                twin = dark_twin(tall)
                if twin:
                    item["dark_tall_media"] = save_optimized_image(
                        twin, f"{rel}-dark-tall.webp", max_width=720, max_height=1100, quality=82
                    )
                    item["dark_tall_full"] = save_optimized_image(
                        twin, f"{rel}-dark-tall-full.webp", max_width=1000, max_height=1500, quality=86
                    )
        out.append(item)
    return out


def papers_beyond(highlights: list[dict], publications: list[dict]) -> dict:
    """What the last Highlights card says about the papers without a card: how many, when and where."""
    shown = {h["pub"]["anchor_id"] for h in highlights}
    rest = [p for p in publications if p["anchor_id"] not in shown]
    if not rest:
        return {"count": 0}
    venues = Counter((p["venue_abbr"], p["badge_hue"]) for p in rest).most_common()
    named = [{"abbr": abbr, "hue": hue, "count": n} for (abbr, hue), n in venues if n > 1]
    years = [int(p["year"]) for p in rest]
    return {
        "count": len(rest),
        "first_year": min(years),
        "last_year": max(years),
        "venues": named,
        "other_venues": len(venues) - len(named),
    }


SHARE_SIZE = (1200, 630)  # the shape chat apps and social sites show large
SHARE_MIN_WIDTH = 400  # chat apps skip smaller pictures


def open_flat(src: Path) -> Image.Image:
    """Open an image as RGB, with any transparency on white."""
    with Image.open(src) as im:
        if not image_has_alpha(im):
            return im.convert("RGB")
        rgba = im.convert("RGBA")
        return Image.alpha_composite(Image.new("RGBA", rgba.size, "white"), rgba).convert("RGB")


def save_share_image(im: Image.Image, name: str) -> dict:
    """Save a link-preview picture. JPEG with an absolute URL, which every chat app accepts.

    Pictures wider than the preview shape get white bands, so their ends are not cropped off.
    Each is saved once per build, under its name: every language shares it.
    """
    if name in _shared:
        return _shared[name]
    if im.width < SHARE_MIN_WIDTH:
        im = im.resize((SHARE_MIN_WIDTH, round(im.height * SHARE_MIN_WIDTH / im.width)), Image.Resampling.LANCZOS)
    im = im.resize(fit_size(*im.size, *SHARE_SIZE), Image.Resampling.LANCZOS)
    band_height = round(im.width * SHARE_SIZE[1] / SHARE_SIZE[0])
    if im.height < band_height:
        im = ImageOps.pad(im, (im.width, band_height), color="white")
    rel = f"share/{name}.jpg"
    dst = DIST / GENERATED_ASSETS / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
    _shared[name] = {"url": f"{SITE_URL}/{generated_asset_url(rel)}", "width": im.width, "height": im.height}
    return _shared[name]


def portrait_share_image() -> dict:
    """The About photo, cropped square around the face."""
    im = open_flat(STATIC / "kaa.png")
    top = round(im.height * 0.06)
    return save_share_image(im.crop((0, top, im.width, top + im.width)), "about")


def projects_share_image(projects: list[dict]) -> tuple[dict, str] | None:
    """The picture of the first project that has a landscape one, with its title."""
    for project in projects:
        src = source_path_for_site_asset(project.get("imageUrl", ""))
        if not src:
            continue
        im = open_flat(src)
        if im.width >= im.height * 1.4:
            return save_share_image(im, "projects"), project.get("imageAlt") or project["title"]
    return None


def conferences_share_image() -> dict:
    """A drawn picture: the list has none of its own. tests/test_share_picture.py keeps it in step with the list."""
    return save_share_image(open_flat(ROOT / "img" / "share" / "conferences.jpg"), "conferences")


def linked_text(text: str) -> Markup | None:
    """Words for a card that names several projects: "a [filter](project-slug)"."""
    html = re.sub(r"\[([^\]]+)\]\(([a-z0-9-]+)\)", r'<a href="projects/\2/">\1</a>', esc_text(text))
    return Markup(html) if "<a " in html else None


def landing_cards(cards: list[dict], projects: list[dict], media: dict[str, dict]) -> list[dict]:
    """The landing page's pictures: a project's picture with words for a general reader."""
    by_slug = {p["slug"]: p for p in projects}
    return [
        {
            **card,
            "href": f"projects/{card['project']}/",
            "media": media[card["project"]],
            "alt": by_slug[card["project"]].get("imageAlt", ""),
            "linked_text": linked_text(card["text"]),
        }
        for card in cards
    ]


def career_path(experience: list[dict], present: str = "present") -> list[dict]:
    """One stop per employer, oldest first, with years only. A translation names each city as `city`."""
    stops: list[dict] = []
    for job in reversed(experience):
        start, end = job["startDate"][-4:], present if job["endDate"] == "Present" else job["endDate"][-4:]
        if stops and stops[-1]["name"] == job["short"]:
            stops[-1]["end"] = end
        else:
            city = job.get("city") or job["location"].split(",")[0]
            stops.append({"name": job["short"], "city": city, "start": start, "end": end})
    return [{**stop, "years": f"{stop['start']}–{stop['end']}"} for stop in stops]


def share_meta(title: str, description: str, image: dict, alt: str) -> dict:
    """What a chat app shows for a link to the page; base_build.html writes the tags."""
    return {"title": title, "description": " ".join(description.split()), "image": image, "alt": alt}


def author_name_span(name: str, is_me: bool = False) -> str:
    safe = esc_text(name.strip())
    if is_me:
        safe = f"<b><u>{safe}</u></b>"
    return f'<span class="author-name">{safe}</span>'


def clean_publication_title(title: str | None) -> str:
    text = str(title or "")
    replacements = {
        r"$\beta$p": "βₚ",
        r"$\beta_p$": "βₚ",
        r"\beta": "β",
        "$": "",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r"\bH2\b", "H₂", text)
    text = re.sub(r"\bD2\b", "D₂", text)
    text = text.replace("Q-shu university experiment", "Q-shu University Experiment")
    # Word joiners keep the film's formula on one line.
    text = text.replace("B-N-O", "B-\u2060N-\u2060O")
    return text


def normalize_author_text(author: str) -> str:
    text = str(author or "").strip()
    text = re.sub(r",(?=\S)", ", ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def initials_name(parts: list[str]) -> str:
    parts = [p.strip() for p in parts if p.strip()]
    if len(parts) == 2:
        initials = " ".join(p[0] + "." for p in parts[1].split() if p)
        return f"{initials} {parts[0]}".strip()
    if len(parts) <= 1:
        return parts[0] if parts else ""
    initials = " ".join(p[0] + "." for p in parts[:-1] if p)
    return f"{initials} {parts[-1]}".strip()


def transform_authors_py(authors: str | None) -> Markup:
    """Port of transformAuthors() in publications_runtime.js."""
    if not authors:
        return Markup("")
    if " and " not in authors:
        normalized = normalize_author_text(authors)
        name_parts = [x.strip() for x in normalized.split(", ")]
        return Markup(author_name_span(initials_name(name_parts), "kuzmin" in authors.lower()))
    out: list[str] = []
    for author in authors.split(" and "):
        normalized = normalize_author_text(author)
        name_parts = [x.strip() for x in normalized.split(", ")]
        out.append(author_name_span(initials_name(name_parts), "kuzmin" in author.lower()))
    return Markup(", ".join(out))


def list_authors(authors: str | None) -> Markup:
    """Names written as "A. Kuzmin, M. Hasuo": the site owner's marked, none broken across lines."""
    names = [name.strip() for name in str(authors or "").split(",") if name.strip()]
    return Markup(", ".join(author_name_span(name, "kuzmin" in name.lower()) for name in names))


def initial_publications_sorted(data: list) -> list:
    return sorted(data, key=lambda x: int(x["year"]), reverse=True)


def conference_start(conference: dict) -> tuple[int, int, int]:
    """Year, month and first day; a date without a month sorts last in its year."""
    text = str(conference.get("date") or "")
    months = [MONTHS.index(word) for word in re.findall(r"[A-Z][a-z]+", text) if word in MONTHS]
    day = re.match(r"\d{1,2}\b", text)
    return int(conference["year"]), months[0] if months else 0, int(day.group()) if day else 0


def initial_conferences_sorted(data: list) -> list:
    return sorted(data, key=lambda x: conference_start(x["conference"]), reverse=True)


def parse_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip()
    fm = yaml.safe_load(raw) or {}
    body = text[end + 4 :].lstrip("\n").lstrip()
    return fm, body


def split_lead(body: str) -> tuple[str, str]:
    parts = body.split("<!--more-->")
    if len(parts) == 1:
        return body, ""
    return parts[0], "<!--more-->".join(parts[1:])


def page_anchors(fragment: str, page: str) -> str:
    """A link to a place on the same page (href="#x") written as page#x: every page has <base href="/">, so a bare
    #x would lead to the home page. A translated page then gets its language like every other page link."""
    return re.sub(r'(\bhref=)(["\'])#', lambda m: f"{m[1]}{m[2]}{page}#", fragment)


def md_to_html_fragment(
    md: str, sizes: dict, rows: dict | None = None, words: Words | None = None, films: dict | None = None
) -> str:
    if not md.strip():
        return ""
    html_out = markdown.markdown(
        md,
        extensions=["extra", "tables", "sane_lists"],
    )
    words = words or Words(DEFAULT_LANG)
    soup = BeautifulSoup(html_out, "html.parser")
    for p in list(soup.find_all("p")):
        named = re.fullmatch(r"\[\[([a-z0-9-]+)\]\]", p.get_text(strip=True))
        if named:
            name = named.group(1)
            if name in (films or {}):
                figure = film_figure(films[name], sizes, words)
            else:
                figure = picture_row((rows or {})[name], sizes, words)
            p.replace_with(BeautifulSoup(figure, "html.parser"))
            continue
        imgs = [c for c in p.children if getattr(c, "name", None) == "img"]
        if len(imgs) != 1:
            continue
        non_empty_text = False
        for c in p.children:
            if getattr(c, "name", None) == "img":
                continue
            if isinstance(c, str):
                if c.strip():
                    non_empty_text = True
                    break
            else:
                non_empty_text = True
                break
        if non_empty_text:
            continue
        img = imgs[0]
        raw_src = img.get("src") or ""
        sau = site_asset_url(raw_src)
        fig = soup.new_tag("figure", attrs={"class": "md-figure"})
        # The picture opens in the page's viewer (project_detail_ui.js), like gallery and row pictures.
        named = img.get("title") or img.get("alt") or ""
        label = words("enlarge_named", label=named.strip()) if named.strip() else words("enlarge_picture")
        thumb = soup.new_tag("button", attrs={"class": "thumb", "type": "button", "aria-label": label})
        fig.append(thumb)
        new_img = soup.new_tag("img", src=sau)
        new_img["data-full"] = sau
        new_img["alt"] = img.get("alt") or ""
        new_img["loading"] = "lazy"
        new_img["decoding"] = "async"
        wh = size_attr_dict(sizes, sau)
        if wh:
            new_img["width"] = wh["width"]
            new_img["height"] = wh["height"]
        thumb.append(new_img)
        src_path = source_path_for_site_asset(raw_src)
        light_copy = web_copy(src_path, max_width=1440)
        if light_copy:
            new_img["src"] = light_copy["url"]
        twin = dark_twin(src_path) if src_path else None
        if twin:
            dark_img = copy.copy(new_img)
            dark_copy = web_copy(twin, max_width=1440)
            dark_full = site_asset_url(twin.relative_to(ROOT).as_posix())
            dark_img["src"] = dark_copy["url"] if dark_copy else dark_full
            dark_img["data-full"] = dark_full
            new_img["class"], dark_img["class"] = "theme-light", "theme-dark"
            thumb.append(dark_img)
        title = img.get("title")
        if title:
            fc = soup.new_tag("figcaption")
            fc.string = title
            fig.append(fc)
        p.replace_with(fig)
    return str(soup)


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", str(text).lower()).strip()
    s = re.sub(r"[\s_]+", "-", s)
    return s or "section"


def build_project_container_html(
    slug: str, project: dict, sizes: dict, hero_media: dict | None = None, words: Words | None = None
) -> tuple[Markup, list[dict], dict]:
    """The page of one project, from projects/<slug>/index.<lang>.md, or index.md where no translation is."""
    words = words or Words(DEFAULT_LANG)
    md_path = PROJECTS_SRC / slug / f"index.{words.lang}.md"
    if not md_path.is_file():
        md_path = PROJECTS_SRC / slug / "index.md"
    raw = md_path.read_text(encoding="utf-8")
    fm, body = parse_front_matter(raw)
    lead, rest = split_lead(body)
    title = project["title"]
    parts: list[str] = []
    parts.append('<header class="project-header">')
    parts.append(f'<p class="project-kicker">{esc_text(project.get("category") or words("selected_work"))}</p>')
    parts.append(f'<h1 class="project-title">{esc_text(title)}</h1>')
    summary = fm.get("subtitle") or project.get("summary")
    if summary:
        parts.append(f'<p class="project-subtitle">{esc_text(summary)}</p>')
    parts.append("</header>")
    layout_classes = ["project-layout"]
    hero_raw = fm.get("hero") or project.get("imageUrl") or ""
    use_optimized_hero = hero_media and hero_raw == project.get("imageUrl")
    hero_alt = project.get("imageAlt") or title if use_optimized_hero else title
    hero_src = hero_media["url"] if use_optimized_hero else site_asset_url(hero_raw) if hero_raw else ""
    layout_mode = fm.get("layout")
    if not hero_src:
        layout_classes.append("full")
    elif layout_mode == "full":
        layout_classes.append("full")
    else:
        layout_classes.append("flow")
    parts.append(f'<section class="{" ".join(layout_classes)}">')
    if hero_src:
        wh = (
            {"width": str(hero_media["width"]), "height": str(hero_media["height"])}
            if use_optimized_hero
            else size_attr_dict(sizes, hero_src)
        )
        w_h = ""
        if wh:
            w_h = f' width="{esc_attr(wh["width"])}" height="{esc_attr(wh["height"])}"'
        hero_dark = hero_media.get("dark") if use_optimized_hero else None
        fig_inner = themed_img(
            hero_src,
            hero_dark["url"] if hero_dark else None,
            f'alt="{esc_attr(hero_alt)}" decoding="async" fetchpriority="high"{w_h}',
        )
        cap = fm.get("hero_caption")
        if cap:
            fig_inner += f"<figcaption>{esc_text(cap)}</figcaption>"
        parts.append(f'<figure class="project-figure">{fig_inner}</figure>')
    page = f"projects/{slug}/"
    lead_html = page_anchors(md_to_html_fragment(lead, sizes, fm.get("rows"), words, fm.get("films")), page)
    parts.append(f'<article class="project-body">{lead_html}</article>')
    parts.append("</section>")
    if rest.strip():
        more_html = page_anchors(md_to_html_fragment(rest, sizes, fm.get("rows"), words, fm.get("films")), page)
        parts.append(f'<section class="project-more">{more_html}</section>')
    gallery = fm.get("gallery")
    if isinstance(gallery, list) and gallery:
        parts.append(f'<h2 class="project-section-title">{esc_text(words("project_gallery"))}</h2>')
        parts.append('<div class="gallery">')
        for item in gallery:
            if not isinstance(item, dict):
                continue
            src = site_asset_url(item.get("src", ""))
            wh = size_attr_dict(sizes, src)
            w_h = ""
            if wh:
                w_h = f' width="{esc_attr(wh["width"])}" height="{esc_attr(wh["height"])}"'
            cap = item.get("caption")
            cap_h = f"<figcaption>{esc_text(cap)}</figcaption>" if cap else ""
            src_path = source_path_for_site_asset(item.get("src", ""))
            twin = dark_twin(src_path) if src_path else None
            attrs = f'alt="" decoding="async"{w_h} loading="lazy"'
            if twin:
                dark = site_asset_url(twin.relative_to(ROOT).as_posix())
                img = gallery_img(src, src_path, f'class="theme-light" {attrs}')
                img += gallery_img(dark, twin, f'class="theme-dark" {attrs}')
            else:
                img = gallery_img(src, src_path, attrs)
            label = esc_attr(words("enlarge_named", label=cap.strip()) if cap else words("enlarge_picture"))
            parts.append(
                f'<figure><button class="thumb" type="button" aria-label="{label}">{img}</button>{cap_h}</figure>'
            )
        parts.append("</div>")

    body_html = "".join(parts)
    soup = BeautifulSoup(body_html, "html.parser")
    outline: list[dict] = []
    used_ids: set[str] = set()
    for heading in soup.find_all(["h2", "h3"]):
        text = heading.get_text(strip=True)
        if not text:
            continue
        base = slugify(text)
        hid = base
        n = 1
        while hid in used_ids:
            hid = f"{base}-{n}"
            n += 1
        used_ids.add(hid)
        heading["id"] = hid
        outline.append({"id": hid, "text": text, "level": int(heading.name[1])})
    project_meta = {
        "period": fm.get("period") or project.get("period"),
        "lab": fm.get("lab") or project.get("lab"),
        "links": fm.get("links") or [],
        "math": bool(re.search(r"\$|\\\(|\\\[", body)),
    }
    if project.get("relatedUrl"):
        project_meta["links"] = [
            *project_meta["links"],
            {"label": words("project_related"), "url": project["relatedUrl"]},
        ]
    return Markup(str(soup)), outline, project_meta


def make_env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "xml"]),
    )
    env.filters["transform_authors"] = transform_authors_py
    env.filters["list_authors"] = list_authors
    env.filters["clean_publication_title"] = clean_publication_title
    env.globals["asset_url"] = asset_url
    return env


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def copy_file(src: Path, dst: Path) -> None:
    if not src.exists():
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


BIB_PRIVATE_FIELDS = {"aknotes", "abstracttex", "hyphenation", "opturl", "peerreview"}
BIB_PRIVATE_KEYWORDS = {"featured", "first", "corresponding", "japanese", "noreview"}


def public_bibtex(text: str) -> str:
    """The BibTeX file offered for download: the working copy without its private tags, newest first.

    Its header counts the papers and carries no date, so it cannot go out of date.
    """
    entries = []
    for kind, key, fields in parse_bibtex(text):
        values = {name: value for name, value in fields.items() if name not in BIB_PRIVATE_FIELDS}
        words = [word.strip() for word in values.pop("keywords", "").strip("{}").split(",")]
        words = [word for word in words if word and word.lower() not in BIB_PRIVATE_KEYWORDS]
        if words:
            values["keywords"] = "{" + ", ".join(words) + "}"
        lines = "".join(f"  {name} = {value},\n" for name, value in values.items())
        entries.append((int(values["year"].strip("{}")), f"@{kind}{{{key},\n{lines}}}\n"))
    entries.sort(key=lambda entry: -entry[0])
    years = f"{entries[-1][0]}-{entries[0][0]}"
    head = f"% Arseniy Kuzmin: {len(entries)} publications, {years}\n% {SITE_URL}/publications.html\n\n"
    return head + "\n".join(entry for _, entry in entries)


def copy_static_assets() -> None:
    for dirname in STATIC_DIRS:
        shutil.copytree(ROOT / dirname, DIST / dirname)

    for filename in ROOT_STATIC_FILES:
        copy_file(ROOT / filename, DIST / filename)

    write(
        DIST / "data" / "ArseniyKuzmin.bib",
        public_bibtex((DATA / "mypapers.bib").read_text(encoding="utf-8")),
    )

    for filename in SCRIPT_FILES:
        copy_file(ROOT / "scripts" / filename, DIST / "scripts" / filename)

    for path in PROJECTS_SRC.rglob("*"):
        if not path.is_file() or path.suffix.lower() in {".html", ".md"}:
            continue
        copy_file(path, DIST / path.relative_to(ROOT))


def clean_dist(path: Path, retries: int = 8, delay: float = 0.5) -> None:
    """Empty dist/ in place, keeping the folder itself.

    Deleting the contents rather than the folder preserves any per-folder
    marker set on it -- notably the Dropbox "ignored" flag -- so the output
    dir stays out of sync across rebuilds. On Windows, Dropbox / antivirus /
    indexers briefly hold handles under dist/, so retry on transient locks
    (WinError 32) instead of crashing the build.
    """
    path.mkdir(parents=True, exist_ok=True)
    for attempt in range(1, retries + 1):
        try:
            for child in path.iterdir():
                if child.is_dir() and not child.is_symlink():
                    shutil.rmtree(child)
                else:
                    child.unlink()
            return
        except OSError:
            if attempt == retries:
                raise
            print(f"{path} is locked; retrying ({attempt}/{retries - 1})...")
            time.sleep(delay)


def main() -> None:
    for cache in (_optimized, _web_copies, _shared):
        cache.clear()
    clean_dist(DIST)
    copy_static_assets()

    env = make_env()
    publications = enrich_publications(load_json("publications.json"))
    conferences = enrich_conferences(load_json("conferences.json"))
    projects = load_json("projects.json")
    shared = {
        "publications": publications,
        "conferences": conferences,
        "image_sizes": load_json("image-sizes.json"),
        "about_media": build_about_media(),
        "project_card_media": build_project_card_media(projects),
        "paper_highlights": build_paper_highlights(load_json("paper-highlights.json"), publications, projects),
    }
    for lang in LANGS:
        build_language(env, Words(lang), shared)
    print(f"Wrote site under {DIST}")


def build_language(env: Environment, t: Words, shared: dict) -> None:
    """Every page in one language, from the English data with that language's translation laid over it."""
    lang = t.lang
    out = DIST / lang_prefix(lang)
    over = lang_file(lang)

    def page(rel: str, template: str, path: str, nav_active: str | None, **values) -> None:
        html_text = env.get_template(template).render(**render_ctx(path, nav_active, t), owner=about, **values)
        write(out / rel, localize_links(html_text, lang))

    about = deep_merge(load_json("about.json"), over.get("about", {}))
    publications, conferences = shared["publications"], shared["conferences"]
    image_sizes, about_media = shared["image_sizes"], shared["about_media"]
    project_card_media = shared["project_card_media"]
    projects = enrich_projects(
        [deep_merge(p, over.get("projects", {}).get(p["slug"], {})) for p in load_json("projects.json")], publications
    )
    places = [deep_merge(p, over.get("places", {}).get(p["key"], {})) for p in load_json("project-places.json")]
    titles = {p["slug"]: p["title"] for p in projects}
    paper_highlights = [
        {**h, **over.get("highlights", {}).get(h["doi"], {}), "project_title": titles.get(h.get("project"), "")}
        for h in shared["paper_highlights"]
    ]
    project_groups = group_projects(projects, places, t)

    pubs_sorted = initial_publications_sorted(publications)
    conf_sorted = initial_conferences_sorted(conferences)
    own = [conf for conf in conferences if not conf["student"]]
    abroad = sum(conf["scope"] == "international" for conf in own)

    name = about["name"]
    role = about["landing"]["role"]
    portrait = portrait_share_image()
    portrait_alt = t("portrait_alt", name=name)
    pubs_image, pubs_alt = portrait, portrait_alt
    pubs_text = t("share_publications", n=len(publications))
    if paper_highlights:
        newest = paper_highlights[0]
        newest_src = source_path_for_site_asset(newest["image"])
        if newest_src:
            pubs_image, pubs_alt = save_share_image(open_flat(newest_src), "publications"), newest["alt"]
        pubs_text = t(
            "share_publications_latest",
            title=newest["pub"]["title"],
            venue=newest["pub"]["venue_abbr"],
            year=newest["pub"]["year"],
            rest=pubs_text,
        )

    doors = [
        {
            "href": "publications.html",
            "count": len(publications),
            "label": t("door_publications", n=len(publications)),
            "note": t("door_publications_note", year=min(int(p["year"]) for p in publications)),
        },
        {
            "href": "conferences.html",
            "count": len(own),
            "label": t("door_conferences", n=len(own)),
            "note": t("door_conferences_note", n=abroad),
        },
        {
            "href": "projects.html",
            "count": len(projects),
            "label": t("door_projects", n=len(projects)),
            "note": t("door_projects_note"),
        },
    ]

    page(
        "index.html",
        "pages/index.html",
        "",
        "home",
        about=about,
        about_media=about_media,
        landing_cards=landing_cards(about["landing"]["cards"], projects, project_card_media),
        feature={
            **landing_cards([about["landing"]["feature"]], projects, project_card_media)[0],
            "photo": save_optimized_image(
                source_path_for_site_asset(about["landing"]["feature"]["photo"]),
                "landing/feature.webp",
                max_width=1120,
                quality=84,
            ),
        },
        newest=paper_highlights[0] if paper_highlights else None,
        doors=doors,
        career_path=career_path(about["experience"], t("present")),
        project_count=len(projects),
        paper_count=len(publications),
        landing_papers=[
            next(h for h in paper_highlights if publication_doi_key(h["doi"]) == publication_doi_key(doi))
            for doi in about["landing"]["papers"]
        ],
        share=share_meta(
            name, t("share_home", headline=about["landing"]["headline"], role=role[:1].upper() + role[1:]), portrait, portrait_alt
        ),
    )
    page(
        "cv.html",
        "pages/cv.html",
        "cv.html",
        "cv",
        about=about,
        doors=doors,
        about_media=about_media,
        share=share_meta(
            t("title_cv", name=name),
            f"{about['title']}. {about['position']}, {about['location']}." if lang == "en" else about["profile"],
            portrait,
            portrait_alt,
        ),
    )
    page(
        "projects.html",
        "pages/projects.html",
        "projects.html",
        "projects",
        project_groups=project_groups,
        image_sizes=image_sizes,
        project_card_media=project_card_media,
        share=share_meta(
            t("title_projects", name=name),
            t("share_projects", n=len(projects)),
            *(projects_share_image([p for g in project_groups for p in g["projects"]]) or (portrait, portrait_alt)),
        ),
    )
    page(
        "publications.html",
        "pages/publications.html",
        "publications.html",
        "publications",
        publications=publications,
        publications_sorted=pubs_sorted,
        paper_highlights=paper_highlights,
        more_papers=papers_beyond(paper_highlights, publications),
        share=share_meta(t("title_publications", name=name), pubs_text, pubs_image, pubs_alt),
    )
    page(
        "conferences.html",
        "pages/conferences.html",
        "conferences.html",
        "conferences",
        conferences_sorted=conf_sorted,
        share=share_meta(
            t("title_conferences", name=name),
            t("share_conferences", intl=abroad, dom=len(own) - abroad, students=len(conferences) - len(own)),
            conferences_share_image(),
            t("share_conferences_alt", name=name),
        ),
    )

    # <lang>/projects/<slug>/index.html
    projects_nav = [{"slug": p["slug"], "title": p["title"]} for g in project_groups for p in g["projects"]]
    in_order = [p for g in project_groups for p in g["projects"]]
    following = {
        p["slug"]: {**after, "media": project_card_media[after["slug"]]}
        for p, after in zip(in_order, in_order[1:] + in_order[:1], strict=True)
    }
    for proj in projects:
        slug = proj["slug"]
        share_src = source_path_for_site_asset(proj.get("imageUrl", ""))
        body_html, outline, project_meta = build_project_container_html(
            slug, proj, image_sizes, project_card_media.get(slug), t
        )
        page(
            f"projects/{slug}/index.html",
            "pages/project_detail.html",
            f"projects/{slug}/",
            "projects",
            project=proj,
            project_body=body_html,
            outline=outline,
            project_meta=project_meta,
            projects_nav=projects_nav,
            project_groups=project_groups,
            next_project=following[slug],
            current_slug=slug,
            share=share_meta(
                proj["title"],
                proj.get("summary", ""),
                save_share_image(open_flat(share_src), f"project-{slug}") if share_src else portrait,
                (proj.get("imageAlt") or proj["title"]) if share_src else portrait_alt,
            ),
        )

if __name__ == "__main__":
    main()
