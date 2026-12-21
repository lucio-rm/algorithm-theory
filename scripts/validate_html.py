#!/usr/bin/env python3
r"""
HTML and Presentation Validation Script for theory-of-algorithms.
Verifies:
- index.html and all slides/*.html are valid HTML with zero unknown/corrupted tags
- Zero duplicate element IDs within any HTML document
- Local references to slides.css, slides.js, href links, and assets exist on disk
- data/timeline.json and data/study-path.json are valid and populated
- No external CDN script/stylesheet dependencies
- Pristine mathematical typography: zero unparsed LaTeX delimiters or raw ^{...}/_{...}
- Interactive quiz card completeness (data-correct="true" and non-empty data-explanation)
- Slide presentation structure and toolbar slide-counter consistency
"""

from collections import Counter
import html.parser
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Preserved FIUBA university coursework directories treated as read-only academic
# archives (contain exported course Jupyter HTML plots and local venv templates).
READONLY_ACADEMIC_ARCHIVES = {"00-0-TDA-FIUBA", "00-1-AYED-FIUBA"}

STANDARD_TAGS = {
    "html", "head", "body", "meta", "title", "link", "style", "script", "noscript",
    "header", "footer", "nav", "main", "section", "article", "aside", "div", "span",
    "h1", "h2", "h3", "h4", "h5", "h6", "p", "br", "hr", "pre", "code", "blockquote",
    "ul", "ol", "li", "dl", "dt", "dd", "table", "thead", "tbody", "tfoot", "tr", "th", "td",
    "caption", "colgroup", "col", "a", "strong", "b", "em", "i", "u", "s", "small",
    "sub", "sup", "mark", "abbr", "cite", "q", "kbd", "samp", "var", "time",
    "button", "input", "select", "option", "optgroup", "textarea", "label", "form",
    "fieldset", "legend", "progress", "meter", "details", "summary", "dialog",
    "figure", "figcaption", "img", "canvas", "iframe", "template",
    "svg", "g", "path", "rect", "circle", "ellipse", "line", "polyline", "polygon",
    "text", "tspan", "textpath", "defs", "marker", "lineargradient", "radialgradient",
    "stop", "filter", "fegaussianblur", "femerge", "femergenode", "fedropshadow",
    "feoffset", "feblend", "fecolormatrix", "clippath", "mask", "pattern", "use",
    "symbol", "desc", "foreignobject", "animate", "animatetransform",
}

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
    (re.compile(r"(?:\^\{[^{}]+\}|_\{[^{}]+\})"), "Unformatted curly-brace superscript/subscript (^{...}/_{...})"),
]


class SimpleTagValidator(html.parser.HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.errors = []
        self.local_assets = []
        self.local_links = []
        self.ids = []
        self.unknown_tags = []

    def handle_starttag(self, tag, attrs):
        tl = tag.lower()
        if tl not in STANDARD_TAGS:
            self.unknown_tags.append((tag, self.getpos()[0]))
        attr_dict = dict(attrs)
        if "id" in attr_dict and attr_dict["id"]:
            self.ids.append(attr_dict["id"])
        if tag == "link" and attr_dict.get("rel") == "stylesheet":
            href = attr_dict.get("href", "")
            if href.startswith(("http://", "https://", "//")):
                self.errors.append(f"External CDN stylesheet forbidden: {href}")
            elif href:
                self.local_assets.append(href)
        elif tag == "script" and "src" in attr_dict:
            src = attr_dict.get("src", "")
            if src.startswith(("http://", "https://", "//")):
                self.errors.append(f"External CDN script forbidden: {src}")
            elif src:
                self.local_assets.append(src)
        elif tag == "a" and "href" in attr_dict:
            href = (attr_dict.get("href") or "").strip()
            if href and not href.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
                self.local_links.append(href)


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
    """Asserts that no raw unparsed LaTeX delimiters or curly-brace ^{}/_{} exist in rendered text outside code blocks."""
    errors = []
    clean_text = re.sub(r"<(pre|code|script|style)\b[^>]*>.*?</\1>", "", content, flags=re.DOTALL | re.IGNORECASE)
    clean_text = re.sub(r"<!--.*?-->", "", clean_text, flags=re.DOTALL)
    # Strip tag markup attributes so only visible text is scanned for curly braces/LaTeX
    vis_text = re.sub(r"<[^>]+>", " ", clean_text)

    for pattern, description in LATEX_PATTERNS:
        matches = list(pattern.finditer(vis_text))
        if matches:
            rel_path = html_file.relative_to(ROOT)
            snippet = vis_text[max(0, matches[0].start() - 15):min(len(vis_text), matches[0].end() + 25)]
            errors.append(
                f"Unparsed math in {rel_path}: found {len(matches)} occurrence(s) of {description}. "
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
    html_files = sorted(ROOT.rglob("*.html"))
    if not html_files:
        errors.append("No HTML files found in repository")

    for html_file in html_files:
        if ".git" in html_file.parts or ".agents" in html_file.parts:
            continue
        rel = html_file.relative_to(ROOT)
        if rel.parts[0] in READONLY_ACADEMIC_ARCHIVES:
            continue
        try:
            content = html_file.read_text(encoding="utf-8")
        except Exception as e:
            errors.append(f"Failed to read {rel}: {e}")
            continue

        parser = SimpleTagValidator(html_file)
        try:
            parser.feed(content)
        except Exception as e:
            errors.append(f"HTML parse error in {rel}: {e}")

        for err in parser.errors:
            errors.append(f"{rel}: {err}")

        for tag, ln in parser.unknown_tags:
            errors.append(f"Unknown/corrupted HTML tag <{tag}> in {rel}:{ln}")

        dups = [k for k, c in Counter(parser.ids).items() if c > 1]
        if dups:
            errors.append(f"Duplicate element IDs in {rel}: {dups[:10]}")

        for asset in parser.local_assets:
            asset_path = (html_file.parent / asset.split("#")[0].split("?")[0]).resolve()
            if not asset_path.exists():
                errors.append(f"Missing local asset in {rel}: {asset} (expected at {asset_path})")

        for link in parser.local_links:
            clean_link = link.split("#")[0].split("?")[0]
            if not clean_link:
                continue
            target = (html_file.parent / clean_link).resolve()
            if not target.exists():
                errors.append(f"Broken relative link in {rel}: {link} (expected at {target})")

        errors.extend(validate_latex_typography(html_file, content))
        errors.extend(validate_quiz_cards(html_file, content))
        errors.extend(validate_slide_structure(html_file, content))

    return errors


def main():
    print("Running HTML and presentation validation...")
    data_errors = validate_data_files()
    html_errors = validate_html_files()
    all_errors = data_errors + html_errors

    print(f"Validation finished. Total errors: {len(all_errors)}")
    if all_errors:
        for err in all_errors[:40]:
            print(f"  [ERROR] {err}")
        if len(all_errors) > 40:
            print(f"  ... ({len(all_errors) - 40} more)")
        return 1
    else:
        print("All HTML and presentation checks passed cleanly!")
        return 0


if __name__ == "__main__":
    sys.exit(main())
