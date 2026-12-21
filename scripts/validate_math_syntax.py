#!/usr/bin/env python3
"""
Context-Aware Mathematical Syntax & Formula Integrity Validator
(`scripts/validate_math_syntax.py`)

Scans Markdown (.md), HTML (slides/**/*.html, index.html), and JSON (data/*.json,
contacts/*.json) files across the repository while respecting:
  - Fenced code blocks (``` / ~~~) and inline code spans (`...`) in Markdown
  - <script>, <style>, <pre>, <code>, HTML comments, and <svg> in HTML
  - Intentional non-math $ characters (e.g., BWT/Suffix-Tree end-of-string sentinel '$',
    currency, and verbatim historical prompt records in history/0001..0020)

Exits 0 iff ZERO unresolved CRITICAL or MAJOR mathematical syntax defects exist.
"""

from __future__ import annotations

import argparse
import glob
import html.parser
import json
import pathlib
import re
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Preserved FIUBA university coursework directories treated as read-only academic
# archives. Their public catalogue READMEs remain audited for Markdown/math syntax.
READONLY_ACADEMIC_ARCHIVES = {"00-0-TDA-FIUBA", "00-1-AYED-FIUBA"}
ARCHIVE_PUBLIC_READMES = {"00-0-TDA-FIUBA/README.md", "00-1-AYED-FIUBA/README.md"}

STANDARD_HTML_SVG_TAGS = {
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

LATEX_CMD_OUTSIDE_RE = re.compile(
    r"\\(frac|mathbb|mathcal|mathrm|mathbf|operatorname|Theta|Omega|Lambda|Delta|Sigma|Phi|Psi|Gamma|"
    r"alpha|beta|gamma|delta|epsilon|varepsilon|lambda|mu|pi|sigma|tau|phi|chi|psi|omega|"
    r"ge|le|geq|leq|neq|ne|in|notin|subseteq|subset|subsetneq|cup|cap|setminus|forall|exists|"
    r"sum|prod|int|infty|sqrt|cdot|times|oplus|otimes|to|rightarrow|leftarrow|iff|implies|"
    r"Rightarrow|Leftarrow|mapsto|approx|equiv|binom|lfloor|rfloor|lceil|rceil|langle|rangle)\b"
)

HTML_RAW_LATEX_RE = re.compile(
    r"(\$\$|\\(?:frac|mathbb|mathcal|mathrm|mathbf|text|sum|prod|int|sqrt|le|leq|ge|geq|neq|in|notin|"
    r"subseteq|cup|cap|forall|exists|Theta|Omega|alpha|beta|gamma|delta|epsilon|varepsilon|lambda|"
    r"mu|sigma|tau|phi|omega|to|rightarrow|iff|implies)\b|\\\(|\\\)|\\\[|\\\])"
)

HTML_BRACE_SUBSUP_RE = re.compile(r"(?:\^|_)\{(?:[^{}]|\{[^{}]*\})+\}")


class HTMLTagScanner(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.unknown_tags: list[tuple[str, int]] = []
        self.attr_issues: list[tuple[str, int, str]] = []
        self.ids: list[tuple[str, int]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        if tag.lower() not in STANDARD_HTML_SVG_TAGS:
            self.unknown_tags.append((tag, line))
        for k, v in attrs:
            if not v:
                continue
            if k == "id":
                self.ids.append((v, line))
            if k in ("data-explanation", "title", "aria-label"):
                if HTML_BRACE_SUBSUP_RE.search(v) or HTML_RAW_LATEX_RE.search(v):
                    self.attr_issues.append((k, line, v[:90]))


def check_env_stack(body: str) -> str | None:
    tokens = list(re.finditer(r"\\(begin|end)\{([^}]+)\}", body))
    stack: list[str] = []
    for m in tokens:
        kind, env = m.group(1), m.group(2)
        if kind == "begin":
            stack.append(env)
        else:
            if not stack or stack[-1] != env:
                return f"Unmatched \\end{{{env}}} (stack={stack})"
            stack.pop()
    if stack:
        return f"Unclosed \\begin{{{stack[-1]}}}"
    return None


def audit_markdown() -> list[dict]:
    issues: list[dict] = []
    md_files = sorted(
        p for p in ROOT.rglob("*.md")
        if ".git" not in p.parts
        and ".agents" not in p.parts
        and (
            p.relative_to(ROOT).parts[0] not in READONLY_ACADEMIC_ARCHIVES
            or p.relative_to(ROOT).as_posix() in ARCHIVE_PUBLIC_READMES
        )
    )

    for mf in md_files:
        rel = str(mf.relative_to(ROOT))
        is_historical = rel.startswith("history/") and not rel.startswith("history/0021-")
        text = mf.read_text(encoding="utf-8")

        # 1. Display math blocks $$...$$ outside code fences
        no_fence = re.sub(r"(?m)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[^\n]*$", "", text, flags=re.S)
        no_code = re.sub(r"(`+)([^`]*?)\1", " CODE ", no_fence)
        for m in re.finditer(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", no_code, flags=re.S):
            body = m.group(1)
            ln = text[:m.start()].count("\n") + 1
            env_err = check_env_stack(body)
            if env_err:
                issues.append({
                    "file": rel, "line": ln, "type": "DISPLAY_ENV_MISMATCH",
                    "severity": "MAJOR", "detail": env_err,
                })
            clean_b = body.replace(r"\{", "").replace(r"\}", "")
            if clean_b.count("{") != clean_b.count("}"):
                issues.append({
                    "file": rel, "line": ln, "type": "DISPLAY_UNBALANCED_BRACES",
                    "severity": "MAJOR", "detail": body.strip()[:80],
                })

        # 2. Line-by-line inline math checks
        lines = text.splitlines()
        in_fence = False
        fence_mk = ""
        in_disp = False
        disp_start = 0

        for idx, line in enumerate(lines, 1):
            st = line.lstrip()
            mf_m = re.match(r"^(`{3,}|~{3,})", st)
            if mf_m:
                mk = mf_m.group(1)
                if not in_fence:
                    in_fence, fence_mk = True, mk[0] * len(mk)
                elif st.startswith(fence_mk):
                    in_fence, fence_mk = False, ""
                continue
            if in_fence:
                continue

            nc = re.sub(r"(`+)([^`]*?)\1", " CODE ", line)
            dd_count = len(re.findall(r"(?<!\\)\$\$", nc))
            if dd_count % 2 == 1:
                if not in_disp:
                    in_disp, disp_start = True, idx
                else:
                    in_disp = False
                continue
            if in_disp:
                continue

            rem = re.sub(r"(?<!\\)\$\$.*?(?<!\\)\$\$", " DISPMATH ", nc)

            # Check table-row inline pipes inside $...$
            if st.startswith("|") and st.rstrip().endswith("|"):
                for mi in re.finditer(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", rem):
                    if "|" in mi.group(1):
                        issues.append({
                            "file": rel, "line": idx, "type": "GFM_TABLE_PIPE_IN_MATH",
                            "severity": "INFO_INTENTIONAL" if is_historical else "MAJOR",
                            "detail": mi.group(0)[:80],
                        })

            # Only treat unambiguous currency ($100, $2.5M) as non-math when odd $ count exists
            singles = list(re.finditer(r"(?<!\\)\$", rem))
            rem_nocurr = rem
            if len(singles) % 2 == 1:
                rem_nocurr = re.sub(
                    r"(?<!\\)\$[0-9]+(?:[.,][0-9]+)*(?:[KMBkmb])?\b(?!\s*(?:\$|[\^_\\=<>+\-*/]))",
                    " CURR ",
                    rem,
                )
                singles = list(re.finditer(r"(?<!\\)\$", rem_nocurr))
            if len(singles) % 2 == 1:
                sev = "INFO_INTENTIONAL" if is_historical else "MAJOR"
                issues.append({
                    "file": rel, "line": idx,
                    "type": "INTENTIONAL_HISTORICAL_QUOTE" if is_historical else "UNBALANCED_INLINE_DOLLAR",
                    "severity": sev, "detail": line[:100],
                })
                continue

            for mi in re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", rem_nocurr):
                inn = mi.group(1).replace(r"\{", "").replace(r"\}", "")
                if inn.count("{") != inn.count("}"):
                    issues.append({
                        "file": rel, "line": idx, "type": "INLINE_UNBALANCED_BRACES",
                        "severity": "INFO_INTENTIONAL" if is_historical else "MAJOR",
                        "detail": mi.group(0)[:80],
                    })

            outside = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", " INLMATH ", rem_nocurr)
            if re.search(r"\\\(|\\\)|\\\[|\\\]", outside):
                issues.append({
                    "file": rel, "line": idx, "type": "NONSTANDARD_MD_MATH_DELIM",
                    "severity": "INFO_INTENTIONAL" if is_historical else "MINOR",
                    "detail": line[:100],
                })
            mc = LATEX_CMD_OUTSIDE_RE.search(outside)
            if mc:
                issues.append({
                    "file": rel, "line": idx, "type": "RAW_LATEX_OUTSIDE_MATH",
                    "severity": "INFO_INTENTIONAL" if is_historical else "MAJOR",
                    "detail": f"{mc.group(0)} in: {line[:90]}",
                })

        if in_disp:
            issues.append({
                "file": rel, "line": disp_start, "type": "UNCLOSED_DISPLAY_MATH",
                "severity": "CRITICAL", "detail": "Unclosed $$ display math block",
            })

    return issues


def audit_html() -> list[dict]:
    issues: list[dict] = []
    html_files = sorted(
        p for p in ROOT.rglob("*.html")
        if ".git" not in p.parts
        and ".agents" not in p.parts
        and p.relative_to(ROOT).parts[0] not in READONLY_ACADEMIC_ARCHIVES
    )
    for hf in html_files:
        rel = str(hf.relative_to(ROOT))
        content = hf.read_text(encoding="utf-8")

        scanner = HTMLTagScanner()
        scanner.feed(content)
        for tag, ln in scanner.unknown_tags:
            issues.append({
                "file": rel, "line": ln, "type": "HTML_MATH_INTERPRETED_AS_TAG",
                "severity": "CRITICAL", "detail": f"Unknown tag <{tag}> (likely unescaped < in math/code)",
            })
        for attr, ln, snippet in scanner.attr_issues:
            issues.append({
                "file": rel, "line": ln, "type": "HTML_ATTR_RAW_MATH",
                "severity": "MAJOR", "detail": f"{attr}={snippet!r}",
            })

        # Strip script, style, pre, code, and comments to scan visible rendered source text
        vis = re.sub(r"<(script|style|pre|code)\b[^>]*>.*?</\1>", "", content, flags=re.S | re.I)
        vis = re.sub(r"<!--.*?-->", "", vis, flags=re.S)
        # Strip HTML tags, keeping line numbers roughly by preserving newlines
        vis_text = re.sub(r"<[^>]+>", lambda m: "\n" * m.group(0).count("\n"), vis)

        for idx, line in enumerate(vis_text.splitlines(), 1):
            if HTML_RAW_LATEX_RE.search(line):
                m = HTML_RAW_LATEX_RE.search(line)
                issues.append({
                    "file": rel, "line": idx, "type": "HTML_VISIBLE_RAW_LATEX",
                    "severity": "CRITICAL", "detail": f"{m.group(0)!r} in: {line.strip()[:80]}",
                })
            if HTML_BRACE_SUBSUP_RE.search(line):
                m = HTML_BRACE_SUBSUP_RE.search(line)
                issues.append({
                    "file": rel, "line": idx, "type": "HTML_UNFORMATTED_BRACE_SUBSUP",
                    "severity": "MAJOR", "detail": f"{m.group(0)!r} in: {line.strip()[:80]}",
                })
            # Check for non-sentinel inline $...$ in visible HTML text
            for m_dol in re.finditer(r"(?<!\\)\$(?!\$)([^$\n]{1,80}?)(?<!\\)\$", line):
                inner = m_dol.group(1)
                # Classify intentional BWT / suffix-tree sentinel literals like "$", "banana$"
                if re.search(r"['\"][^'\"]*\$|\$['\"]", line):
                    issues.append({
                        "file": rel, "line": idx, "type": "INTENTIONAL_SENTINEL_DOLLAR",
                        "severity": "INFO_INTENTIONAL", "detail": m_dol.group(0)[:60],
                    })
                else:
                    issues.append({
                        "file": rel, "line": idx, "type": "HTML_VISIBLE_DOLLAR_MATH",
                        "severity": "CRITICAL", "detail": m_dol.group(0)[:80],
                    })

    return issues


def audit_json() -> list[dict]:
    issues: list[dict] = []
    json_files = sorted(
        list((ROOT / "data").glob("*.json")) + list((ROOT / "contacts").glob("*.json"))
    )
    for jf in json_files:
        rel = str(jf.relative_to(ROOT))
        try:
            data = json.loads(jf.read_text(encoding="utf-8"))
        except Exception as e:
            issues.append({
                "file": rel, "line": 1, "type": "JSON_SYNTAX_ERROR",
                "severity": "CRITICAL", "detail": str(e),
            })
            continue

        def walk(obj, path: str) -> None:
            if isinstance(obj, dict):
                for k, v in obj.items():
                    walk(v, f"{path}.{k}")
            elif isinstance(obj, list):
                for idx, v in enumerate(obj):
                    walk(v, f"{path}[{idx}]")
            elif isinstance(obj, str):
                # Check unbalanced $ in JSON text fields
                if obj.count("$") % 2 == 1 and not re.search(r"\$[0-9]", obj):
                    issues.append({
                        "file": rel, "line": 0, "type": "JSON_UNBALANCED_DOLLAR",
                        "severity": "MAJOR", "detail": f"{path}: {obj[:90]}",
                    })
        walk(data, "$")
    return issues


def run_audit() -> dict:
    md_issues = audit_markdown()
    html_issues = audit_html()
    json_issues = audit_json()
    all_issues = md_issues + html_issues + json_issues
    by_sev = Counter(i["severity"] for i in all_issues)
    by_type = Counter(i["type"] for i in all_issues)
    blocking = [i for i in all_issues if i["severity"] in ("CRITICAL", "MAJOR")]
    return {
        "total_issues": len(all_issues),
        "blocking_count": len(blocking),
        "by_severity": dict(by_sev),
        "by_type": dict(by_type),
        "issues": all_issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate mathematical syntax across MD, HTML, and JSON.")
    parser.add_argument("--json", action="store_true", help="Print full JSON report")
    args = parser.parse_args()

    res = run_audit()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print("=" * 72)
        print("THEORY OF ALGORITHMS — MATHEMATICAL SYNTAX & FORMULA AUDIT")
        print("=" * 72)
        print(f"  Blocking Defects (CRITICAL/MAJOR): {res['blocking_count']}")
        print(f"  By Severity: {res['by_severity']}")
        print(f"  By Type:     {res['by_type']}")
        blocking = [i for i in res["issues"] if i["severity"] in ("CRITICAL", "MAJOR")]
        if blocking:
            print("\nBLOCKING DEFECTS:")
            for item in blocking[:40]:
                print(f"  [{item['severity']}] {item['file']}:{item['line']} {item['type']} — {item['detail']}")
            if len(blocking) > 40:
                print(f"  ... ({len(blocking) - 40} more)")
        else:
            print("\nSTATUS: PASS (0 CRITICAL, 0 MAJOR mathematical syntax defects)")
    return 0 if res["blocking_count"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
