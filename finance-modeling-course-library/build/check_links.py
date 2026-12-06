#!/usr/bin/env python3
"""Check internal links in the built site (href/src targets and #anchors).

Run: python3 build/check_links.py        (exit code 1 if anything is broken)
External http(s) links, mailto: and javascript: are skipped.
Links that leave this report folder (e.g. ../index.html of the Reports Lab) are
checked against the repo root.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
ids_cache = {}


def ids_of(p):
    if p not in ids_cache:
        t = p.read_text(encoding="utf-8", errors="ignore")
        ids_cache[p] = set(re.findall(r'\bid="([^"]+)"', t))
    return ids_cache[p]


def main():
    broken, checked = [], 0
    for page in sorted(ROOT.rglob("*.html")):
        text = page.read_text(encoding="utf-8", errors="ignore")
        text = re.sub(r"<script\b[^>]*>.*?</script>", "", text, flags=re.S)  # skip inline JS
        for attr, url in re.findall(r'\b(href|src)="([^"]*)"', text):
            if not url or url.startswith(("http://", "https://", "mailto:", "javascript:", "data:", "//")):
                continue
            checked += 1
            u = urlparse(url)
            target = page if not u.path else (page.parent / unquote(u.path)).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                broken.append((str(page.relative_to(REPO)), url, "missing file"))
                continue
            if u.fragment and target.suffix == ".html":
                if u.fragment not in ids_of(target):
                    broken.append((str(page.relative_to(REPO)), url, "missing anchor"))
    print(f"checked {checked} internal links; broken {len(broken)}")
    for b in broken[:200]:
        print("  BROKEN", *b)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
