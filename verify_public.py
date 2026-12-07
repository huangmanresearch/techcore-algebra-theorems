"""Read back the public TCA6 v6.20 channels against the Zenodo 1.0 release."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from http.client import IncompleteRead
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zipfile import ZipFile


DEFAULT_ORIGIN = "https://technocentrics.com"
BOOK_DOI = "10.5281/zenodo.24926743"
CONCEPT_DOI = "10.5281/zenodo.24926742"
DOI_URL = f"https://doi.org/{BOOK_DOI}"
CONCEPT_URL = f"https://doi.org/{CONCEPT_DOI}"
TAG = "tca6.20-library-r1"
PROGRAMME = "/jiben-core-unfolding"
EDITION = f"{PROGRAMME}/editions/theorem-library/zenodo.24926743"
LANGUAGES = ("zh", "en")
INDEX_FILE = "TCA6.20-theorem-index.json"
FILES = {
    "SHA256SUMS.txt": (255, "cdee45c38f8780f232272fa4b91eacb512866c1daddef050c5f5b0ae756def3b"),
    "TCA6.20-en.zip": (683961, "ea44aa2db4af2c4dce639fd6c470587640f41f14492c7611939ec6b7ef0306dc"),
    INDEX_FILE: (1505075, "8aed7e90ebee52578a3bbc8558b50fa2aa73e26151bbe9ef4df082e5e5a7e471"),
    "TCA6.20-zh.zip": (753589, "4b517adc9db558f10ef50de68cdd2dbae4723694a7f4171392301e5f1837271e"),
}
TITLES = {"zh": "科技核代数定理库", "en": "TechCore Algebra Theorem Library"}
SECTION_NAMES = ("assumptions", "statement", "proof")
LANGUAGE_FORMS = {"zh": {"zh", "zh-cn", "zh-hans"}, "en": {"en", "en-us", "en-gb"}}
AUX_ID = re.compile(r"TCA6\.20-[ORE]-\d{4}")


def verify_file(filename, payload):
    expected_size, expected_hash = FILES[filename]
    actual_hash = sha256(payload).hexdigest()
    if len(payload) != expected_size or actual_hash != expected_hash:
        raise ValueError(f"{filename}: size or SHA-256 differs from Zenodo")
    return {"bytes": len(payload), "sha256": actual_hash}


def load_release(directory):
    artifacts = {name: verify_file(name, (directory / name).read_bytes()) for name in FILES}
    index = json.loads((directory / INDEX_FILE).read_bytes())
    rows = index["theorems"]
    ids = {row["canon_id"] for row in rows}
    expected_ids = {f"TCA6.20-T-{number:04d}" for number in range(1, 1181)}
    if len(rows) != 1180 or ids != expected_ids or len(index["families"]) != 9:
        raise ValueError("Zenodo index does not contain the exact 1,180-number set and nine volumes")
    appendix = {}
    for language in LANGUAGES:
        with ZipFile(directory / f"TCA6.20-{language}.zip") as archive:
            lines = archive.read("Appendix.md").decode("utf-8").splitlines()
        entries = {}
        for line in lines:
            if identifier := AUX_ID.search(line):
                entries[identifier.group()] = re.findall(r"TCA6\.20-T-\d{4}", line)
        appendix[language] = entries
    if appendix["zh"] != appendix["en"] or Counter(x[8] for x in appendix["en"]) != {"O": 26, "R": 24, "E": 19}:
        raise ValueError("Zenodo appendices do not agree on their 69 records")
    return artifacts, rows, appendix, index["families"]


class Page(HTMLParser):
    """Collect link targets, anchors, and the published theorem article."""

    def __init__(self, payload):
        super().__init__(convert_charrefs=True)
        self.articles = []
        self.anchors = Counter()
        self.links = []
        self.appendix_links = {}
        self.active_appendix = ""
        self.html_lang = ""
        self.text = []
        self.article_text = []
        self.article_heading = []
        self.article_anchors = set()
        self.section_text = Counter()
        self.active_section = ""
        self.section_heading = ""
        self.inside_article = False
        self.inside_heading = False
        self.skip_text = 0
        self.feed(payload.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "html":
            self.html_lang = (data.get("lang") or "").lower()
        if tag in ("script", "style", "template"):
            self.skip_text += 1
        if tag == "article":
            self.inside_article = "data-theorem-id" in data
            if self.inside_article:
                self.articles.append(data)
        if tag == "h1" and self.inside_article:
            self.inside_heading = True
        if identifier := data.get("id"):
            self.anchors[identifier] += 1
            if AUX_ID.fullmatch(identifier):
                self.active_appendix = identifier
                self.appendix_links.setdefault(identifier, [])
            if self.inside_article:
                self.article_anchors.add(identifier)
                if identifier in SECTION_NAMES and tag in ("h2", "h3", "h4", "h5"):
                    self.active_section = identifier
                    self.section_heading = tag
        if tag in ("a", "link") and data.get("href"):
            self.links.append((tag, data))
            if tag == "a" and self.active_appendix:
                self.appendix_links[self.active_appendix].append(data["href"])

    def handle_endtag(self, tag):
        if tag == "article":
            self.inside_article = False
            self.active_section = ""
        if tag == self.section_heading:
            self.section_heading = ""
        if tag == "h1":
            self.inside_heading = False
        if tag in ("script", "style", "template") and self.skip_text:
            self.skip_text -= 1

    def handle_data(self, data):
        if not self.skip_text and data.strip():
            self.text.append(data.strip())
            if self.inside_article:
                self.article_text.append(data.strip())
                if self.active_section and not self.section_heading:
                    self.section_text[self.active_section] += len(data.strip())
            if self.inside_heading:
                self.article_heading.append(data.strip())


def fetch(url, attempts, timeout):
    request = Request(url, headers={"User-Agent": "TechCore-Theorem-Library-release-verifier/1.0", "Accept-Encoding": "identity"})
    for attempt in range(attempts):
        try:
            with urlopen(request, timeout=timeout) as response:
                if response.status != 200:
                    raise ValueError(f"HTTP {response.status}")
                return response.read(), response.geturl(), response.headers.get_content_type()
        except (HTTPError, URLError, TimeoutError, ConnectionError, IncompleteRead) as error:
            if isinstance(error, HTTPError) and error.code not in (408, 425, 429, 500, 502, 503, 504, 522, 524):
                raise
            if attempt + 1 >= attempts:
                raise
            time.sleep(min(0.25 * 2 ** attempt, 2))


def edition_page(language, identifier=""):
    path = f"{EDITION}/{language}/"
    return f"{path}{identifier}/" if identifier else path


def hub(language):
    return f"{PROGRAMME}/{language}/theorems/"


def local_file(root, route):
    target = root / route.lstrip("/")
    return target / "index.html" if route.endswith("/") else target


def resolved_links(page, url, tag):
    return {urljoin(url, item["href"]) for kind, item in page.links if kind == tag}


def title_text(text):
    return re.sub(r"[\s`$]", "", text)


def check_theorem(page, origin, language, row):
    identifier = row["canon_id"]
    route = edition_page(language, identifier)
    other = next(locale for locale in LANGUAGES if locale != language)
    alternate = origin + edition_page(other, identifier)
    expected_sha256 = row["entry_sha256"][language]
    failures = []
    if page.html_lang not in LANGUAGE_FORMS[language]:
        failures.append(f"incorrect page language {page.html_lang!r}")
    if len(page.articles) != 1 or page.articles[0].get("data-theorem-id") != identifier:
        failures.append("missing or duplicate theorem article")
    else:
        article = page.articles[0]
        if article.get("data-entry-sha256") != expected_sha256:
            failures.append("published entry SHA-256 mismatch")
        if article.get("data-source-layout") != "combined":
            for section in SECTION_NAMES:
                if not page.section_text[section]:
                    failures.append(f"empty article section #{section}")
    for anchor in (identifier, *SECTION_NAMES):
        if page.anchors[anchor] != 1 or anchor not in page.article_anchors:
            failures.append(f"missing or duplicate article anchor #{anchor}")
    if not page.article_text:
        failures.append("no substantive article text")
    if title_text(row["title"][language]) not in title_text("".join(page.article_heading)):
        failures.append("the main heading does not include the archive title")
    links = resolved_links(page, origin + route, "a")
    if DOI_URL not in links:
        failures.append("missing exact edition DOI link")
    if CONCEPT_URL not in links:
        failures.append("missing concept DOI link")
    if alternate not in links:
        failures.append("missing readable link to the same theorem in the other language")
    canonical = [
        urljoin(origin + route, attrs["href"]) for tag, attrs in page.links
        if tag == "link" and "canonical" in (attrs.get("rel") or "").split()
    ]
    if canonical != [origin + route]:
        failures.append("incorrect canonical URL")
    alternates = [
        urljoin(origin + route, attrs["href"]) for tag, attrs in page.links
        if tag == "link" and "alternate" in (attrs.get("rel") or "").split()
        and (attrs.get("hreflang") or "").lower() in LANGUAGE_FORMS[other]
    ]
    if alternates != [alternate]:
        failures.append("missing or inconsistent alternate-language metadata")
    rendered = " ".join(page.text)
    if row["verification"][language] not in rendered:
        failures.append("verification category differs from Zenodo index")
    if row["canonical_proof"]["sha256"] not in rendered or row["location"] not in rendered:
        failures.append("missing published proof or archive locator")
    return failures


def command_line():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, required=True, help="directory with the four original Zenodo attachments")
    parser.add_argument("--base-url", default=DEFAULT_ORIGIN, help="public origin and canonical URL prefix")
    parser.add_argument("--local-root", type=Path, help="inspect a generated static tree instead of fetching public pages")
    parser.add_argument("--against-tree", type=Path, help="also compare exact public page bytes against this tree")
    parser.add_argument("--check-site-entries", action="store_true", help="include both personal and programme homepages, llms.txt and sitemap.xml")
    parser.add_argument("--github-release", metavar="OWNER/REPO", help=f"check the four public assets under GitHub tag {TAG}")
    parser.add_argument("--github-assets-base", help="alternative public release asset URL directory")
    parser.add_argument("--output", type=Path, required=True, help="write the full readback report as JSON")
    parser.add_argument("--workers", type=int, default=8, help="concurrent public requests")
    parser.add_argument("--attempts", type=int, default=3, help="maximum attempts for a transient fetch failure")
    parser.add_argument("--timeout", type=float, default=12, help="timeout in seconds for each fetch attempt")
    args = parser.parse_args()
    parsed = urlsplit(args.base_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.path not in ("", "/") or parsed.query or parsed.fragment:
        parser.error("--base-url must be a bare HTTP(S) origin")
    if args.workers < 1 or args.attempts < 1 or args.timeout <= 0:
        parser.error("workers, attempts and timeout must be positive")
    if args.github_release and args.github_assets_base or args.local_root and args.against_tree:
        parser.error("choose one GitHub asset location, and use --against-tree only when fetching public pages")
    if args.github_release and not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", args.github_release):
        parser.error("--github-release must be OWNER/REPO")
    return args


def verify(args):
    artifacts, rows, appendix, families = load_release(args.artifacts)
    origin = args.base_url.rstrip("/")
    failures = []

    def read_route(route):
        if args.local_root:
            return local_file(args.local_root, route).read_bytes()
        payload, actual_url, content_type = fetch(origin + route, args.attempts, args.timeout)
        if origin + route != actual_url or (route.endswith("/") and content_type != "text/html"):
            raise ValueError(f"unexpected route or content type: {actual_url} ({content_type})")
        if args.against_tree and sha256(payload).digest() != sha256(local_file(args.against_tree, route).read_bytes()).digest():
            raise ValueError("deployed page bytes differ from build")
        return payload

    def check(task):
        kind, language, route, row = task
        try:
            page = Page(read_route(route))
            if kind == "theorem":
                problems = check_theorem(page, origin, language, row)
            else:
                links = resolved_links(page, origin + route, "a")
                problems = []
                if DOI_URL not in links:
                    problems.append("missing exact edition DOI link")
                if kind == "hub" and origin + edition_page(language) not in links:
                    problems.append("hub does not link to the indexed edition")
                if kind == "edition":
                    destinations = ("auxiliary", "studies", *(f"volumes/{family}" for family in families))
                    for destination in destinations:
                        if origin + edition_page(language, destination) not in links:
                            problems.append(f"edition does not link to {destination}")
                if kind == "volume":
                    missing = [identifier for identifier in row if origin + edition_page(language, identifier) not in links]
                    if missing:
                        problems.append(f"volume omits {len(missing)} expected theorems")
                if kind == "auxiliary":
                    for identifier, references in appendix[language].items():
                        if page.anchors[identifier] != 1:
                            problems.append(f"missing or duplicate appendix anchor #{identifier}")
                        reference_links = {
                            urljoin(origin + route, href) for href in page.appendix_links.get(identifier, [])
                        }
                        for target in references:
                            if origin + edition_page(language, target) not in reference_links:
                                problems.append(f"missing appendix cross-reference {identifier} to {target}")
            return kind, language, route, problems
        except (OSError, ValueError, IncompleteRead) as error:
            return kind, language, route, [f"{type(error).__name__}: {error}"]

    family_members = {family: [] for family in families}
    for row in rows:
        family_members[row["family"]].append(row["canon_id"])
    primary = []
    for language in LANGUAGES:
        primary.extend((
            ("hub", language, hub(language), None),
            ("edition", language, edition_page(language), None),
            ("auxiliary", language, edition_page(language, "auxiliary"), None),
            ("studies", language, edition_page(language, "studies"), None),
        ))
        primary.extend(
            ("volume", language, edition_page(language, f"volumes/{family}"), members)
            for family, members in family_members.items()
        )
    theorem_pages = [
        ("theorem", language, edition_page(language, row["canon_id"]), row)
        for language in LANGUAGES for row in rows
    ]
    passed = Counter()
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        entry_results = list(executor.map(check, primary))
        briefly_available = any(not result[-1] for result in entry_results)
        if args.local_root or briefly_available:
            theorem_results = list(executor.map(check, theorem_pages))
        else:
            theorem_results = []
    for kind, language, route, problems in entry_results + theorem_results:
        if problems:
            failures.append({"route": route, "issues": problems})
        else:
            passed[f"{kind}:{language}"] += 1

    mirror_base = args.github_assets_base
    if args.github_release:
        mirror_base = f"https://github.com/{args.github_release}/releases/download/{TAG}"
    mirror = {}
    if mirror_base:
        for filename in FILES:
            url = mirror_base.rstrip("/") + "/" + quote(filename)
            try:
                payload, _, _ = fetch(url, args.attempts, args.timeout)
                mirror[filename] = verify_file(filename, payload)
            except (OSError, ValueError, IncompleteRead) as error:
                failures.append({"route": url, "issues": [f"{type(error).__name__}: {error}"]})

    site = {}
    if args.check_site_entries:
        landing_pages = {"/": "en", "/zh/": "zh", f"{PROGRAMME}/en/": "en", f"{PROGRAMME}/zh/": "zh"}
        for route in (*landing_pages, "/llms.txt", "/sitemap.xml"):
            try:
                payload = read_route(route)
                if route == "/sitemap.xml":
                    document = ElementTree.fromstring(payload)
                    urls = {location.text for location in document.findall(".//{*}loc")}
                    expected = {origin + hub(language) for language in LANGUAGES}
                    expected.update(origin + route for _, _, route, _ in theorem_pages)
                    missing = expected - urls
                    if missing:
                        raise ValueError(f"missing {len(missing)} theorem or language hub URLs in sitemap")
                elif route == "/llms.txt":
                    body = payload.decode("utf-8")
                    if BOOK_DOI not in body or not all(hub(language) in body for language in LANGUAGES):
                        raise ValueError("both language hubs and version DOI are required in llms.txt")
                else:
                    language = landing_pages[route]
                    page = Page(payload)
                    links = resolved_links(page, origin + route, "a")
                    if origin + hub(language) not in links or TITLES[language] not in " ".join(page.text):
                        raise ValueError("missing named language-appropriate library link")
                site[route] = True
            except (OSError, ValueError, IncompleteRead, ElementTree.ParseError) as error:
                site[route] = False
                failures.append({"route": route, "issues": [f"{type(error).__name__}: {error}"]})

    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "mode": "local" if args.local_root else "public",
        "origin": origin,
        "canonical_version": "TCA6 v6.20",
        "edition": "1.0",
        "version_doi": BOOK_DOI,
        "concept_doi": CONCEPT_DOI,
        "canonical_count": len(rows),
        "family_count": len(families),
        "appendix_records_per_language": len(appendix["en"]),
        "theorem_pages_expected": len(theorem_pages),
        "theorem_pages_checked": len(theorem_results),
        "theorem_pages_unchecked": len(theorem_pages) - len(theorem_results),
        "pages_passed": dict(passed),
        "exact_comparison_to_local_tree": bool(args.against_tree),
        "input_artifacts": artifacts,
        "github_asset_readback": mirror,
        "site_entrypoints": site,
        "failures": failures,
        "ok": not failures and len(theorem_results) == len(theorem_pages),
    }


def main():
    args = command_line()
    try:
        report = verify(args)
    except (OSError, ValueError, KeyError) as error:
        report = {"ok": False, "failures": [{"issues": [f"{type(error).__name__}: {error}"]}]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in (
        "ok", "theorem_pages_expected", "theorem_pages_checked", "pages_passed", "site_entrypoints"
    ) if key in report}, ensure_ascii=False))
    for failure in report["failures"][:8]:
        print(f"{failure.get('route', 'release inputs')}: {'; '.join(failure['issues'])}", file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
