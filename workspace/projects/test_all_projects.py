#!/usr/bin/env python3
"""
Master Test Suite for Practical Projects (Projects 01–11)
=========================================================

Discovers and runs all test suites across all eleven practical capstone projects:
- Project 01: Sublinear Streaming Telemetry
- Project 02: Dual Budget Pacing & Bipartite Matching
- Project 03: Fault-Tolerant Distributed Consensus Engine
- Project 04: SMT DPLL(T) Decision Procedure Engine
- Project 05: Spectral Graph Partitioning & Semidefinite Max-Cut Relaxation Engine
- Project 06: Quantum Stabilizer Code & Topological Surface Code Fault-Tolerance Engine
- Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
- Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
- Project 09: Multi-Pattern Aho-Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine
- Project 10: Equality Saturation (E-Graph) & Polyhedral Affine Loop Optimizer Engine
- Project 11: Hybrid BM25 Block-Max WAND & HNSW / Vamana Vector Similarity Engine
"""

import importlib.util
import pathlib
import sys
import unittest


def load_tests(loader, standard_tests, pattern):
    """Dynamically discover and aggregate test suites from all project subdirectories."""
    suite = unittest.TestSuite()
    suite.addTests(standard_tests)
    root_dir = pathlib.Path(__file__).resolve().parent

    test_files = sorted(
        set(root_dir.glob("*/test_*.py")) | set(root_dir.glob("*/tests/test_*.py"))
    )

    for test_file in test_files:
        dir_str = str(test_file.parent)
        if dir_str not in sys.path:
            sys.path.insert(0, dir_str)
        src_dir = test_file.parent.parent / "src"
        if test_file.parent.name == "tests" and src_dir.is_dir():
            src_str = str(src_dir)
            if src_str not in sys.path:
                sys.path.insert(0, src_str)

        proj_slug = (
            test_file.parent.parent.name
            if test_file.parent.name == "tests"
            else test_file.parent.name
        )
        unique_mod_name = f"capstone_{proj_slug.replace('-', '_')}_{test_file.stem}"
        try:
            spec = importlib.util.spec_from_file_location(unique_mod_name, test_file)
            if spec is None or spec.loader is None:
                raise ImportError(f"Could not create module spec for {test_file}")
            mod = importlib.util.module_from_spec(spec)
            sys.modules[unique_mod_name] = mod
            spec.loader.exec_module(mod)
            suite.addTests(loader.loadTestsFromModule(mod))
        except Exception as e:
            print(f"Error loading {test_file}: {e}", file=sys.stderr)
            raise

    return suite


if __name__ == "__main__":
    unittest.main()
