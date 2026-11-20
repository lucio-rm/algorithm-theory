# String Algorithms, Pattern Matching & Combinatorics on Words — Standardized Exercise Set (`problems.md`)

**Branch**: [`03-beyond-tda/branches/25-string-algorithms-and-suffix-structures`](../README.md)  
**Companion Implementation**: [`../string_algorithms.py`](../string_algorithms.py)  
**Distribution**: 15 graded exercises across Levels 0–6 (`Level 0`: 1, `Level 1`: 1, `Level 2`: 4, `Level 3`: 2, `Level 4`: 3, `Level 5`: 2, `Level 6`: 2).  
**Instructions**: Attempt each problem independently before consulting [`hints.md`](./hints.md) and [`solutions.md`](./solutions.md).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Problem 1: KMP Prefix Function $\pi$, Border Chain Enumeration & Text Scan Trace <a id="problem-1"></a>
- **Difficulty**: `Level 0`
- **Sub-Branch**: [25.1 Exact Matching: KMP, Z & Aho–Corasick](../01-exact-matching-kmp-z-and-aho-corasick/README.md)
- **Problem Focus**: Trace the Knuth–Morris–Pratt prefix function $\pi$ step-by-step on a periodic pattern, enumerate all proper borders via $\pi$-iteration, and trace text scanning without backtracking.
- **Statement**:
  Consider the pattern $P = \text{"ababcabab"}$ ($m = 9$) and text $T = \text{"abababcababcabab"}$ ($n = 16$).
  1. Compute $\pi[0..8]$ entry-by-entry, explicitly recording every `while j > 0 and pattern[i] != pattern[j]` fallback transition.
  2. By iterating $b \leftarrow \pi[b - 1]$ starting from $b = \pi[8]$, enumerate **all** non-empty proper borders of $P$ and compute $P$'s smallest period $p = m - \pi[m-1]$.
  3. Trace `kmp_search(T, P)` across indices $i = 0 \dots 15$, listing the exact state `j` after each character and all match starting indices.
  4. Verify your trace in Python using `kmp_prefix_function` and `kmp_search`.
- **Links**: [Hint 1](./hints.md#hint-1) | [Solution 1](./solutions.md#solution-1)

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Problem 2: Gusfield's $Z$-Algorithm Box Trace & Bijection with KMP Prefix Function <a id="problem-2"></a>
- **Difficulty**: `Level 1`
- **Sub-Branch**: [25.1 Exact Matching: KMP, Z & Aho–Corasick](../01-exact-matching-kmp-z-and-aho-corasick/README.md)
- **Problem Focus**: Trace $[l, r]$ $Z$-box updates by hand and prove the deterministic $O(n)$ conversion between the $Z$-array and KMP prefix function $\pi$.
- **Statement**:
  Consider $S = \text{"aabxaabxcaabxaabxay"}$ ($n = 19$).
  1. Compute $Z[0..8]$ by hand, recording for each index $i \in \{1..8\}$ the active box $[l, r]$ entering step $i$, whether $Z[i]$ was resolved via $Z[i - l] < r - i + 1$ in $O(1)$ comparisons or entered the `while` loop, and the updated box $[l, r]$.
  2. Prove that for any string $P[0..m-1]$, given its $Z$-array $Z[0..m-1]$, we can compute the KMP prefix function $\pi[0..m-1]$ in $O(m)$ time using the identity $\pi[i + Z[i] - 1] \leftarrow \max(\pi[i + Z[i] - 1], Z[i])$ followed by a single right-to-left relaxation $\pi[k] \leftarrow \max(\pi[k], \pi[k+1] - 1)$.
  3. Implement `z_to_pi(z)` in Python and verify against `kmp_prefix_function` on `"ababcabab"` and $100$ random strings over `"abc"`.
- **Links**: [Hint 2](./hints.md#hint-2) | [Solution 2](./solutions.md#solution-2)

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Problem 3: Aho–Corasick Automaton: Failure Links vs. Dictionary Output-Link Compression <a id="problem-3"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [25.1 Exact Matching: KMP, Z & Aho–Corasick](../01-exact-matching-kmp-z-and-aho-corasick/README.md)
- **Problem Focus**: Build an Aho–Corasick trie automaton with `fail` and `dict_link` pointers and prove why `dict_link` compression prevents $\Theta(n m)$ worst-case slowdown.
- **Statement**:
  Consider the pattern dictionary $\mathcal{P} = \{\text{"he"}, \text{"she"}, \text{"hers"}, \text{"his"}\}$ and text $T = \text{"ushers"}$.
  1. Draw/list every trie state $u$, its string label, `fail[u]`, `dict_link[u]`, and `outputs[u]`. Trace `search("ushers")` to recover all $(s, \text{pid}, P_{\text{pid}})$ matches.
  2. Construct an explicit dictionary $\mathcal{P}_k = \{a^k, a^{k-1} b\}$ ($M = 2k$) and text $T = a^n$ showing that a naive implementation that walks the entire `fail` chain at every character without `dict_link` incurs $\Theta(n k)$ work even when $z = 0$ matches occur!
  3. Prove that with `dict_link`, `AhoCorasick.search(T)` runs in $O(n + z)$ time and verify both `["he", "she", "hers", "his"]` and `["a", "aa", "aaa", "ab"]` in Python.
- **Links**: [Hint 3](./hints.md#hint-3) | [Solution 3](./solutions.md#solution-3)

---

### Problem 4: Rabin–Karp Rolling-Hash Collision Bounds over $\mathbb{F}_p$ & Thue–Morse Counterexamples <a id="problem-4"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [25.1 Exact Matching: KMP, Z & Aho–Corasick](../01-exact-matching-kmp-z-and-aho-corasick/README.md)
- **Problem Focus**: Bound polynomial rolling-hash collision probability via the Schwartz–Zippel / Lagrange root theorem and construct deterministic $2^{64}$ collisions via Thue–Morse words.
- **Statement**:
  Let $X, Y \in \Sigma^m$ be distinct length-$m$ strings encoded into $\phi(c) \in \{0, \dots, p-1\}$ modulo prime $p$, and define $H_r(X) = \sum_{t=0}^{m-1} \phi(X[t])\, r^{m-1-t} \bmod p$.
  1. Prove that if $r$ is sampled uniformly at random from $\mathbb{F}_p$, then $\Pr_r[H_r(X) = H_r(Y)] \le \frac{m-1}{p}$. Deduce how large $p$ must be (e.g., $p \ge n m^2$) so that the union bound over all $n - m + 1$ shifts keeps false-alarm probability $\le 1/m$.
  2. Explain why choosing a deterministic power-of-2 modulus $2^{64}$ with odd base $B = 257$ fails against **Thue–Morse** pairs $(A_k, B_k)$ defined by $A_0 = \text{"a"}, B_0 = \text{"c"}, A_{k+1} = A_k B_k, B_{k+1} = B_k A_k$ (show that $v_2(H_B(A_k) - H_B(B_k)) \ge 1 + \sum_{t=0}^{k-1}(8+t) \ge 64$ once $k \ge 6$, length $64$, and likewise at $k \ge 7$, length $128$, even over `{"a", "b"}`).
  3. Construct the length-$64$ (`{"a", "c"}`) and length-$128$ (`{"a", "b"}`) Thue–Morse collision pairs modulo $2^{64}$ for $B = 257$ in Python, verify exact hash collision modulo $2^{64}$, and verify that `rabin_karp_search` with prime `mod=2_147_483_647` separates them cleanly.
- **Links**: [Hint 4](./hints.md#hint-4) | [Solution 4](./solutions.md#solution-4)

---

### Problem 5: Ukkonen's Online Suffix Tree: Rule 2 Splits, Rule 3 Showstoppers & $\le 2n - 1$ Node Bound <a id="problem-5"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [25.2 Suffix Trees & SA-IS](../02-suffix-trees-ukkonen-and-sa-is/README.md)
- **Problem Focus**: Prove the exact $\le 2n - 1$ node bound for explicit sentinel-terminated suffix trees and trace Ukkonen's online active-point transitions and suffix links.
- **Statement**:
  1. Prove that for any string $S$ of length $n \ge 1$ ending in a unique sentinel $\$ \notin \Sigma$, the explicit Suffix Tree $\mathcal{T}(S)$ has exactly $n$ leaves and at most $n - 1$ internal nodes (total $\le 2n - 1$ nodes).
  2. Trace Ukkonen's algorithm phase-by-phase on `"cacao$"` ($n = 6$), specifying `(active_node, active_edge, active_length, remainder)` after every phase and highlighting Rule 2 splits, Rule 3 showstoppers, and created suffix links.
  3. Prove why every newly split internal node $u$ with path-label $c\alpha$ receives a valid suffix link inside the very same phase in which $u$ is created.
  4. Verify `UkkonenSuffixTree("banana")` and `UkkonenSuffixTree("cacao")` in Python (`contains`, `find_all`, `longest_repeated_substring`, `to_suffix_array`).
- **Links**: [Hint 5](./hints.md#hint-5) | [Solution 5](./solutions.md#solution-5)

---

### Problem 6: SA-IS Induced Sorting: L/S Classification, LMS Bound & Three-Pass Proof <a id="problem-6"></a>
- **Difficulty**: `Level 2`
- **Sub-Branch**: [25.2 Suffix Trees & SA-IS](../02-suffix-trees-ukkonen-and-sa-is/README.md)
- **Problem Focus**: Trace SA-IS on `"banana$"` and prove LMS non-adjacency ($n_{\text{LMS}} \le \lfloor n/2 \rfloor$) and the correctness of Pass 2 (L-induction) and Pass 3 (S-induction).
- **Statement**:
  Consider $S = \text{"banana\$"}$ ($n = 7$, `$ < a < b < n`).
  1. Compute the right-to-left type array $t[0..6] \in \{L, S\}$ and identify all Leftmost S-type (LMS) positions.
  2. Prove that $n_{\text{LMS}} \le \lfloor n/2 \rfloor$ holds for every string $S$ of length $n \ge 2$, yielding the linear-time recurrence $T(n) \le T(\lfloor n/2 \rfloor) + O(n) = O(n)$.
  3. Prove why inside every character bucket $c$, all $L$-type suffixes strictly precede all $S$-type suffixes, and prove why Pass 2 (left-to-right L-induction) and Pass 3 (right-to-left S-induction) place every suffix in exact sorted order assuming LMS suffixes are seeded in sorted order.
  4. Trace Pass 1–3 on `"banana$"` and verify `sais_suffix_array` against `dc3_suffix_array` in Python.
- **Links**: [Hint 6](./hints.md#hint-6) | [Solution 6](./solutions.md#solution-6)

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Problem 7: Kasai's $O(n)$ LCP Array Proof & $O(m + \log n)$ LCP-Accelerated Suffix Array Search <a id="problem-7"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [25.2 Suffix Trees & SA-IS](../02-suffix-trees-ukkonen-and-sa-is/README.md)
- **Problem Focus**: Prove Kasai's $h_{i+1} \ge h_i - 1$ inequality and upgrade standard $O(m \log n)$ Suffix Array binary search to $O(m + \log n)$ using precomputed interval LCPs.
- **Statement**:
  1. Let $\text{SA}[0..n-1]$ be the Suffix Array of $S[0..n-1]$, $\text{rank}[\text{SA}[r]] = r$, and $\text{LCP}[r] = \operatorname{lcp}(S[\text{SA}[r]..], S[\text{SA}[r-1]..])$ for $r \ge 1$ ($\text{LCP}[0] = 0$). Prove that whenever $r = \text{rank}[i] > 0$ and $\text{LCP}[r] = h > 0$ (with $i + 1 < n$ and $\text{rank}[i+1] > 0$), we have $\text{LCP}[\text{rank}[i+1]] \ge h - 1$.
  2. Deduce that `kasai_lcp` performs at most $2n$ character comparisons and runs in $\Theta(n)$ time.
  3. Standard binary search for pattern $P$ ($|P| = m$) over `SA` performs $O(m \log n)$ character comparisons. Design and implement an $O(m + \log n)$-time lower/upper-bound binary search over `SA` using `LCP` (or `LCE(mid, l)` / `LCE(mid, r)` interval minima `LLCP`/`RLCP`), and prove why the sum of new character comparisons across all $O(\log n)$ binary-search steps never exceeds $m + O(\log n)$.
- **Links**: [Hint 7](./hints.md#hint-7) | [Solution 7](./solutions.md#solution-7)

---

### Problem 8: Duval's $O(n)$ Lyndon Factorization & Lexicographically Minimal Cyclic Rotation <a id="problem-8"></a>
- **Difficulty**: `Level 3`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md)
- **Problem Focus**: Prove the Chen–Fox–Lyndon merging invariant in Duval's algorithm and show how running Duval on $S + S$ identifies the lexicographically minimal cyclic rotation in $O(n)$ time.
- **Statement**:
  1. Trace `duval_lyndon_factorization` on $S = \text{"bbcabbca"}$, recording `(i, j, k, period)` at every step until emitting `["bbc", "abbc", "a"]`.
  2. Prove the **Lyndon Concatenation Lemma**: if $u, v \in \Sigma^+$ are Lyndon words with $u <_{\text{lex}} v$, then $uv$ is also a Lyndon word. Use this to prove the uniqueness of the non-increasing Chen–Fox–Lyndon factorization $S = w_1 \cdots w_k$ ($w_1 \ge_{\text{lex}} \cdots \ge_{\text{lex}} w_k$).
  3. Prove that in `min_cyclic_rotation(S)` (running Duval's loop over $S + S$), the last factor start index `best < n` visited before `i` crosses $n$ is the starting index of a lexicographically minimal cyclic rotation of $S$.
  4. Verify both functions on `"abaabaab"`, `"bbcabbca"`, and periodic edge cases in Python.
- **Links**: [Hint 8](./hints.md#hint-8) | [Solution 8](./solutions.md#solution-8)

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### Problem 9: Bender–Farach-Colton $\langle O(n), O(1) \rangle$ RMQ & Constant-Time `LCEIndex` <a id="problem-9"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md)
- **Problem Focus**: Prove the Cartesian-tree $\to$ Euler-tour $\pm 1$ RMQ $\to$ Four-Russians pipeline achieving $\langle O(n), O(1) \rangle$ preprocessing/query complexity for `LCE(i, j)`.
- **Statement**:
  1. Prove that for any integer array $A[0..n-1]$, its min-Cartesian tree $T$ built in $O(n)$ time via a monotone stack satisfies $\arg\min_{l \le k \le r} A[k] = \operatorname{LCA}_T(l, r)$, and that recording node depths during an Euler tour of length $m = 2n - 1$ reduces $\operatorname{LCA}_T(l, r)$ to $\pm 1$ RMQ on depths $D[0..m-1]$.
  2. With block size $b = \max(1, \lfloor \frac{1}{2} \log_2 m \rfloor)$, prove that:
     - the Sparse Table over $m' = \lceil m/b \rceil$ block minima takes $O(m)$ space and $O(m)$ build time, and
     - precomputing all distinct normalized $\pm 1$ in-block lookup tables takes $O(\sqrt{m} \log^2 m) = o(m)$ time and space.
  3. Prove the `LCE` range-minimum formula $\operatorname{LCE}(i, j) = \min_{\text{rank}[i]+1 \le k \le \text{rank}[j]} \text{LCP}[k]$ (when $\text{rank}[i] < \text{rank}[j]$) and verify `PlusMinusOneRMQ`, `BenderFarachColtonRMQ`, and `LCEIndex` in Python.
- **Links**: [Hint 9](./hints.md#hint-9) | [Solution 9](./solutions.md#solution-9)

---

### Problem 10: Burrows–Wheeler Transform, `LF`-Mapping Lemma & Sentinel-Free Periodic Root Reduction <a id="problem-10"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md)
- **Problem Focus**: Prove the order-preserving `LF`-mapping bijection and analyze why sentinel-free BWT on periodic strings requires KMP primitive-root reduction.
- **Statement**:
  1. Prove the **LF-Mapping Lemma**: in the sorted cyclic-rotation matrix $M$ of length-$n$ string $S$, the $k$-th occurrence of character $c$ in the last column $L$ represents the exact same character index in $S$ as the $k$-th occurrence of $c$ in the first column $F$.
  2. Explain why sentinel-free BWT sorting cannot simply run `SA-IS` on `S + S + $` when $S$ is periodic (e.g., $S = \text{"abab"}$ or check `"aba"` vs `"abab"` suffix lengths when suffixes hit `$`!), and prove that reducing $S = w^r$ to its primitive root $w$ (via KMP period $p = n - \pi[n-1]$) and sorting suffixes of $w + w + 0$ produces the exact cyclic rotation order of $S$ in $O(n)$ time.
  3. Verify `bwt_transform` and `bwt_inverse` (both sentinel and sentinel-free) on periodic, repetitive, and random strings in Python, and measure how BWT collapses run counts $r(L)$ on repetitive texts.
- **Links**: [Hint 10](./hints.md#hint-10) | [Solution 10](./solutions.md#solution-10)

---

### Problem 11: Kangaroo Jumps via `LCEIndex`: $O(nk)$ $k$-Mismatch Search & $O(n)$ All Maximal Palindromes <a id="problem-11"></a>
- **Difficulty**: `Level 4`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md)
- **Problem Focus**: Use $\langle O(n), O(1) \rangle$ `LCE` queries ("kangaroo jumping") to solve $k$-mismatch approximate pattern matching in $O(n k)$ time and all maximal palindromes in $O(n)$ time.
- **Statement**:
  1. (**Landau–Vishkin Kangaroo Matching**) Given text $T$ ($|T|=n$), pattern $P$ ($|P|=m$), and mismatch budget $k \ge 0$, build a single `LCEIndex(P + sep + T)`. Show how to test whether Hamming distance $d_H(P, T[s..s+m-1]) \le k$ in **$O(k)$ worst-case time** per alignment $s$, achieving $O((n + m) + n k)$ total time without suffix trees!
  2. (**$O(n)$ Maximal Palindromes**) Show how building `LCEIndex(S + sep + reversed(S))` computes the radius of the longest palindrome centered at every character and every inter-character gap in $O(n)$ total time (matching Manacher's bound via LCE!).
  3. Implement both algorithms in Python using `LCEIndex` from `string_algorithms.py` and test exhaustively against naive brute-force verifiers.
- **Links**: [Hint 11](./hints.md#hint-11) | [Solution 11](./solutions.md#solution-11)

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### Problem 12: FM-Index Backward Search & Run-Length BWT ($r$-Index) Compression on Repetitive Pangenomes <a id="problem-12"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md) / [Branch 18.2 FM-Index](../../18-computational-biology-and-genomics/02-compressed-text-indexing-and-fm-index/README.md)
- **Problem Focus**: Prove the Ferragina–Manzini backward-search recurrence and demonstrate Gagie–Navarro–Prezza's $O(r)$ run-bounded BWT scaling on multi-haplotype pangenomic collections.
- **Statement**:
  1. Let $B = \text{BWT}(S\$)$ and let $[l, r]$ be the inclusive suffix-array interval of all suffixes prefixed by string $Q$. Prove that prepending character $c \in \Sigma$ yields the exact interval $[l', r']$ for $cQ$:
     $$l' = C[c] + \operatorname{occ}(c, l), \qquad r' = C[c] + \operatorname{occ}(c, r + 1) - 1,$$
     where $\operatorname{occ}(c, t)$ counts occurrences of $c$ in $B[0..t-1]$ ($l' > r'$ iff $cQ$ does not occur).
  2. Explain Gagie–Navarro–Prezza's (`[gagie2020fully]`) **$\Phi$ / `r`-index** insight: why storing `SA` values *only* at the start and end of each equal-letter run in $B$ (only $2r$ integers instead of $n$) suffices to recover all $\text{occ} = r' - l' + 1$ occurrence positions via the predecessor structure $\Phi(\text{SA}[i]) = \text{SA}[i-1]$.
  3. Implement a clean FM-index (`count` and sampled-SA `locate`) in Python over `bwt_transform` and empirically verify on $H = 20$ mutated copies of a 200-bp DNA reference ($1\%$ SNP rate, $N \approx 4{,}000$) that total BWT runs $r$ stays within $O(1)$ per mutation rather than growing linearly with $N$!
- **Links**: [Hint 12](./hints.md#hint-12) | [Solution 12](./solutions.md#solution-12)

---

### Problem 13: SETH-Based $\Omega(n^{2-o(1)})$ Lower Bound for Edit Distance & Sequence-to-Graph Alignment <a id="problem-13"></a>
- **Difficulty**: `Level 5`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md) / [02 Fine-Grained Complexity](../../../../02-advanced-tda/fine-grained-complexity/README.md)
- **Problem Focus**: Reconstruct the Backurs–Indyk (2015) Orthogonal Vectors (OV) to Edit Distance coordinate-gadget construction and Equi et al. (2019) sequence-to-DAG SETH barrier.
- **Statement**:
  Under the Strong Exponential Time Hypothesis (SETH), Orthogonal Vectors (OV)—deciding whether two sets $A, B \subseteq \{0, 1\}^d$ ($|A| = |B| = N$, $d = \omega(\log N)$) contain $a \in A, b \in B$ with $\langle a, b \rangle = 0$—requires $N^{2-o(1)}$ time (`[backurs2015edit]`).
  1. Design coordinate-level binary gadgets $\operatorname{CG}_A(x), \operatorname{CG}_B(y)$ over a constant alphabet such that $\operatorname{ed}(\operatorname{CG}_A(x), \operatorname{CG}_B(y))$ attains a strictly smaller value $c_0$ when $x \cdot y = 0$ (i.e., $(x, y) \neq (1, 1)$) than $c_1 > c_0$ when $x = y = 1$, and explain how vector gadgets $\operatorname{VG}_A(a), \operatorname{VG}_B(b)$ sum coordinate edit costs linearly into $\operatorname{ed}(\operatorname{VG}_A(a), \operatorname{VG}_B(b)) = E_{\text{no}}$ iff $\langle a, b \rangle = 0$ and $\ge E_{\text{no}} + \Delta$ otherwise.
  2. Contrast exact matching on linear strings ($O(n + m)$, Branch 25) against **exact pattern matching on labeled DAGs** (Equi et al. `[equi2019complexity]`): explain why verifying whether pattern $P$ matches *any* path in an acyclic variation graph $G = (V, E)$ cannot run in $O(|E|^{1-\varepsilon}|P| + |E||P|^{1-\varepsilon})$ time unless SETH fails!
  3. Implement the Backurs–Indyk coordinate and vector gadget encoder in Python, verify exact separation between orthogonal pairs ($\langle a, b \rangle = 0$) and non-orthogonal pairs ($\langle a, b \rangle \ge 1$) using standard Wagner–Fischer `edit_distance`.
- **Links**: [Hint 13](./hints.md#hint-13) | [Solution 13](./solutions.md#solution-13)

---

## Level 6 — Frontier Research Challenges (2 Problems)

### Problem 14: Substring Complexity $\delta$-Measure vs. BWT Runs $r$ & Optimal Compressed Text Indexing <a id="problem-14"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md) / [Level 6 Frontier Dossiers](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)
- **Problem Focus**: Analyze the substring complexity measure $\delta(S) = \max_{k \ge 1} d_k(S)/k$, its separation from BWT run count $r(S)$, and the open gap to $O(\delta \log(n/\delta))$ space with optimal $O(m + \operatorname{occ})$ locate time.
- **Statement**:
  For any string $S$ of length $n$, let $d_k(S)$ be the number of distinct substrings of length $k$ in $S$, and define the **substring complexity** $\delta(S) = \max_{1 \le k \le n} \frac{d_k(S)}{k}$.
  1. Prove that $\delta(S)$ is invariant under string reversal ($\delta(S) = \delta(S^R)$), whereas the number of BWT runs $r(S)$ can diverge from $r(S^R)$ and satisfy $r(S) = \Omega(\delta(S) \log n)$ on specific word families (e.g., Fibonacci words vs. reversed binary de Bruijn / Thue–Morse constructions).
  2. Compute exact bounds on $\delta(S)$ for: (a) a periodic string $(ab)^m$, (b) a Sturmian / **Fibonacci word** $F_k$ (using the classical $d_m(F_k) = m + 1$ property for $m \le |F_{k-1}|$!), and (c) a random string over alphabet $\sigma$.
  3. State what is **proven** vs. **open**: compare Gagie–Navarro–Prezza (`[gagie2020fully]`, $O(r)$ space, $O(m + \operatorname{occ})$ locate up to $\log\log n$ factors) against $\delta$-optimal indices that achieve $O(\delta \log \frac{n \log \sigma}{\delta \log n})$ space at the expense of $\operatorname{polylog}(n)$ or $O(\log^\varepsilon n)$ per-occurrence overhead.
  4. Derive the exact suffix-array formula expressing $d_k(S)$ in terms of `SA` and `LCP`, implement it in Python using `sais_suffix_array` and `kasai_lcp`, and compare $\delta(S)$ against BWT runs $r(S)$ on Fibonacci words $F_{12}$ and mutated pangenome sequences.
- **Links**: [Hint 14](./hints.md#hint-14) | [Solution 14](./solutions.md#solution-14)

---

### Problem 15: Deterministic Dynamic LCE Under Cut-and-Paste Operations (`String Synchronizing Sets`) <a id="problem-15"></a>
- **Difficulty**: `Level 6`
- **Sub-Branch**: [25.3 Lyndon, BWT & LCE Queries](../03-lyndon-words-bwt-and-lce-queries/README.md) / [Level 6 Frontier Dossiers](../../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)
- **Problem Focus**: Contrast randomized Karp–Rabin fingerprinted ropes ($O(\log n)$ w.h.p.) against deterministic locally consistent parsing (String Synchronizing Sets) for dynamic `split`, `concat`, and `lce(i, j)` maintenance.
- **Statement**:
  Suppose we maintain a dynamic collection of persistent strings supporting `make_string(S)`, `concat(u, v)`, `split(u, pos)`, and `lce(u, i, v, j)` under $Q$ operations totaling text length $N$.
  1. Show how augmenting an AVL/weight-balanced binary tree (rope) with polynomial rolling hashes $H_r(\text{subtree})$ modulo prime $p$ answers `lce(u, i, v, j)` via binary search over prefix hashes in $O(\log^2 N)$ (or $O(\log N)$ via synchronized parallel tree descent) randomized time w.h.p.
  2. Explain the **deterministic barrier**: why polynomial fingerprints fail worst-case deterministic guarantees (adversarial collision construction!) and how **Kempa–Kociumaka $\tau$-String Synchronizing Sets** (dense, locally consistent anchor positions of spacing $\Theta(\tau)$ determined purely by length-$2\tau$ local contexts) achieve deterministic $O(\operatorname{polylog} N)$ dynamic maintenance—while achieving simultaneous worst-case optimal $O(\log N / \log \log N)$ deterministic updates and $O(1)$ LCE queries remains an active frontier.
  3. Implement a clean pure-Python persistent/dynamic rolling-hash rope supporting `build`, `concat`, `split`, `substring_hash`, and `lce(i, j)` in $O(\log^2 N)$ time, and verify 100% agreement with `LCEIndex` across random splits and concatenations!
- **Links**: [Hint 15](./hints.md#hint-15) | [Solution 15](./solutions.md#solution-15)
