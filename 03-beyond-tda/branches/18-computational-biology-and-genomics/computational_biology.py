#!/usr/bin/env python3
"""
Computational Biology & Genomics Companion Engine.

Implements foundational bioinformatics and genomics algorithms:
1. Sequence Alignment: Needleman-Wunsch (global) and Smith-Waterman with Affine Gaps (local).
2. Burrows-Wheeler Transform (BWT) & FM-Index Backward Search (Ferragina & Manzini 2000).
3. De Bruijn Graph Construction & Eulerian Genome Sequence Assembly (Pevzner et al. 2001).
4. Profile Hidden Markov Models (HMM) & Viterbi State Decoding (Durbin et al. 1998).

All implementations use pure Python standard library.
"""

from __future__ import annotations

import collections
import math
from typing import List, Tuple, Dict, Set, Optional, Sequence


# ---------------------------------------------------------------------------
# 1. Sequence Alignment: Needleman-Wunsch & Smith-Waterman (Affine Gaps)
# ---------------------------------------------------------------------------

def needleman_wunsch(
    s1: str,
    s2: str,
    match_score: int = 2,
    mismatch_penalty: int = -1,
    gap_penalty: int = -2
) -> Tuple[int, str, str]:
    """Global sequence alignment with linear gap penalty."""
    n, m = len(s1), len(s2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        dp[i][0] = i * gap_penalty
    for j in range(1, m + 1):
        dp[0][j] = j * gap_penalty

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score = match_score if s1[i - 1] == s2[j - 1] else mismatch_penalty
            dp[i][j] = max(
                dp[i - 1][j - 1] + score,
                dp[i - 1][j] + gap_penalty,
                dp[i][j - 1] + gap_penalty
            )

    # Traceback
    align1 = []
    align2 = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            score = match_score if s1[i - 1] == s2[j - 1] else mismatch_penalty
            if dp[i][j] == dp[i - 1][j - 1] + score:
                align1.append(s1[i - 1])
                align2.append(s2[j - 1])
                i -= 1
                j -= 1
                continue
        if i > 0 and dp[i][j] == dp[i - 1][j] + gap_penalty:
            align1.append(s1[i - 1])
            align2.append("-")
            i -= 1
        else:
            align1.append("-")
            align2.append(s2[j - 1])
            j -= 1

    return dp[n][m], "".join(reversed(align1)), "".join(reversed(align2))


def smith_waterman_affine(
    s1: str,
    s2: str,
    match_score: int = 3,
    mismatch_penalty: int = -2,
    gap_open: int = -4,
    gap_extend: int = -1
) -> Tuple[int, str, str]:
    """
    Local sequence alignment with affine gap penalty: gap_cost(k) = gap_open + (k-1)*gap_extend.
    Uses Gotoh's 3-matrix dynamic programming formulation (M, Ix, Iy).
    """
    n, m = len(s1), len(s2)
    neg_inf = -10**8
    M = [[0] * (m + 1) for _ in range(n + 1)]
    Ix = [[neg_inf] * (m + 1) for _ in range(n + 1)]
    Iy = [[neg_inf] * (m + 1) for _ in range(n + 1)]

    max_score = 0
    max_pos = (0, 0)

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            score = match_score if s1[i - 1] == s2[j - 1] else mismatch_penalty

            Ix[i][j] = max(M[i - 1][j] + gap_open, Ix[i - 1][j] + gap_extend)
            Iy[i][j] = max(M[i][j - 1] + gap_open, Iy[i][j - 1] + gap_extend)
            M[i][j] = max(0, M[i - 1][j - 1] + score, Ix[i][j], Iy[i][j])

            if M[i][j] > max_score:
                max_score = M[i][j]
                max_pos = (i, j)

    # Traceback local alignment from max_pos until 0
    align1 = []
    align2 = []
    i, j = max_pos
    while i > 0 and j > 0 and M[i][j] > 0:
        score = match_score if s1[i - 1] == s2[j - 1] else mismatch_penalty
        if M[i][j] == M[i - 1][j - 1] + score:
            align1.append(s1[i - 1])
            align2.append(s2[j - 1])
            i -= 1
            j -= 1
        elif M[i][j] == Ix[i][j]:
            align1.append(s1[i - 1])
            align2.append("-")
            i -= 1
        else:
            align1.append("-")
            align2.append(s2[j - 1])
            j -= 1

    return max_score, "".join(reversed(align1)), "".join(reversed(align2))


# ---------------------------------------------------------------------------
# 2. Burrows-Wheeler Transform & FM-Index Backward Search
# ---------------------------------------------------------------------------

def burrows_wheeler_transform(text: str, sentinel: str = "$") -> str:
    """Computes Burrows-Wheeler Transform (BWT) of text appending sentinel if absent."""
    if sentinel not in text:
        text = text + sentinel
    n = len(text)
    rotations = sorted(text[i:] + text[:i] for i in range(n))
    return "".join(rot[n - 1] for rot in rotations)


def inverse_bwt(bwt: str, sentinel: str = "$") -> str:
    """Inverts Burrows-Wheeler Transform via Last-to-First (LF) mapping in O(n) time."""
    n = len(bwt)
    if n == 0:
        return ""
    chars_sorted = sorted(bwt)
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
    orig_chars: List[str] = []
    curr_pos = 0
    for _ in range(n - 1):
        char_and_rank = L_indexed[curr_pos]
        orig_chars.append(char_and_rank[0])
        curr_pos = F_to_pos[char_and_rank]
    orig_chars.reverse()
    return "".join(orig_chars)


class FMIndex:
    """
    Full-text Minute (FM) Index using Burrows-Wheeler Transform (BWT).
    Allows exact substring counting and location queries in O(pattern_len).
    """

    def __init__(self, text: str, sentinel: str = "$"):
        if sentinel not in text:
            text = text + sentinel
        self.text = text
        self.sentinel = sentinel
        self.n = len(self.text)

        # 1. Build Suffix Array
        suffixes = sorted(range(self.n), key=lambda i: self.text[i:])
        self.suffix_array = suffixes

        # 2. Build BWT
        self.bwt = "".join(self.text[sa - 1] if sa > 0 else self.text[-1] for sa in suffixes)

        # 3. Build C array: C[c] is the total number of characters in text strictly smaller than c
        char_counts = collections.Counter(self.text)
        sorted_chars = sorted(char_counts.keys())
        self.C: Dict[str, int] = {}
        cum = 0
        for ch in sorted_chars:
            self.C[ch] = cum
            cum += char_counts[ch]

        # 4. Build Occ table (rank dictionary): Occ[c][i] = count of char c in bwt[0:i]
        self.Occ: Dict[str, List[int]] = {ch: [0] * (self.n + 1) for ch in sorted_chars}
        for i, ch in enumerate(self.bwt):
            for c in sorted_chars:
                self.Occ[c][i + 1] = self.Occ[c][i] + (1 if ch == c else 0)

    def count(self, pattern: str) -> int:
        """Counts occurrences of pattern using backward search in O(|pattern|) steps."""
        if not pattern:
            return 0
        l = 0
        r = self.n - 1
        for i in reversed(range(len(pattern))):
            ch = pattern[i]
            if ch not in self.C:
                return 0
            l = self.C[ch] + self.Occ[ch][l]
            r = self.C[ch] + self.Occ[ch][r + 1] - 1
            if l > r:
                return 0
        return r - l + 1

    def locate(self, pattern: str) -> List[int]:
        """Finds all starting indices of pattern in original text."""
        if not pattern:
            return []
        l = 0
        r = self.n - 1
        for i in reversed(range(len(pattern))):
            ch = pattern[i]
            if ch not in self.C:
                return []
            l = self.C[ch] + self.Occ[ch][l]
            r = self.C[ch] + self.Occ[ch][r + 1] - 1
            if l > r:
                return []
        return sorted([self.suffix_array[idx] for idx in range(l, r + 1)])


# ---------------------------------------------------------------------------
# 3. De Bruijn Graph & Sequence Assembly
# ---------------------------------------------------------------------------

class DeBruijnGraph:
    """
    De Bruijn graph for genome assembly from k-mers.
    Nodes are (k-1)-mers, directed edges represent observed k-mers.
    """

    def __init__(self, k: int):
        if k < 2:
            raise ValueError("k must be >= 2 for De Bruijn graphs")
        self.k = k
        self.adj: Dict[str, List[str]] = collections.defaultdict(list)
        self.in_deg: Dict[str, int] = collections.defaultdict(int)
        self.out_deg: Dict[str, int] = collections.defaultdict(int)
        self.in_degree = self.in_deg
        self.out_degree = self.out_deg
        self.nodes: Set[str] = set()

    def add_edge(self, prefix: str, suffix: str) -> None:
        self.adj[prefix].append(suffix)
        self.out_deg[prefix] += 1
        self.in_deg[suffix] += 1
        self.nodes.add(prefix)
        self.nodes.add(suffix)
        if prefix not in self.in_deg:
            self.in_deg[prefix] = self.in_deg[prefix]
        if suffix not in self.out_deg:
            self.out_deg[suffix] = self.out_deg[suffix]

    @classmethod
    def from_reads(cls, reads: Sequence[str], k: int) -> "DeBruijnGraph":
        dbg = cls(k)
        dbg.add_reads(list(reads))
        return dbg

    def add_reads(self, reads: Sequence[str]) -> None:
        for read in reads:
            for i in range(len(read) - self.k + 1):
                kmer = read[i : i + self.k]
                self.add_edge(kmer[:-1], kmer[1:])

    def find_eulerian_path(self) -> Optional[List[str]]:
        """Finds an Eulerian path using Hierholzer's algorithm."""
        all_nodes = set(self.in_deg.keys()).union(self.out_deg.keys())
        if not all_nodes:
            return []
        start_node = None
        end_node = None

        for node in all_nodes:
            diff = self.out_deg[node] - self.in_deg[node]
            if diff == 1:
                if start_node is not None:
                    return None  # More than one start node
                start_node = node
            elif diff == -1:
                if end_node is not None:
                    return None
                end_node = node
            elif diff != 0:
                return None

        if start_node is None:
            # Eulerian circuit: start at any node with outgoing edges
            start_node = next(iter(all_nodes))

        # Hierholzer's algorithm
        adj_copy = {u: list(edges) for u, edges in self.adj.items()}
        curr_path = [start_node]
        circuit = []

        while curr_path:
            curr_node = curr_path[-1]
            if adj_copy.get(curr_node):
                next_node = adj_copy[curr_node].pop()
                curr_path.append(next_node)
            else:
                circuit.append(curr_path.pop())

        return list(reversed(circuit))

    def assemble(self) -> Optional[str]:
        """Reconstructs sequence from the Eulerian path."""
        path = self.find_eulerian_path()
        if not path:
            return None
        # Stitch sequence: first (k-1)-mer + last char of each subsequent node
        seq = path[0] + "".join(node[-1] for node in path[1:])
        return seq

    def reconstruct_sequence(self) -> str:
        """Reconstructs sequence string (returning '' when empty)."""
        return self.assemble() or ""


# ---------------------------------------------------------------------------
# 4. Profile Hidden Markov Model (HMM) & Viterbi Decoding
# ---------------------------------------------------------------------------

def viterbi_decode(
    obs: str,
    states: List[str],
    start_p: Dict[str, float],
    trans_p: Dict[str, Dict[str, float]],
    emit_p: Dict[str, Dict[str, float]]
) -> Tuple[float, List[str]]:
    """
    Viterbi algorithm for finding most likely sequence of hidden states.
    Calculates in log-space to prevent underflow.
    """
    V: List[Dict[str, float]] = [{}]
    path: Dict[str, List[str]] = {}

    for s in states:
        p_emit = emit_p[s].get(obs[0], 1e-12)
        p_start = start_p.get(s, 1e-12)
        V[0][s] = math.log(p_start) + math.log(p_emit)
        path[s] = [s]

    for t in range(1, len(obs)):
        V.append({})
        new_path: Dict[str, List[str]] = {}

        for curr_s in states:
            p_emit = emit_p[curr_s].get(obs[t], 1e-12)
            log_emit = math.log(p_emit)

            # Find best previous state
            max_prob, best_prev = max(
                (V[t - 1][prev_s] + math.log(trans_p[prev_s].get(curr_s, 1e-12)) + log_emit, prev_s)
                for prev_s in states
            )
            V[t][curr_s] = max_prob
            new_path[curr_s] = path[best_prev] + [curr_s]

        path = new_path

    # Best terminal state
    max_final, best_final_s = max((V[-1][s], s) for s in states)
    return max_final, path[best_final_s]


# ---------------------------------------------------------------------------
# Self-Test Verification Suite
# ---------------------------------------------------------------------------

def run_self_tests():
    print("Running Computational Biology & Genomics Verification Suite...")

    # 1. Test Needleman-Wunsch Global Alignment
    s1 = "GATTACA"
    s2 = "GCATGCU"
    score_nw, a1, a2 = needleman_wunsch(s1, s2)
    assert len(a1) == len(a2)
    print(f"  [OK] Needleman-Wunsch Alignment (Score={score_nw}): {a1} / {a2}")

    # 2. Test Smith-Waterman Affine Gap Local Alignment
    ref = "AAAGGGTTTAAAACCC"
    query = "GGGTTT"
    score_sw, sa1, sa2 = smith_waterman_affine(ref, query)
    assert sa1 == sa2 == "GGGTTT"
    print(f"  [OK] Smith-Waterman Affine Exact Motif Local Recovery: {sa1}")

    # 3. Test FM-Index Exact Backward Search & Location
    genome = "ACGTACGTACGTTTGCAACGT"
    fm = FMIndex(genome)
    cnt = fm.count("ACGT")
    assert cnt == 4, f"Expected 4 occurrences of ACGT, got {cnt}"
    locs = fm.locate("ACGT")
    assert locs == [0, 4, 8, 17], f"Expected locations [0, 4, 8, 17], got {locs}"
    print(f"  [OK] FM-Index Backward Search: Found {cnt} occurrences at indices {locs}.")

    # 4. Test De Bruijn Assembly
    target_seq = "ATGCAATGACCTG"
    k = 4
    reads = [target_seq[i:i+k] for i in range(len(target_seq) - k + 1)]
    dbg = DeBruijnGraph(k=k)
    dbg.add_reads(reads)
    assembled = dbg.assemble()
    assert assembled == target_seq, f"Assembly mismatch: {assembled} vs {target_seq}"
    print(f"  [OK] De Bruijn Graph Assembly: Successfully assembled '{assembled}'.")

    # 5. Test Viterbi HMM State Decoding (CpG Island model)
    states = ["LowGC", "HighGC"]
    start_p = {"LowGC": 0.5, "HighGC": 0.5}
    trans_p = {
        "LowGC": {"LowGC": 0.8, "HighGC": 0.2},
        "HighGC": {"LowGC": 0.2, "HighGC": 0.8}
    }
    emit_p = {
        "LowGC": {"A": 0.35, "T": 0.35, "C": 0.15, "G": 0.15},
        "HighGC": {"A": 0.15, "T": 0.15, "C": 0.35, "G": 0.35}
    }
    seq_test = "CGCGCGATATAT"
    log_p, state_path = viterbi_decode(seq_test, states, start_p, trans_p, emit_p)
    assert state_path[:6] == ["HighGC"] * 6
    assert state_path[6:] == ["LowGC"] * 6
    print(f"  [OK] Viterbi Decoding: Successfully detected CpG island transition.")
    print("All Computational Biology & Genomics tests passed successfully!")


if __name__ == "__main__":
    run_self_tests()
