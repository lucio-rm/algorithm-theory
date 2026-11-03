"""
Streaming Algorithms and Linear Sketches prototype runner.
Re-exports MorrisCounter, HyperLogLogF0, AMSF2Sketch, CountMinSketch, and CountSketch.
"""

from __future__ import annotations
import subprocess
import sys
from pathlib import Path

# Re-export key classes from streaming_sketches
from streaming_sketches import (
    PolynomialHash,
    MorrisCounter,
    HyperLogLogF0,
    AMSF2Sketch,
    CountMinSketch,
    CountSketch,
)

if __name__ == "__main__":
    script_path = Path(__file__).parent / "streaming_sketches.py"
    res = subprocess.run([sys.executable, str(script_path)], check=True)
    print("All streaming algorithms verified successfully via algorithm.py.")
