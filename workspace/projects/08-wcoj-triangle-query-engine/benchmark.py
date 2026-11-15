#!/usr/bin/env python3
"""
benchmark.py: Empirical performance and scaling benchmarks for Project 08 (WCOJ Triangle Query Engine).
"""

import pathlib
import sys

_PROJECT_DIR = pathlib.Path(__file__).resolve().parent
if str(_PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(_PROJECT_DIR))

import project


def main() -> None:
    print("================================================================================")
    print("Project 08: Worst-Case Optimal Join (WCOJ) Triangle Query Benchmarks")
    print("================================================================================")
    project.run_benchmarks()


if __name__ == "__main__":
    main()
