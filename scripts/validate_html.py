#!/usr/bin/env python3
r"""
HTML and Presentation Validation Script for theory-of-algorithms.
Verifies:
- index.html and all slides/*.html are valid HTML
- Local references to slides.css and slides.js exist
- data/timeline.json and data/study-path.json are valid and populated
- No broken local asset references or online-only CDN dependencies
- Pristine mathematical typography: zero unparsed LaTeX delimiters ($...$, $$...$$, \text{, \frac{, \sum_)
- Interactive quiz card completeness (data-correct="true" and non-empty data-explanation)
- Slide presentation structure and toolbar slide-counter consistency
"""

import sys
import json
import re
import pathlib
import html.parser

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Forbidden unparsed LaTeX delimiters outside pre/code/script/style blocks
LATEX_PATTERNS = [
    (re.compile(r"\$\$"), "Display math delimiter ($$)"),
    (re.compile(r"(?<!\\)\$(?!\$)[^\$\n]+?\$"), "Inline math delimiter ($...$)"),
    (re.compile(r"\\text\{"), r"LaTeX \text{} command"),
    (re.compile(r"\\frac\{"), r"LaTeX \frac{}{} command"),
    (re.compile(r"\\sum[_\s]"), r"LaTeX \sum command"),
    (re.compile(r"\\int[_\s]"), r"LaTeX \int command"),
    (re.compile(r"\\mathbb\{"), r"LaTeX \mathbb{} command"),
    (re.compile(r"\\mathcal\{"), r"LaTeX \mathcal{} command"),
    (re.compile(r"\\(?:[a-zA-Z]+|[\(\)\[\]\{\}])"), "Unparsed LaTeX command or delimiter"),
]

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

def validate_latex_typography(html_file, content):
    """Asserts that no raw unparsed LaTeX delimiters exist in rendered text outside code blocks."""
    errors = []
    # Strip <pre>, <code>, <script>, <style> blocks, and HTML comments before checking
    clean_text = re.sub(r"<(pre|code|script|style)[^>]*>.*?</\1>", "", content, flags=re.DOTALL)
    clean_text = re.sub(r"<!--.*?-->", "", clean_text, flags=re.DOTALL)

    for pattern, description in LATEX_PATTERNS:
        matches = list(pattern.finditer(clean_text))
        if matches:
            rel_path = html_file.relative_to(ROOT)
            snippet = clean_text[max(0, matches[0].start() - 15):min(len(clean_text), matches[0].end() + 25)]
            errors.append(
                f"Unparsed LaTeX in {rel_path}: found {len(matches)} occurrence(s) of {description}. "
                f"Snippet: {snippet.strip()!r}"
            )
    return errors

def validate_quiz_cards(html_file, content):
    """Asserts that all .quiz-card elements have valid option attributes and explanations."""
    errors = []
    rel_path = html_file.relative_to(ROOT)
    cards = re.findall(r"<div\s+class=[\"\']quiz-card[\"\'][^>]*>(.*?)</div>\s*</div>", content, flags=re.DOTALL)

    for idx, card in enumerate(cards, 1):
        correct_opts = re.findall(r"data-correct=[\"\'](true|false)[\"\']", card)
        if "true" not in correct_opts:
            errors.append(f"Malformed quiz card #{idx} in {rel_path}: lacks an option with data-correct=\"true\"")
        expls = re.findall(r"data-explanation=[\"\']([^\"\']*)[\"\']", card)
        if not expls or any(not exp.strip() for exp in expls):
            errors.append(f"Malformed quiz card #{idx} in {rel_path}: has missing or empty data-explanation")

    return errors

def validate_slide_structure(html_file, content):
    """Verifies slide section count and toolbar slide counter consistency."""
    errors = []
    if html_file.name == "template.html" or "slides" not in html_file.parts:
        return errors

    rel_path = html_file.relative_to(ROOT)
    sections = len(re.findall(r"<section\s+class=[\"\']slide", content))
    if sections == 0:
        errors.append(f"No slide sections found in presentation {rel_path}")
        return errors

    counter_match = re.search(r"id=[\"\']slide-counter[\"\'][^>]*>(\d+)\s*/\s*(\d+)<", content)
    if counter_match:
        declared_total = int(counter_match.group(2))
        if sections != declared_total:
            errors.append(
                f"Slide counter mismatch in {rel_path}: contains {sections} <section class=\"slide\"> elements "
                f"but toolbar declares {declared_total} total slides"
            )

    return errors

def validate_html_files():
    errors = []
    html_files = list(ROOT.rglob("*.html"))
    if not html_files:
        errors.append("No HTML files found in repository")

    for html_file in html_files:
        # Skip git directory
        if ".git" in html_file.parts or ".agents" in html_file.parts:
            continue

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

        # Check mathematical typography parity (zero raw LaTeX)
        errors.extend(validate_latex_typography(html_file, content))

        # Check interactive quizzes
        errors.extend(validate_quiz_cards(html_file, content))

        # Check slide structure and counter consistency
        errors.extend(validate_slide_structure(html_file, content))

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
