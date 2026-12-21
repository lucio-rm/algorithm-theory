#!/usr/bin/env python3
"""
Structural and Link Validation Script for theory-of-algorithms.
Verifies:
- All required topic indexes exist
- No broken relative markdown links
- No broken asset references
- Clean directory naming
- Zero leftover .pptx, .go, or legacy Spanish directories in active tree
"""

import sys
import os
import re
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Preserved FIUBA university coursework directories treated as read-only academic
# archives (contain original .pptx slides, Go solutions, and course statements).
# Their public English catalogue READMEs remain validated for link and text hygiene.
READONLY_ACADEMIC_ARCHIVES = {"00-0-TDA-FIUBA", "00-1-AYED-FIUBA"}
ARCHIVE_PUBLIC_READMES = {"00-0-TDA-FIUBA/README.md", "00-1-AYED-FIUBA/README.md"}

FORBIDDEN_EXTENSIONS = {".pptx", ".go", ".exe", ".bin"}
FORBIDDEN_DIR_NAMES = {"ayed", "tda", "teoria"}

REQUIRED_TOP_LEVEL_DIRS = [
    "00-prerequisites",
    "01-core-tda",
    "02-advanced-tda",
    "03-beyond-tda",
    "04-research-frontier",
    "slides",
    "python",
    "docs",
    "data",
    "history",
    "tests",
    "scripts"
]

def check_forbidden_files():
    errors = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        rel = path.relative_to(ROOT)
        rel_posix = rel.as_posix()
        if rel.parts[0] in READONLY_ACADEMIC_ARCHIVES and rel_posix not in ARCHIVE_PUBLIC_READMES:
            continue
        if path.is_file():
            if path.suffix.lower() in FORBIDDEN_EXTENSIONS:
                errors.append(f"Forbidden file extension found: {path.relative_to(ROOT)}")
            # Check for estilista scope contamination in text files
            if path.suffix.lower() in {".md", ".py", ".html", ".json", ".txt"}:
                try:
                    rel_str = str(path.relative_to(ROOT))
                    # Ignore the script itself and agent metadata / teamwork directory
                    if path.name == "validate_structure.py" or ".agents" in path.parts or ".agents" in rel_str:
                        continue
                    text = path.read_text(encoding="utf-8", errors="ignore").lower()
                    if "estilista" in text:
                        # Allow mentions in audit/history/inventory/gaps where it explicitly records legacy purge
                        if not any(k in rel_str for k in ["audit", "history", "source-inventory", "gaps", "open-decisions", "official-course-material", ".agents"]):
                            errors.append(f"Scope contamination ('estilista') found in active material: {path.relative_to(ROOT)}")
                    if "nivel 6" in text:
                        # Allow mentions in audit/history/methodology where it explicitly documents the disproof
                        if not any(k in rel_str for k in ["audit", "history", "study-methodology", "legacy-mathematics", ".agents"]):
                            errors.append(f"Invented tier ('Nivel 6') found in active material: {path.relative_to(ROOT)}")
                except Exception as e:
                    errors.append(f"Error reading {path.relative_to(ROOT)}: {e}")
        elif path.is_dir():
            if path.name.lower() in FORBIDDEN_DIR_NAMES:
                errors.append(f"Forbidden legacy directory found in active tree: {path.relative_to(ROOT)}")
    return errors

def check_relative_links():
    errors = []
    link_pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

    for md_file in ROOT.rglob("*.md"):
        # Skip git, agent internal directories, and unmodified archived coursework markdown
        # (while still validating the public catalogue README.md of each academic archive).
        if ".git" in md_file.parts or ".agents" in md_file.parts:
            continue
        rel = md_file.relative_to(ROOT)
        if rel.parts[0] in READONLY_ACADEMIC_ARCHIVES and rel.as_posix() not in ARCHIVE_PUBLIC_READMES:
            continue
        try:
            content = md_file.read_text(encoding="utf-8")
        except Exception as e:
            errors.append(f"Cannot read {md_file.relative_to(ROOT)}: {e}")
            continue

        for match in link_pattern.finditer(content):
            target = match.group(2).strip()
            # Ignore external URLs, mailto, anchor-only links
            if target.startswith(("http://", "https://", "mailto:", "#", "conversation://", "file://")):
                continue
            
            # Remove intra-file anchor if present and decode percent-encoded spaces/characters
            file_part = urllib.parse.unquote(target.split("#")[0])
            if not file_part:
                continue

            # Resolve relative to the markdown file's directory
            resolved = (md_file.parent / file_part).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md_file.relative_to(ROOT)}: '{target}' -> missing {resolved}")

    return errors

def main():
    print(f"Running structural validation on: {ROOT}")
    all_errors = []

    # 1. Top level check
    for d in REQUIRED_TOP_LEVEL_DIRS:
        dp = ROOT / d
        if not dp.is_dir():
            all_errors.append(f"Missing required top-level directory: {d}")

    # 2. Forbidden files & scope contamination
    forbidden_errors = check_forbidden_files()
    all_errors.extend(forbidden_errors)

    # 3. Broken markdown links
    link_errors = check_relative_links()
    all_errors.extend(link_errors)

    print(f"Validation finished. Total errors: {len(all_errors)}")
    if all_errors:
        for err in all_errors[:30]:
            print(f"  [ERROR] {err}")
        if len(all_errors) > 30:
            print(f"  ... and {len(all_errors) - 30} more errors.")
        return 1
    else:
        print("All structural and link checks passed cleanly!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
