"""Check the site sources and the rendered RSS feed. Exit code 1 on any failure.

Usage:
    python3 check_site.py                # after `quarto render`: sources + feed
    python3 check_site.py --source-only  # before rendering: sources only
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "_site"
FEED = SITE / "blog" / "index.xml"
SOURCE_GLOBS = ["*.qmd", "*.yml", "blog/**/*.qmd", "blog/**/*.yml", "projects/**/*.qmd"]
IMAGE_MD = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
IMAGE_YAML = re.compile(r"^image:\s*(\S+)\s*$", re.MULTILINE)


def site_url() -> str:
    match = re.search(r"^\s*site-url:\s*(\S+)", (ROOT / "_quarto.yml").read_text(), re.MULTILINE)
    if not match:
        sys.exit("FAIL: site-url missing from _quarto.yml (the RSS feed needs it)")
    return match.group(1).rstrip("/")


def source_files():
    seen = set()
    for pattern in SOURCE_GLOBS:
        for path in ROOT.glob(pattern):
            if path not in seen and "_site" not in path.parts:
                seen.add(path)
                yield path


def check_sources(errors):
    for path in source_files():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for n, line in enumerate(text.splitlines(), 1):
            if "TODO" in line:
                errors.append(f"{rel}:{n}: placeholder left: {line.strip()}")
        for ref in IMAGE_MD.findall(text) + IMAGE_YAML.findall(text):
            if ref.startswith(("http://", "https://")):
                continue
            if not (path.parent / ref).exists():
                errors.append(f"{rel}: image not found: {ref}")


def check_feed(errors, base):
    if not FEED.exists():
        errors.append(f"feed not found at {FEED.relative_to(ROOT)}; run `quarto render` first")
        return
    try:
        channel = ET.parse(FEED).getroot().find("channel")
    except ET.ParseError as exc:
        errors.append(f"feed is not valid XML: {exc}")
        return
    if channel is None:
        errors.append("feed has no <channel> element")
        return
    if not (channel.findtext("link") or "").startswith(base):
        errors.append(f"feed channel link does not start with {base}")
    items = channel.findall("item")
    if not items:
        errors.append("feed has no items; publish at least one non-draft post")
    for item in items:
        title = item.findtext("title") or "(no title)"
        link = item.findtext("link") or ""
        try:
            parsedate_to_datetime(item.findtext("pubDate") or "")
        except (TypeError, ValueError):
            errors.append(f"feed item '{title}': missing or invalid pubDate")
        if not link.startswith(base + "/"):
            errors.append(f"feed item '{title}': link {link!r} is not under {base}")
            continue
        target = SITE / link[len(base) + 1:]
        if link.endswith("/"):
            target = target / "index.html"
        if not target.exists():
            errors.append(f"feed item '{title}': {link} has no page in _site")
    print(f"feed: {len(items)} item(s) in {FEED.relative_to(ROOT)}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-only", action="store_true", help="skip the rendered-feed checks")
    args = parser.parse_args()

    errors = []
    base = site_url()
    check_sources(errors)
    if not args.source_only:
        check_feed(errors, base)

    for error in errors:
        print("FAIL:", error)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
