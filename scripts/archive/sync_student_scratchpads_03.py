#!/usr/bin/env python3
"""Synchronize Stage 03 student scratchpads in workspace/my-solutions/03-beyond-tda/."""

import re
from pathlib import Path

ROOT = Path("/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica")
BRANCHES_DIR = ROOT / "03-beyond-tda" / "branches"
TARGET_DIR = ROOT / "workspace" / "my-solutions" / "03-beyond-tda"
TARGET_DIR.mkdir(parents=True, exist_ok=True)

branches = sorted([d for d in BRANCHES_DIR.iterdir() if d.is_dir() and re.match(r"^\d{2}-", d.name)])

for b in branches:
    b_name = b.name
    prefix_num = b_name[:2]
    suffix = b_name[3:]
    out_name = f"03.{prefix_num}-{suffix}.md"
    out_path = TARGET_DIR / out_name

    prob_file = b / "exercises" / "problems.md"
    exercises = []
    if prob_file.exists():
        content = prob_file.read_text(encoding="utf-8")
        for match in re.finditer(r"###\s+Exercise\s+\d+[^:\n]*:\s*([^\n]+)", content):
            exercises.append(match.group(1).strip())

    title = suffix.replace("-", " ").title()

    lines = [
        f"# My Solutions: {title}",
        "",
        f"**Branch**: [`{b_name}`](../../../03-beyond-tda/branches/{b_name}/README.md)  ",
        f"**Problem Set**: [`problems.md`](../../../03-beyond-tda/branches/{b_name}/exercises/problems.md)  ",
        f"**Progressive Hints**: [`hints.md`](../../../03-beyond-tda/branches/{b_name}/exercises/hints.md)  ",
        f"**Reference Solutions**: [`solutions.md`](../../../03-beyond-tda/branches/{b_name}/exercises/solutions.md)  ",
        "**Author**: [Your Name / Student ID]  ",
        "**Status**: In Progress  ",
        "",
        "---",
        "",
        "## Instructions",
        "1. Write down your mathematical proofs, derivations, invariants, and step-by-step algorithms here.",
        "2. For code implementations, verify your solutions against the companion engine using assertions.",
        f"3. Compare your derivations with [`solutions.md`](../../../03-beyond-tda/branches/{b_name}/exercises/solutions.md) after completing each problem.",
        "",
        "---",
        ""
    ]

    for i, ex in enumerate(exercises, 1):
        lvl = i - 1
        lines.extend([
            f"## Level {lvl} — Exercise {i}: {ex}",
            "",
            "### Problem Statement",
            f"Refer to [`problems.md`](../../../03-beyond-tda/branches/{b_name}/exercises/problems.md) for full statement and audit criteria.",
            "",
            "### My Mathematical Derivation & Proof",
            "```text",
            "[Write your derivation, proof steps, or code design here]",
            "```",
            "",
            "### Python Verification Block",
            "```python",
            "# Implement and verify your solution here",
            "```",
            "",
            "### Self-Audit Checklist",
            "  - [ ] Theoretical proof / derivation written and checked for edge cases.",
            "  - [ ] Invariants and complexity bounds rigorously stated.",
            "  - [ ] Executable Python solution passes all assertions.",
            "",
            "---",
            ""
        ])

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {out_path.name} with {len(exercises)} exercises")

print("All 14 student scratchpads successfully generated!")
