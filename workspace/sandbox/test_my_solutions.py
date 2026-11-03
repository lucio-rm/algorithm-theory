#!/usr/bin/env python3
"""
Student Self-Testing Suite (workspace/sandbox/test_my_solutions.py)
-------------------------------------------------------------------
Use this harness to test your own custom algorithm implementations against
canonical test vectors.

Run:
    python3 workspace/sandbox/test_my_solutions.py
"""

from __future__ import annotations
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import python as top


class TestStudentImplementations(unittest.TestCase):
    """
    Add test cases here for algorithms you implement in the sandbox!
    """

    def test_repository_import(self) -> None:
        """Sanity check that top-level repository package loads cleanly."""
        self.assertTrue(hasattr(top, "AVLTree"))
        self.assertTrue(hasattr(top, "solve_master_theorem"))
        self.assertTrue(hasattr(top, "Dinic"))

    def test_example_custom_fibonacci(self) -> None:
        """Example test for a user-written algorithm."""
        def custom_fib(n: int) -> int:
            if n <= 1:
                return n
            a, b = 0, 1
            for _ in range(2, n + 1):
                a, b = b, a + b
            return b

        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for i, val in enumerate(expected):
            self.assertEqual(custom_fib(i), val)


if __name__ == "__main__":
    unittest.main()
