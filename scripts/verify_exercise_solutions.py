#!/usr/bin/env python3
"""
Verify Stage 02 exercise solution files.

For each `02-advanced-tda/*/exercises/solutions.md`:
  1. Extract every ```python fenced code block.
  2. Execute each block in an isolated namespace with __name__ == "__main__".
  3. Report placeholder markers that indicate unfinished templates:
     - `test_passed = True` (dummy harness)
     - the generic `\\Phi(\\mathcal{I}) \\le \\sum` recurrence boilerplate
     - `Consider the formal framework of` in problems.md

Usage:
    python3 scripts/verify_exercise_solutions.py            # all modules
    python3 scripts/verify_exercise_solutions.py MODULE ...  # selected modules

Exit status is 0 only if every block executes and no placeholder remains.
"""

from __future__ import annotations

import contextlib
import io
import pathlib
import re
import sys
import traceback

ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGE02 = ROOT / "02-advanced-tda"
BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
PLACEHOLDERS_SOL = ["test_passed = True", r"\Phi(\mathcal{I}) \le \sum"]
PLACEHOLDERS_PROB = ["Consider the formal framework of"]


def check_module(module_dir: pathlib.Path) -> tuple[int, int, list[str]]:
    errors: list[str] = []
    sol = module_dir / "exercises" / "solutions.md"
    prob = module_dir / "exercises" / "problems.md"
    if not sol.exists() or not prob.exists():
        return 0, 0, [f"{module_dir.name}: missing exercises files"]
    sol_text = sol.read_text(encoding="utf-8")
    prob_text = prob.read_text(encoding="utf-8")
    for marker in PLACEHOLDERS_SOL:
        n = sol_text.count(marker)
        if n:
            errors.append(f"{module_dir.name}/solutions.md: {n}x placeholder '{marker}'")
    for marker in PLACEHOLDERS_PROB:
        n = prob_text.count(marker)
        if n:
            errors.append(f"{module_dir.name}/problems.md: {n}x placeholder '{marker}'")
    n_ex = len(re.findall(r"^### Exercise \d+", prob_text, re.MULTILINE))
    n_sol = len(re.findall(r"^### Solution \d+", sol_text, re.MULTILINE))
    if n_ex != 15 or n_sol != 15:
        errors.append(f"{module_dir.name}: expected 15/15 exercises/solutions, found {n_ex}/{n_sol}")
    blocks = BLOCK_RE.findall(sol_text)
    passed = 0
    for i, code in enumerate(blocks, 1):
        ns = {"__name__": "__main__"}
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(code, f"{module_dir.name}:block{i}", "exec"), ns)
            passed += 1
        except Exception:  # noqa: BLE001 - report every failure
            tb = traceback.format_exc(limit=2).strip().splitlines()[-1]
            errors.append(f"{module_dir.name}: python block {i} failed: {tb}")
    return len(blocks), passed, errors


def main(argv: list[str]) -> int:
    modules = sorted(p for p in STAGE02.iterdir() if (p / "exercises").is_dir())
    if argv:
        modules = [m for m in modules if m.name in argv]
    all_errors: list[str] = []
    for m in modules:
        total, ok, errs = check_module(m)
        status = "PASS" if not errs else "FAIL"
        print(f"[{status}] {m.name}: {ok}/{total} python blocks executed")
        all_errors.extend(errs)
    if all_errors:
        print("\nIssues:")
        for e in all_errors:
            print("  -", e)
        return 1
    print("\nAll selected Stage 02 exercise modules verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
