"""
Web Scraper — extracts structured records (rows) from an HTML page into a CSV.

Dependency-free: uses only the Python standard library (urllib + html.parser),
so clients can run it with zero installs.

Features:
    - Row-based extraction: you define a "row" element and the fields inside it.
    - Matches by tag + class.
    - Writes clean CSV output.
    - Handles pages that need a custom User-Agent.

Usage:
    python scraper.py --url https://example.com/products --row "div.item" \
        --fields name=h3.product-title price=p.price,img=img.src --output products.csv

To run it offline against a local file:
    python scraper.py --url sample.html --row "div.item" \
        --fields name=h3.product-title price=span.price --output products.csv

IMPORTANT: Only scrape sites you are allowed to scrape. Check the site's
robots.txt and Terms of Service first, and be polite (rate-limit requests).
"""

import argparse
import csv
import os
import ssl
import sys
import urllib.request
from html.parser import HTMLParser


class HTMLScraper(HTMLParser):
    VOID_ELEMENTS = {
        "area", "base", "br", "col", "embed", "hr", "img",
        "input", "link", "meta", "source", "track", "wbr",
    }

    def __init__(self, row, fields):
        super().__init__(convert_charrefs=True)
        self.row = row
        self.fields = fields
        self.items = []
        self._stack = []
        self._capture = None
        self._buf = []
        self._row_depth = 0

    @staticmethod
    def _classes(attrs):
        return set(attrs.get("class", "").split())

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        classes = self._classes(attrs_dict)
        is_void = tag in self.VOID_ELEMENTS

        if self._stack:
            if not is_void:
                self._row_depth += 1
            if self._capture is None:
                for f in self.fields:
                    if tag == f["tag"] and (
                        not f.get("class") or f["class"] in classes
                    ):
                        if f.get("attr"):
                            value = attrs_dict.get(f["attr"], "")
                            item = self._stack[-1]
                            item[f["name"]] = value
                        else:
                            self._capture = [f["name"], 0]
                            self._buf = []
                        break
            if self._capture and not is_void:
                self._capture[1] += 1

        if tag == self.row["tag"] and (
            not self.row.get("class") or self.row["class"] in classes
        ):
            self._stack.append({})
            self._row_depth = 0
            self._capture = None

    def handle_endtag(self, tag):
        if self._capture:
            self._capture[1] -= 1
            if self._capture[1] == 0:
                item = self._stack[-1] if self._stack else None
                if item is not None:
                    item[self._capture[0]] = " ".join(
                        "".join(self._buf).split()
                    )
                self._capture = None
        if self._stack:
            if tag == self.row["tag"] and self._row_depth == 0:
                self.items.append(self._stack.pop())
            else:
                self._row_depth -= 1

    def handle_data(self, data):
        if self._capture:
            self._buf.append(data)


def fetch(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "PortfolioScraper/1.0 (educational demo)"},
    )
    context = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=context) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_field(field: str):
    """Convert 'name=h3.product-title' or 'img=img.src' into a spec dict."""
    name, _, selector = field.partition("=")
    tag, dot, class_ = selector.partition(".")
    spec = {"name": name.strip(), "tag": tag.strip()}
    if dot:
        spec["class"] = class_.strip()
    if tag.strip() == "img":
        spec["attr"] = "src"
    return spec


def main():
    parser = argparse.ArgumentParser(description="Extract records from HTML into CSV.")
    parser.add_argument("--url", required=True, help="Page URL or local .html file")
    parser.add_argument("--row", required=True, help="Row element, e.g. div.item")
    parser.add_argument("--fields", nargs="+", required=True,
                        help="Fields, e.g. name=h3.title price=span.price img=img.src")
    parser.add_argument("--output", default="output.csv", help="Output CSV path")
    args = parser.parse_args()

    html = fetch(args.url) if args.url.startswith(("http://", "https://")) \
        else open(args.url, encoding="utf-8").read()

    row_tag, _, row_class = args.row.partition(".")
    row_spec = {"tag": row_tag.strip()}
    if row_class:
        row_spec["class"] = row_class.strip()

    scraper = HTMLScraper(row_spec, [parse_field(f) for f in args.fields])
    scraper.feed(html)

    if not scraper.items:
        print("No matching rows found. Check the --row and --fields selectors.")
        sys.exit(1)

    headers = [f.split("=")[0].strip() for f in args.fields]
    with open(args.output, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=headers, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(scraper.items)

    print(f"Extracted {len(scraper.items)} record(s) -> {args.output}")


if __name__ == "__main__":
    main()
