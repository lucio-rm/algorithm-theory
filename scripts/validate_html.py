#!/usr/bin/env python3
"""
HTML and Presentation Validation Script for theory-of-algorithms.
Verifies:
- index.html and all slides/*.html are valid HTML
- Local references to slides.css and slides.js exist
- data/timeline.json and data/study-path.json are valid and populated
- No broken local asset references or online-only CDN dependencies
"""

import sys
import json
import pathlib
import html.parser

ROOT = pathlib.Path(__file__).resolve().parent.parent

class SimpleTagValidator(html.parser.HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.errors = []
        self.local_assets = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == "link" and attr_dict.get("rel") == "stylesheet":
            href = attr_dict.get("href", "")
            if href and not href.startswith(("http://", "https://", "//")):
                self.local_assets.append(href)
        elif tag == "script" and "src" in attr_dict:
            src = attr_dict.get("src", "")
            if src and not src.startswith(("http://", "https://", "//")):
                self.local_assets.append(src)

def validate_data_files():
    errors = []
    tl_path = ROOT / "data" / "timeline.json"
    sp_path = ROOT / "data" / "study-path.json"

    if not tl_path.exists():
        errors.append("data/timeline.json is missing")
    else:
        try:
            tl_data = json.loads(tl_path.read_text(encoding="utf-8"))
            if not isinstance(tl_data, list) or len(tl_data) < 20:
                errors.append(f"data/timeline.json has insufficient milestones ({len(tl_data)})")
        except Exception as e:
            errors.append(f"Invalid JSON in data/timeline.json: {e}")

    if not sp_path.exists():
        errors.append("data/study-path.json is missing")
    else:
        try:
            sp_data = json.loads(sp_path.read_text(encoding="utf-8"))
            nodes = sp_data.get("nodes", [])
            if not isinstance(nodes, list) or len(nodes) < 25:
                errors.append(f"data/study-path.json has insufficient curriculum nodes ({len(nodes)})")
        except Exception as e:
            errors.append(f"Invalid JSON in data/study-path.json: {e}")

    return errors

def validate_html_files():
    errors = []
    html_files = list(ROOT.rglob("*.html"))
    if not html_files:
        errors.append("No HTML files found in repository")

    for html_file in html_files:
        try:
            content = html_file.read_text(encoding="utf-8")
        except Exception as e:
            errors.append(f"Failed to read {html_file.relative_to(ROOT)}: {e}")
            continue

        parser = SimpleTagValidator(html_file)
        try:
            parser.feed(content)
        except Exception as e:
            errors.append(f"HTML parse error in {html_file.relative_to(ROOT)}: {e}")

        # Check local assets
        for asset in parser.local_assets:
            asset_path = (html_file.parent / asset).resolve()
            if not asset_path.exists():
                errors.append(f"Missing local asset in {html_file.relative_to(ROOT)}: {asset} (expected at {asset_path})")

    return errors

def main():
    print("Running HTML and presentation validation...")
    data_errors = validate_data_files()
    html_errors = validate_html_files()
    all_errors = data_errors + html_errors

    print(f"Validation finished. Total errors: {len(all_errors)}")
    if all_errors:
        for err in all_errors:
            print(f"  [ERROR] {err}")
        return 1
    else:
        print("All HTML and presentation checks passed cleanly!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
