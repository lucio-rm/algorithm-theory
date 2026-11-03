"""
Information Theory & Communication Complexity Core Implementations.

Module: 03-beyond-tda/information-theory/info_theory.py
Standard Library Only (Python 3).
"""

from __future__ import annotations
import heapq
import math
from typing import Any, Dict, List, Optional, Tuple


# =====================================================================
# 1. Shannon Entropy and KL Divergence
# =====================================================================

def shannon_entropy(dist: Dict[Any, float]) -> float:
    """
    Computes Shannon Entropy H(X) in bits: H(X) = -sum p(x) * log2(p(x)).
    """
    total = sum(dist.values())
    if abs(total - 1.0) > 1e-6:
        raise ValueError("Distribution probabilities must sum to 1.0")

    h = 0.0
    for p in dist.values():
        if p > 0.0:
            h -= p * math.log2(p)
    return h


def kl_divergence(p: Dict[Any, float], q: Dict[Any, float]) -> float:
    """
    Computes Kullback-Leibler Divergence D_KL(P || Q) in bits.
    """
    d_kl = 0.0
    for x, px in p.items():
        if px > 0.0:
            qx = q.get(x, 0.0)
            if qx <= 0.0:
                return float("inf")  # Absolute continuity violated
            d_kl += px * math.log2(px / qx)
    return d_kl


# =====================================================================
# 2. Huffman Coding: Tree Construction and Encoding/Decoding
# =====================================================================

class HuffmanNode:
    def __init__(
        self,
        weight: float,
        symbol: Optional[str] = None,
        left: Optional[HuffmanNode] = None,
        right: Optional[HuffmanNode] = None
    ) -> None:
        self.weight: float = weight
        self.symbol: Optional[str] = symbol
        self.left: Optional[HuffmanNode] = left
        self.right: Optional[HuffmanNode] = right

    def __lt__(self, other: HuffmanNode) -> bool:
        return self.weight < other.weight


def build_huffman_tree(frequencies: Dict[str, float]) -> HuffmanNode:
    """
    Constructs an optimal prefix-free binary tree via Huffman's greedy algorithm.
    Time Complexity: O(k log k) where k is alphabet size.
    """
    pq: List[HuffmanNode] = [
        HuffmanNode(weight=freq, symbol=sym)
        for sym, freq in frequencies.items()
    ]
    heapq.heapify(pq)

    if len(pq) == 1:
        # Single symbol edge case
        root = heapq.heappop(pq)
        return HuffmanNode(weight=root.weight, left=root)

    while len(pq) > 1:
        left = heapq.heappop(pq)
        right = heapq.heappop(pq)
        parent = HuffmanNode(weight=left.weight + right.weight, left=left, right=right)
        heapq.heappush(pq, parent)

    return pq[0]


def generate_huffman_codes(root: HuffmanNode) -> Dict[str, str]:
    """Traverses Huffman tree to generate prefix-free binary string codewords."""
    codes: Dict[str, str] = {}

    def _dfs(node: Optional[HuffmanNode], prefix: str) -> None:
        if not node:
            return
        if node.symbol is not None:
            codes[node.symbol] = prefix or "0"
            return
        _dfs(node.left, prefix + "0")
        _dfs(node.right, prefix + "1")

    _dfs(root, "")
    return codes


# =====================================================================
# 3. Communication Complexity: Monochromatic Rectangle Verifier
# =====================================================================

def verify_monochromatic_rectangle(
    f: Dict[Tuple[int, int], int],
    rows: List[int],
    cols: List[int]
) -> Tuple[bool, Optional[int]]:
    """
    Checks if combinatorial rectangle R = rows x cols is monochromatic under f.
    Returns (is_monochromatic, constant_color).
    """
    if not rows or not cols:
        return True, None

    first_val = f.get((rows[0], cols[0]))
    for r in rows:
        for c in cols:
            val = f.get((r, c))
            if val != first_val:
                return False, None
    return True, first_val


def _run_self_tests() -> None:
    # 1. Entropy of Fair Coin
    fair_coin = {"H": 0.5, "T": 0.5}
    assert abs(shannon_entropy(fair_coin) - 1.0) < 1e-6

    # 2. Huffman Tree
    freqs = {"a": 0.45, "b": 0.13, "c": 0.12, "d": 0.16, "e": 0.09, "f": 0.05}
    root = build_huffman_tree(freqs)
    codes = generate_huffman_codes(root)
    assert len(codes["a"]) <= len(codes["f"])
    for s1, c1 in codes.items():
        for s2, c2 in codes.items():
            if s1 != s2:
                assert not c2.startswith(c1), f"Prefix collision: {c1} in {c2}"

    # 3. Rectangle verification on Equality
    eq_fn = {(x, y): 1 if x == y else 0 for x in range(4) for y in range(4)}
    is_mono, _ = verify_monochromatic_rectangle(eq_fn, [0, 1], [0, 1])
    assert not is_mono

    print("[OK] Information Theory self-tests passed successfully.")


if __name__ == "__main__":
    _run_self_tests()
