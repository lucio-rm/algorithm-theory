#!/usr/bin/env python3
"""
Algorithm entrypoint for Dynamic Graph Algorithms and Cell-Probe Lower Bounds.
Re-exports and executes tests from dynamic_connectivity.py.
"""
import sys
import subprocess
from pathlib import Path

def main():
    script = Path(__file__).parent / "dynamic_connectivity.py"
    res = subprocess.run([sys.executable, str(script)], check=True)
    return res.returncode

if __name__ == "__main__":
    sys.exit(main())
