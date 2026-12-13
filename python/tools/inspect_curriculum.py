#!/usr/bin/env python3
"""
Curriculum and Progress Inspector CLI for theory-of-algorithms.

Usage:
    python3 python/tools/inspect_curriculum.py [--summary]
    python3 python/tools/inspect_curriculum.py --topic <query>
    python3 python/tools/inspect_curriculum.py --workspace
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent.parent

_EXERCISE_HEADING_RE = re.compile(
    r"^#{2,4}\s+(?:<a\s+[^>]+></a>)?(?:Problem|Exercise)\s+\d+",
    re.MULTILINE,
)


def load_study_path() -> dict:
    path = ROOT / "data" / "study-path.json"
    if not path.exists():
        return {"nodes": []}
    return json.loads(path.read_text(encoding="utf-8"))


def load_references() -> list:
    path = ROOT / "data" / "references.json"
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def count_slides() -> int:
    slides = [
        p for p in (ROOT / "slides").glob("**/*.html")
        if "shared" not in p.parts and p.name != "template.html"
    ]
    return len(slides)


def scan_exercise_counts() -> dict:
    """Dynamically count exercise suites and problems across Stages 00–03."""
    stage_dirs = {
        "00": ROOT / "00-prerequisites",
        "01": ROOT / "01-core-tda",
        "02": ROOT / "02-advanced-tda",
        "03": ROOT / "03-beyond-tda" / "branches",
    }
    stages: dict[str, dict[str, int]] = {}
    total_suites = 0
    total_exercises = 0
    for sid, sdir in stage_dirs.items():
        if not sdir.exists():
            stages[sid] = {"suites": 0, "exercises": 0}
            continue
        files = sorted(sdir.glob("**/problems.md"))
        count = sum(
            len(_EXERCISE_HEADING_RE.findall(f.read_text(encoding="utf-8")))
            for f in files
        )
        stages[sid] = {"suites": len(files), "exercises": count}
        total_suites += len(files)
        total_exercises += count
    return {
        "stages": stages,
        "total_suites": total_suites,
        "total_exercises": total_exercises,
    }


def print_summary():
    sp = load_study_path()
    nodes = sp.get("nodes", [])
    refs = load_references()
    slides_count = count_slides()
    ex_stats = scan_exercise_counts()
    breakdown = ", ".join(
        f"S{sid}={info['exercises']} ({info['suites']})"
        for sid, info in ex_stats["stages"].items()
    )

    print("=" * 72)
    print(" THEORY OF ALGORITHMS — INTELLECTUAL INFRASTRUCTURE OVERVIEW")
    print("=" * 72)
    print(f" Total Registered Curriculum Nodes:  {len(nodes)}")
    print(f" Master Bibliography Records:       {len(refs)} primary literature works")
    print(f" Interactive HTML Slide Decks:       {slides_count} standalone presentations")
    print(
        f" Standardized Exercise Suites:       {ex_stats['total_exercises']} problems across "
        f"{ex_stats['total_suites']} suites (Stages 00–03)"
    )
    print(f"   • Stage Exercise Breakdown:       {breakdown}")
    print("-" * 72)

    stages = {}
    for node in nodes:
        st = node.get("stageLabel", node.get("stage", "Unknown"))
        stages[st] = stages.get(st, 0) + 1

    print(" Curriculum Stage Distribution:")
    for st, count in stages.items():
        print(f"   • {st:<40} : {count:>2} modules")

    print("=" * 72)
    print(" To inspect a topic:   python3 python/tools/inspect_curriculum.py --topic <name>")
    print(" To inspect workspace: python3 python/tools/inspect_curriculum.py --workspace")
    print("=" * 72)


def inspect_topic(query: str):
    sp = load_study_path()
    nodes = sp.get("nodes", [])
    query_lower = query.lower()

    matches = []
    for node in nodes:
        if (
            query_lower in node.get("id", "").lower()
            or query_lower in node.get("code", "").lower()
            or query_lower in node.get("title", "").lower()
        ):
            matches.append(node)

    if not matches:
        print(f"No module found matching query: '{query}'")
        print("Try: 'dp', 'flows', 'greedy', 'simplex', 'game', 'evolutionary', 'quantum', '01.01'...")
        return

    for node in matches:
        print("=" * 72)
        print(f" MODULE [{node.get('code')}] : {node.get('title')}")
        print("=" * 72)
        print(f" Stage:           {node.get('stageLabel')}")
        print(f" Recommended Pos: #{node.get('recommendedOrder')}")
        print(f" Upstream Prereqs: {', '.join(node.get('prerequisites', [])) or 'None (Foundational)'}")
        print(f" Unlocks:         {', '.join(node.get('unlocks', [])) or 'Terminal / PhD Frontier'}")
        print("-" * 72)
        print(f" Why Learn First:\n   {node.get('whyLearnFirst', 'N/A')}")
        print("-" * 72)
        print(" Required Mathematics:")
        for m in node.get("mathRequired", []):
            print(f"   • {m}")
        print("-" * 72)
        print(" Primary Readings:")
        for r in node.get("recommendedReadings", []):
            print(f"   • {r}")
        print("-" * 72)
        print(" Key Resources:")
        res = node.get("resources", {})
        for k, v in res.items():
            print(f"   • {k:<10}: {v}")
        print("=" * 72)
        print()


def inspect_workspace():
    ws_dir = ROOT / "workspace"
    q_file = ws_dir / "notes-and-questions" / "questions-log.md"
    solutions_dir = ws_dir / "my-solutions"

    print("=" * 72)
    print(" STUDENT WORKSPACE STATUS & PROGRESS TRACKER")
    print("=" * 72)

    if not ws_dir.exists():
        print(" Workspace directory not found!")
        return

    # 1. Questions log
    if q_file.exists():
        q_text = q_file.read_text(encoding="utf-8")
        unresolved = q_text.count("[OPEN]")
        resolved = q_text.count("[RESOLVED]")
        print(f" Questions Log: {unresolved} Open Questions · {resolved} Resolved Questions")
    else:
        print(" Questions Log: Not yet initialized.")

    # 2. My Solutions
    sol_files = list(solutions_dir.glob("**/*.md"))
    print(f" Student Solution Sheets Available: {len(sol_files)} sheets across Stages 00–03")

    # 3. Sandbox
    sandbox_py = ws_dir / "sandbox" / "sandbox.py"
    if sandbox_py.exists():
        print(f" Personal Sandbox: Ready at {sandbox_py.relative_to(ROOT)}")

    print("=" * 72)


def main():
    parser = argparse.ArgumentParser(description="Inspect Theory of Algorithms Curriculum & Progress")
    parser.add_argument("--summary", action="store_true", help="Print overall curriculum statistics")
    parser.add_argument("--topic", type=str, help="Search for and inspect a specific module or paradigm")
    parser.add_argument("--workspace", action="store_true", help="Inspect student workspace status")

    args = parser.parse_args()

    if args.topic:
        inspect_topic(args.topic)
    elif args.workspace:
        inspect_workspace()
    else:
        print_summary()


if __name__ == "__main__":
    main()
