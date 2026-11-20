"""
Suffix Structures, Multi-Pattern Automata, and Cache-Blocked Sequence Alignment Engine
======================================================================================

Pure Python 3 standard-library engine synthesizing three algorithmic paradigms:
1. String Algorithms:
   - Aho-Corasick multi-pattern automaton with dictionary/exit links.
   - O(n log n) prefix-doubling Suffix Array via counting sort + O(n) Kasai LCP array.
   - Compressed FM-Index (BWT + checkpointed Occ table + text-position SA sampling).
2. Dynamic Programming & Computational Genomics:
   - Exact Gotoh (1982) affine-gap global alignment with (H, E, F) recurrences.
   - Seed-and-extend alignment via FM-index k-mer seeding and 1D collinear chaining.
3. Cache-Conscious / Block-Tiled Execution:
   - B x B cache-blocked banded DP restricting active boundary working set to O(B)
     and traceback storage to O((m + n) * band_width).
"""

from __future__ import annotations

from array import array
from bisect import bisect_left
from collections import deque
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


_NEG_INF = -(10**15)


def _compute_affine_score(
    aligned_a: str,
    aligned_b: str,
    match: int,
    mismatch: int,
    gap_open: int,
    gap_extend: int,
) -> int:
    """Computes the exact Gotoh affine-gap score of two aligned gapped strings."""
    if len(aligned_a) != len(aligned_b):
        raise ValueError("Aligned sequences must have identical lengths.")
    score = 0
    in_gap_a = False
    in_gap_b = False
    for ca, cb in zip(aligned_a, aligned_b):
        if ca == "-" and cb == "-":
            raise ValueError("Aligned columns cannot both contain gap characters.")
        if ca == "-":
            score += gap_extend if in_gap_a else (gap_open + gap_extend)
            in_gap_a = True
            in_gap_b = False
        elif cb == "-":
            score += gap_extend if in_gap_b else (gap_open + gap_extend)
            in_gap_b = True
            in_gap_a = False
        else:
            score += match if ca == cb else mismatch
            in_gap_a = False
            in_gap_b = False
    return score


class AhoCorasickMatcher:
    """
    Aho-Corasick multi-pattern finite automaton with precomputed dictionary/exit links.

    Methodology:
        1. Insert each unique non-empty pattern into a character trie.
        2. Run BFS from root state 0 to construct failure links `fail[u]` pointing to
           the longest proper suffix of `u`'s prefix present in the trie.
        3. Precompute compressed dictionary/exit links `dict_link[u]` pointing to the
           nearest strict suffix along `fail[u]` that owns at least one terminal pattern.

    Invariants:
        - `fail[0] == 0` and `dict_link[0] == 0`.
        - For every state `u > 0`, `depth(fail[u]) < depth(u)`.
        - Every pattern occurrence ending at index `i` is reachable in O(1) per match
          by following `u -> dict_link[u] -> ...` without scanning non-output failure states.

    Time Complexity:
        - Build: O(sum(|P_i|) * log |Sigma|) worst-case (O(sum(|P_i|)) with hash trie).
        - Search: O(|T| + z log z) where `z` is the number of reported matches
          (O(|T| + z) for traversal + emission, O(z log z) for deterministic sorting).
    Space Complexity:
        - O(sum(|P_i|)) trie states, failure links, and output lists.
    """

    def __init__(self, patterns: Iterable[str]) -> None:
        unique_patterns: List[str] = []
        seen: set[str] = set()
        for pat in patterns:
            if not isinstance(pat, str):
                raise TypeError("All patterns must be strings.")
            if pat == "":
                raise ValueError("Patterns for AhoCorasickMatcher must be non-empty.")
            if pat not in seen:
                seen.add(pat)
                unique_patterns.append(pat)

        self._patterns: Tuple[str, ...] = tuple(unique_patterns)
        self._children: List[Dict[str, int]] = [{}]
        self._fail: List[int] = [0]
        self._dict_link: List[int] = [0]
        self._output: List[List[int]] = [[]]

        for pat_idx, pat in enumerate(self._patterns):
            state = 0
            for ch in pat:
                nxt = self._children[state].get(ch)
                if nxt is None:
                    nxt = len(self._children)
                    self._children[state][ch] = nxt
                    self._children.append({})
                    self._fail.append(0)
                    self._dict_link.append(0)
                    self._output.append([])
                state = nxt
            self._output[state].append(pat_idx)

        self._build_links()

    def _build_links(self) -> None:
        queue: deque[int] = deque()
        for ch, nxt in self._children[0].items():
            self._fail[nxt] = 0
            self._dict_link[nxt] = 0
            queue.append(nxt)

        while queue:
            u = queue.popleft()
            for ch, v in self._children[u].items():
                f = self._fail[u]
                while f != 0 and ch not in self._children[f]:
                    f = self._fail[f]
                self._fail[v] = self._children[f].get(ch, 0)
                f_v = self._fail[v]
                if self._output[f_v]:
                    self._dict_link[v] = f_v
                else:
                    self._dict_link[v] = self._dict_link[f_v]
                queue.append(v)

        assert self._fail[0] == 0 and self._dict_link[0] == 0

    @property
    def patterns(self) -> Tuple[str, ...]:
        """Returns the tuple of deduplicated patterns indexed by the automaton."""
        return self._patterns

    @property
    def num_states(self) -> int:
        """Returns total number of trie states including root 0."""
        return len(self._children)

    def search(self, text: str) -> List[Tuple[int, str]]:
        """
        Finds all occurrences (including overlapping ones) of indexed patterns in `text`.

        Returns:
            Sorted list of `(start_index, pattern)` pairs in deterministic order.
        """
        if not self._patterns or not text:
            return []

        matches: List[Tuple[int, str]] = []
        state = 0
        for idx, ch in enumerate(text):
            while state != 0 and ch not in self._children[state]:
                state = self._fail[state]
            state = self._children[state].get(ch, 0)

            cur = state
            if not self._output[cur]:
                cur = self._dict_link[cur]
            while cur != 0:
                for pat_idx in self._output[cur]:
                    pat = self._patterns[pat_idx]
                    matches.append((idx - len(pat) + 1, pat))
                cur = self._dict_link[cur]

        matches.sort(key=lambda item: (item[0], item[1]))
        return matches


def _build_sa_with_sentinel(text: str) -> List[int]:
    """
    Constructs the Suffix Array of `text + sentinel` in O(n log n) worst-case time
    using coordinate-compressed two-pass prefix-doubling counting sort.

    The sentinel is mapped to rank `0` and all characters of `text` are mapped to
    ranks `>= 1` in Unicode code-point order, so arbitrary characters (including '\\0')
    are handled safely and `sa[0] == len(text)` always holds.
    """
    n = len(text)
    if n == 0:
        return [0]

    unique_chars = sorted(set(text))
    char_to_rank = {ch: idx + 1 for idx, ch in enumerate(unique_chars)}
    m = n + 1
    s = [char_to_rank[ch] for ch in text] + [0]
    classes = len(unique_chars) + 1

    sa = [0] * m
    cnt = [0] * max(classes, m)
    for val in s:
        cnt[val] += 1
    for i in range(1, classes):
        cnt[i] += cnt[i - 1]
    for i in range(m - 1, -1, -1):
        val = s[i]
        cnt[val] -= 1
        sa[cnt[val]] = i

    rk = list(s)
    rk_new = [0] * m
    pn = [0] * m

    h = 1
    while h < m:
        for i in range(m):
            pos = sa[i] - h
            if pos < 0:
                pos += m
            pn[i] = pos

        for i in range(classes):
            cnt[i] = 0
        for i in range(m):
            cnt[rk[pn[i]]] += 1
        for i in range(1, classes):
            cnt[i] += cnt[i - 1]
        for i in range(m - 1, -1, -1):
            x = pn[i]
            r = rk[x]
            cnt[r] -= 1
            sa[cnt[r]] = x

        rk_new[sa[0]] = 0
        classes = 1
        for i in range(1, m):
            cur = sa[i]
            prev = sa[i - 1]
            cur_next = cur + h
            if cur_next >= m:
                cur_next -= m
            prev_next = prev + h
            if prev_next >= m:
                prev_next -= m
            if rk[cur] != rk[prev] or rk[cur_next] != rk[prev_next]:
                classes += 1
            rk_new[cur] = classes - 1

        rk, rk_new = rk_new, rk
        if classes == m:
            break
        h <<= 1

    assert sa[0] == n
    return sa


class SuffixArrayIndex:
    """
    O(n log n) Suffix Array and O(n) Kasai LCP Array index for a reference string.

    Invariants:
        - `len(sa) == len(text)` and `sa` is a permutation of `range(len(text))`.
        - For all `1 <= i < len(text)`: `text[sa[i-1]:] < text[sa[i]:]`.
        - `lcp[0] == 0`, and for all `1 <= i < len(text)`:
          `lcp[i] == longest_common_prefix(text[sa[i-1]:], text[sa[i]:])`.

    Time Complexity:
        - Construction: O(n log n) via prefix-doubling counting sort + O(n) Kasai LCP.
        - `bsearch_count(pattern)`: O(|P| log n).
        - `longest_repeated_substring()`: O(n).
    Space Complexity:
        - O(n) words for `sa` and `lcp`.
    """

    def __init__(self, text: str) -> None:
        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        self.text: str = text
        self.n: int = len(text)
        self.sa: List[int] = self.build_sa(text)
        self.lcp: List[int] = self.build_lcp_kasai(text, self.sa)

    @staticmethod
    def build_sa(text: str) -> List[int]:
        """Builds the suffix array of `text` (excluding sentinel) in O(n log n) time."""
        if not text:
            return []
        sa_with_sentinel = _build_sa_with_sentinel(text)
        return sa_with_sentinel[1:]

    @staticmethod
    def build_lcp_kasai(text: str, sa: Sequence[int]) -> List[int]:
        """
        Computes Kasai's LCP array in O(n) time where `lcp[0] = 0` and
        `lcp[i] = lcp_len(text[sa[i-1]:], text[sa[i]:])` for `i >= 1`.
        """
        n = len(text)
        if n == 0:
            return []
        if len(sa) != n:
            raise ValueError("sa length must equal text length.")

        rank_pos = [0] * n
        for i, suf in enumerate(sa):
            rank_pos[suf] = i

        lcp = [0] * n
        h = 0
        for i in range(n):
            r = rank_pos[i]
            if r == 0:
                h = 0
                continue
            j = sa[r - 1]
            while i + h < n and j + h < n and text[i + h] == text[j + h]:
                h += 1
            lcp[r] = h
            if h > 0:
                h -= 1
        return lcp

    def longest_repeated_substring(self) -> str:
        """Returns a longest substring occurring at least twice in `text` (or '' if none)."""
        if self.n < 2:
            return ""
        best_len = 0
        best_idx = 0
        for i in range(1, self.n):
            if self.lcp[i] > best_len:
                best_len = self.lcp[i]
                best_idx = i
        if best_len == 0:
            return ""
        start = self.sa[best_idx]
        return self.text[start : start + best_len]

    def _compare_suffix(self, suf_start: int, pattern: str) -> int:
        """Compares `text[suf_start : suf_start + len(pattern)]` against `pattern` in O(|P|)."""
        p_len = len(pattern)
        avail = self.n - suf_start
        limit = p_len if p_len < avail else avail
        text = self.text
        for j in range(limit):
            ca = text[suf_start + j]
            cb = pattern[j]
            if ca < cb:
                return -1
            if ca > cb:
                return 1
        if avail < p_len:
            return -1
        return 0

    def _lower_bound(self, pattern: str) -> int:
        lo, hi = 0, self.n
        while lo < hi:
            mid = (lo + hi) >> 1
            if self._compare_suffix(self.sa[mid], pattern) < 0:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def _upper_bound(self, pattern: str) -> int:
        lo, hi = 0, self.n
        while lo < hi:
            mid = (lo + hi) >> 1
            if self._compare_suffix(self.sa[mid], pattern) <= 0:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def bsearch_count(self, pattern: str) -> int:
        """Counts exact occurrences of `pattern` in `text` in O(|P| log n) time."""
        if not pattern or self.n == 0:
            return 0
        return self._upper_bound(pattern) - self._lower_bound(pattern)

    def bsearch_locate(self, pattern: str) -> List[int]:
        """Returns sorted 0-based start positions of `pattern` in `text`."""
        if not pattern or self.n == 0:
            return []
        lo = self._lower_bound(pattern)
        hi = self._upper_bound(pattern)
        return sorted(self.sa[lo:hi])


class FMIndex:
    """
    Compressed Full-Text FM-Index using Burrows-Wheeler Transform, checkpointed
    rank/occurrence tables, and text-position Suffix Array sampling.

    Methodology:
        - Appends a sentinel token (`""`, strictly smaller than all 1-char symbols)
          and constructs the BWT from a temporary O(n log n) suffix array, which is
          then discarded.
        - Stores `sampled_sa` only at BWT indices `i` where `sa[i] % sa_sample_rate == 0`.
          Because `0 % sa_sample_rate == 0`, every LF-walk reaches a sampled position
          in at most `sa_sample_rate - 1` steps without wrapping past index 0.

    Invariants:
        - `lf(i)` is a strict bijection on `[0, len(text)]`.
        - Backward search maintains half-open SA interval `[l, r)`.
        - Full suffix array is NOT retained on `self`.

    Time Complexity:
        - Construction: O(n log n).
        - `count(pattern)`: O(|P| * occ_step).
        - `locate(pattern)`: O(|P| * occ_step + occ * sa_sample_rate * occ_step).
    Space Complexity:
        - O(n + |Sigma| * (n / occ_step) + n / sa_sample_rate).
    """

    def __init__(self, text: str, sa_sample_rate: int = 4, occ_step: int = 32) -> None:
        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        if sa_sample_rate < 1:
            raise ValueError("sa_sample_rate must be >= 1.")
        if occ_step < 1:
            raise ValueError("occ_step must be >= 1.")

        self.n: int = len(text)
        self.sa_sample_rate: int = sa_sample_rate
        self.occ_step: int = occ_step
        n_total = self.n + 1
        self._n_total: int = n_total

        sa_full = _build_sa_with_sentinel(text)

        # Build BWT and text-position sampled SA; drop full SA afterwards.
        bwt_list: List[str] = [""] * n_total
        sampled_indices = array("I")
        sampled_positions = array("I")
        counts: Dict[str, int] = {}

        for i, pos in enumerate(sa_full):
            ch = text[pos - 1] if pos > 0 else ""
            bwt_list[i] = ch
            counts[ch] = counts.get(ch, 0) + 1
            if pos % sa_sample_rate == 0:
                sampled_indices.append(i)
                sampled_positions.append(pos)

        del sa_full

        # Store only sampled SA entries (monotonically smaller as sample_rate grows).
        self._sampled_sa: Dict[int, int] = {
            idx: pos for idx, pos in zip(sampled_indices, sampled_positions)
        }
        del sampled_indices, sampled_positions
        # Store BWT compactly as a single string with sentinel mapped if absent, or tuple
        # of characters; tuple/list of 1-char strings + "" handles arbitrary Unicode.
        self._bwt: Tuple[str, ...] = tuple(bwt_list)

        # Build C table (cumulative count of characters strictly smaller than ch).
        self._c_table: Dict[str, int] = {}
        cumulative = 0
        for ch in sorted(counts):
            self._c_table[ch] = cumulative
            cumulative += counts[ch]

        # Build checkpointed Occ table every `occ_step` positions.
        num_cp = (n_total // occ_step) + 1
        self._occ_checkpoints: Dict[str, array] = {
            ch: array("I", [0]) * num_cp for ch in self._c_table
        }
        running: Dict[str, int] = {ch: 0 for ch in self._c_table}
        for i, ch in enumerate(self._bwt):
            if i % occ_step == 0:
                cp_idx = i // occ_step
                for sym, val in running.items():
                    self._occ_checkpoints[sym][cp_idx] = val
            running[ch] += 1
        if n_total % occ_step == 0:
            cp_idx = n_total // occ_step
            for sym, val in running.items():
                self._occ_checkpoints[sym][cp_idx] = val

    def occ(self, ch: str, pos: int) -> int:
        """Returns number of occurrences of `ch` in `bwt[0 : pos]`."""
        if pos <= 0:
            return 0
        if pos > self._n_total:
            pos = self._n_total
        cp = self._occ_checkpoints.get(ch)
        if cp is None:
            return 0
        block = pos // self.occ_step
        base = block * self.occ_step
        count = cp[block]
        bwt = self._bwt
        for idx in range(base, pos):
            if bwt[idx] == ch:
                count += 1
        return count

    def lf(self, idx: int) -> int:
        """Last-to-First (LF) mapping `C[bwt[idx]] + occ(bwt[idx], idx)`."""
        if idx < 0 or idx >= self._n_total:
            raise IndexError(f"BWT index {idx} out of range [0, {self._n_total}).")
        ch = self._bwt[idx]
        return self._c_table[ch] + self.occ(ch, idx)

    def _backward_search_range(self, pattern: str) -> Tuple[int, int]:
        if not pattern or self.n == 0:
            return (0, 0)
        l = 0
        r = self._n_total
        c_table = self._c_table
        for ch in reversed(pattern):
            c_base = c_table.get(ch)
            if c_base is None:
                return (0, 0)
            l = c_base + self.occ(ch, l)
            r = c_base + self.occ(ch, r)
            if l >= r:
                return (0, 0)
        return (l, r)

    def count(self, pattern: str) -> int:
        """Counts exact occurrences of `pattern` using backward search."""
        l, r = self._backward_search_range(pattern)
        return r - l

    def locate(self, pattern: str) -> List[int]:
        """Returns sorted 0-based start positions of `pattern` via sampled LF walks."""
        l, r = self._backward_search_range(pattern)
        if l >= r:
            return []
        positions: List[int] = []
        sampled = self._sampled_sa
        for idx in range(l, r):
            cur = idx
            steps = 0
            while cur not in sampled:
                cur = self.lf(cur)
                steps += 1
            positions.append(sampled[cur] + steps)
        positions.sort()
        return positions


@dataclass(frozen=True)
class AlignmentResult:
    """Result of global or banded affine-gap sequence alignment."""

    score: int
    aligned_a: str
    aligned_b: str
    cells_evaluated: int = 0


def gotoh_affine_align(
    seq_a: str,
    seq_b: str,
    match: int = 2,
    mismatch: int = -1,
    gap_open: int = -3,
    gap_extend: int = -1,
) -> AlignmentResult:
    """
    Exact Gotoh (1982) global alignment with affine gap penalty W(k) = gap_open + k * gap_extend.

    Methodology:
        Maintains three DP matrices `(H, E, F)` where:
        - `E[i][j]`: best alignment ending with a gap in `seq_a` (consuming `seq_b[j-1]`).
        - `F[i][j]`: best alignment ending with a gap in `seq_b` (consuming `seq_a[i-1]`).
        - `H[i][j]`: best overall alignment of `seq_a[:i]` and `seq_b[:j]`.

    Invariants:
        - `gap_open <= 0` and `gap_extend <= 0`.
        - Re-scoring `(aligned_a, aligned_b)` yields `score` exactly.

    Time Complexity: O(|seq_a| * |seq_b|).
    Space Complexity: O(|seq_a| * |seq_b|).
    """
    if gap_open > 0 or gap_extend > 0:
        raise ValueError("gap_open and gap_extend must be <= 0.")

    m = len(seq_a)
    n = len(seq_b)

    H = [[_NEG_INF] * (n + 1) for _ in range(m + 1)]
    E = [[_NEG_INF] * (n + 1) for _ in range(m + 1)]
    F = [[_NEG_INF] * (n + 1) for _ in range(m + 1)]

    H[0][0] = 0
    for j in range(1, n + 1):
        val = gap_open + j * gap_extend
        H[0][j] = val
        E[0][j] = val
    for i in range(1, m + 1):
        val = gap_open + i * gap_extend
        H[i][0] = val
        F[i][0] = val

    open_extend = gap_open + gap_extend
    for i in range(1, m + 1):
        ca = seq_a[i - 1]
        H_prev = H[i - 1]
        F_prev = F[i - 1]
        H_cur = H[i]
        E_cur = E[i]
        F_cur = F[i]
        for j in range(1, n + 1):
            e_open = H_cur[j - 1] + open_extend
            e_ext = E_cur[j - 1] + gap_extend
            e_val = e_open if e_open >= e_ext else e_ext
            E_cur[j] = e_val

            f_open = H_prev[j] + open_extend
            f_ext = F_prev[j] + gap_extend
            f_val = f_open if f_open >= f_ext else f_ext
            F_cur[j] = f_val

            sub = match if ca == seq_b[j - 1] else mismatch
            diag = H_prev[j - 1] + sub
            best = diag if diag >= e_val else e_val
            if f_val > best:
                best = f_val
            H_cur[j] = best

    # State-aware traceback from (m, n, 'H').
    out_a: List[str] = []
    out_b: List[str] = []
    i, j = m, n
    state = "H"
    while i > 0 or j > 0:
        if state == "H":
            if i > 0 and j > 0:
                sub = match if seq_a[i - 1] == seq_b[j - 1] else mismatch
                if H[i][j] == H[i - 1][j - 1] + sub:
                    out_a.append(seq_a[i - 1])
                    out_b.append(seq_b[j - 1])
                    i -= 1
                    j -= 1
                    continue
            if j > 0 and H[i][j] == E[i][j]:
                state = "E"
            else:
                state = "F"
        elif state == "E":
            out_a.append("-")
            out_b.append(seq_b[j - 1])
            if j == 1 or E[i][j] == H[i][j - 1] + open_extend:
                state = "H"
            j -= 1
        else:  # state == "F"
            out_a.append(seq_a[i - 1])
            out_b.append("-")
            if i == 1 or F[i][j] == H[i - 1][j] + open_extend:
                state = "H"
            i -= 1

    out_a.reverse()
    out_b.reverse()
    aligned_a = "".join(out_a)
    aligned_b = "".join(out_b)
    return AlignmentResult(
        score=H[m][n],
        aligned_a=aligned_a,
        aligned_b=aligned_b,
        cells_evaluated=m * n,
    )


def blocked_banded_align(
    seq_a: str,
    seq_b: str,
    band_width: int,
    block_size: int = 16,
    match: int = 2,
    mismatch: int = -1,
    gap_open: int = -3,
    gap_extend: int = -1,
) -> AlignmentResult:
    """
    Cache-blocked B x B tiled banded Gotoh affine-gap global alignment.

    Methodology:
        Partitions the `(m + 1) x (n + 1)` DP grid into `B x B` tiles (`B = block_size`),
        skipping any tile completely outside `|i - j| <= effective_band` where
        `effective_band = max(band_width, abs(m - n))`. Inside each active tile,
        computation uses O(B) active boundary vectors (`top` and `left` strips of
        size `<= B + 1`), while storing compact 1-byte traceback codes only inside
        the band corridor.

    Invariants:
        - When `band_width >= max(len(seq_a), len(seq_b))`, all cells are evaluated and
          the score matches `gotoh_affine_align` identically.
        - Traceback storage uses O((m + n) * effective_band) bytes instead of O(m * n).

    Time Complexity: O((m + n) * effective_band).
    Space Complexity: O(B^2 + (m + n) * effective_band) bytes (O(B) active DP tile strip).
    """
    if band_width < 0:
        raise ValueError("band_width must be >= 0.")
    if block_size < 1:
        raise ValueError("block_size must be >= 1.")
    if gap_open > 0 or gap_extend > 0:
        raise ValueError("gap_open and gap_extend must be <= 0.")

    m = len(seq_a)
    n = len(seq_b)
    w = max(band_width, abs(m - n))
    open_extend = gap_open + gap_extend

    # Compact per-row band bounds [lo_j, hi_j] for i in 0..m.
    row_lo = [max(0, i - w) for i in range(m + 1)]
    row_hi = [min(n, i + w) for i in range(m + 1)]

    # Compact traceback codes per row within [row_lo[i], row_hi[i]].
    # Bit packing: bits 0..1 = H choice (0=diag, 1=E, 2=F), bit 2 = E from H (1) vs E (0),
    # bit 3 = F from H (1) vs F (0).
    tb_rows: List[bytearray] = [
        bytearray(row_hi[i] - row_lo[i] + 1) for i in range(m + 1)
    ]

    # Initialize row 0 within band.
    for j in range(1, row_hi[0] + 1):
        # H[0][j] = E[0][j]; H choice = 1 (E), E from H when j == 1.
        tb_rows[0][j - row_lo[0]] = 1 | (4 if j == 1 else 0)
    # Initialize col 0 within band.
    for i in range(1, min(m, w) + 1):
        # H[i][0] = F[i][0]; H choice = 2 (F), F from H when i == 1.
        tb_rows[i][0 - row_lo[i]] = 2 | (8 if i == 1 else 0)

    if m == 0 or n == 0:
        score = 0 if (m == 0 and n == 0) else (gap_open + (m + n) * gap_extend)
        if m == 0:
            return AlignmentResult(score=score, aligned_a="-" * n, aligned_b=seq_b, cells_evaluated=0)
        return AlignmentResult(score=score, aligned_a=seq_a, aligned_b="-" * m, cells_evaluated=0)

    # Active horizontal frontier across the current row-block strip: O(n) -> only band columns needed,
    # stored per column j in 0..n as the previous row-block bottom values.
    strip_H = [_NEG_INF] * (n + 1)
    strip_E = [_NEG_INF] * (n + 1)
    strip_F = [_NEG_INF] * (n + 1)
    strip_H[0] = 0
    for j in range(1, row_hi[0] + 1):
        val = gap_open + j * gap_extend
        strip_H[j] = val
        strip_E[j] = val

    B = block_size
    cells_evaluated = 0
    final_score = _NEG_INF

    for r0 in range(1, m + 1, B):
        r1 = min(m, r0 + B - 1)
        bh = r1 - r0 + 1

        # Determine active column span for this row block [r0..r1].
        blk_j_min = max(1, r0 - w)
        blk_j_max = min(n, r1 + w)

        # Left boundary for the first active column tile (column c0 - 1).
        # Aligned to tile boundary c0_start.
        c0_start = ((blk_j_min - 1) // B) * B + 1
        left_H = [_NEG_INF] * (bh + 1)
        left_E = [_NEG_INF] * (bh + 1)
        left_F = [_NEG_INF] * (bh + 1)
        left_H[0] = strip_H[c0_start - 1]
        left_E[0] = strip_E[c0_start - 1]
        left_F[0] = strip_F[c0_start - 1]
        if c0_start == 1:
            for di in range(1, bh + 1):
                gi = r0 + di - 1
                if gi <= w:
                    val = gap_open + gi * gap_extend
                    left_H[di] = val
                    left_F[di] = val

        for c0 in range(c0_start, blk_j_max + 1, B):
            c1 = min(n, c0 + B - 1)
            # Skip tiles completely outside band |i - j| <= w.
            if r0 - c1 > w or c0 - r1 > w:
                left_H = [strip_H[c1]] + [_NEG_INF] * bh
                left_E = [strip_E[c1]] + [_NEG_INF] * bh
                left_F = [strip_F[c1]] + [_NEG_INF] * bh
                for gj in range(c0, c1 + 1):
                    strip_H[gj] = _NEG_INF
                    strip_E[gj] = _NEG_INF
                    strip_F[gj] = _NEG_INF
                continue

            bw = c1 - c0 + 1

            # Load top boundary (row r0 - 1, cols c0 - 1 .. c1) into O(B) local buffer.
            top_H = [left_H[0]] + strip_H[c0 : c1 + 1]
            top_E = [left_E[0]] + strip_E[c0 : c1 + 1]
            top_F = [left_F[0]] + strip_F[c0 : c1 + 1]

            # Save next tile's left boundary (the rightmost column c1 of this tile).
            next_left_H = [_NEG_INF] * (bh + 1)
            next_left_E = [_NEG_INF] * (bh + 1)
            next_left_F = [_NEG_INF] * (bh + 1)
            next_left_H[0] = top_H[bw]
            next_left_E[0] = top_E[bw]
            next_left_F[0] = top_F[bw]

            # Rolling row buffers of size bw + 1 inside the B x B tile.
            prev_H = top_H
            prev_E = top_E
            prev_F = top_F

            for di in range(1, bh + 1):
                gi = r0 + di - 1
                ca = seq_a[gi - 1]
                lo_j = row_lo[gi]
                hi_j = row_hi[gi]
                tb_row = tb_rows[gi]

                cur_H = [_NEG_INF] * (bw + 1)
                cur_E = [_NEG_INF] * (bw + 1)
                cur_F = [_NEG_INF] * (bw + 1)
                cur_H[0] = left_H[di]
                cur_E[0] = left_E[di]
                cur_F[0] = left_F[di]

                dj_start = max(1, lo_j - c0 + 1)
                dj_end = min(bw, hi_j - c0 + 1)
                for dj in range(dj_start, dj_end + 1):
                    gj = c0 + dj - 1
                    cells_evaluated += 1

                    # E[gi][gj]
                    e_open = cur_H[dj - 1] + open_extend
                    e_ext = cur_E[dj - 1] + gap_extend
                    if e_open >= e_ext:
                        e_val = e_open
                        e_bit = 4
                    else:
                        e_val = e_ext
                        e_bit = 0
                    cur_E[dj] = e_val

                    # F[gi][gj]
                    f_open = prev_H[dj] + open_extend
                    f_ext = prev_F[dj] + gap_extend
                    if f_open >= f_ext:
                        f_val = f_open
                        f_bit = 8
                    else:
                        f_val = f_ext
                        f_bit = 0
                    cur_F[dj] = f_val

                    # H[gi][gj]
                    sub = match if ca == seq_b[gj - 1] else mismatch
                    diag = prev_H[dj - 1] + sub
                    if diag >= e_val and diag >= f_val:
                        h_val = diag
                        h_code = 0
                    elif e_val >= f_val:
                        h_val = e_val
                        h_code = 1
                    else:
                        h_val = f_val
                        h_code = 2
                    cur_H[dj] = h_val
                    tb_row[gj - lo_j] = h_code | e_bit | f_bit

                next_left_H[di] = cur_H[bw]
                next_left_E[di] = cur_E[bw]
                next_left_F[di] = cur_F[bw]
                prev_H = cur_H
                prev_E = cur_E
                prev_F = cur_F

            # Write bottom row of this tile back to horizontal frontier strip.
            for dj in range(1, bw + 1):
                gj = c0 + dj - 1
                strip_H[gj] = prev_H[dj]
                strip_E[gj] = prev_E[dj]
                strip_F[gj] = prev_F[dj]

            left_H = next_left_H
            left_E = next_left_E
            left_F = next_left_F

            if r1 == m and c1 == n:
                final_score = prev_H[bw]

        # Reset column 0 entry of strip_H/E/F to row r1 for next row-block strip.
        if r1 <= w:
            val = gap_open + r1 * gap_extend
            strip_H[0] = val
            strip_E[0] = _NEG_INF
            strip_F[0] = val
        else:
            strip_H[0] = _NEG_INF
            strip_E[0] = _NEG_INF
            strip_F[0] = _NEG_INF

    # Traceback through compact banded bytearrays.
    out_a: List[str] = []
    out_b: List[str] = []
    i, j = m, n
    state = "H"
    while i > 0 or j > 0:
        code = tb_rows[i][j - row_lo[i]]
        if state == "H":
            h_choice = code & 3
            if h_choice == 0:
                out_a.append(seq_a[i - 1])
                out_b.append(seq_b[j - 1])
                i -= 1
                j -= 1
            elif h_choice == 1:
                state = "E"
            else:
                state = "F"
        elif state == "E":
            out_a.append("-")
            out_b.append(seq_b[j - 1])
            state = "H" if (code & 4) else "E"
            j -= 1
        else:  # state == "F"
            out_a.append(seq_a[i - 1])
            out_b.append("-")
            state = "H" if (code & 8) else "F"
            i -= 1

    out_a.reverse()
    out_b.reverse()
    return AlignmentResult(
        score=final_score,
        aligned_a="".join(out_a),
        aligned_b="".join(out_b),
        cells_evaluated=cells_evaluated,
    )


@dataclass(frozen=True)
class SeededAlignmentResult:
    """Result returned by `SeedAndExtendAligner.align(query)`."""

    ref_start: int
    ref_end: int
    score: int
    aligned_ref: str
    aligned_query: str
    num_seeds: int
    chain_length: int
    cells_evaluated: int
    used_fallback: bool


class SeedAndExtendAligner:
    """
    FM-Index Seed-and-Extend Sequence Aligner combining:
    1. Exact k-mer seeding via compressed `FMIndex.locate`.
    2. 1D collinear anchor chaining DP (`r1 < r2` and `q1 < q2` with diagonal penalty).
    3. `blocked_banded_align` cache-blocked Gotoh extension over the localized window.

    Time Complexity:
        - Index build: O(N log N).
        - Query alignment: O((M / step) * k + S^2 + M * band_width), avoiding O(N * M) DP.
    Space Complexity:
        - O(N) compressed FM-Index + O(M * band_width) DP traceback.
    """

    def __init__(
        self,
        ref_text: str,
        kmer_len: int = 6,
        band_width: int = 8,
        block_size: int = 16,
        sa_sample_rate: int = 4,
        match: int = 2,
        mismatch: int = -1,
        gap_open: int = -3,
        gap_extend: int = -1,
    ) -> None:
        if kmer_len < 1:
            raise ValueError("kmer_len must be >= 1.")
        if band_width < 0:
            raise ValueError("band_width must be >= 0.")
        self.ref_text: str = ref_text
        self.kmer_len: int = kmer_len
        self.band_width: int = band_width
        self.block_size: int = block_size
        self.match: int = match
        self.mismatch: int = mismatch
        self.gap_open: int = gap_open
        self.gap_extend: int = gap_extend
        self.fm_index: FMIndex = FMIndex(ref_text, sa_sample_rate=sa_sample_rate)

    def _collect_anchors(self, query: str) -> List[Tuple[int, int]]:
        """Collects sorted `(ref_pos, query_pos)` exact k-mer seed anchors."""
        q_len = len(query)
        k = self.kmer_len
        if q_len < k or not self.ref_text:
            return []

        step = max(1, k // 2)
        positions = list(range(0, q_len - k + 1, step))
        if positions[-1] != q_len - k:
            positions.append(q_len - k)

        anchors: List[Tuple[int, int]] = []
        for q_pos in positions:
            kmer = query[q_pos : q_pos + k]
            hits = self.fm_index.locate(kmer)
            # Guard against repetitive seeds exploding O(S^2) chaining.
            if len(hits) > 64:
                hits = hits[:64]
            for r_pos in hits:
                anchors.append((r_pos, q_pos))
        anchors.sort()
        return anchors

    def _chain_anchors(self, anchors: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        """Finds the highest-scoring strictly collinear chain of anchors via 1D DP."""
        m = len(anchors)
        if m == 0:
            return []
        k = self.kmer_len
        dp = [float(k)] * m
        parent = [-1] * m

        best_idx = 0
        for i in range(m):
            ri, qi = anchors[i]
            best_val = float(k)
            best_p = -1
            # Bounded lookback window keeps chaining sub-quadratic on large genomes.
            j_start = max(0, i - 128)
            for j in range(i - 1, j_start - 1, -1):
                rj, qj = anchors[j]
                if rj < ri and qj < qi:
                    overlap = max(0, (rj + k) - ri, (qj + k) - qi)
                    gain = max(1, k - overlap)
                    diag_gap = abs((ri - qi) - (rj - qj))
                    cand = dp[j] + gain - 0.5 * diag_gap
                    if cand > best_val:
                        best_val = cand
                        best_p = j
            dp[i] = best_val
            parent[i] = best_p
            if best_val > dp[best_idx]:
                best_idx = i

        chain: List[Tuple[int, int]] = []
        cur = best_idx
        while cur != -1:
            chain.append(anchors[cur])
            cur = parent[cur]
        chain.reverse()
        return chain

    def align(self, query: str) -> SeededAlignmentResult:
        """
        Aligns `query` against `ref_text` using FM-index seeding, collinear chaining,
        and cache-blocked banded Gotoh extension.
        """
        if not self.ref_text or not query:
            res = blocked_banded_align(
                self.ref_text,
                query,
                band_width=self.band_width,
                block_size=self.block_size,
                match=self.match,
                mismatch=self.mismatch,
                gap_open=self.gap_open,
                gap_extend=self.gap_extend,
            )
            return SeededAlignmentResult(
                ref_start=0,
                ref_end=len(self.ref_text),
                score=res.score,
                aligned_ref=res.aligned_a,
                aligned_query=res.aligned_b,
                num_seeds=0,
                chain_length=0,
                cells_evaluated=res.cells_evaluated,
                used_fallback=True,
            )

        anchors = self._collect_anchors(query)
        if not anchors:
            res = blocked_banded_align(
                self.ref_text,
                query,
                band_width=max(self.band_width, abs(len(self.ref_text) - len(query))),
                block_size=self.block_size,
                match=self.match,
                mismatch=self.mismatch,
                gap_open=self.gap_open,
                gap_extend=self.gap_extend,
            )
            return SeededAlignmentResult(
                ref_start=0,
                ref_end=len(self.ref_text),
                score=res.score,
                aligned_ref=res.aligned_a,
                aligned_query=res.aligned_b,
                num_seeds=0,
                chain_length=0,
                cells_evaluated=res.cells_evaluated,
                used_fallback=True,
            )

        chain = self._chain_anchors(anchors)
        first_r, first_q = chain[0]
        last_r, last_q = chain[-1]

        ref_start = max(0, first_r - first_q - self.band_width)
        ref_end = min(len(self.ref_text), last_r + (len(query) - last_q) + self.band_width)
        if ref_end <= ref_start:
            ref_start = 0
            ref_end = len(self.ref_text)

        ref_window = self.ref_text[ref_start:ref_end]
        res = blocked_banded_align(
            ref_window,
            query,
            band_width=self.band_width,
            block_size=self.block_size,
            match=self.match,
            mismatch=self.mismatch,
            gap_open=self.gap_open,
            gap_extend=self.gap_extend,
        )
        return SeededAlignmentResult(
            ref_start=ref_start,
            ref_end=ref_end,
            score=res.score,
            aligned_ref=res.aligned_a,
            aligned_query=res.aligned_b,
            num_seeds=len(anchors),
            chain_length=len(chain),
            cells_evaluated=res.cells_evaluated,
            used_fallback=False,
        )
