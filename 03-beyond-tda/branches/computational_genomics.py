#!/usr/bin/env python3
"""
Branch 18: Computational Biology & Genomics
Companion Implementation: computational_genomics.py

Provides standard-library Python 3 implementations for:
1. De Bruijn Graph assembly from k-mers with Hierholzer's Eulerian path solver.
2. Burrows-Wheeler Transform (BWT) and exact Inverse BWT via LF-mapping.
3. FM-Index (Ferragina-Manzini 2000) for exact string matching in O(pattern_length) time.

Zero external dependencies (pure Python collections & bisect).
"""

from __future__ import annotations

import collections
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. De Bruijn Graph & Eulerian Assembly
# ---------------------------------------------------------------------------

class DeBruijnGraph:
    """
    De Bruijn Graph for genomic sequence assembly from k-mers.
    Vertices are (k - 1)-mers; directed edges represent k-mers.
    """

    def __init__(self, k: int):
        if k < 2:
            raise ValueError("k must be >= 2 for De Bruijn graphs")
        self.k = k
        # Adjacency list: node -> list of outgoing nodes (with multiplicity)
        self.adj: Dict[str, List[str]] = collections.defaultdict(list)
        self.in_degree: Dict[str, int] = collections.defaultdict(int)
        self.out_degree: Dict[str, int] = collections.defaultdict(int)
        self.nodes: set[str] = set()

    def add_edge(self, prefix: str, suffix: str) -> None:
        """Adds a directed edge from prefix to suffix."""
        self.adj[prefix].append(suffix)
        self.out_degree[prefix] += 1
        self.in_degree[suffix] += 1
        self.nodes.add(prefix)
        self.nodes.add(suffix)

    @classmethod
    def from_reads(cls, reads: Sequence[str], k: int) -> DeBruijnGraph:
        """Constructs De Bruijn graph from a collection of sequence reads."""
        dbg = cls(k)
        for read in reads:
            for i in range(len(read) - k + 1):
                kmer = read[i : i + k]
                prefix = kmer[:-1]
                suffix = kmer[1:]
                dbg.add_edge(prefix, suffix)
        return dbg

    def find_eulerian_path(self) -> List[str]:
        """
        Computes an Eulerian path (or circuit) using Hierholzer's algorithm.
        Returns:
            List of node labels representing sequence of (k - 1)-mers.
        """
        # Determine start node: node with out_degree - in_degree == 1, or arbitrary
        start_node = None
        end_node = None

        for u in self.nodes:
            diff = self.out_degree[u] - self.in_degree[u]
            if diff == 1:
                if start_node is not None:
                    raise ValueError("Graph has multiple nodes with out_degree - in_degree == 1")
                start_node = u
            elif diff == -1:
                if end_node is not None:
                    raise ValueError("Graph has multiple nodes with in_degree - out_degree == 1")
                end_node = u
            elif diff != 0:
                raise ValueError(f"Graph is not Eulerian: degree disparity {diff} at node {u}")

        if start_node is None:
            # Eulerian circuit: pick any node with positive out-degree
            for u in self.nodes:
                if self.out_degree[u] > 0:
                    start_node = u
                    break

        if start_node is None:
            return []

        # Hierholzer's algorithm with copy of edge lists
        edges = {u: list(neighbors) for u, neighbors in self.adj.items()}
        stack = [start_node]
        path = []

        while stack:
            u = stack[-1]
            if edges.get(u):
                v = edges[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())

        path.reverse()
        return path

    def reconstruct_sequence(self) -> str:
        """Reconstructs the original genomic sequence from the Eulerian path."""
        path = self.find_eulerian_path()
        if not path:
            return ""
        # First node gives first k-1 characters, each subsequent node adds 1 character
        seq = [path[0]]
        for node in path[1:]:
            seq.append(node[-1])
        return "".join(seq)


# ---------------------------------------------------------------------------
# 2. Burrows-Wheeler Transform (BWT)
# ---------------------------------------------------------------------------

def burrows_wheeler_transform(text: str, sentinel: str = "$") -> str:
    """
    Computes Burrows-Wheeler Transform (BWT) of text.
    Appends sentinel '$' (lexicographically smallest character) if not present.
    """
    if sentinel not in text:
        text = text + sentinel

    n = len(text)
    # Generate all cyclic rotations
    rotations = [text[i:] + text[:i] for i in range(n)]
    # Sort lexicographically
    rotations.sort()
    # Extract last column L
    return "".join(rot[n - 1] for rot in rotations)


def inverse_bwt(bwt: str, sentinel: str = "$") -> str:
    """
    Inverts the Burrows-Wheeler Transform using Last-to-First (LF) mapping in O(n) time.
    """
    n = len(bwt)
    if n == 0:
        return ""

    # Sort characters to produce first column F
    chars_sorted = sorted(bwt)

    # Compute LF mapping: rank of char in L matches rank in F
    char_counts_L: Dict[str, int] = collections.defaultdict(int)
    L_indexed: List[Tuple[str, int]] = []
    for c in bwt:
        L_indexed.append((c, char_counts_L[c]))
        char_counts_L[c] += 1

    char_counts_F: Dict[str, int] = collections.defaultdict(int)
    F_to_pos: Dict[Tuple[str, int], int] = {}
    for pos, c in enumerate(chars_sorted):
        F_to_pos[(c, char_counts_F[c])] = pos
        char_counts_F[c] += 1

    # Traverse backwards from sentinel
    # Sentinel is at position 0 in sorted F
    orig_chars: List[str] = []
    curr_pos = 0

    for _ in range(n - 1):
        char_and_rank = L_indexed[curr_pos]
        orig_chars.append(char_and_rank[0])
        curr_pos = F_to_pos[char_and_rank]

    orig_chars.reverse()
    return "".join(orig_chars)


# ---------------------------------------------------------------------------
# 3. FM-Index (Ferragina & Manzini 2000)
# ---------------------------------------------------------------------------

class FMIndex:
    """
    FM-Index: Compressed full-text index based on the Burrows-Wheeler Transform.
    Allows exact substring search in O(m) time where m is pattern length,
    independent of the reference text size.
    """

    def __init__(self, text: str, sentinel: str = "$"):
        if sentinel not in text:
            text = text + sentinel
        self.text = text
        self.sentinel = sentinel
        self.n = len(text)

        # 1. Compute BWT and Suffix Array
        rotations = sorted((text[i:] + text[:i], i) for i in range(self.n))
        self.bwt = "".join(rot[0][-1] for rot in rotations)
        self.suffix_array = [rot[1] for rot in rotations]

        # 2. Count table C[c]: total count of characters strictly smaller than c in text
        distinct_chars = sorted(set(self.bwt))
        char_freq: Dict[str, int] = collections.defaultdict(int)
        for c in self.bwt:
            char_freq[c] += 1

        self.C: Dict[str, int] = {}
        total = 0
        for c in distinct_chars:
            self.C[c] = total
            total += char_freq[c]

        # 3. Occurrence table Occ[c][i]: count of c in bwt[0 : i]
        self.Occ: Dict[str, List[int]] = {c: [0] * (self.n + 1) for c in distinct_chars}
        for i, char in enumerate(self.bwt):
            for c in distinct_chars:
                self.Occ[c][i + 1] = self.Occ[c][i] + (1 if char == c else 0)

    def count(self, pattern: str) -> int:
        """
        Returns number of occurrences of pattern in reference text in O(|pattern|) time.
        """
        sp, ep = self._backward_search(pattern)
        if sp >= ep:
            return 0
        return ep - sp

    def locate(self, pattern: str) -> List[int]:
        """
        Finds all start indices of pattern in reference text in O(|pattern| + matches) time.
        """
        sp, ep = self._backward_search(pattern)
        if sp >= ep:
            return []
        matches = [self.suffix_array[i] for i in range(sp, ep)]
        return sorted(matches)

    def _backward_search(self, pattern: str) -> Tuple[int, int]:
        """
        Executes Ferragina-Manzini backward search.
        Returns range [sp, ep) in suffix array containing matches.
        """
        if not pattern:
            return 0, 0

        # Start with last character of pattern
        c = pattern[-1]
        if c not in self.C:
            return 0, 0

        sp = self.C[c]
        ep = self.C[c] + self.Occ[c][self.n]

        # Iterate backwards from second-to-last character to first
        for idx in range(len(pattern) - 2, -1, -1):
            c = pattern[idx]
            if c not in self.C:
                return 0, 0
            sp = self.C[c] + self.Occ[c][sp]
            ep = self.C[c] + self.Occ[c][ep]
            if sp >= ep:
                return 0, 0

        return sp, ep


# ---------------------------------------------------------------------------
# Self-Verification Unit
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Testing computational_genomics module...")

    # 1. De Bruijn Graph sequence assembly
    original_dna = "TAATGCCATGGGATGTT"
    k = 4
    # Generate 4-mers
    kmers = [original_dna[i : i + k] for i in range(len(original_dna) - k + 1)]
    dbg = DeBruijnGraph.from_reads(kmers, k=k)
    assembled = dbg.reconstruct_sequence()
    # Check that assembled sequence has identical length and identical k-mer multiset
    assembled_kmers = [assembled[i : i + k] for i in range(len(assembled) - k + 1)]
    print(f"Original DNA:  {original_dna}")
    print(f"Assembled DNA: {assembled}")
    assert len(assembled) == len(original_dna)
    assert collections.Counter(assembled_kmers) == collections.Counter(kmers)

    # 2. BWT and Inverse BWT
    text = "GATTACA"
    bwt = burrows_wheeler_transform(text)
    inverted = inverse_bwt(bwt)
    print(f"Text: {text} -> BWT: {bwt} -> Inverted: {inverted}")
    assert inverted == text

    # 3. FM-Index exact search
    genome = "ACGTACGTTAGCTAACGT"
    fm = FMIndex(genome)
    pattern = "ACGT"
    cnt = fm.count(pattern)
    positions = fm.locate(pattern)
    print(f"FM-Index match for '{pattern}': count={cnt}, positions={positions}")
    assert cnt == 3
    for p in positions:
        assert genome[p : p + len(pattern)] == pattern

    print("All computational_genomics tests passed cleanly!")
