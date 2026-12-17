"""Generate the sitemap from published pages, never drafts or test fixtures."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
from xml.sax.saxutils import escape

from tools.guide_status import withdrawn_urls

BASE_URL = "https://jaketroubleshoots.com"
ROOT = Path(__file__).resolve().parent
CONTENT_DIRECTORIES = ("guides", "preventive-maintenance", "biomed-basics", "directory")
CANONICAL_OVERRIDES = {
    "ge-mac-vu360-leads-noisy-ecg.html": f"{BASE_URL}/guides/ge-mac-vu360-leads-noisy.html",
}
HUB_TYPES = ("asset", "manufacturer", "model")
SITEMAP_EXCLUDED_PATHS = frozenset({
    "ge-mac-vu360-leads-noisy-ecg.html",
    *(f"hub-{kind}.html" for kind in HUB_TYPES),
})


def _filesystem_path(path: Path) -> Path:
    """Return a Windows extended-length path when the checkout path requires it."""
    resolved = path.resolve()
    value = str(resolved)
    if os.name == "nt" and not value.startswith("\\\\?\\"):
        return Path("\\\\?\\" + value)
    return resolved


def _flat_html_files(directory: Path) -> list[Path]:
    """List direct HTML children without dropping valid long Windows paths."""
    try:
        with os.scandir(_filesystem_path(directory)) as entries:
            return [
                directory / entry.name
                for entry in entries
                if entry.name.lower().endswith(".html")
                and not entry.name.startswith(".")
                and entry.is_file()
            ]
    except FileNotFoundError:
        return []


def production_html_files(root: Path = ROOT) -> list[Path]:
    """The deployed site uses flat root pages and four flat content libraries.

    Keep this explicit: recursive discovery can publish temporary transaction
    output, review reports, incoming drafts, or fixtures in a public sitemap.
    Add a directory here when intentionally introducing a new public library.
    """
    pages = _flat_html_files(root)
    for directory in CONTENT_DIRECTORIES:
        pages.extend(_flat_html_files(root / directory))
    return sorted(pages)


def hub_urls(root: Path = ROOT) -> list[str]:
    """Use only published, exact catalog URLs for query-driven hub pages."""
    urls = []
    for kind in HUB_TYPES:
        catalog = root / "data" / f"hub-{kind}.json"
        template = root / f"hub-{kind}.html"
        if not catalog.is_file():
            if template.is_file():
                raise ValueError(f"Hub inventory missing for {template}")
            continue
        if not template.is_file():
            raise ValueError(f"Hub template missing for {catalog}")
        records = json.loads(catalog.read_text(encoding="utf-8"))
        if not isinstance(records, list):
            raise ValueError(f"Invalid hub inventory: {catalog}")
        seen = set()
        for record in records:
            if not isinstance(record, dict):
                raise ValueError(f"Invalid {kind} hub record: {record!r}")
            if not record.get("flags", {}).get("exists"):
                continue
            slug = record.get("slug")
            if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                raise ValueError(f"Invalid {kind} hub slug: {slug!r}")
            expected = f"hub-{kind}.html?slug={slug}"
            if slug in seen or record.get("url") != expected:
                raise ValueError(f"Duplicate or incorrect {kind} hub URL: {expected}")
            seen.add(slug)
            urls.append(f"{BASE_URL}/{expected}")
    return urls


def sitemap_urls(root: Path = ROOT) -> list[str]:
    urls = []
    withdrawn = withdrawn_urls(root)
    for path in production_html_files(root):
        relative = path.relative_to(root).as_posix()
        if relative in SITEMAP_EXCLUDED_PATHS or relative in withdrawn:
            continue
        urls.append(CANONICAL_OVERRIDES.get(relative, f"{BASE_URL}/" if relative == "index.html" else f"{BASE_URL}/{relative}"))
    urls.extend(hub_urls(root))
    return sorted(urls, key=lambda url: (url != f"{BASE_URL}/", url))


def render_sitemap(root: Path = ROOT) -> str:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in sitemap_urls(root):
        lines.extend(("<url>", f"<loc>{escape(url)}</loc>", "</url>"))
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    (root / "sitemap.xml").write_text(render_sitemap(root), encoding="utf-8")
    print(f"Sitemap generated with {len(sitemap_urls(root))} URLs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
