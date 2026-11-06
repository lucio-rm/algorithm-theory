#!/usr/bin/env python3
"""
update_stage02_readmes.py
Updates section 12 of 02-advanced-tda/*/README.md to reference dedicated exercises/problems.md and exercises/solutions.md
"""

import pathlib

root = pathlib.Path(__file__).resolve().parent.parent / "02-advanced-tda"

for mod in sorted(root.iterdir()):
    readme = mod / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if "## 12." in text:
            idx = text.find("## 12.")
            new_sec = """## 12. Graded Exercises (Levels 0–5)

The complete pedagogical suite of **15 standardized exercises** with detailed mathematical proofs, progressive `<details>` hints, and pure Python verification tests is organized in dedicated files:

- 📄 **Problem Set**: [`exercises/problems.md`](exercises/problems.md) — 15 exercises spanning Levels 0 through 5 (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).
- 📄 **Complete Solutions**: [`exercises/solutions.md`](exercises/solutions.md) — Full step-by-step proofs, induction derivations, and executable verification harnesses.
- 💻 **Student Workspace**: [`workspace/my-solutions/02-advanced-tda/`](../../workspace/my-solutions/02-advanced-tda/) — Active worksheets for independent problem solving.
"""
            updated = text[:idx] + new_sec
            readme.write_text(updated, encoding="utf-8")
            print(f"Updated {mod.name}/README.md section 12.")

print("Done updating Stage 02 READMEs.")
