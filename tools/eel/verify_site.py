"""Check the built MkDocs site against the published EEL catalog. Run from repository root."""

import argparse
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

BASE = "https://pyextrusion.com/"
LIC = "https://creativecommons.org/licenses/by/4.0/"
# Independent acceptance criteria: display equations and figures per translation.
ARTICLES = {"GEO-01": (4, 2), "GEO-02": (14, 1)}
HOMES = {"en": "engineering-library/", "es": "engineering-library/es/"}


def path_for(article, lang):
    return f"engineering-library/{article.lower()}-{lang}/" if article else HOMES[lang]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.images = []
        self.math = 0
        self.html_lang = None
        self.canonical = None
        self.alternates = {}
        self.licence = False
        self.robots = []
        self.nav_depth = 0
        self.nav_hrefs = []
        self.schema = None
        self.in_json = False
        self.active = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script":
            self.in_json = a.get("type") == "application/ld+json"
        if tag == "a" and a.get("aria-current") == "page":
            self.active.append(a.get("href"))
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canonical = a.get("href")
            elif a.get("rel") == "alternate" and a.get("hreflang"):
                self.alternates[a["hreflang"]] = a.get("href")
            elif a.get("rel") == "license" and a.get("href") == LIC:
                self.licence = True
        elif tag == "meta" and a.get("name") == "robots":
            self.robots.append(a.get("content", ""))
        elif tag == "div" and "arithmatex" in a.get("class", "").split():
            self.math += 1
        elif tag == "img":
            self.images.append(a.get("src", ""))
        elif tag == "nav":
            self.nav_depth += 1
        elif tag == "a" and "href" in a:
            self.links.append(a["href"])
            if self.nav_depth:
                self.nav_hrefs.append(a["href"])

    def handle_data(self, data):
        if self.in_json:
            obj = json.loads(data)
            if isinstance(obj, dict) and obj.get("@type") == "TechArticle":
                self.schema = obj

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_json = False
        if tag == "nav":
            self.nav_depth = max(0, self.nav_depth - 1)


def target(href, path, site):
    u = urlparse("/" + href[len(BASE) :] if href.startswith(BASE) else href)
    if u.scheme or u.netloc or not u.path:
        return None
    loc = (
        site / unquote(u.path.lstrip("/"))
        if u.path.startswith("/")
        else path.parent / unquote(u.path)
    )
    loc = loc.resolve()
    return loc / "index.html" if loc.is_dir() else loc


def check_page(site, article, lang, urls, search, release):
    rel = path_for(article, lang)
    f = site / rel / "index.html"
    page = Page(f)
    assert page.html_lang == lang and page.canonical == BASE + rel, rel
    alternates = {key: BASE + path_for(article, key) for key in HOMES}
    alternates["x-default"] = alternates["en"]
    assert page.alternates == alternates, (rel, page.alternates)
    assert any("noindex" in r for r in page.robots) != release, (rel, "preview")
    assert BASE + rel in urls and rel in search, (rel, "sitemap or search")

    def local(href):
        return target(href, f, site)

    links = {local(href) for href in page.links}
    for href in page.links + page.images:
        dst = local(href)
        assert dst is None or dst.is_file(), (rel, "broken target", href)
        # Match article IDs in EEL routes, PDFs and figures, including absolute URLs.
        route = urlparse(href).path
        if not urlparse(href).netloc or href.startswith(BASE):
            for identifier in re.findall(r"(?:^|/)([a-z]{3}-\d{2,})(?=[-/ .]|$)", route, re.I):
                assert identifier.upper() in ARTICLES, (rel, "unpublished article", href)
    for other in HOMES:
        if other != lang:
            assert site / path_for(article, other) / "index.html" in links, (rel, "switch")
    nav = [local(href) for href in page.nav_hrefs]
    positions = [nav.index(site / path_for(key, lang) / "index.html") for key in ARTICLES]
    assert positions == sorted(positions), (rel, "menu order")
    if not article:
        for key in ARTICLES:
            assert site / f"engineering-library/pdf/{key}-{lang.upper()}.pdf" in links, (rel, key)
        return
    assert {local(href) for href in page.active} == {f}, (rel, "active page")
    equations, figures = ARTICLES[article]
    assert page.math == equations, (rel, "display equations", page.math)
    stem = f"{article}-{lang.upper()}"
    images = [local(src) for src in page.images if "/assets/" in src and "-fig" in src]
    expected = [
        site / f"engineering-library/assets/{stem}-fig{i}.png" for i in range(1, figures + 1)
    ]
    assert images == expected and set(expected) <= links, (rel, images)
    pdf = site / f"engineering-library/pdf/{stem}.pdf"
    assert pdf in links and pdf.read_bytes().startswith(b"%PDF-"), (rel, "PDF")
    data = page.schema
    assert data and data["identifier"] == article and data["inLanguage"] == lang, rel
    assert data["url"] == page.canonical and data["license"] == LIC and page.licence, rel
    assert data["author"]["name"] == "Enrique Calvo Ordonez", rel
    assert "https://orcid.org/0009-0003-8673-1831" in data["author"]["sameAs"], rel


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("site"))
    parser.add_argument("--release", action="store_true", help="Require indexable pages")
    args = parser.parse_args()
    site = args.site.resolve()
    sitemap = ET.parse(site / "sitemap.xml")
    urls = {x.text for x in sitemap.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
    index = json.loads((site / "search/search_index.json").read_text(encoding="utf-8"))
    search = {e["location"].split("#")[0] for e in index["docs"]}
    expected = set()
    for lang in HOMES:
        for key in [None, *ARTICLES]:
            expected.add(site / path_for(key, lang) / "index.html")
            check_page(site, key, lang, urls, search, args.release)
            print(lang, key or "overview", "OK")
    actual = set((site / "engineering-library").rglob("*.html"))
    assert actual == expected, actual ^ expected


if __name__ == "__main__":
    main()
