#!/usr/bin/env python3
"""
String Algorithms, Pattern Matching & Combinatorics on Words
============================================================

Companion Pure-Python Implementation for Stage 03, Branch 25 (`03-strings`):
- Exact Single- & Multi-Pattern Matching:
  - Knuth-Morris-Pratt (KMP) prefix function and linear-time search
  - Z-algorithm and linear-time pattern search
  - Aho-Corasick failure & dictionary-link automaton for multi-pattern search
  - Rabin-Karp Las Vegas rolling hash search
- Linear-Time Suffix Structures & Constant-Time LCE:
  - Ukkonen's O(n) online Suffix Tree (active point, suffix links, global end)
  - SA-IS (Nong-Zhang-Chan) O(n) induced-sorting Suffix Array
  - DC3 / Skew O(n) difference-cover Suffix Array (for structural comparison)
  - Kasai's O(n) LCP array construction
  - Bender-Farach-Colton <O(n), O(1)> +/-1 RMQ, Cartesian-tree RMQ, and LCEIndex
- Combinatorics on Words & Reversible Text Transforms:
  - Duval's O(n) Lyndon factorization (Chen-Fox-Lyndon theorem) & min rotation
  - Invertible Burrows-Wheeler Transform (BWT) and O(n) LF-mapping inversion

Zero external dependencies (Python standard library only).
"""

from __future__ import annotations

from collections import deque
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Single- and Multi-Pattern Matching
# ---------------------------------------------------------------------------

def kmp_prefix_function(pattern: str) -> List[int]:
    """Compute the KMP prefix function pi[0..m-1] in O(m) time.

    pi[i] is the length of the longest proper prefix of pattern[:i+1]
    that is also a suffix of pattern[:i+1].
    """
    m = len(pattern)
    if m == 0:
        return []
    pi = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    return pi


def kmp_search(text: str, pattern: str) -> List[int]:
    """Return all 0-based starting indices where pattern occurs in text in O(n + m) time."""
    if not pattern:
        return list(range(len(text) + 1))
    n, m = len(text), len(pattern)
    if m > n:
        return []
    pi = kmp_prefix_function(pattern)
    matches: List[int] = []
    j = 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == m:
            matches.append(i - m + 1)
            j = pi[j - 1]
    return matches


def z_algorithm(s: str) -> List[int]:
    """Compute the Z-array Z[0..n-1] in O(n) time.

    Z[0] = 0 by convention; for i >= 1, Z[i] = LCP(s, s[i:]).
    Maintains the rightmost Z-box [l, r] with r = i + Z[i] - 1.
    """
    n = len(s)
    if n == 0:
        return []
    z = [0] * n
    l = r = 0
    for i in range(1, n):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l, r = i, i + z[i] - 1
    return z


def _choose_unused_sentinel(strings: Sequence[str]) -> str:
    """Select a character guaranteed not to appear in any input string."""
    used = set().union(*(set(s) for s in strings))
    for code in range(0, 0x110000):
        ch = chr(code)
        if ch not in used:
            return ch
    raise ValueError("Exhausted Unicode range searching for unused sentinel.")


def z_search(text: str, pattern: str) -> List[int]:
    """Return all 0-based starting indices of pattern in text via Z-algorithm in O(n + m) time."""
    if not pattern:
        return list(range(len(text) + 1))
    m = len(pattern)
    if m > len(text):
        return []
    sep = _choose_unused_sentinel((text, pattern))
    combined = pattern + sep + text
    z = z_algorithm(combined)
    offset = m + 1
    return [i - offset for i in range(offset, len(combined)) if z[i] == m]


class AhoCorasick:
    """Aho-Corasick multi-pattern matching automaton with failure and dictionary links.

    Preprocessing runs in O(sum |P_i| * log |Sigma|) time (O(sum |P_i|) for constant alphabet),
    and scanning text T of length n reports all z occurrences in O(n + z) time.
    """

    def __init__(self, patterns: Optional[Iterable[str]] = None) -> None:
        self.children: List[Dict[str, int]] = [{}]
        self.fail: List[int] = [0]
        self.dict_link: List[int] = [0]
        self.outputs: List[List[int]] = [[]]
        self.patterns: List[str] = []
        self._built: bool = False
        if patterns is not None:
            for pat in patterns:
                self.add_pattern(pat)
            self.build()

    def add_pattern(self, pattern: str) -> int:
        """Insert a non-empty pattern into the trie and return its pattern ID."""
        if not pattern:
            raise ValueError("AhoCorasick requires non-empty patterns.")
        self._built = False
        pid = len(self.patterns)
        self.patterns.append(pattern)
        node = 0
        for ch in pattern:
            nxt = self.children[node].get(ch)
            if nxt is None:
                nxt = len(self.children)
                self.children[node][ch] = nxt
                self.children.append({})
                self.fail.append(0)
                self.dict_link.append(0)
                self.outputs.append([])
            node = nxt
        self.outputs[node].append(pid)
        return pid

    def build(self) -> None:
        """Compute BFS failure links and dictionary (output) suffix links."""
        queue: deque[int] = deque()
        for ch, nxt in self.children[0].items():
            self.fail[nxt] = 0
            self.dict_link[nxt] = 0
            queue.append(nxt)

        while queue:
            u = queue.popleft()
            for ch, v in self.children[u].items():
                f = self.fail[u]
                while f != 0 and ch not in self.children[f]:
                    f = self.fail[f]
                self.fail[v] = self.children[f].get(ch, 0)
                f_v = self.fail[v]
                # Dictionary link jumps straight to the longest suffix state with an output.
                self.dict_link[v] = f_v if self.outputs[f_v] else self.dict_link[f_v]
                queue.append(v)
        self._built = True

    def search(self, text: str) -> List[Tuple[int, int, str]]:
        """Return all matches as sorted tuples (start_index, pattern_id, pattern)."""
        if not self._built:
            self.build()
        matches: List[Tuple[int, int, str]] = []
        state = 0
        for idx, ch in enumerate(text):
            while state != 0 and ch not in self.children[state]:
                state = self.fail[state]
            state = self.children[state].get(ch, 0)

            out_state = state
            while out_state != 0:
                for pid in self.outputs[out_state]:
                    pat = self.patterns[pid]
                    matches.append((idx - len(pat) + 1, pid, pat))
                out_state = self.dict_link[out_state]
        matches.sort(key=lambda item: (item[0], item[1]))
        return matches


def rabin_karp_search(
    text: str,
    pattern: str,
    base: int = 257,
    mod: int = 2_147_483_647,
) -> List[int]:
    """Las Vegas Rabin-Karp rolling-hash pattern search.

    Expected O(n + m) time with exact substring verification on hash equality.
    """
    if not pattern:
        return list(range(len(text) + 1))
    n, m = len(text), len(pattern)
    if m > n:
        return []

    high_pow = pow(base, m - 1, mod)
    pat_hash = 0
    win_hash = 0
    for i in range(m):
        pat_hash = (pat_hash * base + ord(pattern[i])) % mod
        win_hash = (win_hash * base + ord(text[i])) % mod

    matches: List[int] = []
    for i in range(n - m + 1):
        if win_hash == pat_hash and text[i : i + m] == pattern:
            matches.append(i)
        if i + m < n:
            win_hash = (win_hash - ord(text[i]) * high_pow) % mod
            win_hash = (win_hash * base + ord(text[i + m])) % mod
    return matches


# ---------------------------------------------------------------------------
# 2. Linear-Time Suffix Structures & Constant-Time LCE
# ---------------------------------------------------------------------------

class _EndBox:
    """Mutable box representing the shared global leaf end in Ukkonen's algorithm."""

    __slots__ = ("value",)

    def __init__(self, value: int = -1) -> None:
        self.value = value


class _SuffixTreeNode:
    """Node in Ukkonen's Suffix Tree representing edge [start, end] from parent."""

    __slots__ = ("start", "end", "suffix_link", "children", "leaf_index")

    def __init__(
        self,
        start: int,
        end: _EndBox,
        leaf_index: int = -1,
    ) -> None:
        self.start = start
        self.end = end
        self.suffix_link: Optional[_SuffixTreeNode] = None
        self.children: Dict[str, _SuffixTreeNode] = {}
        self.leaf_index = leaf_index

    def edge_length(self) -> int:
        return self.end.value - self.start + 1


class UkkonenSuffixTree:
    """Genuine O(n) online Suffix Tree construction via Ukkonen's algorithm.

    Appends an internal unique terminal sentinel to guarantee a bijection between
    the n + 1 suffixes (including the sentinel) and leaves of the tree.
    """

    def __init__(self, text: str) -> None:
        self.original_text = text
        self._sentinel = _choose_unused_sentinel((text,))
        self.text = text + self._sentinel
        self._global_end = _EndBox(-1)
        self.root = _SuffixTreeNode(-1, _EndBox(-1))
        self.root.suffix_link = self.root

        self._active_node: _SuffixTreeNode = self.root
        self._active_edge: int = -1
        self._active_length: int = 0
        self._remainder: int = 0
        self._next_leaf_index: int = 0

        self._build()

    def _build(self) -> None:
        for pos in range(len(self.text)):
            self._extend(pos)

    def _extend(self, pos: int) -> None:
        ch = self.text[pos]
        self._global_end.value = pos
        self._remainder += 1
        last_new_node: Optional[_SuffixTreeNode] = None

        while self._remainder > 0:
            if self._active_length == 0:
                self._active_edge = pos

            edge_char = self.text[self._active_edge]
            nxt = self._active_node.children.get(edge_char)

            if nxt is None:
                # Rule 2 (no branching edge): create a new leaf directly.
                leaf = _SuffixTreeNode(pos, self._global_end, self._next_leaf_index)
                self._next_leaf_index += 1
                self._active_node.children[edge_char] = leaf
                if last_new_node is not None and self._active_node is not self.root:
                    last_new_node.suffix_link = self._active_node
                    last_new_node = None
            else:
                elen = nxt.edge_length()
                if self._active_length >= elen:
                    # Skip/count trick: walk down past the full edge in O(1).
                    self._active_edge += elen
                    self._active_length -= elen
                    self._active_node = nxt
                    continue

                # Rule 3 (showstopper): next character on the edge already matches.
                if self.text[nxt.start + self._active_length] == ch:
                    if last_new_node is not None and self._active_node is not self.root:
                        last_new_node.suffix_link = self._active_node
                    self._active_length += 1
                    break

                # Rule 2 (split): insert an internal node in the middle of the edge.
                split_end = _EndBox(nxt.start + self._active_length - 1)
                split = _SuffixTreeNode(nxt.start, split_end)
                split.suffix_link = self.root
                self._active_node.children[edge_char] = split

                leaf = _SuffixTreeNode(pos, self._global_end, self._next_leaf_index)
                self._next_leaf_index += 1
                split.children[ch] = leaf

                nxt.start += self._active_length
                split.children[self.text[nxt.start]] = nxt

                if last_new_node is not None:
                    last_new_node.suffix_link = split
                last_new_node = split

            self._remainder -= 1
            if self._active_node is self.root and self._active_length > 0:
                self._active_length -= 1
                self._active_edge = pos - self._remainder + 1
            elif self._active_node is not self.root:
                self._active_node = (
                    self._active_node.suffix_link
                    if self._active_node.suffix_link is not None
                    else self.root
                )

    def _walk_pattern(self, pattern: str) -> Optional[_SuffixTreeNode]:
        """Traverse the suffix tree for pattern; return landing node or None."""
        if not pattern:
            return self.root
        if self._sentinel in pattern:
            return None
        node = self.root
        idx = 0
        m = len(pattern)
        while idx < m:
            child = node.children.get(pattern[idx])
            if child is None:
                return None
            elen = child.edge_length()
            take = min(elen, m - idx)
            if self.text[child.start : child.start + take] != pattern[idx : idx + take]:
                return None
            idx += take
            node = child
        return node

    def _collect_leaves(self, node: _SuffixTreeNode) -> List[int]:
        out: List[int] = []
        stack = [node]
        while stack:
            cur = stack.pop()
            if not cur.children:
                if cur.leaf_index < len(self.original_text):
                    out.append(cur.leaf_index)
            else:
                for ch in sorted(cur.children.keys(), reverse=True):
                    stack.append(cur.children[ch])
        return out

    def contains(self, pattern: str) -> bool:
        """Return True iff pattern is a substring of the indexed text in O(|pattern|) time."""
        return self._walk_pattern(pattern) is not None

    def find_all(self, pattern: str) -> List[int]:
        """Return sorted 0-based occurrence indices of pattern in O(|pattern| + occ) time."""
        if not pattern:
            return list(range(len(self.original_text) + 1))
        node = self._walk_pattern(pattern)
        if node is None:
            return []
        res = self._collect_leaves(node)
        res.sort()
        return res

    def longest_repeated_substring(self) -> str:
        """Return a longest substring occurring at least twice in O(n) time."""
        best_len = 0
        best_start = 0
        stack: List[Tuple[_SuffixTreeNode, int]] = [(self.root, 0)]
        while stack:
            node, depth = stack.pop()
            if node.children:
                if node is not self.root and depth > best_len:
                    best_len = depth
                    best_start = node.end.value - depth + 1
                for child in node.children.values():
                    if child.children:
                        stack.append((child, depth + child.edge_length()))
        return self.original_text[best_start : best_start + best_len]

    def to_suffix_array(self) -> List[int]:
        """Extract the Suffix Array of original_text by lexicographic DFS in O(n log |Sigma|) time."""
        sa: List[int] = []
        stack: List[_SuffixTreeNode] = [self.root]
        while stack:
            cur = stack.pop()
            if not cur.children:
                if cur.leaf_index < len(self.original_text):
                    sa.append(cur.leaf_index)
            else:
                for ch in sorted(cur.children.keys(), reverse=True):
                    stack.append(cur.children[ch])
        return sa


def _sais_int(s: Sequence[int], alphabet_size: int) -> List[int]:
    """Core SA-IS recursive algorithm on integer alphabet [0 .. alphabet_size - 1] with s[-1] == 0."""
    n = len(s)
    if n == 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [1, 0] if s[1] < s[0] else [0, 1]

    # Step 1: Classify suffixes as S-type (True) or L-type (False).
    is_s = [False] * n
    is_s[-1] = True
    for i in range(n - 2, -1, -1):
        if s[i] < s[i + 1]:
            is_s[i] = True
        elif s[i] > s[i + 1]:
            is_s[i] = False
        else:
            is_s[i] = is_s[i + 1]

    def is_lms(idx: int) -> bool:
        return idx > 0 and is_s[idx] and not is_s[idx - 1]

    # Compute bucket boundaries.
    counts = [0] * alphabet_size
    for val in s:
        counts[val] += 1
    b_heads = [0] * alphabet_size
    b_tails = [0] * alphabet_size
    acc = 0
    for c in range(alphabet_size):
        b_heads[c] = acc
        acc += counts[c]
        b_tails[c] = acc - 1

    def induce_sort(lms_order: Sequence[int]) -> List[int]:
        sa = [-1] * n
        tails = b_tails[:]
        # Place LMS suffixes at the tail of their respective buckets (reverse preserves order).
        for idx in reversed(lms_order):
            c = s[idx]
            sa[tails[c]] = idx
            tails[c] -= 1

        # Induce L-type suffixes left-to-right into bucket heads.
        heads = b_heads[:]
        for pos in range(n):
            j = sa[pos]
            if j > 0 and not is_s[j - 1]:
                c = s[j - 1]
                sa[heads[c]] = j - 1
                heads[c] += 1

        # Induce S-type suffixes right-to-left into bucket tails.
        tails = b_tails[:]
        for pos in range(n - 1, -1, -1):
            j = sa[pos]
            if j > 0 and is_s[j - 1]:
                c = s[j - 1]
                sa[tails[c]] = j - 1
                tails[c] -= 1
        return sa

    lms_positions = [i for i in range(1, n) if is_lms(i)]
    sa = induce_sort(lms_positions)

    # Assign lexicographic names to LMS substrings.
    lms_names = [-1] * n
    cur_name = 0
    prev_lms = -1
    for pos in sa:
        if is_lms(pos):
            if prev_lms == -1:
                lms_names[pos] = cur_name
                prev_lms = pos
            else:
                same = False
                off = 0
                while True:
                    a = prev_lms + off
                    b = pos + off
                    if s[a] != s[b] or is_s[a] != is_s[b]:
                        break
                    if off > 0 and (is_lms(a) or is_lms(b)):
                        same = is_lms(a) and is_lms(b)
                        break
                    off += 1
                if not same:
                    cur_name += 1
                lms_names[pos] = cur_name
                prev_lms = pos

    reduced_s = [lms_names[i] for i in lms_positions]
    num_names = cur_name + 1
    if num_names < len(lms_positions):
        sa1 = _sais_int(reduced_s, num_names)
    else:
        sa1 = [-1] * len(lms_positions)
        for i, name in enumerate(reduced_s):
            sa1[name] = i

    ordered_lms = [lms_positions[i] for i in sa1]
    return induce_sort(ordered_lms)


def sais_suffix_array(text: str) -> List[int]:
    """Compute the Suffix Array of text in O(n) worst-case time via SA-IS (Nong-Zhang-Chan)."""
    if not text:
        return []
    # Map characters to compact 1..sigma integers + unique 0 sentinel at index n.
    unique_chars = sorted(set(text))
    char_to_int = {ch: i + 1 for i, ch in enumerate(unique_chars)}
    s = [char_to_int[ch] for ch in text] + [0]
    sa = _sais_int(s, len(unique_chars) + 1)
    # sa[0] is always the trailing sentinel position len(text).
    return sa[1:]


def _dc3_radix_pass(
    indices: Sequence[int],
    key_source: Sequence[int],
    offset: int,
    alphabet_size: int,
) -> List[int]:
    counts = [0] * alphabet_size
    for idx in indices:
        counts[key_source[idx + offset]] += 1
    starts = [0] * alphabet_size
    acc = 0
    for c in range(alphabet_size):
        starts[c] = acc
        acc += counts[c]
    out = [0] * len(indices)
    for idx in indices:
        k = key_source[idx + offset]
        out[starts[k]] = idx
        starts[k] += 1
    return out


def _dc3_int(s: Sequence[int], alphabet_size: int) -> List[int]:
    """Karkkainen-Sanders (DC3 / Skew) O(n) recursive Suffix Array on integer array s."""
    n = len(s)
    if n == 0:
        return []
    if n == 1:
        return [0]
    n0 = (n + 2) // 3
    n1 = (n + 1) // 3
    n2 = n // 3
    n02 = n0 + n2

    # Pad with three zeros for safe triplet access.
    padded = list(s) + [0, 0, 0]
    s12 = [i for i in range(n + (n0 - n1)) if i % 3 != 0]

    s12 = _dc3_radix_pass(s12, padded, 2, alphabet_size)
    s12 = _dc3_radix_pass(s12, padded, 1, alphabet_size)
    s12 = _dc3_radix_pass(s12, padded, 0, alphabet_size)

    name = 0
    c0 = c1 = c2 = -1
    s12_names = [0] * n02
    for idx in s12:
        if padded[idx] != c0 or padded[idx + 1] != c1 or padded[idx + 2] != c2:
            name += 1
            c0, c1, c2 = padded[idx], padded[idx + 1], padded[idx + 2]
        if idx % 3 == 1:
            s12_names[idx // 3] = name
        else:
            s12_names[idx // 3 + n0] = name

    if name < n02:
        sa12 = _dc3_int(s12_names, name + 1)
        for i, pos in enumerate(sa12):
            s12_names[pos] = i + 1
    else:
        sa12 = [0] * n02
        for i, nm in enumerate(s12_names):
            sa12[nm - 1] = i

    rank12 = [0] * (n + 3)
    for r, pos in enumerate(sa12, start=1):
        orig = pos * 3 + 1 if pos < n0 else (pos - n0) * 3 + 2
        rank12[orig] = r

    s0 = [3 * sa12[i] for i in range(n02) if sa12[i] < n0]
    sa0 = _dc3_radix_pass(s0, padded, 0, alphabet_size)

    sa: List[int] = []
    p = 0
    t = n0 - n1  # Skip the dummy index if n % 3 == 1.
    k = 0
    while k < n:
        i = sa12[t] * 3 + 1 if sa12[t] < n0 else (sa12[t] - n0) * 3 + 2
        j = sa0[p] if p < n0 else -1

        def leq_pair(a1: int, a2: int, b1: int, b2: int) -> bool:
            return a1 < b1 or (a1 == b1 and a2 <= b2)

        def leq_triple(a1: int, a2: int, a3: int, b1: int, b2: int, b3: int) -> bool:
            return a1 < b1 or (a1 == b1 and leq_pair(a2, a3, b2, b3))

        if p >= n0:
            take_s12 = True
        elif sa12[t] < n0:
            take_s12 = leq_pair(
                padded[i], rank12[i + 1],
                padded[j], rank12[j + 1],
            )
        else:
            take_s12 = leq_triple(
                padded[i], padded[i + 1], rank12[i + 2],
                padded[j], padded[j + 1], rank12[j + 2],
            )

        if take_s12:
            sa.append(i)
            t += 1
            k += 1
            if t == n02:
                while p < n0:
                    sa.append(sa0[p])
                    p += 1
                    k += 1
        else:
            sa.append(j)
            p += 1
            k += 1
            if p == n0:
                while t < n02:
                    idx = sa12[t] * 3 + 1 if sa12[t] < n0 else (sa12[t] - n0) * 3 + 2
                    sa.append(idx)
                    t += 1
                    k += 1
    return sa


def dc3_suffix_array(text: str) -> List[int]:
    """Compute the Suffix Array of text in O(n) worst-case time via DC3 (Karkkainen-Sanders)."""
    if not text:
        return []
    unique_chars = sorted(set(text))
    char_to_int = {ch: i + 1 for i, ch in enumerate(unique_chars)}
    s = [char_to_int[ch] for ch in text]
    return _dc3_int(s, len(unique_chars) + 1)


def kasai_lcp(text: str, sa: Sequence[int]) -> List[int]:
    """Compute the LCP array in O(n) time via Kasai's algorithm.

    lcp[0] = 0; for i >= 1, lcp[i] = LCP(text[sa[i]:], text[sa[i - 1]:]).
    """
    n = len(sa)
    if n == 0:
        return []
    if n != len(text):
        raise ValueError("Suffix array length must equal text length.")
    rank = [0] * n
    for i, pos in enumerate(sa):
        rank[pos] = i

    lcp = [0] * n
    k = 0
    for i in range(n):
        r = rank[i]
        if r == 0:
            k = 0
            continue
        j = sa[r - 1]
        while i + k < n and j + k < n and text[i + k] == text[j + k]:
            k += 1
        lcp[r] = k
        if k > 0:
            k -= 1
    return lcp


class PlusMinusOneRMQ:
    """Genuine <O(m), O(1)> Bender-Farach-Colton RMQ for +/-1 arrays.

    Requires |arr[i + 1] - arr[i]| == 1 for all 0 <= i < m - 1.
    Uses Method of Four Russians block decomposition of size b = max(1, floor(log2(m) / 2)):
    - Sparse table over m/b block minima -> O(m) space & build time
    - Bitmask-indexed in-block lookup tables (<= 2^{b-1} distinct normalized patterns) -> O(sqrt(m) * b^2) = o(m)
    """

    def __init__(self, arr: Sequence[int]) -> None:
        self.arr = list(arr)
        self.m = len(self.arr)
        if self.m == 0:
            raise ValueError("RMQ array must be non-empty.")
        for i in range(self.m - 1):
            if abs(self.arr[i + 1] - self.arr[i]) != 1:
                raise ValueError("PlusMinusOneRMQ requires |arr[i+1] - arr[i]| == 1.")

        self.block_size = max(1, self.m.bit_length() // 2)
        self.num_blocks = (self.m + self.block_size - 1) // self.block_size

        # Pad the last block virtually using +1 steps so every block has uniform bitmask length.
        self.block_masks: List[int] = [0] * self.num_blocks
        self.block_min_idx: List[int] = [0] * self.num_blocks
        for blk in range(self.num_blocks):
            start = blk * self.block_size
            end = min(self.m, start + self.block_size)
            best_idx = start
            mask = 0
            for j in range(1, self.block_size):
                pos = start + j
                if pos < end:
                    step = 1 if self.arr[pos] > self.arr[pos - 1] else 0
                    if self.arr[pos] < self.arr[best_idx]:
                        best_idx = pos
                else:
                    step = 1
                mask = (mask << 1) | step
            self.block_masks[blk] = mask
            self.block_min_idx[blk] = best_idx

        # Precompute O(log m)-size logs and Sparse Table over block minima (m/b blocks -> O(m) total).
        self._logs = [0] * (self.num_blocks + 1)
        for i in range(2, self.num_blocks + 1):
            self._logs[i] = self._logs[i >> 1] + 1

        max_k = self._logs[self.num_blocks] + 1
        self._st: List[List[int]] = [self.block_min_idx[:]]
        for k in range(1, max_k):
            step = 1 << (k - 1)
            prev = self._st[k - 1]
            cur = [0] * (self.num_blocks - (1 << k) + 1)
            for i in range(len(cur)):
                a = prev[i]
                b_idx = prev[i + step]
                cur[i] = a if self.arr[a] <= self.arr[b_idx] else b_idx
            self._st.append(cur)

        # Precompute lookup tables for every distinct normalized +/-1 block mask encountered.
        self._block_tables: Dict[int, List[List[int]]] = {}
        for mask in set(self.block_masks):
            b = self.block_size
            rel = [0] * b
            for j in range(1, b):
                bit = (mask >> (b - 1 - j)) & 1
                rel[j] = rel[j - 1] + (1 if bit else -1)
            table = [[0] * b for _ in range(b)]
            for l_off in range(b):
                best_off = l_off
                table[l_off][l_off] = best_off
                for r_off in range(l_off + 1, b):
                    if rel[r_off] < rel[best_off]:
                        best_off = r_off
                    table[l_off][r_off] = best_off
            self._block_tables[mask] = table

    def _query_in_block(self, blk: int, l_off: int, r_off: int) -> int:
        mask = self.block_masks[blk]
        return blk * self.block_size + self._block_tables[mask][l_off][r_off]

    def query_index(self, left: int, right: int) -> int:
        """Return index i in [left, right] minimizing arr[i] in O(1) time."""
        if not (0 <= left <= right < self.m):
            raise IndexError(f"Invalid RMQ range [{left}, {right}] for length {self.m}.")
        b = self.block_size
        lb = left // b
        rb = right // b
        if lb == rb:
            return self._query_in_block(lb, left % b, right % b)

        best = self._query_in_block(lb, left % b, b - 1)
        right_cand = self._query_in_block(rb, 0, right % b)
        if self.arr[right_cand] < self.arr[best]:
            best = right_cand

        if lb + 1 <= rb - 1:
            span = (rb - 1) - (lb + 1) + 1
            k = self._logs[span]
            c1 = self._st[k][lb + 1]
            c2 = self._st[k][rb - (1 << k)]
            mid_best = c1 if self.arr[c1] <= self.arr[c2] else c2
            if self.arr[mid_best] < self.arr[best]:
                best = mid_best
        return best

    def query_value(self, left: int, right: int) -> int:
        """Return min(arr[left .. right]) in O(1) time."""
        return self.arr[self.query_index(left, right)]


class BenderFarachColtonRMQ:
    """General <O(n), O(1)> RMQ via Cartesian Tree + Euler Tour + +/-1 RMQ."""

    def __init__(self, arr: Sequence[int]) -> None:
        self.arr = list(arr)
        self.n = len(self.arr)
        if self.n == 0:
            raise ValueError("RMQ array must be non-empty.")

        # Step 1: Build Cartesian tree in O(n) time using a monotone increasing stack.
        left_child = [-1] * self.n
        right_child = [-1] * self.n
        parent = [-1] * self.n
        stack: List[int] = []
        for i, val in enumerate(self.arr):
            last_popped = -1
            while stack and self.arr[stack[-1]] > val:
                last_popped = stack.pop()
            if last_popped != -1:
                left_child[i] = last_popped
                parent[last_popped] = i
            if stack:
                right_child[stack[-1]] = i
                parent[i] = stack[-1]
            stack.append(i)
        root = stack[0]

        # Step 2: Iterative Euler tour recording node IDs and +/-1 depth array.
        self.euler_nodes: List[int] = []
        self.euler_depths: List[int] = []
        self.first_occ: List[int] = [-1] * self.n

        # Explicit DFS stack frames: (node, depth, phase: 0=enter, 1=after_left, 2=after_right)
        dfs: List[Tuple[int, int, int]] = [(root, 0, 0)]
        while dfs:
            u, d, phase = dfs.pop()
            if phase == 0:
                if self.first_occ[u] == -1:
                    self.first_occ[u] = len(self.euler_nodes)
                self.euler_nodes.append(u)
                self.euler_depths.append(d)
                if left_child[u] != -1:
                    dfs.append((u, d, 1))
                    dfs.append((left_child[u], d + 1, 0))
                elif right_child[u] != -1:
                    dfs.append((u, d, 2))
                    dfs.append((right_child[u], d + 1, 0))
            elif phase == 1:
                self.euler_nodes.append(u)
                self.euler_depths.append(d)
                if right_child[u] != -1:
                    dfs.append((u, d, 2))
                    dfs.append((right_child[u], d + 1, 0))
            else:
                self.euler_nodes.append(u)
                self.euler_depths.append(d)

        self._pm_rmq = PlusMinusOneRMQ(self.euler_depths)

    def query_index(self, left: int, right: int) -> int:
        """Return index i in [left, right] minimizing arr[i] in O(1) time."""
        if not (0 <= left <= right < self.n):
            raise IndexError(f"Invalid RMQ range [{left}, {right}] for length {self.n}.")
        el = self.first_occ[left]
        er = self.first_occ[right]
        if el > er:
            el, er = er, el
        euler_idx = self._pm_rmq.query_index(el, er)
        return self.euler_nodes[euler_idx]

    def query_value(self, left: int, right: int) -> int:
        """Return min(arr[left .. right]) in O(1) time."""
        return self.arr[self.query_index(left, right)]


class LCEIndex:
    """<O(n), O(1)> Longest Common Extension (LCE) oracle using SA-IS + Kasai + BFC RMQ."""

    def __init__(self, text: str) -> None:
        self.text = text
        self.n = len(text)
        self.sa: List[int] = sais_suffix_array(text)
        self.rank: List[int] = [0] * self.n
        for idx, pos in enumerate(self.sa):
            self.rank[pos] = idx
        self.lcp: List[int] = kasai_lcp(text, self.sa)
        self._rmq: Optional[BenderFarachColtonRMQ] = (
            BenderFarachColtonRMQ(self.lcp) if self.n > 0 else None
        )

    def lce(self, i: int, j: int) -> int:
        """Return LCP(text[i:], text[j:]) in O(1) time."""
        if not (0 <= i <= self.n and 0 <= j <= self.n):
            raise IndexError("LCE indices out of bounds.")
        if i == self.n or j == self.n:
            return 0
        if i == j:
            return self.n - i
        assert self._rmq is not None
        ri, rj = self.rank[i], self.rank[j]
        if ri > rj:
            ri, rj = rj, ri
        return self._rmq.query_value(ri + 1, rj)


# ---------------------------------------------------------------------------
# 3. Combinatorics on Words & Reversible Text Transforms
# ---------------------------------------------------------------------------

def is_lyndon_word(word: str) -> bool:
    """Return True iff word is strictly smaller lexicographically than all non-empty proper suffixes."""
    if not word:
        return False
    return len(duval_lyndon_factorization(word)) == 1


def duval_lyndon_factorization(s: str) -> List[str]:
    """Decompose s into its unique non-increasing Lyndon factorization w_1 >= w_2 >= ... >= w_k in O(n) time.

    Implements Duval's (1983) three-pointer partition algorithm (Chen-Fox-Lyndon theorem).
    """
    n = len(s)
    factors: List[str] = []
    i = 0
    while i < n:
        j = i + 1
        k = i
        while j < n and s[k] <= s[j]:
            if s[k] < s[j]:
                k = i
            else:
                k += 1
            j += 1
        period = j - k
        while i <= k:
            factors.append(s[i : i + period])
            i += period
    return factors


def min_cyclic_rotation(s: str) -> int:
    """Return the starting index of the lexicographically minimal cyclic rotation of s in O(n) time."""
    n = len(s)
    if n == 0:
        return 0
    ss = s + s
    i = 0
    best = 0
    while i < n:
        best = i
        j = i + 1
        k = i
        while j < 2 * n and ss[k] <= ss[j]:
            if ss[k] < ss[j]:
                k = i
            else:
                k += 1
            j += 1
        period = j - k
        while i <= k:
            i += period
    return best


def bwt_transform(
    text: str,
    sentinel: Optional[str] = None,
) -> Tuple[str, int]:
    """Compute the Burrows-Wheeler Transform in O(n) time using SA-IS.

    If sentinel is provided (e.g. '#' or '$'), appends sentinel (checking it does not
    appear in text) so the BWT is invertible from the sentinel alone as well as primary_index.
    If sentinel is None, computes the classical sentinel-free BWT over cyclic rotations,
    invertible via the returned primary_index.

    Returns (bwt_string, primary_index).
    """
    if sentinel is not None:
        if len(sentinel) != 1:
            raise ValueError("Sentinel must be a single character.")
        if sentinel in text:
            raise ValueError("Sentinel character must not appear in text.")
        s = text + sentinel
        sa = sais_suffix_array(s)
        n = len(s)
        bwt_chars = [s[(pos - 1) % n] for pos in sa]
        primary_index = sa.index(0)
        return "".join(bwt_chars), primary_index

    if not text:
        return "", 0
    n = len(text)
    # Sort cyclic rotations in O(n) time via SA-IS on a Lyndon/periodic-safe construction:
    # Doubling text and sorting suffixes of text+text with unique smallest sentinel at end
    # matches cyclic rotation order for primitive strings; for repeated powers t^k, ties
    # break identically by rotation index.
    # For arbitrary strings (including periodic ones like "abab"), append text + sentinel
    # where sentinel is smaller than any char? Wait: "aba" vs "ab" cyclic: "abab" -> cyclic
    # rotations of "abab" are "abab", "baba", "abab", "baba". Sorting on text+text+min_sentinel
    # breaks ties by length, which could invert ("aba" < "ab" cyclic is "aba..." vs "ab...").
    # Exact cyclic sorting in O(n): use Duval's Lyndon factorization or SA-IS on s + s + high/low!
    # Actually: let u = text + text. For two rotations i, j in [0, n), compare u[i:i+n] vs u[j:j+n].
    # Notice that if we double-pad via SA-IS on u + min_sentinel? Not always if one is prefix of other.
    # Standard O(n) exact cyclic rotation sort: reduce via Lyndon factorization or compare ranks
    # after doubling; even simpler and O(n): if text = w^p (periodic), sort primitive root w!
    #Wait: for primitive w, no two distinct cyclic rotations are equal, so any mismatch happens within |w| chars!
    # Thus on w + w + min_sentinel, all offsets 0..|w|-1 mismatch BEFORE reaching the sentinel!
    # Therefore SA-IS on w + w + min_sentinel orders all cyclic rotations of w in exact O(n) time!
    factors = duval_lyndon_factorization(text)
    # Check if text is a power of a primitive word by KMP border check:
    pi = kmp_prefix_function(text)
    period = n - pi[-1]
    root_len = period if n % period == 0 else n
    reps = n // root_len
    root = text[:root_len]

    unique_chars = sorted(set(root))
    char_to_int = {ch: i + 1 for i, ch in enumerate(unique_chars)}
    doubled_int = [char_to_int[ch] for ch in (root + root)] + [0]
    sa_doubled = _sais_int(doubled_int, len(unique_chars) + 1)
    # Filter suffixes starting in [0, root_len)
    root_rotations = [pos for pos in sa_doubled[1:] if pos < root_len]

    bwt_chars: List[str] = []
    primary_index = 0
    out_idx = 0
    for rot in root_rotations:
        for r in range(reps):
            pos = rot + r * root_len
            if pos == 0:
                primary_index = out_idx
            bwt_chars.append(text[(pos - 1) % n])
            out_idx += 1
    return "".join(bwt_chars), primary_index


def bwt_inverse(
    bwt: str,
    primary_index: Optional[int] = None,
    sentinel: Optional[str] = None,
) -> str:
    """Invert a Burrows-Wheeler Transform in O(n) time via LF-mapping.

    Supports both sentinel-free BWT (using primary_index) and sentinel-terminated BWT
    (stripping the trailing sentinel if sentinel is provided).
    """
    n = len(bwt)
    if n == 0:
        return ""

    if primary_index is None:
        if sentinel is None or sentinel not in bwt:
            raise ValueError("Either primary_index or a valid sentinel present in bwt is required.")
        # Row ending with sentinel is the original string starting at index 0.
        primary_index = bwt.index(sentinel)

    if not (0 <= primary_index < n):
        raise IndexError(f"primary_index {primary_index} out of range [0, {n}).")

    # Compute C[c] = number of characters lexicographically smaller than c,
    # and rank_before[i] = occurrences of bwt[i] in bwt[:i].
    counts: Dict[str, int] = {}
    rank_before = [0] * n
    for i, ch in enumerate(bwt):
        c = counts.get(ch, 0)
        rank_before[i] = c
        counts[ch] = c + 1

    c_table: Dict[str, int] = {}
    total = 0
    for ch in sorted(counts.keys()):
        c_table[ch] = total
        total += counts[ch]

    lf = [c_table[bwt[i]] + rank_before[i] for i in range(n)]

    out = [""] * n
    row = primary_index
    for pos in range(n - 1, -1, -1):
        out[pos] = bwt[row]
        row = lf[row]

    # When constructed with s = text + sentinel, primary_index points to row starting at s[0],
    # whose last-column character L[primary_index] is s[-1] == sentinel.
    reconstructed = "".join(out)
    if sentinel is not None:
        if not reconstructed.endswith(sentinel):
            raise ValueError("Reconstructed string does not terminate with the expected sentinel.")
        return reconstructed[:-1]
    return reconstructed


# ---------------------------------------------------------------------------
# 4. Self-Verification Suite
# ---------------------------------------------------------------------------

def _naive_suffix_array(text: str) -> List[int]:
    return sorted(range(len(text)), key=lambda i: text[i:])


def _naive_lcp(text: str, sa: Sequence[int]) -> List[int]:
    n = len(sa)
    lcp = [0] * n
    for i in range(1, n):
        a, b = sa[i - 1], sa[i]
        k = 0
        while a + k < len(text) and b + k < len(text) and text[a + k] == text[b + k]:
            k += 1
        lcp[i] = k
    return lcp


def _run_self_tests() -> None:
    import random

    rng = random.Random(20261120)

    # 1. KMP, Z, Rabin-Karp differential tests
    assert kmp_prefix_function("ababcabab") == [0, 0, 1, 2, 0, 1, 2, 3, 4]
    assert kmp_search("abracadabra", "abra") == [0, 7]
    assert z_algorithm("aabxaabxcaabxaabxay")[:9] == [0, 1, 0, 0, 4, 1, 0, 0, 0]
    assert z_search("aaaaa", "aa") == [0, 1, 2, 3]
    assert rabin_karp_search("mississippi", "issi") == [1, 4]

    for _ in range(100):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 40)))
        p = "".join(rng.choice("abc") for _ in range(rng.randint(1, 8)))
        expected = [i for i in range(len(t) - len(p) + 1) if t[i : i + len(p)] == p]
        assert kmp_search(t, p) == expected
        assert z_search(t, p) == expected
        assert rabin_karp_search(t, p) == expected

    # 2. Aho-Corasick overlapping multi-pattern test
    ac = AhoCorasick(["he", "she", "hers", "his"])
    assert ac.search("ushers") == [
        (1, 1, "she"),
        (2, 0, "he"),
        (2, 2, "hers"),
    ]
    ac2 = AhoCorasick(["a", "aa", "aaa", "ab"])
    assert ac2.search("aaab") == [
        (0, 0, "a"), (0, 1, "aa"), (0, 2, "aaa"),
        (1, 0, "a"), (1, 1, "aa"),
        (2, 0, "a"), (2, 3, "ab"),
    ]

    # 3. Ukkonen Suffix Tree, SA-IS, DC3, Kasai LCP
    for word in ["", "a", "aaaa", "banana", "mississippi", "abacaba", "cacao"]:
        sa_naive = _naive_suffix_array(word)
        sa_sais = sais_suffix_array(word)
        sa_dc3 = dc3_suffix_array(word)
        st = UkkonenSuffixTree(word)
        sa_tree = st.to_suffix_array()
        assert sa_sais == sa_naive, (word, sa_sais, sa_naive)
        assert sa_dc3 == sa_naive, (word, sa_dc3, sa_naive)
        assert sa_tree == sa_naive, (word, sa_tree, sa_naive)
        assert kasai_lcp(word, sa_sais) == _naive_lcp(word, sa_naive)

    st_ban = UkkonenSuffixTree("banana")
    assert st_ban.contains("nan") and not st_ban.contains("nab")
    assert st_ban.find_all("ana") == [1, 3]
    assert st_ban.longest_repeated_substring() == "ana"

    for _ in range(120):
        w = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 60)))
        sa_n = _naive_suffix_array(w)
        sa_s = sais_suffix_array(w)
        sa_d = dc3_suffix_array(w)
        st = UkkonenSuffixTree(w)
        assert sa_s == sa_n
        assert sa_d == sa_n
        assert st.to_suffix_array() == sa_n
        assert kasai_lcp(w, sa_s) == _naive_lcp(w, sa_n)
        sub = w[rng.randrange(len(w)) :][: rng.randint(1, 5)]
        expected_occ = [i for i in range(len(w) - len(sub) + 1) if w[i : i + len(sub)] == sub]
        assert st.find_all(sub) == expected_occ

    # 4. Bender-Farach-Colton +/-1 RMQ, General RMQ, and LCEIndex
    pm = PlusMinusOneRMQ([0, 1, 2, 1, 0, -1, 0, 1, 0, -1, -2, -1])
    for l in range(len(pm.arr)):
        for r in range(l, len(pm.arr)):
            assert pm.query_value(l, r) == min(pm.arr[l : r + 1])

    for _ in range(40):
        arr = [rng.randint(-50, 50) for _ in range(rng.randint(1, 45))]
        rmq = BenderFarachColtonRMQ(arr)
        for l in range(len(arr)):
            for r in range(l, len(arr)):
                assert rmq.query_value(l, r) == min(arr[l : r + 1])

    lce_oracle = LCEIndex("abacabadabacaba")
    assert lce_oracle.lce(0, 8) == 7
    assert lce_oracle.lce(0, 4) == 3
    assert lce_oracle.lce(2, 6) == 1
    assert lce_oracle.lce(3, 3) == len("abacabadabacaba") - 3

    # 5. Duval Lyndon Factorization & Min Cyclic Rotation
    assert duval_lyndon_factorization("abaabaab") == ["ab", "aab", "aab"]
    assert duval_lyndon_factorization("bbcabbca") == ["bbc", "abbc", "a"]
    assert is_lyndon_word("aab") and not is_lyndon_word("aba")
    for _ in range(80):
        w = "".join(rng.choice("abc") for _ in range(rng.randint(1, 35)))
        factors = duval_lyndon_factorization(w)
        assert "".join(factors) == w
        assert all(is_lyndon_word(f) for f in factors)
        assert all(factors[i] >= factors[i + 1] for i in range(len(factors) - 1))
        rot_idx = min_cyclic_rotation(w)
        all_rots = [w[k:] + w[:k] for k in range(len(w))]
        assert w[rot_idx:] + w[:rot_idx] == min(all_rots)

    # 6. Invertible BWT (both sentinel and sentinel-free)
    bwt_s, pid_s = bwt_transform("banana", sentinel="#")
    assert bwt_s == "annb#aa"
    assert bwt_inverse(bwt_s, sentinel="#") == "banana"
    assert bwt_inverse(bwt_s, primary_index=pid_s, sentinel="#") == "banana"

    for sample in ["", "a", "aaaa", "abab", "mississippi", "cacao", "abracadabra"]:
        bwt_ns, pid_ns = bwt_transform(sample, sentinel=None)
        assert bwt_inverse(bwt_ns, primary_index=pid_ns) == sample
        bwt_ws, pid_ws = bwt_transform(sample, sentinel="#")
        assert bwt_inverse(bwt_ws, primary_index=pid_ws, sentinel="#") == sample
        assert bwt_inverse(bwt_ws, sentinel="#") == sample

    for _ in range(80):
        w = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 40)))
        b1, p1 = bwt_transform(w, sentinel=None)
        assert bwt_inverse(b1, primary_index=p1) == w
        b2, p2 = bwt_transform(w, sentinel="$")
        assert bwt_inverse(b2, sentinel="$") == w
        assert bwt_inverse(b2, primary_index=p2, sentinel="$") == w

    print("string_algorithms.py: ALL SELF-TESTS PASSED.")


if __name__ == "__main__":
    _run_self_tests()
