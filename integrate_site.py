#!/usr/bin/env python3
"""Generate the TechCore theorem library entries for the existing academic website."""

import argparse
import html
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


PROGRAMME = "/jiben-core-unfolding"
RECORD = "24926743"
DOI_URL = f"https://doi.org/10.5281/zenodo.{RECORD}"
EDITION = f"{PROGRAMME}/editions/theorem-library/zenodo.{RECORD}"
RELEASE_DATE = "2026-12-07"
TITLES = {"zh": "科技核代数定理库", "en": "TechCore Algebra Theorem Library"}
THEOREM_IDS = tuple(f"TCA6.20-T-{number:04d}" for number in range(1, 1181))
SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
BEGIN = "<!-- techcore-algebra-library:begin -->"
END = "<!-- techcore-algebra-library:end -->"


def language_hub(language):
    return f"{PROGRAMME}/{language}/theorems/"


def insert_section(source, block, anchor, location, separator="\n"):
    if BEGIN in source or END in source:
        if source.count(BEGIN) != 1 or source.count(END) != 1:
            raise ValueError(f"{location} has duplicate or incomplete theorem library markers")
        start = source.index(BEGIN)
        stop = source.index(END)
        if start >= stop:
            raise ValueError(f"{location} has out-of-order theorem library markers")
        return source[:start] + block + source[stop + len(END):]
    matches = list(re.finditer(anchor, source))
    if len(matches) != 1:
        raise ValueError(f"{location} requires exactly one theorem library insertion point, found {len(matches)}")
    start = matches[0].start()
    return source[:start] + block + separator + source[start:]


def homepage_block(language, personal, count):
    if language == "zh":
        other_language = "en"
        details = f"TCA6 v6.20 · 公开版 1.0 · {count:,} 条定理 · 九卷"
        read, cite, download = "在线检索", "引用本版", "下载中文版"
    else:
        other_language = "zh"
        details = f"TCA6 v6.20 · Public edition 1.0 · {count:,} theorems · 9 volumes"
        read, cite, download = "Search the library", "Cite this edition", "Download the English edition"
    hub = language_hub(language)
    zip_url = f"https://zenodo.org/api/records/{RECORD}/files/TCA6.20-{language}.zip/content"
    heading = "h3" if personal else "h2"
    navigation_class = "programme-route" if personal else "rr-route key-documents"
    return f"""{BEGIN}
<section id="techcore-theorem-library" aria-labelledby="techcore-theorem-library-title">
  <{heading} id="techcore-theorem-library-title"><a href="{hub}">{TITLES[language]}</a></{heading}>
  <p><span lang="{other_language}">{TITLES[other_language]}</span> · {details}</p>
  <p class="{navigation_class}"><a href="{hub}">{read}</a> · <a href="{hub}#citation">{cite}</a> · <a href="{zip_url}">{download}</a> · <a href="{DOI_URL}" aria-label="Zenodo DOI 10.5281/zenodo.{RECORD}">Zenodo DOI</a></p>
</section>
{END}"""


def machine_reader_block(origin, count):
    return f"""{BEGIN}
## TechCore Algebra Theorem Library · 科技核代数定理库

TCA6 v6.20 public edition 1.0 contains {count:,} checked theorems in nine volumes. Both languages give assumptions, statements, and proofs. Cite an individual theorem by its exact TCA6.20 identifier and the edition DOI.

- [English theorem library]({origin}{language_hub("en")})
- [科技核代数定理库]({origin}{language_hub("zh")})
- [Published bilingual theorem index (JSON)](https://zenodo.org/api/records/{RECORD}/files/TCA6.20-theorem-index.json/content)
- [Zenodo edition DOI and downloads]({DOI_URL})
- [Zenodo version series](https://doi.org/10.5281/zenodo.24926742)
{END}"""


def sitemap_locations(source):
    root = ET.fromstring(source)
    if root.tag != f"{SITEMAP}urlset":
        raise ValueError("sitemap.xml must be an existing Sitemap Protocol urlset")
    return [node.text for node in root.findall(f"{SITEMAP}url/{SITEMAP}loc")]


def sitemap_patch(source, origin, theorem_ids):
    block_pattern = re.escape(BEGIN) + r".*?" + re.escape(END)
    old_locations = set(sitemap_locations(re.sub(block_pattern, "", source, flags=re.S)))
    routes = []
    for language in TITLES:
        routes.extend([language_hub(language), f"{EDITION}/{language}/"])
        routes.extend(f"{EDITION}/{language}/{identifier}/" for identifier in theorem_ids)
    lines = [BEGIN]
    for route in routes:
        location = origin + route
        if location not in old_locations:
            lines.extend(
                ("  <url>", f"    <loc>{html.escape(location)}</loc>", f"    <lastmod>{RELEASE_DATE}</lastmod>", "  </url>")
            )
    lines.append(END)
    patched = insert_section(source, "\n".join(lines), r"</urlset>", "sitemap.xml")
    locations = Counter(sitemap_locations(patched))
    published = {origin + route for route in routes}
    if any(locations[url] != 1 for url in published):
        raise ValueError("a theorem library URL is missing or duplicated in sitemap.xml")
    return patched


def load_theorem_ids(index):
    if index is None:
        return THEOREM_IDS
    source = json.loads(index.read_text(encoding="utf-8"))
    identifiers = [row["canon_id"] for row in source["theorems"]]
    if (
        source["edition"] != "1.0"
        or source["canonical_version"] != "TCA6 v6.20"
        or source["titles"] != TITLES
        or source["accepted_theorems"] != len(THEOREM_IDS)
        or tuple(sorted(identifiers)) != THEOREM_IDS
    ):
        raise ValueError("the theorem index does not match Zenodo edition 24926743")
    return tuple(sorted(identifiers))


def create_patches(site_root, origin, theorem_ids):
    patches = {}
    pages = (
        ("index.html", "en", True),
        ("zh/index.html", "zh", True),
        (f"{PROGRAMME.lstrip('/')}/en/index.html", "en", False),
        (f"{PROGRAMME.lstrip('/')}/zh/index.html", "zh", False),
    )
    for location, language, personal in pages:
        source = (site_root / location).read_bytes().decode("utf-8")
        anchor = r'<nav class="programme-route"(?=\s|>)' if personal else r'<div class="actions">'
        patches[location] = insert_section(source, homepage_block(language, personal, len(theorem_ids)), anchor, location)
    source = (site_root / "llms.txt").read_bytes().decode("utf-8")
    patches["llms.txt"] = insert_section(
        source,
        machine_reader_block(origin, len(theorem_ids)),
        r"(?m)^## Two recommended routes for research AI\r?$",
        "llms.txt",
        separator="\n\n",
    )
    source = (site_root / "sitemap.xml").read_bytes().decode("utf-8")
    patches["sitemap.xml"] = sitemap_patch(source, origin, theorem_ids)
    return patches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-root", required=True, type=Path, help="existing static site root")
    parser.add_argument("--output", required=True, type=Path, help="directory for the six scoped patch files")
    parser.add_argument("--base-url", default="https://technocentrics.com", help="canonical origin for sitemap and llms.txt")
    parser.add_argument("--index", type=Path, help="optional exact TCA6.20-theorem-index.json to verify")
    args = parser.parse_args()
    origin = args.base_url.rstrip("/")
    url = urlsplit(origin)
    if url.scheme not in {"http", "https"} or not url.hostname or url.path or url.query or url.fragment or url.username:
        parser.error("--base-url must be an HTTP(S) origin")
    if args.site_root.resolve() == args.output.resolve():
        parser.error("--output must differ from --site-root")
    try:
        theorem_ids = load_theorem_ids(args.index)
        patches = create_patches(args.site_root, origin, theorem_ids)
        for location, contents in patches.items():
            dest = args.output / location
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(contents.encode("utf-8"))
    except (OSError, ValueError, ET.ParseError, KeyError) as error:
        parser.error(str(error))
    print(f"Wrote {len(patches)} website integration files for {len(theorem_ids):,} bilingual theorems")


if __name__ == "__main__":
    main()
