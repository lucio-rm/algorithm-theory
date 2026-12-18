#!/usr/bin/env python3
"""
Universal Automated Exercise Validation Tool for Theory of Algorithms.

Supersedes and augments `scripts/verify_exercise_solutions.py` by dynamically
discovering and executing every Python code block in:
  - Stage 00 prerequisites: `00-prerequisites/**/solutions.md` (46 blocks across 5 modules)
  - Stage 01 core TDA:       `01-core-tda/**/solutions.md`       (8 blocks across 9 modules)
  - Stage 02 advanced TDA:   `02-advanced-tda/**/solutions.md`   (165 blocks across 11 modules)
  Total: 219 Python code blocks across 25 modules.

Environment & Safety Guarantees:
  1. Configures `sys.path` with workspace root, `python/`, Stage 00/01/02 python directories.
  2. Executes each block inside an isolated namespace with `__future__.annotations` and typing TypeVars.
  3. Captures stdout/stderr via `contextlib.redirect_stdout/redirect_stderr`.
  4. Audits unfinished placeholder markers (`test_passed = True`, template recurrences).
  5. Provides clean CLI summary and exit code (0 on success, non-zero on failure).
  6. Exposes `run_verification()` API for programmatic execution in unit tests.

Usage:
    python3 scripts/verify_all_exercises.py             # Verify all stages (00, 01, 02)
    python3 scripts/verify_all_exercises.py --stage 00  # Verify Stage 00 only
    python3 scripts/verify_all_exercises.py --stage 01  # Verify Stage 01 only
    python3 scripts/verify_all_exercises.py --stage 02  # Verify Stage 02 only
    python3 scripts/verify_all_exercises.py -v          # Verbose per-block trace
"""

from __future__ import annotations

import argparse
import contextlib
import dataclasses
import io
import os
import pathlib
import re
import sys
import time
import traceback
import typing
from typing import Any, Sequence

ROOT = pathlib.Path(__file__).resolve().parent.parent

STAGE_CONFIGS = {
    "00": {
        "name": "Stage 00 (Prerequisites & Foundations)",
        "dir": ROOT / "00-prerequisites",
        "expected_blocks": 46,
    },
    "01": {
        "name": "Stage 01 (Core Theory of Algorithms)",
        "dir": ROOT / "01-core-tda",
        "expected_blocks": 8,
    },
    "02": {
        "name": "Stage 02 (Advanced Theory of Algorithms)",
        "dir": ROOT / "02-advanced-tda",
        "expected_blocks": 165,
    },
    "03": {
        "name": "Stage 03 (Beyond TDA — Multiverse Branches)",
        "dir": ROOT / "03-beyond-tda" / "branches",
        "expected_blocks": 133,
    },
}

BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
PLACEHOLDERS_SOL = ["test_passed = True", r"\Phi(\mathcal{I}) \le \sum"]
PLACEHOLDERS_PROB = ["Consider the formal framework of"]


@dataclasses.dataclass
class ModuleResult:
    stage_id: str
    module_name: str
    rel_path: str
    total_blocks: int
    passed_blocks: int
    placeholder_errors: list[str]
    execution_errors: list[str]
    duration_s: float

    @property
    def is_pass(self) -> bool:
        return (
            len(self.placeholder_errors) == 0
            and len(self.execution_errors) == 0
            and self.passed_blocks == self.total_blocks
        )


def setup_environment(root: pathlib.Path) -> None:
    """Configures sys.path with workspace root, python library, and stage paths."""
    paths: list[str] = [
        str(root),
        str(root / "python"),
        str(root / "python" / "algorithms"),
    ]

    # Add Stage 00 python directories
    stage00 = root / "00-prerequisites"
    if stage00.is_dir():
        for p in sorted(stage00.rglob("python")):
            if p.is_dir():
                paths.append(str(p))

    # Add Stage 01 python directories
    stage01 = root / "01-core-tda"
    if stage01.is_dir():
        for p in sorted(stage01.rglob("python")):
            if p.is_dir():
                paths.append(str(p))

    # Add Stage 02 module directories and sub-python directories
    stage02 = root / "02-advanced-tda"
    if stage02.is_dir():
        for m in sorted(stage02.iterdir()):
            if m.is_dir():
                paths.append(str(m))
                if (m / "python").is_dir():
                    paths.append(str(m / "python"))

    # Add Stage 03 branches and python files
    stage03 = root / "03-beyond-tda" / "branches"
    if stage03.is_dir():
        paths.append(str(stage03))
        for b in sorted(stage03.iterdir()):
            if b.is_dir():
                paths.append(str(b))
                if (b / "python").is_dir():
                    paths.append(str(b / "python"))

    for p in reversed(paths):
        if p not in sys.path:
            sys.path.insert(0, p)


def create_isolated_namespace(sol_path: pathlib.Path, module_name: str) -> dict[str, Any]:
    """Builds a fresh, isolated execution namespace populated with typing and standard tools."""
    import collections
    import heapq
    import itertools
    import math
    import random

    ns: dict[str, Any] = {
        "__name__": "__main__",
        "__file__": str(sol_path),
        "__doc__": None,
        "math": math,
        "sys": sys,
        "os": os,
        "random": random,
        "collections": collections,
        "heapq": heapq,
        "itertools": itertools,
    }

    # Pre-populate typing symbols
    for attr in dir(typing):
        if not attr.startswith("_"):
            ns[attr] = getattr(typing, attr)

    # Pre-populate standard generic TypeVars
    ns["T"] = typing.TypeVar("T")
    ns["K"] = typing.TypeVar("K")
    ns["V"] = typing.TypeVar("V")

    # Pre-import core data structures if available to support exercises
    try:
        import data_structures as ds  # type: ignore

        for attr in [
            "DynamicStack",
            "LinkedQueue",
            "SinglyLinkedList",
            "ChainedHashTable",
            "OpenAddressingHashTable",
            "BST",
            "AVLTree",
            "BinaryHeap",
            "DisjointSet",
            "Node",
            "_BSTNode",
            "_AVLNode",
        ]:
            if hasattr(ds, attr):
                ns[attr] = getattr(ds, attr)
    except Exception:
        pass

    return ns


def check_placeholders(sol_path: pathlib.Path) -> list[str]:
    """Audits solutions.md and sibling problems.md for unfinished template markers."""
    errors: list[str] = []
    sol_text = sol_path.read_text(encoding="utf-8")
    for ph in PLACEHOLDERS_SOL:
        cnt = sol_text.count(ph)
        if cnt:
            errors.append(f"{sol_path.name}: {cnt}x placeholder '{ph}'")

    prob_path = sol_path.parent / "problems.md"
    if prob_path.is_file():
        prob_text = prob_path.read_text(encoding="utf-8")
        for ph in PLACEHOLDERS_PROB:
            cnt = prob_text.count(ph)
            if cnt:
                errors.append(f"{prob_path.name}: {cnt}x placeholder '{ph}'")

    return errors


def verify_module(
    stage_id: str,
    sol_path: pathlib.Path,
    verbose: bool = False,
) -> ModuleResult:
    """Extracts and executes every Python code block within a single solutions.md."""
    start_time = time.perf_counter()
    rel_path = str(sol_path.relative_to(ROOT))
    module_dir = sol_path.parent.parent if sol_path.parent.name == "exercises" else sol_path.parent
    module_name = module_dir.name

    placeholder_errors = check_placeholders(sol_path)
    sol_text = sol_path.read_text(encoding="utf-8")
    blocks = BLOCK_RE.findall(sol_text)

    # Specific Stage 02 contract verification: exactly 15 solutions
    if stage_id == "02":
        n_sol = len(re.findall(r"^### Solution \d+", sol_text, re.MULTILINE))
        if n_sol != 15:
            placeholder_errors.append(f"{module_name}: expected 15 solutions in solutions.md, found {n_sol}")

    # Specific Stage 03 contract verification: exactly 7 solutions (L0 to L6)
    if stage_id == "03":
        n_sol = len(re.findall(r"^### Solution \d+", sol_text, re.MULTILINE))
        if n_sol != 7:
            placeholder_errors.append(f"{module_name}: expected 7 solutions in solutions.md, found {n_sol}")

    passed = 0
    execution_errors: list[str] = []

    for idx, code in enumerate(blocks, start=1):
        import textwrap
        code = textwrap.dedent(code)
        ns = create_isolated_namespace(sol_path, module_name)
        # Prepend future annotations to ensure deferred evaluation of type hints
        if "from __future__ import annotations" not in code:
            exec_code = "from __future__ import annotations\n" + code
        else:
            exec_code = code

        buf_out = io.StringIO()
        buf_err = io.StringIO()
        block_label = f"{module_name}:block{idx}"

        try:
            compiled = compile(exec_code, block_label, "exec")
            with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
                exec(compiled, ns)
            passed += 1
            if verbose:
                print(f"    [OK] Block {idx}/{len(blocks)} ({module_name}) passed.")
        except Exception:
            tb = traceback.format_exc(limit=3).strip().splitlines()[-1]
            execution_errors.append(f"{module_name} block {idx} failed: {tb}")
            if verbose:
                print(f"    [FAIL] Block {idx}/{len(blocks)} ({module_name}): {tb}")

    duration = time.perf_counter() - start_time
    return ModuleResult(
        stage_id=stage_id,
        module_name=module_name,
        rel_path=rel_path,
        total_blocks=len(blocks),
        passed_blocks=passed,
        placeholder_errors=placeholder_errors,
        execution_errors=execution_errors,
        duration_s=duration,
    )


def discover_solution_files(stages: Sequence[str] | None = None) -> list[tuple[str, pathlib.Path]]:
    """Returns sorted list of (stage_id, file_path) for all selected stages."""
    target_stages = list(stages) if stages else ["00", "01", "02", "03"]
    discovered: list[tuple[str, pathlib.Path]] = []

    for sid in ["00", "01", "02", "03"]:
        if sid not in target_stages:
            continue
        cfg = STAGE_CONFIGS.get(sid)
        if not cfg:
            continue
        s_dir: pathlib.Path = cfg["dir"]
        if not s_dir.is_dir():
            continue
        for sf in sorted(s_dir.rglob("solutions.md")):
            discovered.append((sid, sf))

    return discovered


def run_verification(
    stages: Sequence[str] | None = None,
    module_filter: str | None = None,
    verbose: bool = False,
    fail_fast: bool = False,
) -> dict[str, Any]:
    """Programmatic API to verify exercises across stages. Returns summary dictionary."""
    setup_environment(ROOT)
    sol_files = discover_solution_files(stages)

    if module_filter:
        sol_files = [
            (sid, sf) for (sid, sf) in sol_files
            if module_filter.lower() in sf.name.lower() or module_filter.lower() in str(sf).lower()
        ]

    results: list[ModuleResult] = []
    all_errors: list[str] = []

    total_blocks = 0
    passed_blocks = 0
    failed_blocks = 0

    for stage_id, sol_path in sol_files:
        res = verify_module(stage_id, sol_path, verbose=verbose)
        results.append(res)
        total_blocks += res.total_blocks
        passed_blocks += res.passed_blocks
        failed_blocks += (res.total_blocks - res.passed_blocks)

        all_errors.extend(res.placeholder_errors)
        all_errors.extend(res.execution_errors)

        if fail_fast and not res.is_pass:
            break

    return {
        "results": results,
        "total_modules": len(results),
        "total_blocks": total_blocks,
        "passed_blocks": passed_blocks,
        "failed_blocks": failed_blocks,
        "placeholder_errors": sum(len(r.placeholder_errors) for r in results),
        "errors": all_errors,
        "all_passed": len(all_errors) == 0 and failed_blocks == 0,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Universal Automated Exercise Validation Tool for Theory of Algorithms"
    )
    parser.add_argument(
        "--stage",
        "-s",
        nargs="+",
        choices=["00", "01", "02", "03"],
        help="Filter by stages: 00 (prerequisites), 01 (core TDA), 02 (advanced TDA), 03 (beyond TDA)",
    )
    parser.add_argument(
        "--filter",
        "-f",
        dest="module_filter",
        help="Filter modules by substring in name or path",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Show detailed per-block execution logs",
    )
    parser.add_argument(
        "--fail-fast",
        action="store_true",
        help="Stop immediately on first error",
    )
    args = parser.parse_args(argv)

    print("=" * 80)
    print("THEORY OF ALGORITHMS — UNIVERSAL EXERCISE VALIDATOR")
    print("Stages: " + (", ".join(args.stage) if args.stage else "00, 01, 02 (All)"))
    print("=" * 80)

    summary = run_verification(
        stages=args.stage,
        module_filter=args.module_filter,
        verbose=args.verbose,
        fail_fast=args.fail_fast,
    )

    current_stage = ""
    for r in summary["results"]:
        if r.stage_id != current_stage:
            current_stage = r.stage_id
            print(f"\n--- {STAGE_CONFIGS[current_stage]['name']} ---")

        status_tag = "[PASS]" if r.is_pass else "[FAIL]"
        print(f"{status_tag} {r.module_name:40s} {r.passed_blocks:3d}/{r.total_blocks:3d} blocks ({r.duration_s:.3f}s)")

    print("\n" + "=" * 80)
    print("SUMMARY AUDIT REPORT")
    print(f"  Modules Audited:       {summary['total_modules']}")
    print(f"  Code Blocks Discovered: {summary['total_blocks']}")
    print(f"  Code Blocks Executed:  {summary['passed_blocks']}")
    print(f"  Code Blocks Failed:    {summary['failed_blocks']}")
    print(f"  Placeholder Warnings:  {summary['placeholder_errors']}")
    print("=" * 80)

    if summary["errors"]:
        print("\nFailures Encountered:")
        for err in summary["errors"]:
            print(f"  - {err}")
        return 1

    print("\n[SUCCESS] All exercise solution code blocks across tested stages executed cleanly.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
