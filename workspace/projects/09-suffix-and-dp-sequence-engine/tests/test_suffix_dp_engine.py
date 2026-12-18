"""
Comprehensive Unit Test Suite for Project 09: Suffix, FM-Index, and Blocked DP Engine.

Covers four mandatory verification groups:
1. Smoke & Boundary conditions (empty text, single char, empty pattern set, longer pattern).
2. Correctness vs. Brute-Force Oracles (naive slice scan, str.find, exact Gotoh & enumerative alignment).
3. Pathological & Adversarial cases (monochromatic, periodic, overlapping Aho-Corasick, null bytes).
4. Structural Invariants (Kasai LCP identity, LF bijection, monotonic FM-Index memory shrinkage).
"""

from __future__ import annotations

import pathlib
import random
import sys
import tracemalloc
import unittest
from typing import List, Tuple

_SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from suffix_dp_engine import (  # noqa: E402
    AhoCorasickMatcher,
    FMIndex,
    SeedAndExtendAligner,
    SuffixArrayIndex,
    blocked_banded_align,
    gotoh_affine_align,
)


def _naive_multi_search(text: str, patterns: List[str]) -> List[Tuple[int, str]]:
    hits: List[Tuple[int, str]] = []
    for pat in set(patterns):
        start = 0
        while True:
            idx = text.find(pat, start)
            if idx == -1:
                break
            hits.append((idx, pat))
            start = idx + 1
    hits.sort(key=lambda item: (item[0], item[1]))
    return hits


def _naive_locate(text: str, pattern: str) -> List[int]:
    if not pattern:
        return []
    out: List[int] = []
    start = 0
    while True:
        idx = text.find(pattern, start)
        if idx == -1:
            break
        out.append(idx)
        start = idx + 1
    return out


def _score_aligned_pair(
    a_aln: str,
    b_aln: str,
    match: int,
    mismatch: int,
    gap_open: int,
    gap_extend: int,
) -> int:
    score = 0
    gap_a = False
    gap_b = False
    for ca, cb in zip(a_aln, b_aln):
        if ca == "-":
            score += gap_extend if gap_a else (gap_open + gap_extend)
            gap_a = True
            gap_b = False
        elif cb == "-":
            score += gap_extend if gap_b else (gap_open + gap_extend)
            gap_b = True
            gap_a = False
        else:
            score += match if ca == cb else mismatch
            gap_a = False
            gap_b = False
    return score


def _brute_force_affine_score(
    seq_a: str,
    seq_b: str,
    match: int = 2,
    mismatch: int = -1,
    gap_open: int = -3,
    gap_extend: int = -1,
) -> int:
    """Exhaustive recursive oracle over all valid gapped alignments for small strings."""
    m, n = len(seq_a), len(seq_b)

    def rec(i: int, j: int, prev_state: str) -> int:
        if i == m and j == n:
            return 0
        best = -(10**12)
        if i < m and j < n:
            sub = match if seq_a[i] == seq_b[j] else mismatch
            best = max(best, sub + rec(i + 1, j + 1, "M"))
        if j < n:
            pen = gap_extend if prev_state == "E" else (gap_open + gap_extend)
            best = max(best, pen + rec(i, j + 1, "E"))
        if i < m:
            pen = gap_extend if prev_state == "F" else (gap_open + gap_extend)
            best = max(best, pen + rec(i + 1, j, "F"))
        return best

    return rec(0, 0, "M")


class TestSuffixAndDpEngine(unittest.TestCase):
    """Test suite for Project 09 sequence indexing and alignment algorithms."""

    def test_01_smoke_and_boundary_inputs(self) -> None:
        # Empty pattern set in Aho-Corasick
        empty_ac = AhoCorasickMatcher([])
        self.assertEqual(empty_ac.search("ACGTACGT"), [])
        self.assertEqual(empty_ac.search(""), [])

        with self.assertRaises(ValueError):
            AhoCorasickMatcher(["valid", ""])

        # Empty text in SuffixArrayIndex & FMIndex
        sa_empty = SuffixArrayIndex("")
        self.assertEqual(sa_empty.sa, [])
        self.assertEqual(sa_empty.lcp, [])
        self.assertEqual(sa_empty.longest_repeated_substring(), "")
        self.assertEqual(sa_empty.bsearch_count("A"), 0)

        fm_empty = FMIndex("", sa_sample_rate=4)
        self.assertEqual(fm_empty.count("A"), 0)
        self.assertEqual(fm_empty.locate("A"), [])

        # Single-character text & pattern longer than text
        sa_single = SuffixArrayIndex("A")
        self.assertEqual(sa_single.sa, [0])
        self.assertEqual(sa_single.bsearch_count("A"), 1)
        self.assertEqual(sa_single.bsearch_count("AA"), 0)
        self.assertEqual(sa_single.bsearch_count("Z"), 0)

        fm_single = FMIndex("A", sa_sample_rate=2)
        self.assertEqual(fm_single.locate("A"), [0])
        self.assertEqual(fm_single.locate("AA"), [])
        self.assertEqual(fm_single.locate("Z"), [])

        # Empty sequences in DP aligners
        g_empty = gotoh_affine_align("", "ACG")
        self.assertEqual(g_empty.aligned_a, "---")
        self.assertEqual(g_empty.aligned_b, "ACG")
        self.assertEqual(g_empty.score, -6)

        b_empty = blocked_banded_align("", "ACG", band_width=2, block_size=2)
        self.assertEqual(b_empty.score, g_empty.score)
        self.assertEqual(b_empty.aligned_a, g_empty.aligned_a)

    def test_02_oracles_aho_corasick_sa_and_fm_index(self) -> None:
        rng = random.Random(2026)
        alphabet = "ACGT"
        # Build a 10th Fibonacci word over {A, B} as well as random DNA strings
        f0, f1 = "A", "B"
        for _ in range(8):
            f0, f1 = f1, f1 + f0
        fib_word = f1

        rand_dna = "".join(rng.choice(alphabet) for _ in range(180))
        patterns = ["ACG", "CGTA", "A", "TT", "GGGG", "ACGTA"]
        ac = AhoCorasickMatcher(patterns)
        self.assertEqual(ac.search(rand_dna), _naive_multi_search(rand_dna, patterns))

        for text in [rand_dna, fib_word]:
            sa_idx = SuffixArrayIndex(text)
            fm_idx = FMIndex(text, sa_sample_rate=4, occ_step=8)
            # Exhaustively check all distinct substrings of length 1..6 (and random longer ones)
            seen_subs = set()
            for length in range(1, min(7, len(text) + 1)):
                for i in range(len(text) - length + 1):
                    seen_subs.add(text[i : i + length])
            seen_subs.add("ZZZZ")
            seen_subs.add(text + "X")

            for sub in sorted(seen_subs):
                expected = _naive_locate(text, sub)
                self.assertEqual(sa_idx.bsearch_count(sub), len(expected))
                self.assertEqual(sa_idx.bsearch_locate(sub), expected)
                self.assertEqual(fm_idx.count(sub), len(expected))
                self.assertEqual(fm_idx.locate(sub), expected)

    def test_03_alignment_oracles_and_seed_and_extend(self) -> None:
        rng = random.Random(909)
        for _ in range(12):
            len_a = rng.randint(2, 5)
            len_b = rng.randint(2, 5)
            seq_a = "".join(rng.choice("ACGT") for _ in range(len_a))
            seq_b = "".join(rng.choice("ACGT") for _ in range(len_b))

            brute_score = _brute_force_affine_score(seq_a, seq_b)
            gotoh_res = gotoh_affine_align(seq_a, seq_b)
            self.assertEqual(gotoh_res.score, brute_score)
            self.assertEqual(gotoh_res.aligned_a.replace("-", ""), seq_a)
            self.assertEqual(gotoh_res.aligned_b.replace("-", ""), seq_b)
            self.assertEqual(
                _score_aligned_pair(gotoh_res.aligned_a, gotoh_res.aligned_b, 2, -1, -3, -1),
                gotoh_res.score,
            )

            for block_sz in (1, 2, 4, 16):
                wide_banded = blocked_banded_align(
                    seq_a, seq_b, band_width=max(len_a, len_b) + 1, block_size=block_sz
                )
                self.assertEqual(wide_banded.score, brute_score)
                self.assertEqual(wide_banded.aligned_a.replace("-", ""), seq_a)
                self.assertEqual(wide_banded.aligned_b.replace("-", ""), seq_b)
                self.assertEqual(
                    _score_aligned_pair(
                        wide_banded.aligned_a, wide_banded.aligned_b, 2, -1, -3, -1
                    ),
                    wide_banded.score,
                )

        # Larger exact Gotoh vs wide-band blocked_banded_align across multi-tile dimensions
        seq_x = "".join(rng.choice("ACGT") for _ in range(55))
        seq_y = "".join(rng.choice("ACGT") for _ in range(49))
        ref_gotoh = gotoh_affine_align(seq_x, seq_y)
        for b_sz in (7, 16, 32):
            res_blk = blocked_banded_align(seq_x, seq_y, band_width=60, block_size=b_sz)
            self.assertEqual(res_blk.score, ref_gotoh.score)
            self.assertEqual(res_blk.aligned_a.replace("-", ""), seq_x)
            self.assertEqual(res_blk.aligned_b.replace("-", ""), seq_y)

        # SeedAndExtendAligner on a 1500-bp reference with a mutated 80-bp query
        ref = "".join(rng.choice("ACGT") for _ in range(1500))
        true_start = 620
        query_list = list(ref[true_start : true_start + 80])
        query_list[25] = "T" if query_list[25] != "T" else "A"
        query_list[55] = "G" if query_list[55] != "G" else "C"
        query = "".join(query_list)

        aligner = SeedAndExtendAligner(ref, kmer_len=8, band_width=8, block_size=16)
        aln = aligner.align(query)
        self.assertFalse(aln.used_fallback)
        self.assertGreater(aln.chain_length, 0)
        self.assertLessEqual(aln.ref_start, true_start)
        self.assertGreaterEqual(aln.ref_end, true_start + 80)
        self.assertEqual(aln.aligned_query.replace("-", ""), query)
        self.assertLess(aln.cells_evaluated, len(ref) * len(query) // 10)

        # Fallback path when no exact k-mer seeds match
        fallback_aln = aligner.align("ZZZZZZZZZZZZ")
        self.assertTrue(fallback_aln.used_fallback)
        self.assertEqual(fallback_aln.aligned_query.replace("-", ""), "ZZZZZZZZZZZZ")

    def test_04_pathological_cases_and_invariants(self) -> None:
        # Overlapping Aho-Corasick patterns + monochromatic string
        overlap_pats = ["a", "ab", "abc", "bc", "aa", "aaa"]
        ac = AhoCorasickMatcher(overlap_pats)
        for text in ["aaabcbc", "aaaaaa", "abababc"]:
            self.assertEqual(ac.search(text), _naive_multi_search(text, overlap_pats))

        # Pathological monochromatic & periodic suffix arrays + Kasai LCP invariant
        for text in ["A" * 160, "AB" * 80, "banana\x00bandana"]:
            sa_idx = SuffixArrayIndex(text)
            n = len(text)
            self.assertEqual(sorted(sa_idx.sa), list(range(n)))
            self.assertEqual(sa_idx.lcp[0], 0)
            for i in range(1, n):
                s1 = text[sa_idx.sa[i - 1] :]
                s2 = text[sa_idx.sa[i] :]
                self.assertLess(s1, s2)
                exact_lcp = 0
                while exact_lcp < len(s1) and exact_lcp < len(s2) and s1[exact_lcp] == s2[exact_lcp]:
                    exact_lcp += 1
                self.assertEqual(sa_idx.lcp[i], exact_lcp)

        self.assertEqual(SuffixArrayIndex("banana").longest_repeated_substring(), "ana")
        self.assertEqual(SuffixArrayIndex("abcdef").longest_repeated_substring(), "")

        # FMIndex LF bijection invariant & non-retention of full suffix array
        fm = FMIndex("mississippi_mississippi", sa_sample_rate=4)
        self.assertFalse(hasattr(fm, "sa"))
        lf_images = [fm.lf(i) for i in range(fm.n + 1)]
        self.assertEqual(sorted(lf_images), list(range(fm.n + 1)))

        # Monotonic memory reduction as sa_sample_rate grows
        rng = random.Random(77)
        big_text = "".join(rng.choice("ACGT") for _ in range(4000))
        sample_counts: List[int] = []
        peak_bytes: List[int] = []
        for rate in (1, 2, 4, 8, 16):
            tracemalloc.start()
            idx_obj = FMIndex(big_text, sa_sample_rate=rate, occ_step=32)
            curr_mem, _ = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            sample_counts.append(len(idx_obj._sampled_sa))
            peak_bytes.append(curr_mem)
            self.assertEqual(idx_obj.locate(big_text[500:512]), _naive_locate(big_text, big_text[500:512]))

        for a, b in zip(sample_counts, sample_counts[1:]):
            self.assertGreater(a, b)
        for m_prev, m_next in zip(peak_bytes, peak_bytes[1:]):
            self.assertGreater(m_prev, m_next)


if __name__ == "__main__":
    unittest.main(verbosity=2)
