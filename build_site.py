#!/usr/bin/env python3
"""Build the bilingual, term-level reader from the public Zenodo edition."""
import argparse
from collections import Counter, defaultdict
import hashlib
from html import escape
import json
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
from zipfile import ZipFile

SITE = "https://technocentrics.com"
SITE_DIRECTORY = "jiben-core-unfolding"
DOI = "10.5281/zenodo.24926743"
CONCEPT = "10.5281/zenodo.24926742"
DOI_URL = f"https://doi.org/{DOI}"
CONCEPT_URL = f"https://doi.org/{CONCEPT}"
RECORD = "https://zenodo.org/records/24926743"
REPO = "https://github.com/huangmanresearch/techcore-algebra-theorems"
EDITION = f"{SITE_DIRECTORY}/editions/theorem-library/zenodo.24926743"
INDEX_NAME = "TCA6.20-theorem-index.json"
ASSETS = Path(__file__).resolve().with_name("web") / "assets"
VENDOR = ASSETS.parent / "vendor"
LOOKUP = Path(__file__).resolve().with_name("theorems") / "historical-lookup.json"
LANGS = ("zh", "en")
VERIFIED_ATTACHMENTS = {
    "TCA6.20-zh.zip": (753589, "4b517adc9db558f10ef50de68cdd2dbae4723694a7f4171392301e5f1837271e"),
    "TCA6.20-en.zip": (683961, "ea44aa2db4af2c4dce639fd6c470587640f41f14492c7611939ec6b7ef0306dc"),
    INDEX_NAME: (1505075, "8aed7e90ebee52578a3bbc8558b50fa2aa73e26151bbe9ef4df082e5e5a7e471"),
    "SHA256SUMS.txt": (255, "cdee45c38f8780f232272fa4b91eacb512866c1daddef050c5f5b0ae756def3b"),
}
THEOREM_ID = r"TCA6\.20-T-\d{4}"
SOURCE_START = re.compile(rb'^<a id="(' + THEOREM_ID.encode() + rb')"></a>$', re.M)
HTML_MARKER = re.compile(r'<h1 id="entry-(' + THEOREM_ID + r')">\s*\1\s*</h1>')
APPENDIX_ROW = re.compile(r"^- (TCA6\.20-[ORE]-\d{4})(?: → (.+))?$", re.M)
SECTIONS = {
    "zh": {"assumptions": "前件", "statement": "结论", "proof": "证明"},
    "en": {"assumptions": "Assumptions", "statement": "Statement", "proof": "Proof"},
}
SOURCE_LABELS = {
    "zh": (
        r"前件|额外假设|现行复核采用的前件|假设",
        r"结论(?: A)?|定理|命题|严格反例(?: CE\d+)?",
        r"证明(?:纲要| P\d+)?",
    ),
    "en": (
        r"Assumptions|Additional assumptions",
        r"Statement|Conclusion(?: A)?|Theorem|Proposition|Strict counterexample(?: CE\d+)?",
        r"Proof(?: P\d+)?",
    ),
}
# These unlabelled case-study boundaries are taken verbatim from the published Chinese text.
ZH_CASE_STARTS = {
    "0039": ("则从", "### C-LEM-DEGEN-TRAJECTORY-01"),
    "0040": (r"\frac d{dt}", "### C-LEM-EXPECTED-MONOTONICITY-DET-02"),
    "0041": (r"\mathbb E[V", "### C-LEM-EXPECTED-MONOTONICITY-ITO-03"),
    "0042": ("它在紧单纯形上", "### C-LEM-REPLICATOR-POTENTIAL-01"),
    "0045": ("则一般初值下", "### C-THM-DEGEN-ERROR-02"),
    "0046": ("若 " + chr(96) + "q≠0", "### C-THM-NET-2D-01"),
    "0047": (r"n(t)=\begin{cases}", "### C-THM-NET-POWER-01"),
    "0048": ("则对", "### C-THM-NONEXPLOSION-02"),
}
TEXT = {
    "zh": {
        "tag": "TCA6 v6.20 · 公开版 1.0",
        "catalog": "定理目录",
        "studies": "专题导读",
        "appendix": "附录",
        "history": "版次",
        "download": "下载中文全库",
        "other": "English",
        "search": "按正典号或题名搜索",
        "theme": "主题卷",
        "premise": "前件轴",
        "conclusion": "结论轴",
        "status": "核证",
        "all": "全部",
        "counts": "1,180 条正典定理 · 9 个主题卷",
        "copy": "复制引用",
        "copied": "已复制",
        "citation": "引用本版",
        "evidence": "来源定位",
        "index": "公开定理索引",
        "source_locus": "第 {line} 行",
        "source_intro": "正文按 Zenodo 发行版展示。证据定位使用公开索引所载的原标识、SHA-256 与行号。",
        "combined": "本条前件、结论与论证依公开稿原有结构排布。页内链接帮助定位对应段落。",
        "cc_by": "正文许可 CC BY 4.0",
        "concept": "概念 DOI",
        "version": "版本 DOI",
        "slots": "{n} 条",
        "license": "内容许可",
        "source": "Zenodo 原始定理条目",
        "status_note": "数学证明复核与 Lean 核证按本版标记显示。修正版核证指修订后的陈述。",
        "errata": "提交勘误",
    },
    "en": {
        "tag": "TCA6 v6.20 · Public edition 1.0",
        "catalog": "Theorem catalogue",
        "studies": "Reading guides",
        "appendix": "Appendix",
        "history": "Editions",
        "download": "Download the English library",
        "other": "中文",
        "search": "Search by theorem ID or title",
        "theme": "Thematic volume",
        "premise": "Premise axis",
        "conclusion": "Conclusion axis",
        "status": "Verification",
        "all": "All",
        "counts": "1,180 canonical theorems · 9 thematic volumes",
        "copy": "Copy citation",
        "copied": "Copied",
        "citation": "Cite this edition",
        "evidence": "Source locations",
        "index": "Public theorem index",
        "source_locus": "line {line}",
        "source_intro": "The text follows the Zenodo edition. Source locations use the identifiers, SHA-256 digests and line numbers in its public index.",
        "combined": "Assumptions, statements and arguments follow the structure of the published entry. The section links take you to the relevant passages.",
        "cc_by": "Text licensed CC BY 4.0",
        "concept": "Concept DOI",
        "version": "Version DOI",
        "slots": "{n} theorems",
        "license": "Content license",
        "source": "Original Zenodo theorem entry",
        "status_note": "Mathematical review and Lean verification follow this edition's labels. Verification of a revised statement applies to that revision.",
        "errata": "Report an erratum",
    },
}
GUIDES = {
    "first-techcore": {
        "title": {
            "zh": "什么可以计为首次新增核",
            "en": "When does a TechCore count as new?",
        },
        "intro": {
            "zh": "先看每条候选事件发生与写账的条件，再比对同核去重和首达记录的含义。沿这三条可以从谱系结构读到合法批次的新增计数。",
            "en": "Start with first-generation lineage, then check the assumptions for counting new types in a lawful batch and for the rate of actual first postings.",
        },
        "ids": ("TCA6.20-T-0022", "TCA6.20-T-0172", "TCA6.20-T-0413", "TCA6.20-T-0447"),
    },
    "survival-thresholds": {
        "title": {
            "zh": "局部存续改善何时支持根层判断",
            "en": "When can local persistence support a root-layer claim?",
        },
        "intro": {
            "zh": "先对照两失效域再生中三种门槛各自对应的指标，再检查由局部事件到根层所需的桥前件。",
            "en": "Compare the three criteria for regeneration in two failure domains, then check the bridge premises for a claim at the root layer.",
        },
        "ids": ("TCA6.20-T-0087", "TCA6.20-T-0089", "TCA6.20-T-0967", "TCA6.20-T-1139"),
    },
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_artifacts(root):
    for name, (size, sha) in VERIFIED_ATTACHMENTS.items():
        data = (root / name).read_bytes()
        require(len(data) == size and digest(data) == sha, f"Publication attachment differs: {name}")


def hub(lang):
    return f"{SITE_DIRECTORY}/{lang}/theorems/"


def edition_index(lang):
    return f"{EDITION}/{lang}/"


def theorem_path(lang, ident):
    return f"{edition_index(lang)}{ident}/"


def download(name):
    return f"{RECORD}/files/{name}?download=1"


def relative(source, target):
    path, separator, fragment = target.partition("#")
    result = posixpath.relpath(path, source)
    if path.endswith("/"):
        result += "/"
    return result + separator + fragment


def link(target, text, attributes=""):
    return f'<a href="{escape(target, quote=True)}"{attributes}>{escape(text)}</a>'


def write(output, path, content):
    p = output / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def localized_sections(body, lang, ident):
    """Add web anchors without removing source text, apart from equivalent heading markup."""
    patterns = {
        key: rf"^\*\*{label}\*\*$" for key, label in SECTIONS[lang].items()
    }
    if all(re.search(p, body, re.M) for p in patterns.values()):
        for key, pattern in patterns.items():
            body = re.sub(pattern, f"### {SECTIONS[lang][key]} {{#{key}}}", body, count=1, flags=re.M)
        return body, False

    positions = {}
    for key, label_pattern in zip(SECTIONS[lang], SOURCE_LABELS[lang]):
        match = re.search(rf"^\*\*(?:{label_pattern})[。.:：]?\*\*", body, re.M)
        if match:
            positions[key] = match.start()
    short_id = ident.rsplit("-", 1)[-1]
    if lang == "zh" and short_id in ZH_CASE_STARTS:
        for key, cue in zip(("statement", "proof"), ZH_CASE_STARTS[short_id]):
            offset = body.find(cue)
            if offset >= 0:
                start = body.rfind("\n\n", 0, offset)
                positions.setdefault(key, start + 2 if start >= 0 else 0)

    positions.setdefault("assumptions", 0)
    positions.setdefault("statement", positions["assumptions"])
    # Three published counterexamples use a single construction and proof block.
    positions.setdefault("proof", positions["statement"])
    groups = {}
    for key, offset in positions.items():
        groups.setdefault(offset, []).append(key)
    for offset, keys in sorted(groups.items(), reverse=True):
        anchors = "\n\n".join(f"[]{{#{key} .passage-anchor}}" for key in keys)
        body = body[:offset] + anchors + "\n\n" + body[offset:]
    return body, True


def read_archive(path, lang, theorems):
    manuscripts = {}
    counts = Counter()
    with ZipFile(path) as archive:
        names = [n for n in archive.namelist() if re.fullmatch(r"TCA6\.20-Volume-\d{2}\.md", n)]
        require(len(names) == 9, f"Expected nine volumes for {lang}")
        for name in sorted(names):
            raw = archive.read(name)
            starts = list(SOURCE_START.finditer(raw))
            for i, mark in enumerate(starts):
                stop = starts[i + 1].start() if i + 1 < len(starts) else len(raw)
                entry = raw[mark.start():stop].rstrip(b"\n") + b"\n"
                ident = mark[1].decode()
                require(ident in theorems and ident not in manuscripts, f"Unexpected or repeated {lang} ID: {ident}")
                row = theorems[ident]
                require(row["location"] == f"{name}#{ident}" and row["entry_sha256"][lang] == digest(entry),
                        f"The public index did not verify {lang} {ident}")
                pieces = entry.decode("utf-8").split("\n\n", 3)
                require(len(pieces) == 4 and pieces[1].startswith(f"## {ident} · "),
                        f"Unrecognized Markdown heading: {lang} {ident}")
                require(pieces[2] == row["verification"][lang], f"Verification label mismatch: {lang} {ident}")
                manuscript, combined = localized_sections(pieces[3], lang, ident)
                manuscripts[ident] = (manuscript, combined)
                counts[combined] += 1
        auxiliary = dict(APPENDIX_ROW.findall(archive.read("Appendix.md").decode("utf-8")))
    require(set(manuscripts) == set(theorems), f"Missing {lang} canonical identifiers")
    require(Counter(k.split("-")[1] for k in auxiliary) == {"O": 26, "R": 24, "E": 19}, "Appendix counts differ")
    for ident, targets in auxiliary.items():
        if ident.split("-")[1] == "R":
            require(targets and set(targets.split(" · ")) <= theorems.keys(), f"Bad appendix mapping: {ident}")
        else:
            require(not targets, f"Unexpected appendix mapping: {ident}")
    print(f"{lang}: {len(manuscripts)} entry digests, {counts[True]} combined layouts, {len(auxiliary)} appendix IDs")
    return manuscripts, auxiliary


def render_manuscripts(manuscripts):
    # Conversion is batched. As source raw HTML is disabled, only generated
    # headings can produce these boundary markers.
    document = "\n".join(f"# {ident} {{#entry-{ident}}}\n\n{body}\n" for ident, (body, _) in manuscripts.items())
    result = subprocess.run(
        ["pandoc", "--from=markdown-raw_html+tex_math_single_backslash-smart", "--to=html5", "--mathjax"],
        input=document, text=True, capture_output=True, check=True,
    )
    boundaries = list(HTML_MARKER.finditer(result.stdout))
    require([mark[1] for mark in boundaries] == list(manuscripts), "Pandoc changed entry boundaries")
    fragments = {}
    for i, mark in enumerate(boundaries):
        end = boundaries[i + 1].start() if i + 1 < len(boundaries) else len(result.stdout)
        rendered = result.stdout[mark.end():end]
        for name in SECTIONS["en"]:
            require(f'id="{name}"' in rendered, f"Missing {name} navigation in {mark[1]}")
        fragments[mark[1]] = rendered
    return fragments


def fix_source_link_display(ident, rendered):
    """Render two archived Markdown legacy forms without false public targets."""
    if ident == "TCA6.20-T-0199":
        return re.sub(r'<a\s+href="−d">(.*?)</a>', r'[\1](−d)', rendered, flags=re.S)
    if ident == "TCA6.20-T-1137":
        references = {
            "POST67_FORMATION_CORRELATION_ADMISSION.md", "ROUND68_REVIEW.md",
            "POST68_UNIFORM_TAIL_ADMISSION.md", "round69_tail_certificate.py",
        }
        def render_reference(match):
            filename, label = match.groups()
            if filename not in references:
                return match[0]
            return f'{label} (<code>{escape(filename)}</code>)'
        return re.sub(r'<a\s+href="([^"]+)">(.*?)</a>', render_reference, rendered, flags=re.S)
    return rendered


def page(path, alternate, lang, title, description, contents, structured, canonical=None, math=False):
    labels = TEXT[lang]
    other = "en" if lang == "zh" else "zh"
    asset = relative(path, f"{EDITION}/_assets/")
    stylesheet = f'{asset}style.css'
    script = f'{asset}reader.js'
    math_links = ""
    if math:
        math_asset = f'{asset}vendor/katex/'
        math_links = (f'<link rel="stylesheet" href="{math_asset}katex.min.css">'
                      f'<script defer src="{math_asset}katex.min.js"></script>'
                      f'<script defer src="{asset}math.js"></script>')
    canonical = canonical or path
    jsonld = json.dumps(structured, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    catalog = relative(path, edition_index(lang))
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{SITE}/{canonical}">
<link rel="alternate" hreflang="{lang}" href="{SITE}/{path}">
<link rel="alternate" hreflang="{other}" href="{SITE}/{alternate}">
<link rel="stylesheet" href="{stylesheet}">
{math_links}
<script defer src="{script}"></script>
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<header class="site-bar"><div class="shell top">
{link(catalog, labels['catalog'], ' class="brand"')}
<nav aria-label="{escape(labels['catalog'])}">
{link(relative(path, f"{edition_index(lang)}studies/"), labels['studies'])}
{link(relative(path, f"{edition_index(lang)}auxiliary/"), labels['appendix'])}
{link(relative(path, alternate), labels['other'], f' class="language-switch" lang="{other}" hreflang="{other}"')}
</nav></div></header>
<main class="shell">{contents}</main>
<footer class="shell">{link(DOI_URL, labels['version'])} · {link(CONCEPT_URL, labels['concept'])} ·
{link("https://creativecommons.org/licenses/by/4.0/", labels['cc_by'])} ·
{link(f"{REPO}/issues/new?template=theorem-erratum.md", labels['errata'])}</footer>
</body></html>
"""


def book_metadata(manifest, lang):
    return {
        "@context": "https://schema.org",
        "@type": "Book",
        "name": manifest["titles"][lang],
        "alternateName": manifest["titles"]["en" if lang == "zh" else "zh"],
        "author": {"@type": "Person", "name": "Huang Man", "sameAs": "https://orcid.org/0009-0003-3809-5105"},
        "url": f"{SITE}/{edition_index(lang)}",
        "datePublished": "2026-12-07",
        "bookEdition": "1.0",
        "inLanguage": lang,
        "identifier": DOI,
        "sameAs": DOI_URL,
        "license": "https://creativecommons.org/licenses/by/4.0/",
    }


def citation(text, labels, ident=None):
    if ident:
        suffix = f"，定理 {ident}" if labels["copy"] == "复制引用" else f", theorem {ident}"
    else:
        suffix = ""
    value = f"Huang, Man (2026). {text}. {labels['tag']}{suffix}. doi:{DOI}."
    return (
        f'<section class="citation-panel" id="citation"><h2>{escape(labels["citation"])}</h2>'
        f'<p data-copy-text>{escape(value)}</p><button type="button" data-copy-citation'
        f' data-copied="{escape(labels["copied"], quote=True)}" hidden>{escape(labels["copy"])}</button></section>'
    )


def theorem_page(output, manifest, row, lang, content, combined):
    labels = TEXT[lang]
    ident = row["canon_id"]
    path = theorem_path(lang, ident)
    other = "en" if lang == "zh" else "zh"
    title = row["title"][lang]
    sections = "".join(link(f"#{key}", label) for key, label in SECTIONS[lang].items())
    family = manifest["families"][row["family"]][lang]
    group = link(relative(path, f"{edition_index(lang)}volumes/{row['family']}/"), family)
    metadata_name = escape(row["verification"][lang])
    status = f'<span class="status" data-verification="{metadata_name}">{metadata_name}</span>'
    source = link(download(f"TCA6.20-{lang}.zip"), labels["source"])
    index = link(relative(path, f"{EDITION}/{INDEX_NAME}"), labels["index"])
    reference = row["canonical_proof"]
    locations = [("canonical_proof", reference)]
    locations += [(name, item) for name, links in row["linked_proofs"].items() for item in links]
    source_entries = []
    for name, item in locations:
        line = labels["source_locus"].format(line=item["line"])
        if item.get("end_line", item["line"]) != item["line"]:
            line += f'–{item["end_line"]}'
        source_entries.append(f'<li>{escape(name)} · {escape(line)} · <code>{escape(item["sha256"])}</code></li>')
    content_note = f'<p class="layout-note">{escape(labels["combined"])}</p>' if combined else ""
    axes = ""
    for key, field in (("premise", "premise_axes"), ("conclusion", "conclusion_axes")):
        axes += f'<span>{escape(labels[key])} <b>{escape(", ".join(row[field]) or "—")}</b></span>'
    article = f"""
<article data-theorem-id="{ident}" data-entry-sha256="{row['entry_sha256'][lang]}" data-source-layout="{'combined' if combined else 'sectioned'}">
<div class="heading theorem-heading"><p>{escape(labels['tag'])} · {group}</p>
<h1 id="{ident}">{escape(title)}</h1>
<div class="theorem-meta"><code>{ident}</code>{status}{axes}</div>
<p class="identifier">{link(DOI_URL, DOI)}</p>
<nav class="section-nav" aria-label="{escape(title, quote=True)}">{sections}</nav></div>
<div class="theorem-copy">{content_note}{content}</div>
</article>
<section class="source-panel"><h2>{escape(labels['evidence'])}</h2>
<p>{escape(labels['source_intro'])}</p><p>{source} · {index} · <code>{escape(row['location'])}</code></p>
<details><summary>SHA-256</summary><ul>{"".join(source_entries)}</ul></details>
</section>
{citation(manifest['titles'][lang], labels, ident)}
"""
    structured = {
        "@context": "https://schema.org",
        "@type": "CreativeWork",
        "name": title,
        "identifier": ident,
        "inLanguage": lang,
        "url": f"{SITE}/{path}",
        "isPartOf": {"@type": "Book", "name": manifest["titles"][lang], "identifier": DOI, "url": DOI_URL},
    }
    desc = f"{ident} · {title} · {labels['tag']}"
    write(output, path + "index.html",
          page(path, theorem_path(other, ident), lang, title, desc, article, structured, math=True))


def theorem_row(path, row, lang, aliases=()):
    ident = row["canon_id"]
    title = row["title"][lang]
    verification = row["verification"][lang]
    return (f'<li data-theorem-row data-family="{escape(row["family"], quote=True)}"'
            f' data-premise="{escape(" ".join(row["premise_axes"]), quote=True)}"'
            f' data-conclusion="{escape(" ".join(row["conclusion_axes"]), quote=True)}"'
            f' data-status="{escape(verification, quote=True)}"'
            f' data-aliases="{escape(" ".join(aliases), quote=True)}">'
            f'{link(relative(path, theorem_path(lang, ident)), title)}'
            f'<code>{ident}</code><span class="row-verify">{escape(verification)}</span></li>')


def select(label, key, options, all_label):
    entries = [f'<option value="">{escape(all_label)}</option>']
    entries += [f'<option value="{escape(k, quote=True)}">{escape(v)}</option>' for k, v in options]
    return f'<label>{escape(label)}<select name="{key}">{"".join(entries)}</select></label>'


def catalogue_page(output, path, alternate, lang, manifest, fixed, aliases):
    labels = TEXT[lang]
    title = manifest["titles"][lang]
    local_families = [(key, names[lang]) for key, names in manifest["families"].items()]
    rows = manifest["theorems"]
    amounts = Counter(row["family"] for row in rows)
    cards = "".join(
        f'<li>{link(relative(path, f"{edition_index(lang)}volumes/{key}/"), name)}'
        f'<span>{escape(labels["slots"].format(n=amounts[key]))}</span></li>' for key, name in local_families
    )
    statuses = Counter(row["verification"][lang] for row in rows)
    status_counts = "".join(f'<li><strong>{n}</strong> {escape(status)}</li>' for status, n in statuses.items())
    axis = [(x, x) for x in ("O", "G", "T")]
    controls = "".join((
        select(labels["theme"], "family", local_families, labels["all"]),
        select(labels["premise"], "premise", axis, labels["all"]),
        select(labels["conclusion"], "conclusion", axis, labels["all"]),
        select(labels["status"], "status", [(status, status) for status in statuses], labels["all"]),
    ))
    items = "".join(theorem_row(path, row, lang, aliases.get(row["canon_id"], ())) for row in rows) if fixed else ""
    archive_index = link(relative(path, f"{EDITION}/{INDEX_NAME}"), labels["index"])
    guides = "".join(
        f'<li>{link(relative(path, f"{edition_index(lang)}studies/{slug}/"), guide["title"][lang])}</li>'
        for slug, guide in GUIDES.items()
    )
    search_path = "./" if fixed else relative(path, edition_index(lang))
    details = ""
    if fixed:
        details = f'<p class="results-count"><output id="result-count" data-format="{escape(labels["slots"], quote=True)}" aria-live="polite">{escape(labels["slots"].format(n=len(rows)))}</output></p><ul class="theorems" id="theorem-results">{items}</ul>'
    else:
        browse = link(relative(path, edition_index(lang)), labels["catalog"], ' class="cta"')
        details = f"<p>{browse}</p>"
    submit = "检索" if lang == "zh" else "Search"
    sections = f"""
<section class="heading hero">
<p>{escape(labels['tag'])}</p>
<h1>{escape(title)}</h1>
<p class="hero-summary">{escape(labels['counts'])}</p>
<div class="actions">{link(download(f"TCA6.20-{lang}.zip"), labels['download'], ' class="cta"')}
{link(DOI_URL, labels['version'])}{link(CONCEPT_URL, labels['concept'])}</div>
</section>
<section class="catalog" id="catalog"><h2>{escape(labels['catalog'])}</h2>
<form class="filters" method="get" action="{search_path}#catalog" data-theorem-search>
<label class="wide">{escape(labels['search'])}
<span><input name="q" type="search" autocomplete="off"><button type="submit">{submit}</button></span></label>
{controls}</form>
{details}
</section>
<section id="volumes"><h2>{escape(labels['theme'])}</h2><ul class="volumes">{cards}</ul></section>
<section id="studies"><h2>{escape(labels['studies'])}</h2><ul class="guide-links">{guides}</ul></section>
<section id="versions"><h2>{escape(labels['history'])}</h2><p>{escape(labels['tag'])} ·
{link(relative(path, edition_index(lang)), "1.0")} · {link(DOI_URL, DOI)} · {archive_index}</p>
<ul class="counts">{status_counts}</ul><p class="meta">{escape(labels['status_note'])}</p></section>
{citation(title, labels)}
"""
    canonical = None if fixed else edition_index(lang)
    write(output, path + "index.html",
          page(path, alternate, lang, title, labels["counts"], sections, book_metadata(manifest, lang), canonical))


def collection_page(output, path, alternate, lang, manifest, title, body):
    labels = TEXT[lang]
    publication = f'<p class="eyebrow">{escape(labels["tag"])} · {link(DOI_URL, DOI)}</p>'
    markup = f'<section class="heading">{publication}<h1>{escape(title)}</h1></section>{body}'
    meta = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "inLanguage": lang,
            "isPartOf": {"@type": "Book", "name": manifest["titles"][lang], "identifier": DOI}}
    write(output, path + "index.html",
          page(path, alternate, lang, title, f"{title} · {manifest['titles'][lang]}", markup, meta))


def auxiliary_page(output, lang, other, manifest, auxiliary):
    path = f"{edition_index(lang)}auxiliary/"
    labels = TEXT[lang]
    title = labels["appendix"]
    statuses = {"zh": {"O": "开放事项", "R": "归并", "E": "资料"}, "en": {
        "O": "Open obligations", "R": "Merged entries", "E": "Materials"
    }}[lang]
    html = []
    for key, status in statuses.items():
        entries = []
        for ident, values in auxiliary.items():
            if ident.split("-")[1] != key:
                continue
            related = []
            if values:
                related = [link(relative(path, theorem_path(lang, target)), target) for target in values.split(" · ")]
            locators = " → " + " · ".join(related) if related else ""
            entries.append(f'<li id="{ident}"><code>{ident}</code>{locators}</li>')
        html.append(f'<section><h2>{status}</h2><ul class="auxiliary">{"".join(entries)}</ul></section>')
    collection_page(output, path, f"{edition_index(other)}auxiliary/", lang, manifest, title, "".join(html))
    return path


def render_catalogue(output, lang, manifest, auxiliary, aliases):
    other = "en" if lang == "zh" else "zh"
    labels = TEXT[lang]
    paths = [edition_index(lang)]
    catalogue_page(output, hub(lang), hub(other), lang, manifest, False, aliases)
    catalogue_page(output, edition_index(lang), edition_index(other), lang, manifest, True, aliases)
    for key, names in manifest["families"].items():
        path = f"{edition_index(lang)}volumes/{key}/"
        rows = [row for row in manifest["theorems"] if row["family"] == key]
        body = f'<ul class="theorems">{"".join(theorem_row(path, row, lang) for row in rows)}</ul>'
        collection_page(output, path, f"{edition_index(other)}volumes/{key}/", lang, manifest, names[lang], body)
        paths.append(path)

    paths.append(auxiliary_page(output, lang, other, manifest, auxiliary))
    path = f"{edition_index(lang)}studies/"
    items = []
    root_layer_ids = tuple(row["canon_id"] for row in manifest["theorems"] if row["scope"] == "root")
    rows_by_id = {row["canon_id"]: row for row in manifest["theorems"]}
    for slug, guide in GUIDES.items():
        study_path = f"{path}{slug}/"
        title = guide["title"][lang]
        items.append(f'<li>{link(relative(path, study_path), title)}</li>')
        guide_ids = tuple(dict.fromkeys(guide["ids"] + root_layer_ids)) if slug == "survival-thresholds" else guide["ids"]
        listing = "".join(theorem_row(study_path, rows_by_id[ident], lang) for ident in guide_ids)
        body = f'<p class="guide-intro">{escape(guide["intro"][lang])}</p><ul class="theorems">{listing}</ul>'
        collection_page(output, study_path, f"{edition_index(other)}studies/{slug}/", lang, manifest, title, body)
        paths.append(study_path)
    collection_page(output, path, f"{edition_index(other)}studies/", lang, manifest, labels["studies"],
                    f'<ul class="guide-links">{"".join(items)}</ul>')
    paths.append(path)
    return paths


def edition_metadata(output, manifest, paths):
    release = {
        "edition": manifest["edition"],
        "canonical_version": manifest["canonical_version"],
        "doi": DOI,
        "concept_doi": CONCEPT,
        "canonical_theorems": manifest["accepted_theorems"],
        "release": "tca6.20-library-r1",
        "archive": RECORD,
        "source_attachments": {
            name: {"bytes": size, "sha256": sha} for name, (size, sha) in VERIFIED_ATTACHMENTS.items()
        },
        "landing_pages": {lang: f"{SITE}/{hub(lang)}" for lang in LANGS},
        "corpus_pages": {lang: f"{SITE}/{edition_index(lang)}" for lang in LANGS},
    }
    write(output, f"{EDITION}/publication.json", json.dumps(release, ensure_ascii=False, indent=2) + "\n")
    index = {
        "schema_version": 1,
        "edition": manifest["edition"],
        "doi": DOI,
        "concept_doi": CONCEPT,
        "families": manifest["families"],
        "theorems": [
            {
                **{key: row[key] for key in (
                    "canon_id", "family", "premise_axes", "conclusion_axes", "scope", "verification", "title", "entry_sha256"
                )},
                "urls": {lang: f"{SITE}/{theorem_path(lang, row['canon_id'])}" for lang in LANGS},
            }
            for row in manifest["theorems"]
        ],
    }
    write(output, f"{EDITION}/search-index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")) + "\n")
    xml = ['<?xml version="1.0" encoding="utf-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path in paths:
        zh = path.replace(f"{EDITION}/en/", f"{EDITION}/zh/", 1)
        en = path.replace(f"{EDITION}/zh/", f"{EDITION}/en/", 1)
        xml.append(
            f'<url><loc>{SITE}/{path}</loc><lastmod>2026-12-07</lastmod>'
            f'<xhtml:link rel="alternate" hreflang="zh" href="{SITE}/{zh}"/>'
            f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}/{en}"/></url>'
        )
    write(output, f"{EDITION}/sitemap.xml", "\n".join(xml + ["</urlset>", ""]))


def build(artifacts, output):
    verify_artifacts(artifacts)
    manifest = json.loads((artifacts / INDEX_NAME).read_bytes())
    theorems = {row["canon_id"]: row for row in manifest["theorems"]}
    expected = {f"TCA6.20-T-{i:04d}" for i in range(1, 1181)}
    require(set(theorems) == expected and len(manifest["theorems"]) == len(expected) == manifest["accepted_theorems"],
            "The proper canonical ID set was not found")
    require(len(manifest["families"]) == 9 and {row["family"] for row in theorems.values()} == manifest["families"].keys(),
            "The index families differ")
    require(not output.exists() or (output.is_dir() and not any(output.iterdir())), f"Choose an empty build output: {output}")
    aliases = defaultdict(list)
    if LOOKUP.is_file():
        for prior, current in json.loads(LOOKUP.read_text(encoding="utf-8")).items():
            require(current in theorems, f"Unknown lookup target: {current}")
            aliases[current].append(prior)
    all_paths = []
    appendix = None
    for lang in LANGS:
        manuscripts, current_appendix = read_archive(artifacts / f"TCA6.20-{lang}.zip", lang, theorems)
        require(appendix is None or appendix == current_appendix, "Bilingual appendix mappings differ")
        appendix = current_appendix
        converted = render_manuscripts(manuscripts)
        for ident, (_, combined) in manuscripts.items():
            theorem_page(output, manifest, theorems[ident], lang, fix_source_link_display(ident, converted[ident]), combined)
            all_paths.append(theorem_path(lang, ident))
        all_paths.extend(render_catalogue(output, lang, manifest, appendix, aliases))
    fixed_dir = output / EDITION
    shutil.copytree(ASSETS, fixed_dir / "_assets")
    shutil.copytree(VENDOR, fixed_dir / "_assets" / "vendor")
    shutil.copyfile(artifacts / INDEX_NAME, fixed_dir / INDEX_NAME)
    edition_metadata(output, manifest, all_paths)
    print(f"Built {len(theorems) * len(LANGS)} theorem pages and {len(all_paths) - len(theorems)*len(LANGS)} edition navigation pages")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--artifacts", type=Path, required=True)
    cli.add_argument("--output", type=Path, required=True)
    args = cli.parse_args()
    build(args.artifacts, args.output)


if __name__ == "__main__":
    main()
