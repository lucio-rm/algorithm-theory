#!/usr/bin/env python3
"""
Master Test Suite for Practical Projects
========================================

Discovers and runs all test suites across practical projects:
- Project 01: Sublinear Streaming Telemetry
- Project 02: Dual Budget Pacing & Bipartite Matching
- Project 03: Fault-Tolerant Distributed Consensus Engine
- Project 04: SMT DPLL(T) Decision Procedure Engine
- Project 05: Spectral Graph Partitioning & Semidefinite Max-Cut Relaxation Engine
- Project 06: Quantum Stabilizer Code & Topological Surface Code Fault-Tolerance Engine
- Project 07: Randomized Numerical Linear Algebra (RandNLA) Sketching Engine
- Project 08: Worst-Case Optimal Join (WCOJ) Triangle & Cyclic Query Engine
"""

import pathlib
import sys
import unittest


def load_tests(loader, standard_tests, pattern):
    """Dynamically discover and aggregate test suites from all project subdirectories."""
    suite = unittest.TestSuite()
    suite.addTests(standard_tests)
    root_dir = pathlib.Path(__file__).resolve().parent

    for test_file in sorted(root_dir.glob("*/test_*.py")):
        dir_str = str(test_file.parent)
        if dir_str not in sys.path:
            sys.path.insert(0, dir_str)
        mod_name = test_file.stem
        try:
            mod = __import__(mod_name)
            suite.addTests(loader.loadTestsFromModule(mod))
        except Exception as e:
            print(f"Error loading {test_file}: {e}", file=sys.stderr)
            raise

    return suite


if __name__ == "__main__":
    unittest.main()
