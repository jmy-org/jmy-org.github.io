"""Check the static directory's publishing and navigation contracts."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
import json
import struct
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = "https://jmy-org.github.io/"
EXPECTED_MEMBERS = {
    "juyoung": "https://juyoungwang.pages.dev/",
    "hankyeol": "https://keenranger.github.io/",
    "kimmj8409": "https://www.linkedin.com/in/kimmj8409",
    "jihun": "https://jihunahn.com/",
    "donghyun": "https://donghyunlee.me/",
}
EXPECTED_ENTRIES = {
    "juyoung-wang": "Juyoung Wang",
    "hankyeol-kyung": "Hankyeol Kyung",
    "kimmj8409": "kimmj8409",
    "jihun-ahn": "Jihun Ahn",
    "donghyun-lee": "Donghyun Lee",
}


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.scripts = []
        self.in_script = False

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag == "script":
            self.in_script = True
            self.scripts.append("")

    def handle_data(self, data):
        if self.in_script:
            self.scripts[-1] += data

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False


def check():
    document = Document()
    document.feed((ROOT / "index.html").read_text())
    elements = document.elements
    ids = [attrs["id"] for _, attrs in elements if "id" in attrs]
    assert len(ids) == len(set(ids)), "Duplicate IDs"
    assert any(tag == "html" and attrs.get("lang") == "en" for tag, attrs in elements)
    assert sum(tag == "h1" for tag, _ in elements) == 1, "One page heading is required"
    scripts = [attrs for tag, attrs in elements if tag == "script"]
    assert scripts == [{"type": "application/ld+json"}], "Only inert JSON-LD is allowed"
    structured = json.loads(document.scripts[0])
    assert structured == {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "JMY Member Directory",
        "url": CANONICAL,
        "numberOfItems": len(EXPECTED_ENTRIES),
        "itemListElement": [
            {"@type": "ListItem", "position": position, "name": name, "url": CANONICAL + "#" + fragment}
            for position, (fragment, name) in enumerate(EXPECTED_ENTRIES.items(), 1)
        ],
    }, "Structured data must match the five public entries without invented credentials"
    entries = [attrs.get("id") for tag, attrs in elements if tag == "article" and attrs.get("class") == "member"]
    assert entries == list(EXPECTED_ENTRIES), "Keep permanent member fragments and supplied order"
    permalinks = [attrs.get("href") for tag, attrs in elements if tag == "a" and attrs.get("class") == "permalink"]
    assert permalinks == ["#" + fragment for fragment in EXPECTED_ENTRIES], "Expose each permanent link"
    members = {}
    for tag, attrs in elements:
        assert not any(key.startswith("on") for key in attrs), "No executable event handlers"
        for reference in attrs.get("aria-labelledby", "").split():
            assert reference in ids, f"Missing accessible label: {reference}"
        if tag == "img":
            assert "alt" in attrs, "Every image needs an alt attribute"
            assert "width" in attrs and "height" in attrs, "Reserve image space"
        for attr in ("src", "href"):
            value = attrs.get(attr)
            if value is None:
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc:
                assert url.scheme == "https", f"Non-HTTPS destination: {value}"
            elif url.path:
                path = (ROOT / unquote(url.path)).resolve()
                assert path.is_relative_to(ROOT), f"Asset leaves site root: {value}"
                assert path.exists(), f"Missing local destination: {value}"
            if not url.path and url.fragment:
                assert url.fragment in ids, f"Broken fragment: {value}"
            if "data-member" in attrs:
                key = attrs["data-member"]
                assert tag == "a", "Member navigation must be a native link"
                assert attrs.get("aria-label"), "Domain links need member-specific accessible names"
                assert key not in members, f"Duplicate member: {key}"
                assert parse_qs(url.query).get("utm_source") == ["jmy-org"]
                assert not any(k.startswith("utm_") and k != "utm_source" for k in parse_qs(url.query))
                members[key] = url._replace(query="", fragment="").geturl()
            else:
                assert "utm_" not in url.query, f"Unexpected tracking: {value}"
    assert members == EXPECTED_MEMBERS, f"Member destination mismatch: {members}"
    metadata = {attrs.get("name", attrs.get("property")): attrs.get("content") for tag, attrs in elements if tag == "meta"}
    for key in ("description", "viewport", "og:title", "og:description", "og:image", "og:image:alt", "twitter:card", "twitter:image", "twitter:image:alt"):
        assert metadata.get(key), f"Missing metadata: {key}"
    canonical = [attrs["href"] for tag, attrs in elements if tag == "link" and attrs.get("rel") == "canonical"]
    assert canonical == [CANONICAL] and metadata["og:url"] == CANONICAL
    assert metadata["og:locale"] == "en_US"
    assert metadata["og:title"] == metadata["twitter:title"] == "JMY Member Directory"
    assert metadata["og:image"] == metadata["twitter:image"] == CANONICAL + "assets/share.png"
    for svg in (ROOT / "assets").glob("*.svg"):
        ET.parse(svg)
    sitemap = ET.parse(ROOT / "sitemap.xml")
    assert sitemap.find(".//{*}loc").text == CANONICAL
    assert CANONICAL + "sitemap.xml" in (ROOT / "robots.txt").read_text()
    png = (ROOT / "assets/share.png").read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", png[16:24]) == (1200, 630), "Sharing image must be 1200x630"
    assert (ROOT / ".nojekyll").exists()
    print("PASS: five native member links, permanent fragments, JSON-LD, UTM scope, labels, assets, metadata and sitemap")


if __name__ == "__main__":
    check()
