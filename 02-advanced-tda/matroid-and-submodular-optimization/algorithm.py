#!/usr/bin/env python3
"""
Algorithm entrypoint for Matroid Theory and Submodular Optimization.
Re-exports and executes tests from submodular_and_matroids.py.
"""
import sys
import subprocess
from pathlib import Path

def main():
    script = Path(__file__).parent / "submodular_and_matroids.py"
    res = subprocess.run([sys.executable, str(script)], check=True)
    return res.returncode

if __name__ == "__main__":
    sys.exit(main())
