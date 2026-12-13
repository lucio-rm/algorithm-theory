# Branch 25 — String Algorithms, Pattern Matching & Combinatorics on Words (`03-strings`)

> **Position in Curriculum**: Stage 03 (Beyond Core TDA) — Branch 25 (`03.25`)  
> **Primary Companion Module**: [`string_algorithms.py`](./string_algorithms.py)  
> **Interactive Lecture Deck**: [`25-string-algorithms-and-suffix-structures.html`](../../../slides/beyond-tda/25-string-algorithms-and-suffix-structures.html)  
> **Exercise Suite**: [`problems.md`](./exercises/problems.md) | [`hints.md`](./exercises/hints.md) | [`solutions.md`](./exercises/solutions.md)  
> **Sub-Branches**: [01 Exact Matching: KMP, Z & Aho–Corasick](./01-exact-matching-kmp-z-and-aho-corasick/README.md) | [02 Suffix Trees (Ukkonen) & Suffix Arrays (SA-IS / DC3 / Kasai)](./02-suffix-trees-ukkonen-and-sa-is/README.md) | [03 Lyndon Words, BWT & LCE Queries](./03-lyndon-words-bwt-and-lce-queries/README.md)

---

## Stage A — Plain-Language Intuition: Eliminating Backtracking, Quadratic Tries, and Repeated Substring Scans

Strings—sequences of discrete symbols drawn from an alphabet $\Sigma$—underlie source-code search engines, network intrusion detection signatures, lossless data compressors (`bzip2`, `xz`), and population-scale pangenome aligners (`BWA-MEM2`, `Bowtie2`, `MONI`). Naive character-by-character processing immediately hits three quadratic or exponential walls:

1. **The Backtracking Bottleneck ($\Theta(nm)$ Naive Single/Multi-Pattern Matching)**: Testing pattern $P = a^{m-1}b$ at every shift $0 \le s \le n-m$ inside text $T = a^n$ restarts from $P[0]$ after each mismatch at position $m-1$, performing $\Theta(nm)$ comparisons. Worse, testing $k$ patterns $\mathcal{P} = \{P_1, \dots, P_k\}$ of total length $M = \sum_{i=1}^k |P_i|$ independently takes $\Theta(n M)$ time. **Knuth–Morris–Pratt (KMP)**, **Gusfield's Z-algorithm**, and the **Aho–Corasick automaton** eliminate text-pointer backtracking completely by precomputing **longest proper borders** (suffixes that equal prefixes), compressing all pattern fallbacks into a deterministic state machine that advances monotonically through $T$ in strict $O(n + M + z)$ time (for $z$ reported matches).
2. **The Suffix Indexing Bottleneck ($\Theta(n^2)$ Tries & $\Theta(n^2 \log n)$ Naive Sorting)**: When a text $T$ is fixed and millions of arbitrary queries $P$ arrive online, scanning $T$ per query in $O(n)$ is too slow; we want $O(|P|)$ query time. Building an uncompressed trie over all $n$ suffixes of $T$ requires $\Theta(n^2)$ nodes (for example, $T = a^{n/2} b^{n/2}$), while comparison-sorting $n$ suffixes with `strcmp` costs $\Theta(n^2 \log n)$ work. **Ukkonen's online Suffix Tree** compresses non-branching paths into index intervals $[l, r]$ and traverses **suffix links** in amortized $O(1)$ per character ($O(n)$ total, $\le 2n$ nodes). **Kärkkäinen–Sanders (DC3)** and **Nong–Zhang–Chan (SA-IS)** bypass pointer-heavy trees altogether, constructing the lexicographically sorted **Suffix Array** (`SA`) in deterministic $O(n)$ time via recursive induced sorting over integer alphabets, paired with **Kasai's $O(n)$ LCP array**.
3. **The Word-Periodicity, Context-Clustering & Constant-Time Substring Comparison Bottleneck**: Comparing arbitrary suffixes $T[i..]$ and $T[j..]$ (`LCE(i, j)`) or finding minimal cyclic rotations naively takes $\Theta(n)$ per query. **Duval's algorithm** decomposes any word into unique non-increasing **Lyndon words** in $O(n)$ time and $O(1)$ auxiliary variables; the **Burrows–Wheeler Transform (BWT)** permutes $T$ by suffix/cyclic rank so identical right-contexts cluster into compressible runs while preserving exact $O(n)$ invertibility via **LF-mapping**; and **Bender–Farach-Colton $\pm 1$ RMQ** turns Kasai's `LCP` array into an $\langle O(n), O(1) \rangle$ **Longest Common Extension (LCE)** oracle!

### Curriculum Map of Branch 25 Sub-Branches

| Sub-Branch | Core Mathematical Object | Flagship Guarantee | Companion Code Target |
| :--- | :--- | :--- | :--- |
| [01 Exact Matching: KMP, Z & Aho–Corasick](./01-exact-matching-kmp-z-and-aho-corasick/README.md) | Proper borders $\pi[q]$, $Z$-boxes $[l, r]$, dictionary failure & output links, rolling hashes over $\mathbb{F}_p$ | $O(n + m)$ KMP ($\le 2n$ comps) & Z; $O(n + M + z)$ Aho–Corasick; Las Vegas $O(n+m)$ expected Rabin–Karp | `kmp_prefix_function`, `kmp_search`, `z_algorithm`, `z_search`, `AhoCorasick`, `rabin_karp_search` |
| [02 Suffix Trees (Ukkonen) & Suffix Arrays (SA-IS)](./02-suffix-trees-ukkonen-and-sa-is/README.md) | Implicit/explicit suffix trees, suffix links $s(c\alpha) = \alpha$, L/S & LMS suffixes, `SA`, `ISA`, `LCP` | $O(n)$ online Ukkonen tree ($\le 2n$ nodes); $O(n)$ SA-IS & DC3 over integer alphabets; $O(n)$ Kasai `LCP` | `UkkonenSuffixTree`, `sais_suffix_array`, `dc3_suffix_array`, `kasai_lcp` |
| [03 Lyndon Words, BWT & LCE Queries](./03-lyndon-words-bwt-and-lce-queries/README.md) | Chen–Fox–Lyndon factorization, BWT matrix $M$ & $LF$-map, Cartesian trees & $\pm 1$ RMQ | $O(n)$-time $O(1)$-space Duval; $O(n)$ BWT & inverse; $\langle O(n), O(1) \rangle$ `LCEIndex` | `duval_lyndon_factorization`, `min_cyclic_rotation`, `bwt_transform`, `bwt_inverse`, `PlusMinusOneRMQ`, `BenderFarachColtonRMQ`, `LCEIndex` |

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1975 (Multi-Pattern Finite Automata)**: Alfred V. Aho and Margaret J. Corasick (`[aho1975efficient]`, *Commun. ACM*) generalized single-pattern failure transitions to a trie of $k$ dictionary patterns, introducing BFS-constructed failure links and compressed output links for $O(n + M + z)$ bibliographic search.
- **1977 (Linear Single-Pattern Matching)**: Donald E. Knuth, James H. Morris Jr., and Vaughan R. Pratt (`[knuth1977fast]`, *SIAM J. Comput.*) eliminated text-pointer backup via the prefix function $\pi$, proving a strict worst-case bound of $\le 2n$ character comparisons regardless of pattern periodicity.
- **1987 (Randomized Rolling-Hash Fingerprinting)**: Richard M. Karp and Michael O. Rabin (`[karp1987efficient]`, *IBM J. Res. Dev.*) mapped substrings to degree-$(m-1)$ polynomials evaluated modulo a random prime $p$, achieving expected $O(n + m)$ exact matching (Las Vegas) and extending naturally to 2D submatrix search.
- **1994 (Reversible Block-Sorting Transform)**: Michael Burrows and David J. Wheeler (`[burrows1994block]`, DEC SRC-RR-124) introduced the BWT, demonstrating that sorting cyclic rotations clusters characters with similar right-hand contexts without losing exact $O(n)$ invertibility (`LF`-mapping).
- **1995 (Online Linear-Time Suffix Trees)**: Esko Ukkonen (`[ukkonen1995online]`, *Algorithmica*) transformed McCreight's and Weiner's offline linear-time suffix tree constructions into a clean left-to-right online algorithm driven by an active point, global leaf end, and suffix-link amortization.
- **1997 (Synthesis & Z-Algorithm)**: Dan Gusfield (`[gusfield1997algorithms]`, *Cambridge Univ. Press*) unified Z-box fundamental preprocessing with suffix trees, LCA reductions, and biological sequence alignment.
- **2000 (Constant-Time LCA/RMQ & Compressed Full-Text Indexing)**: Michael A. Bender and Martin Farach-Colton (`[bender2000lca]`, *LATIN 2000*) simplified Harel–Tarjan LCA into Euler tour $\pm 1$ RMQ with Four Russians lookup tables in $\langle O(n), O(1) \rangle$. In the same year, Paolo Ferragina and Giovanni Manzini (`[ferragina2000opportunistic]`, *FOCS 2000*) coupled the BWT with rank queries to create the **FM-Index**, launching compressed text indexing (`03-compbio-02`).
- **2001–2011 (Linear-Time LCP, DC3, and SA-IS)**: Toru Kasai et al. (`[kasai2001linear]`, *CPM 2001*) proved that the `LCP` array can be extracted from a Suffix Array in $O(n)$ time via the $h \leftarrow \max(h-1, 0)$ invariant. Juha Kärkkäinen, Peter Sanders, and Stefan Burkhardt (`[karkkainen2006linear]`, *J. ACM* 2006) gave the divide-and-conquer `DC3` / Skew $O(n)$ algorithm, and Ge Nong, Sen Zhang, and Wai Hong Chan (`[nong2011two]`, *IEEE Trans. Comput.* 2011) introduced **SA-IS**, recursing on $\le n/2$ Leftmost S-type (LMS) positions to achieve optimal practical space and speed.
- **2015–2020 (Fine-Grained Barriers & BWT-Run Bounds)**: Arturs Backurs and Piotr Indyk (`[backurs2015edit]`, *STOC 2015*) proved that strongly subquadratic $O(n^{2-\varepsilon})$ edit distance refutes SETH, and Massimo Equi et al. (`[equi2019complexity]`, *ICALP 2019*) extended SETH hardness to sequence-to-graph matching. Conversely, Travis Gagie, Gonzalo Navarro, and Nicola Prezza (`[gagie2020fully]`, *J. ACM* 2020) proved that full suffix-tree and locate functionality can be stored in $O(r)$ words where $r$ is the number of equal-letter runs in the BWT (`r`-index).

---

## Stage C — Concrete Motivating Problem & Worked Numerical Traces

### Motivating Problem
Suppose a bioinformatics and code-indexing pipeline receives:
1. A corpus text $T = \text{"banana"}$ (with internal unique sentinel `#$` $\implies$ `"banana$"` of length $7$, where `$` $<$ `a` $<$ `b` $<$ `n`),
2. A streaming pattern $P = \text{"ababcabab"}$ and dictionary $\mathcal{P} = \{\text{"he"}, \text{"she"}, \text{"hers"}, \text{"his"}\}$,
3. A periodic/repetitive word $W = \text{"bbcabbca"}$.

We wish to preprocess $\mathcal{P}$ and $T$ in linear time so that pattern occurrence queries, longest repeated substring extraction, arbitrary `LCE(i, j)` queries, Lyndon decomposition, and lossless BWT inversion all execute at optimal asymptotic bounds.

### Worked Trace 1 — KMP $\pi$-Table & Aho–Corasick Dictionary Automaton
1. **KMP Prefix Function on $P = \text{"ababcabab"}$ ($m = 9$)**:
   - $\pi[0] = 0$ (proper prefix of length $1$ is empty).
   - $i=1$ (`b`): $P[1] = \text{'b'} \neq P[0] = \text{'a'} \implies \pi[1] = 0$.
   - $i=2$ (`a`): $P[2] = P[0] = \text{'a'} \implies j=1$, $\pi[2] = 1$.
   - $i=3$ (`b`): $P[3] = P[1] = \text{'b'} \implies j=2$, $\pi[3] = 2$.
   - $i=4$ (`c`): $P[4] = \text{'c'} \neq P[2] = \text{'a'} \implies j = \pi[1] = 0$, $P[4] \neq P[0] \implies \pi[4] = 0$.
   - $i=5..8$ (`a,b,a,b`): match $P[0..3]$ sequentially $\implies \pi[5..8] = [1, 2, 3, 4]$.
   - Full $\pi = [0, 0, 1, 2, 0, 1, 2, 3, 4]$. Its proper borders are lengths $4$ (`"abab"`) and $\pi[3] = 2$ (`"ab"`).
2. **Aho–Corasick on $\mathcal{P} = \{\text{"he"}, \text{"she"}, \text{"hers"}, \text{"his"}\}$ scanning $T = \text{"ushers"}$**:
   - `fail("s") = root`, `fail("sh") = "h"`, `fail("she") = "he"` (terminal! so `dict_link("she") = "he"`).
   - Scan `"ushers"`: `u` $\to$ `root`; `s` $\to$ `"s"`; `h` $\to$ `"sh"`; `e` $\to$ `"she"` (emits `(1, "she")` and via `dict_link` emits `(2, "he")`); `r` follows `fail("she") = "he"` $\to$ `"her"`; `s` $\to$ `"hers"` (emits `(2, "hers")`). All 3 occurrences found in 6 character reads!

### Worked Trace 2 — SA-IS Classification, Suffix Array, Kasai `LCP`, and `LCE` on `"banana"` (and `"banana$"`)
Let $S = \text{"banana\$"}$ (indices $0..6$, with `$ < a < b < n`):

| Index $i$ | Char $S[i]$ | Type ($S$ vs $L$) | LMS? | Rank $r$ | $\text{SA}[r]$ | Suffix $S[\text{SA}[r]..]$ | $\text{LCP}[r]$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `0` | `b` | `L` (`b > a`) | No | `0` | `6` | `$` | `0` |
| `1` | `a` | `S` (`a < n`) | **Yes** (`L -> S`) | `1` | `5` | `a$` | `0` |
| `2` | `n` | `L` (`n > a`) | No | `2` | `3` | `ana$` | `1` |
| `3` | `a` | `S` (`a < n`) | **Yes** (`L -> S`) | `3` | `1` | `anana$` | `3` |
| `4` | `n` | `L` (`n > a`) | No | `4` | `0` | `banana$` | `0` |
| `5` | `a` | `L` (`a > $`) | No | `5` | `4` | `na$` | `0` |
| `6` | `$` | `S` (sentinel) | **Yes** (`L -> S`) | `6` | `2` | `nana$` | `2` |

- Note on `string_algorithms.py` indexing: for `"banana"` (length $6$, without external `$`), `sais_suffix_array("banana") == [5, 3, 1, 0, 4, 2]`, and `kasai_lcp("banana", sa) == [0, 1, 3, 0, 0, 2]`.
- Querying `LCE(1, 3)` (`"anana"` vs `"ana"`): `rank[1] = 2`, `rank[3] = 1` (in 0-based `sa` of `"banana"`), so $\min_{k \in [1+1, 2]} \text{LCP}[k] = \text{LCP}[2] = 3 = |\text{"ana"}|$!

### Worked Trace 3 — Duval Lyndon Factorization & Sentinel-Terminated BWT
1. **Duval Factorization of `"bbcabbca"`**:
   - Start $i = 0$: `b` vs `b` (`k=0, j=1`), then `b > c` resets `k=0` (`"bbc"` is Lyndon), then `c > a` triggers emission of `"bbc"`, advancing $i = 3$.
   - From $i = 3$: `"abbc"` extends until `c > a` at index $7$, emitting `"abbc"`, advancing $i = 7$.
   - From $i = 7$: emits `"a"`.
   - Result: `["bbc", "abbc", "a"]` with `"bbc" >= "abbc" >= "a"`.
2. **BWT & LF-Mapping on `"banana#"` (`# < a < b < n`)**:
   - Reading $S[(\text{SA}[r] - 1) \bmod 7]$ down column `L` of the sorted rotations produces $\text{BWT} = \text{"annb\#aa"}$ with `primary_index = 4` (since $\text{SA}[4] = 0$).
   - Cumulative smaller counts: $C = \{\text{\#}: 0, \text{a}: 1, \text{b}: 4, \text{n}: 5\}$.
   - Walking backwards from `row = 4`: `L[4] = '#'`, `LF(4) = C['#'] + 0 = 0`; `L[0] = 'a'`, `LF(0) = C['a'] + 0 = 1`; `L[1] = 'n'`, `LF(1) = 5`; `L[5] = 'a'`, `LF(5) = 2`; `L[2] = 'n'`, `LF(2) = 6`; `L[6] = 'a'`, `LF(6) = 3`; `L[3] = 'b'`, `LF(3) = 4`. Emitting characters in reverse recovers `"banana#"`, and stripping `#` recovers `"banana"`.

---

## Stage D — Algorithmic Walkthrough: The Linear-Time String Pipeline

```
  [1] EXACT STREAMING MATCHING (Sub-Branch 01)
      Pattern(s) P_1..P_k ──► Build Border/Trie Failure Links π / fail[] + dict_link[]
                                       │
      Text T[0..n-1] ────────► Single Monotonic Scan (never backtracks in T): O(n + z)

  [2] FULL-TEXT SUFFIX INDEXING (Sub-Branch 02)
      Online Path:  T[0..n-1]$ ──► Ukkonen Active Point + Global End + Suffix Links ──► Suffix Tree (<= 2n nodes)
      Offline Path: T[0..n-1]$ ──► SA-IS (Pass 1: LMS seed -> Pass 2: L -> Pass 3: S) ──► SA[0..n-1]
                                                                                            │
                                                                                   Kasai (h >= h-1)
                                                                                            ▼
  [3] CONSTANT-TIME LCE & REVERSIBLE BWT (Sub-Branch 03)                               LCP[0..n-1]
      LCP ──► Monotone-Stack Cartesian Tree ──► Euler Tour (+/-1 Depths) ──► Four Russians RMQ (<O(n), O(1)>)
      SA  ──► L[r] = S[(SA[r]-1) mod n] ────► Run-Clustered BWT + LF-Map Inversion / FM-Index Backward Search
```

---

## Stage E — Mathematical Foundations & Formal Definitions

| Symbol | Domain & Definition |
| :--- | :--- |
| $\Sigma$, $\Sigma^*$, $\Sigma^+$ | Finite ordered alphabet (integer alphabet $\Sigma = \{1, \dots, \sigma\}$ with $\sigma \le n^{O(1)}$); all strings and non-empty strings over $\Sigma$. |
| $S[i..j]$, $S[i..]$ | Contiguous substring $S[i] S[i+1] \cdots S[j]$ (empty if $i > j$) and suffix starting at $0$-based index $i$. |
| $\operatorname{lcp}(X, Y)$ | Longest common prefix length $\max\{k \ge 0 : X[0..k-1] = Y[0..k-1]\}$. |
| $\pi[q]$ | KMP prefix function: length of the longest **proper** border of $P[0..q]$, i.e., $\max\{k < q+1 : P[0..k-1] = P[q-k+1..q]\}$. |
| $Z[i]$ | For $i \ge 1$, $Z[i] = \operatorname{lcp}(S, S[i..])$; $Z[0] = 0$ by convention. |
| $\text{SA}[r]$, $\text{ISA}[i]$ | Suffix array ($\text{SA}[r] = i$ iff $S[i..]$ has lexicographic rank $r$) and its inverse ($\text{ISA}[\text{SA}[r]] = r$). |
| $\text{LCP}[r]$ | For $r \ge 1$, $\operatorname{lcp}(S[\text{SA}[r]..], S[\text{SA}[r-1]..])$ (with $\text{LCP}[0] = 0$). |
| $\text{LCE}(i, j)$ | Longest Common Extension $\operatorname{lcp}(S[i..], S[j..])$ for $0 \le i, j < n$. |
| $t[i] \in \{L, S\}$ | Suffix type in SA-IS: $S$ if $S[i..] <_{\text{lex}} S[i+1..]$ (with sentinel $n-1$ defined as $S$), and $L$ if $S[i..] >_{\text{lex}} S[i+1..]$. |
| $\text{LMS}$ | Leftmost S-type index: $i > 0$ such that $t[i] = S$ and $t[i-1] = L$. |
| Lyndon word $w$ | $w \in \Sigma^+$ strictly smaller lexicographically than every non-empty proper suffix (equivalently, than every non-trivial cyclic shift). |
| $C[c]$, $\operatorname{occ}(c, r)$, $\text{LF}(r)$ | Number of symbols $< c$ in $S$, count of $c$ in $L[0..r-1]$, and last-to-first rank bijection $\text{LF}(r) = C[L[r]] + \operatorname{occ}(L[r], r)$. |

### Core Structural Definitions

1. **Proper Borders & Periodicity**: A string $u$ is a *border* of $X$ ($|u| < |X|$) iff $X = u v = w u$ for some $v, w \in \Sigma^+$, which holds iff $p = |X| - |u|$ is a *period* of $X$ ($X[k] = X[k + p]$ for all $0 \le k < |X| - p$). By the **Fine–Wilf Periodicity Lemma**, if $X$ has periods $p$ and $q$ and $|X| \ge p + q - \gcd(p, q)$, then $\gcd(p, q)$ is also a period of $X$.
2. **Explicit vs. Implicit Suffix Tree**: Given sentinel-terminated $S$ of length $n$ ($S[n-1] = \$ \notin \Sigma$), the Suffix Tree $\mathcal{T}(S)$ is the compact radix trie of all $n$ non-empty suffixes $\{S[i..] : 0 \le i < n\}$, where every unary path of degree-1 internal vertices is contracted into a single edge labeled by index pair $[\text{start}, \text{end}]$ and every internal node has $\ge 2$ children.
3. **Suffix-Array LCP Interval Identity (LCE–RMQ Duality)**: Because $\text{SA}$ places suffixes in strict lexicographic order, for any $0 \le i \neq j < n$ with $r_i = \text{ISA}[i] < r_j = \text{ISA}[j]$:
   $$\operatorname{LCE}(i, j) = \min_{r_i + 1 \le k \le r_j} \text{LCP}[k].$$

---

## Stage F — Algorithm Construction & Correctness Invariants

### 1. KMP & Aho–Corasick Automaton Invariants
- **KMP Loop Invariant**: Prior to reading $T[i]$, variable $j \in [0, m-1]$ equals the exact length of the longest prefix of $P$ that is a suffix of $T[0..i-1]$. If $T[i] \neq P[j]$, stepping $j \leftarrow \pi[j-1]$ traverses all shorter proper borders of $P[0..j-1]$ in strictly decreasing order until $T[i] = P[j]$ or $j = 0$.
- **Aho–Corasick Dictionary Links**: During BFS by trie depth $d = 1, 2, \dots$, `fail[v]` points to the state representing the longest proper suffix of $\operatorname{label}(v)$ present in the trie, and `dict_link[v]` equals `fail[v]` if `outputs[fail[v]]` is non-empty, else `dict_link[fail[v]]`. Walking `dict_link` emits every terminal pattern suffix in $O(1)$ per emitted match.

### 2. Ukkonen's Online Suffix Tree (`UkkonenSuffixTree`)
- **Implicit Global Leaf End**: Every leaf edge stores `end = _global_end`, a mutable integer box incremented once at the start of phase `pos` (`_global_end.value = pos`), executing all Rule 1 leaf extensions in $O(1)$ total time per phase.
- **Active Point & Remainder Invariant**: The triple `(active_node, active_edge, active_length)` points to the locus of the longest suffix of `S[0..pos-1]` not yet explicitly ending at a leaf, and `remainder` counts how many suffixes still need explicit branching in phase `pos`. Whenever Rule 3 (*showstopper*: `S[nxt.start + active_length] == ch`) fires, every remaining shorter suffix is already present in the tree, terminating the phase immediately!

### 3. SA-IS Induced Sorting (`_sais_int`)
- **Pass 1 (LMS Seed)**: Place LMS indices at the **tails** of their character buckets (preserving relative order of LMS suffixes).
- **Pass 2 (Induce $L$-types Left-to-Right)**: Scan `sa` from $0$ to $n-1$. Whenever `j = sa[pos] > 0` and `t[j - 1] == L`, suffix `j - 1` is strictly greater than `j` ($S[j-1..] > S[j..]$) and belongs at the next free **head** slot of bucket $S[j-1]$. Because $S[j..]$ is already placed at index `< pos`, the head slot for `j - 1` lies strictly to the right of `pos`!
- **Pass 3 (Induce $S$-types Right-to-Left)**: Scan `sa` from $n-1$ down to $0$. Whenever `j = sa[pos] > 0` and `t[j - 1] == S`, suffix `j - 1` is strictly smaller than `j` and belongs at the next free **tail** slot of bucket $S[j-1]$, lying strictly to the left of `pos`!

### 4. Duval's Pre-Lyndon Partition (`duval_lyndon_factorization`)
- **Loop Invariant**: At each probe step `(i, j, k)` with $i \le j < k$, the active window $S[i..k-1]$ has the form $w^r v$, where $w = S[i..i+p-1]$ ($p = k - j$) is a Lyndon word, $r \ge 1$, and $v$ is a proper prefix of $w$.
  - If $S[j] = S[k]$, periodicity $p$ extends ($j \mathrel{+}= 1, k \mathrel{+}= 1$).
  - If $S[j] < S[k]$, the entire prefix $w^r v S[k]$ becomes a single strictly larger Lyndon word ($j \leftarrow i$, period resets to $k - i + 1$).
  - If $S[j] > S[k]$, no extension past $k$ can beat $w$; every full copy $w$ in $w^r$ is an exact factor of the Chen–Fox–Lyndon factorization, so we emit $r$ copies of $w$ and restart from $i \leftarrow i + r p$!

---

## Stage G — Theorems, Explicit Assumptions & Step-by-Step Proofs

### Theorem 1 (KMP Border Enumeration & $\le 2n$ Character Comparison Bound, `[knuth1977fast]`)
**Statement**: *For any pattern $P \in \Sigma^m$ and text $T \in \Sigma^n$ over an equality-test alphabet, the prefix table $\pi[0..m-1]$ is computed in $\le 2m$ comparisons, and `kmp_search(T, P)` finds all exact occurrences in at most $2n$ character comparisons.*

**Step-by-Step Proof**:
1. *Border Enumeration by Induction*: For any $q \ge 1$, if $u$ is the longest proper border of $P[0..q]$ ($|u| = \pi[q]$) and $v$ is any shorter proper border ($|v| < |u|$), then $v$ is both a prefix of $u$ and a suffix of $u$ (since both are prefixes and suffixes of $P[0..q]$). Hence $v$ is a proper border of $u = P[0..\pi[q]-1]$. Iterating $k \mapsto \pi[k-1]$ therefore enumerates every proper border of $P[0..q]$ in strictly decreasing order.
2. *Amortized Potential $\Phi = j$*: Let $\Phi_t = j \ge 0$ be the matched prefix length before outer iteration $t \in \{0, \dots, n-1\}$. In iteration $t$, the inner `while` loop executes $c_t \ge 0$ mismatched comparisons, each updating $j \leftarrow \pi[j-1] \le j - 1$ ($\Delta \Phi \le -1$), followed by at most $1$ comparison in `if ch == P[j]`, increasing $j$ by at most $+1$ (or resetting to $\pi[m-1] \le m-1$ when a match completes, which only decreases $\Phi$). Summing $\Phi_{t+1} - \Phi_t \le 1 - c_t$ over $t = 0, \dots, n-1$:
   $$\sum_{t=0}^{n-1} c_t \le \Phi_0 - \Phi_n + n \le n.$$
   Adding the at most $n$ outer comparisons gives at most $2n$ total character comparisons. (Identical analysis on $P$ bounds preprocessing by $\le 2m$.) $\blacksquare$

### Theorem 2 (Aho–Corasick Dictionary Matching in $O(n + M + z)$ Time, `[aho1975efficient]`)
**Statement**: *Given $k$ non-empty patterns $\mathcal{P} = \{P_1, \dots, P_k\}$ of total length $M = \sum_{i=1}^k |P_i|$ over a constant-size alphabet $\Sigma$ (or $O(\log |\Sigma|)$ per edge via ordered maps), building the Aho–Corasick automaton takes $O(M)$ time and space, and scanning text $T \in \Sigma^n$ reports all $z$ occurrences in $O(n + z)$ time.*

**Step-by-Step Proof**:
1. *Preprocessing*: Inserting $\mathcal{P}$ creates at most $M + 1$ trie nodes. During BFS, computing `fail[v]` for edge $(u, c) \to v$ traverses failure links from `fail[u]`. Along any single root-to-leaf path $P_i$ of length $m_i$, state depth $\operatorname{depth}(\text{fail}[u])$ rises by at most $+1$ per edge and strictly drops by $\ge 1$ on every `fail` fallback inside the `while` loop; summing across each pattern bounds total `fail` pointer traversals by $O(M)$.
2. *Text Scan*: Using the exact potential $\Phi = \operatorname{depth}(\text{state}) \ge 0$, advancing through $T[0..n-1]$ performs $\le 2n$ automaton transitions. At each state `state`, following `dict_link` visits **only** states whose `outputs` list is non-empty (every visited state emits $\ge 1$ matched pattern at the current index), so total dictionary-link hops and output iterations are bounded by $O(z)$, yielding $O(n + z)$ search time. $\blacksquare$

### Theorem 3 (Ukkonen's Suffix Tree Size & $O(n)$ Online Construction, `[ukkonen1995online]`)
**Statement**: *Let $S$ be a string of length $n$ terminated by a unique sentinel $\$ \notin \Sigma$. Then the explicit suffix tree $\mathcal{T}(S)$ has $n$ leaves and at most $n-1$ internal nodes (total $\le 2n - 1$ nodes), and Ukkonen's algorithm builds $\mathcal{T}(S)$ in $O(n \log |\Sigma|)$ worst-case time (or $O(n)$ for constant $|\Sigma|$).*

**Step-by-Step Proof**:
1. *Node Count*: Because $\$$ appears only at $S[n-1]$, no proper suffix $S[i..]$ can be a prefix of another suffix $S[j..]$; hence there is a bijection between the $n$ suffixes and the $n$ leaves of $\mathcal{T}(S)$. Every internal node has $\ge 2$ children, and in any rooted tree with $n$ leaves where all internal nodes have degree $\ge 2$, the number of internal nodes is at most $n - 1$ (induction on $n$: merging two leaves reduces leaf count by $1$ and creates $1$ internal parent).
2. *Suffix Link Existence*: Whenever Ukkonen's Rule 2 creates an internal node $u$ with path-label $c\alpha$ ($c \in \Sigma, \alpha \in \Sigma^*$), the string $\alpha$ is also a branching prefix of two distinct continuations in $S[0..\text{pos}]$, so the locus of $\alpha$ already exists (or is created on the very next iteration of the `while remainder > 0` loop within the same phase!), ensuring every internal node has a valid suffix link $s(u)$.
3. *$O(n)$ Amortization*: Each phase `pos` increments `remainder` by $1$; every Rule 2 leaf/split decrements `remainder` by $1$, and Rule 3 breaks out of the loop, so Rule 2 + Rule 3 executes $O(n)$ times total. For skip/count downward traversals, let $d = \operatorname{depth}(\text{active\_node}) + \text{active\_length}$ be the current active suffix length ($\text{pos} - \text{remainder}$ relative to phase). Following a suffix link decreases node string-depth by at most $1$ ($|s(c\alpha)| = |\alpha|$), whereas every skip/count edge jump advances `active_edge` forward through `S` monotonically from $0$ to $n-1$. Hence total skip/count hops across all $n$ phases cannot exceed $2n$. $\blacksquare$

### Theorem 4 (SA-IS Induced Sorting Correctness & Linear $O(n)$ Time, `[nong2011two]`)
**Statement**: *Suppose every LMS substring of $S$ is assigned its exact rank in sorted order in Pass 1. Then Pass 2 (left-to-right L-induction) and Pass 3 (right-to-left S-induction) produce the exact Suffix Array of $S$. Moreover, $n_{\text{LMS}} \le \lfloor n/2 \rfloor$, giving total time $T(n) \le T(\lfloor n/2 \rfloor) + O(n) = O(n)$ over integer alphabets $\Sigma \subseteq [1..n]$.*

**Step-by-Step Proof**:
1. *Bucket Partitioning*: For any $L$-type suffix $S[i..]$ and $S$-type suffix $S[j..]$ starting with the same character $c = S[i] = S[j]$, scan forward to the first index $k > 0$ where characters differ or one suffix hits a different type. By the definition of $L$ and $S$, $S[i+1..]$ is lexicographically smaller than $S[i..]$ until hitting a larger character, whereas $S[j+1..]$ is larger than $S[j..]$. Therefore $S[i..] <_{\text{lex}} S[j..]$ holds universally inside every character bucket $c$: **all $L$-suffixes precede all $S$-suffixes**.
2. *Correctness of Pass 2 (L-induction)*: Proceed by strong induction on bucket position $p = 0, \dots, n-1$. The smallest suffix in bucket $c$ (excluding sentinel `$`) is $L$-type and its predecessor suffix $S[j..]$ with $j-1$ ($L$-type) satisfies $S[j-1..] > S[j..]$ only when $S[j-1] = c$... Wait: if $j-1$ is $L$-type, then by definition of $L$-type, $S[j-1..] >_{\text{lex}} S[j..]$! Therefore `j` appears **strictly before** `j - 1` in the final Suffix Array! When Pass 2 reads `j = sa[p]` (already in its final sorted position by inductive hypothesis, seeded initially by the sorted LMS suffixes and sentinel `$`), any $L$-type `j - 1` has $S[j-1] \ge S[j]$ (if $S[j-1] = S[j]$, both are in bucket $c$ and `j` precedes `j - 1`; if $S[j-1] > S[j]$, `j - 1` lies in a strictly later bucket). Appending `j - 1` to the head of bucket $S[j-1]$ places all $L$-suffixes in exact sorted order, because two $L$-suffixes $j_1-1, j_2-1$ in the same bucket $c$ compare solely by $S[j_1..]$ vs $S[j_2..]$, which Pass 2 encounters in increasing rank order!
3. *Correctness of Pass 3 (S-induction)*: Symmetrically, if `j - 1` is $S$-type, then $S[j-1..] <_{\text{lex}} S[j..]$, so `j` appears **strictly after** `j - 1` in `SA`. Scanning right-to-left from $n-1$ down to $0$ encounters `j` in decreasing sorted order and places `j - 1` at the descending tail pointer of bucket $S[j-1]$ in exact reverse sorted order (overwriting the initial LMS seed positions with their exact global positions).
4. *LMS Bound & Recurrence*: Index $i$ is LMS iff $t[i-1] = L$ and $t[i] = S$; thus $i$ and $i+1$ cannot both be LMS ($t[i]$ cannot simultaneously be $S$ and $L$). Hence $n_{\text{LMS}} \le \lfloor n/2 \rfloor$, and because Pass 1–3, bucket counting, and LMS naming run in $O(n)$ time, $T(n) \le T(\lfloor n/2 \rfloor) + O(n) = O(n)$. $\blacksquare$

### Theorem 5 (Kasai's $O(n)$ LCP Lemma & $\langle O(n), O(1) \rangle$ LCE Reduction, `[kasai2001linear]`, `[bender2000lca]`)
**Statement**: *Let $h_i = \text{LCP}[\text{ISA}[i]]$ for $0 \le i < n$ (with $\text{LCP}[0] = 0$). Whenever $\text{ISA}[i] > 0$ and $\text{ISA}[i+1] > 0$, if $h_i \ge 1$ then $h_{i+1} \ge h_i - 1$. Consequently, `kasai_lcp` computes $\text{LCP}[0..n-1]$ in $O(n)$ time, and pairing it with Bender–Farach-Colton RMQ answers any `LCE(i, j)` in $O(1)$ time.*

**Step-by-Step Proof**:
1. Let $r = \text{ISA}[i] > 0$ and $j = \text{SA}[r - 1]$, so $S[j..] <_{\text{lex}} S[i..]$ and $\operatorname{lcp}(S[j..], S[i..]) = h_i \ge 1$.
2. Dropping the shared first character $S[j] = S[i]$ yields $S[j+1..] <_{\text{lex}} S[i+1..]$ with $\operatorname{lcp}(S[j+1..], S[i+1..]) = h_i - 1$.
3. Because $S[j+1..]$ lies strictly before $S[i+1..]$ in $\text{SA}$, let $r' = \text{ISA}[i+1]$ and $q = \text{SA}[r' - 1]$ be the immediate predecessor of $S[i+1..]$. Since $S[j+1..] \le_{\text{lex}} S[q..] <_{\text{lex}} S[i+1..]$, every prefix shared by $S[j+1..]$ and $S[i+1..]$ must also be shared by $S[q..]$ and $S[i+1..]$; therefore $h_{i+1} = \operatorname{lcp}(S[q..], S[i+1..]) \ge h_i - 1$.
4. In `kasai_lcp`, the counter $k$ drops by at most $1$ per outer step ($n$ times) and never exceeds $n$, so the inner `while` loop increments $k$ at most $2n$ times total.
5. Finally, building the Cartesian tree on `LCP` ($O(n)$ monotone stack), taking its Euler tour of length $2n - 1$ (whose adjacent depths differ by $\pm 1$), and preprocessing Four Russians blocks of size $b = \lfloor \frac{1}{2}\log_2 m \rfloor$ ($O(\sqrt{m}\log^2 m) = o(m)$ lookup tables + $O((m/b)\log m) = O(m)$ sparse table) answers $\min_{r_i + 1 \le k \le r_j} \text{LCP}[k]$ in $O(1)$ time! $\blacksquare$

### Theorem 6 (Chen–Fox–Lyndon Factorization & Duval's $O(n)$ Algorithm)
**Statement**: *Every non-empty string $S \in \Sigma^+$ admits a unique factorization $S = w_1 w_2 \cdots w_k$ into Lyndon words satisfying $w_1 \ge_{\text{lex}} w_2 \ge_{\text{lex}} \cdots \ge_{\text{lex}} w_k$, and Duval's algorithm computes it in $\le 2n$ character comparisons and $O(1)$ auxiliary variables.*

**Step-by-Step Proof**:
1. *Existence & Uniqueness*: Existence follows by starting with length-1 Lyndon words (single characters) and repeatedly merging any adjacent pair $u <_{\text{lex}} v$ into $uv$ (since if $u, v$ are Lyndon with $u <_{\text{lex}} v$, every non-empty proper suffix of $uv$ is either $s v$ for proper suffix $s$ of $u$—where $u <_{\text{lex}} s \implies uv <_{\text{lex}} sv$—or a suffix $t$ of $v$—where $uv <_{\text{lex}} v \le_{\text{lex}} t$—so $uv$ is Lyndon!). For uniqueness, suppose $S = w_1 \cdots w_k$ is non-increasing Lyndon; then $w_k$ must be the **strictly shortest (and lexicographically smallest)** non-empty suffix of $S$ (any longer suffix starting inside $w_r$ begins with a suffix of $w_r$ which is $\ge w_r \ge w_k$, and cannot end identically without contradicting Lyndon primitivity), uniquely fixing $w_k$ and inductively $w_1, \dots, w_{k-1}$.
2. *Duval Correctness & Complexity*: When the probe at index $j$ finds $S[k] > S[j]$ (note in `string_algorithms.py`, `k` is comparison pointer and `j` is lookahead pointer), resetting `k = i` absorbs $w^r v S[j]$ into a valid Lyndon word by the exact merging lemma above. When $S[k] > S[j]$ fails (i.e., $S[j] < S[k]$ in `string_algorithms.py` naming: `s[k] > s[j]` terminates the inner loop), $w = S[i..i+(j-k)-1]$ is strictly smaller than the continuation from $j$, guaranteeing $w \ge_{\text{lex}}$ any future factor starting at $i + r(j-k)$. Each outer reset emits factors of total length $\ge r \cdot (j - k)$ while the inner loop traversed at most $(r+1)(j-k)$ steps; since each emitted character is revisited at most once as part of a failed partial period $v$, total comparisons are at most $2n$. $\blacksquare$

### Theorem 7 (BWT Rank-Preserving LF-Mapping & $O(n)$ Inversion, `[burrows1994block]`)
**Statement**: *In the sorted cyclic-rotation matrix $M$ of any string $S$ of length $n$, the $k$-th occurrence of character $c$ in the last column $L$ represents the exact same position in $S$ as the $k$-th occurrence of $c$ in the first column $F$. Thus $\text{LF}(r) = C[L[r]] + \operatorname{occ}(L[r], r)$ is a bijection mapping row $r$ (ending with $S[p]$) to the row starting with $S[p]$, reconstructing $S$ in $O(n)$ time.*

**Step-by-Step Proof**:
1. Take any two rows $r_1 < r_2$ of $M$ whose last characters are both $c$ ($L[r_1] = L[r_2] = c$). Because rows of $M$ are sorted lexicographically and row $r_1$ precedes row $r_2$, the prefix of row $r_1$ (the suffix of length $n-1$ immediately *following* $c$ cyclically) is lexicographically $\le$ the prefix of row $r_2$.
2. Cyclic right-shifting both rows by $1$ moves $c$ from column $L$ to column $F$, producing rows $r_1', r_2'$ that both begin with $c$ followed by those exact same length-$(n-1)$ prefixes.
3. Because their first characters are equal ($c = c$) and their $(n-1)$-character tails preserve their exact comparison order, row $r_1'$ must precede (or equal on periodic duplicates, broken stably by index) row $r_2'$ in $F$! Hence the $k$-th $c$ in $L$ maps bijectively to the $k$-th $c$ in $F$, which sits at index $C[c] + k$! Walking $n$ backward steps $r \leftarrow \text{LF}(r)$ from `primary_index` emits $S$ from right to left in $O(n)$ time. $\blacksquare$

---

## Stage H — Complexity Derivations (Asymptotic & Non-Asymptotic)

### 1. SA-IS vs. DC3 Work Recurrences
- **DC3 / Skew (`[karkkainen2006linear]`)**: Recurses on positions $i \not\equiv 0 \pmod 3$, giving $T_{\text{DC3}}(n) = T_{\text{DC3}}(\frac{2}{3}n) + \Theta(n) \implies$ geometric series $\sum_{k=0}^\infty (2/3)^k = 3 \cdot \Theta(n)$.
- **SA-IS (`[nong2011two]`)**: Recurses on LMS positions; since no two LMS indices are adjacent, $n_{\text{LMS}} \le \lfloor n/2 \rfloor$, giving $T_{\text{SA-IS}}(n) \le T_{\text{SA-IS}}(n/2) + \Theta(n) \implies$ work factor $\le 2 \cdot \Theta(n)$ (and typically $\approx 1.5n$ on natural text where $n_{\text{LMS}} \approx n/3$).

### 2. Master Complexity Comparison Table ($n = |T|$, $m = |P|$, $M = \sum |P_i|$, $z = \text{occurrences}$)

| Algorithm / Data Structure | Build / Preprocessing | Search / Query Time | Working Space | Alphabet Model |
| :--- | :--- | :--- | :--- | :--- |
| **KMP / Z-Algorithm** | $\Theta(m)$ | $\Theta(n)$ ($\le 2n$ comps) | $\Theta(m)$ words | Equality-test $\Sigma$ |
| **Rabin–Karp (Las Vegas)** | $\Theta(m)$ | $O(n + m)$ expected; $\Theta(nm)$ worst-case | $O(1)$ extra words | Integer $\Sigma \subseteq [0..p-1]$ |
| **Aho–Corasick Automaton** | $\Theta(M \log \lvert \Sigma \rvert)$ ($\Theta(M)$ const $\Sigma$) | $\Theta(n + z)$ (with `dict_link`) | $\Theta(M)$ trie states | Ordered / Integer $\Sigma$ |
| **Ukkonen Suffix Tree** | $\Theta(n \log \lvert \Sigma \rvert)$ ($\Theta(n)$ const $\Sigma$) | $O(m \log \lvert \Sigma \rvert + z)$ | $O(n)$ ($\sim 20n$–$40n$ B) | Online streaming $\Sigma$ |
| **DC3 / Skew Suffix Array** | $\Theta(n)$ | $O(m \log n + z)$ ($O(m + \log n + z)$ w/ LCP) | $O(n)$ ($\sim 12n$ B) | Integer $[1..n^{O(1)}]$ |
| **SA-IS Suffix Array** | $\Theta(n)$ ($\le n/2$ recursion) | $O(m + \log n + z)$ w/ LCP | $\sim 4n$–$5n$ bytes | Integer $[1..n]$ |
| **Kasai LCP + BFC RMQ (`LCEIndex`)** | $\Theta(n)$ | **$O(1)$ per `LCE(i, j)`** | $\Theta(n)$ words | Any ranked SA |
| **Duval Lyndon Factorization** | — | $\Theta(n)$ ($\le 2n$ comps) | **$O(1)$ extra variables** | Totally ordered $\Sigma$ |
| **BWT + LF-Map Inversion** | $\Theta(n)$ (via SA-IS) | $\Theta(n)$ inversion; $O(m)$ FM-count | $\Theta(n)$ (or $O(r)$ runs) | Integer $\Sigma$ |

### 3. Concrete Non-Asymptotic Sizing ($n = 10^6$ ASCII Characters)
- An uncompressed suffix trie of $T = a^{500{,}000} b^{500{,}000}$ creates $> 2.5 \times 10^{11}$ nodes (terabytes of RAM—impossible).
- **Ukkonen's Suffix Tree** compresses it to $\le 2 \times 10^6 - 1$ nodes ($\approx 32$ MB in C).
- **SA-IS** stores `SA` in $4$ bytes per character ($4$ MB) plus $1$ bit/char for `t[]` ($125$ KB), and adding **Kasai `LCP`** + **BFC $\pm 1$ RMQ** requires only $\approx 16$–$24$ MB total while answering arbitrary substring equality queries `LCE(i, j)` in a handful of L2-cache lookups!
- Note also the **model separation**: over an arbitrary comparison-only alphabet $\Sigma$ (without bucket indexing), sorting all $n$ suffixes of distinct characters requires $\Omega(n \log n)$ comparisons via sorting lower bounds; linear $O(n)$ suffix sorting holds specifically over integer alphabets $[1..n^{O(1)}]$.

---

## Stage I — Counterexamples, Tightness & Structural Failure Cases

1. **Missing Terminal Sentinel in Suffix Trees & SA-IS**: On $S = \text{"abab"}$ without a unique smallest sentinel $\$ \notin \Sigma$, suffixes `"ab"` (index $2$) and `"b"` (index $3$) are proper prefixes of `"abab"` ($0$) and `"bab"` ($1$). They end silently mid-edge in an implicit suffix tree without creating leaves, breaking occurrence counts and substring searches.
2. **Aho–Corasick Without Dictionary Output Links ($\Theta(n m)$ Failure Chain)**: Consider dictionary $\mathcal{P} = \{a, a^2, \dots, a^k\}$ ($k = \sqrt{M}$) or $\{a^k, a^{k-1}b\}$ on text $T = a^n$. If search walks the entire failure chain `u -> fail[u] -> ... -> 0` at every text character looking for matching suffixes, each of the $n$ characters traverses a chain of length $k$, degrading $O(n + z)$ to $\Theta(n k)$ even when `z` is small (e.g., $\{a^k, b\}$ or chain of empty outputs). Only `dict_link` jumping strictly to terminal states restores $O(n + z)$!
3. **SA-IS Omitting the S/L Type Check During LMS Naming**: Two LMS substrings $S[i..i']$ and $S[j..j']$ can share identical lengths and identical characters while differing in whether their terminal character is $L$-type or $S$-type (Wait: the terminal LMS character is always $S$-type, *except* inside the interior if an earlier position shifts type due to what follows $i'$ vs $j'$!). Checking `(s[a], is_s[a]) != (s[b], is_s[b])` at every offset (`string_algorithms.py:524`) is mandatory for correctness.
4. **Rabin–Karp Deterministic Modulus Collision Flood**: For any fixed base $B$ and fixed power-of-2 modulus $2^{64}$ (or fixed small prime), **Thue–Morse** polynomials $\prod_{k=0}^{d-1}(1 - B^{2^k})$ create pairs of distinct strings of length $2^{6}$–$2^{12}$ whose polynomial hashes collide identically modulo $2^{64}$, forcing $\Theta(nm)$ naive fallback checks! Randomizing the prime $p$ (or random base $r \in \mathbb{F}_p$) guarantees collision probability $\le (m-1)/p$ per window.
5. **Sentinel-Free BWT Doubling Bug on Periodic Strings**: Sorting suffixes of $S + S + \$$ fails for periodic words like $S = \text{"abab"}$ when comparing length-$n$ cyclic rotations if ties break asymmetrically or if `bwt_transform` relies on raw string termination (`"ab..."` vs `"abab..."`). Reducing $S = w^r$ to its primitive root $w$ via KMP border period $p = n - \pi[n-1]$ (`string_algorithms.py:1041-1064`) guarantees every distinct cyclic rotation of $w$ mismatches *within* $|w|$ characters before reaching the trailing sentinel!

---

## Stage J — Companion Pure Python Implementation Walkthrough

The zero-dependency module [`string_algorithms.py`](./string_algorithms.py) implements every structure in Branch 25 using only the Python standard library:

- **Section 1 — Exact Single & Multi-Pattern Matching**: `kmp_prefix_function`, `kmp_search`, `z_algorithm`, `z_search`, `AhoCorasick` (with `fail` and `dict_link`), and `rabin_karp_search`.
- **Section 2 — Linear-Time Suffix Structures & Constant-Time LCE**: `UkkonenSuffixTree` (`.contains`, `.find_all`, `.longest_repeated_substring`, `.to_suffix_array`), `sais_suffix_array`, `dc3_suffix_array`, `kasai_lcp`, `PlusMinusOneRMQ` (true Method of Four Russians block bitmasks + sparse table), `BenderFarachColtonRMQ` (monotone-stack Cartesian tree + iterative Euler tour), and `LCEIndex`.
- **Section 3 — Combinatorics on Words & Reversible Text Transforms**: `is_lyndon_word`, `duval_lyndon_factorization`, `min_cyclic_rotation`, `bwt_transform` (both sentinel-terminated and periodic-safe sentinel-free), and `bwt_inverse`.

Execute the built-in differential and randomized test suite directly:
```bash
python3 -B 03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/string_algorithms.py
```

---

## Stage K — Industrial & Scientific Grounding

- **Documented Production & Research Systems**:
  - *Network Intrusion Detection & Web Application Firewalls (`Snort`, `Suricata`, `ClamAV`, `Cloudflare WAF`, Intel `Hyperscan`)*: Compile $10^4$–$10^5$ exploit signatures into DFA/Aho–Corasick tables to inspect multi-100 Gbps packet streams in deterministic $O(n)$ time without backtracking catastrophic regular-expression explosions (`ReDoS`).
  - *High-Throughput Suffix Arrays & LLM Corpus Deduplication (`libdivsufsort`, `libsais`, Google Research / ACL 2022)*: Yuta Mori's `libdivsufsort` and Ilya Grebnov's `libsais` construct 32/64-bit SA-IS suffix arrays at hundreds of MB/s per core; exact substring deduplication pipelines across multi-terabyte web crawls (`C4`, `The Pile`, `FineWeb`) use SA-IS + Kasai LCP arrays to identify and excise duplicate passages linearly.
  - *Lossless Compression & Pangenomic Sequence Alignment (`bzip2`, `BWA-MEM2`, `Bowtie2`, `MONI`)*: `bzip2` combines BWT block sorting with Move-to-Front and Huffman coding, while short-read and pangenomic aligners construct SA-IS suffix arrays and FM-index / $r$-index BWT structures over human and multi-haplotype reference genomes.
- **Relevant Engineering Roles & Required Skills**: Search & Text-Indexing Systems Engineer, Network Security / DPI Engine Engineer, Genomics / Bioinformatics Pipeline Architect, ML Data-Curation Infrastructure Engineer. Key skills include cache-conscious induced sorting, succinct rank/select bitvectors, wavelet trees, and rolling-hash deduplication.
- **Reproducible Portfolio Project**: Explore [`workspace/projects/09-suffix-and-dp-sequence-engine/`](../../../workspace/projects/09-suffix-and-dp-sequence-engine/README.md) for integrated sequence indexing, matching, and dynamic-programming benchmarks.

---

## Stage L — Cross-Multiverse Connections & Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Elementary Sorting (`00.4`), Dynamic Programming (`01.04`), and Fine-Grained Complexity (`02.11`) when massive text, code, and genomic corpora require linear-time $O(n)$ indexing (`SA-IS`, `Ukkonen`), combinatorics on words (`Lyndon`/`Duval`), invertible entropy-clustered transforms (`BWT`), and constant-time $O(1)$ longest-common-extension (`LCE`) structures rather than $O(nm)$ matching or comparison sorting.
2. **What Is Genuinely Algorithmic**: Prefix-border periodicity (`Fine–Wilf`), KMP/Z-function/Aho–Corasick automata with amortized $2n$ potential proofs, Ukkonen's online active-point suffix tree rules and $\le 2n-1$ node bound, Nong–Zhang–Chan SA-IS induced sorting ($n_{\text{LMS}} \le \lfloor n/2 \rfloor$), Kasai's $h_{i+1} \ge h_i - 1$ linear LCP theorem, Bender–Farach-Colton $\langle O(n), O(1) \rangle$ Cartesian-tree $\pm 1$ RMQ `LCE`, Duval's $O(1)$-space Lyndon factorization, BWT `LF`-mapping, and $r$-index run-length compression.
3. **Required Mathematical Foundations**: Tries and arrays (`00.2`), linear counting/radix sort (`00.4`), DP edit lattices (`01.04`), Schwartz–Zippel rolling fingerprints (`01.09`), and SETH/OV reductions (`02.11`).
4. **Topics Belonging to a Separate Discipline**: Natural-language semantics, tokenization/BPE heuristics for LLMs, Unicode normalization tables, and PCRE catastrophic-backtracking regex engine quirks belong to Computational Linguistics / NLP and Systems Software rather than TDA.
5. **Cross-Branch Knowledge Transfer**:
   - *Upstream Prerequisites*: [`00-prerequisites/data-structures`](../../../00-prerequisites/data-structures/README.md) (tries, hash tables); [`00-prerequisites/elementary-algorithms`](../../../00-prerequisites/elementary-algorithms/README.md) (counting/radix sorting); [`01-core-tda/dynamic-programming`](../../../01-core-tda/dynamic-programming/README.md) & [`01-core-tda/randomized-algorithms`](../../../01-core-tda/randomized-algorithms/README.md) (edit DP and Rabin–Karp Schwartz–Zippel fingerprinting).
   - *Stage 02 & Stage 03 Sister Branches*: Stage 02 Fine-Grained Complexity ([`02-advanced-tda/fine-grained-complexity`](../../../02-advanced-tda/fine-grained-complexity/README.md)) establishes SETH $\Omega(n^{2-\varepsilon})$ Edit Distance hardness (`[backurs2015edit]`); Branch 08 ([`08-information-theory-and-coding`](../08-information-theory-and-coding/README.md)) shares $H_k(S)$ empirical entropy (`[burrows1994block]`); Branch 18 ([`18-computational-biology-and-genomics`](../18-computational-biology-and-genomics/README.md)) extends `25.2`–`25.3` into FM-index (`[ferragina2000opportunistic]`), $r$-index (`[gagie2020fully]`), and variation-graph alignment (`[equi2019complexity]`); Branches 21 & 24 ([`21-information-retrieval-and-vector-search`](../21-information-retrieval-and-vector-search/README.md), [`24-parallel-and-cache-oblivious-algorithms`](../24-parallel-and-cache-oblivious-algorithms/README.md)) connect to inverted posting indexes and external-memory suffix sorting.
6. **What a Student Should Learn**: Prove KMP/Z linear bounds and Ukkonen's active-point invariants, trace SA-IS induced sorting and Kasai's LCP theorem, build $\langle O(n), O(1) \rangle$ Cartesian-tree RMQ LCE indices, invert BWT via `LF`-mapping, and verify all structures in [`string_algorithms.py`](./string_algorithms.py).

---

## Stages M & N — Level 5 Doctoral Preparation & Level 6 Frontier Challenges

- **Level 5 Doctoral Seminar Track** (see [`phd-pathways/README.md`](../../../04-research-frontier/phd-pathways/README.md)):
  1. **Run-Length Compressed Suffix Trees (`r`-index)**: Replicate Gagie, Navarro, and Prezza (`[gagie2020fully]`, *J. ACM* 2020), proving how storing only SA samples at BWT run boundaries plus a predecessor structure enables $O(m + \operatorname{occ})$-style locate functionality in $O(r)$ words of space rather than $\Theta(n)$!
  2. **SETH Hardness of Approximate & Graph String Matching**: Reconstruct Backurs–Indyk (`[backurs2015edit]`) and Equi et al. (`[equi2019complexity]`) reductions from Orthogonal Vectors to Edit Distance and Sequence-to-DAG matching.
- **Level 6 Frontier Open Problems** (see [`open-problems/level-6-frontier-dossiers.md`](../../../04-research-frontier/open-problems/level-6-frontier-dossiers.md)):
  1. **Optimal Substring-Complexity ($\delta$-Measure) Compressed Text Indexing**: Let $\delta(S) = \max_{k \ge 1} d_k(S)/k$ where $d_k(S)$ counts distinct length-$k$ substrings ($\delta \le \gamma \le b \le z \le O(r \log n)$). Achieving $O(\delta \log(n/\delta))$ index space **simultaneously** with $O(m + \operatorname{occ})$ optimal query time (eliminating $\operatorname{polylog}(n)$ or $O(\log^\varepsilon n)$ per-occurrence overhead) remains open.
  2. **Deterministic Dynamic Longest Common Extension (LCE) Under Cut-and-Paste**: Maintaining a dynamic collection of strings under concatenation, splitting, and substring `LCE(i, j)` queries takes $O(\log n)$ time randomized w.h.p. via Karp–Rabin fingerprinted balanced trees, whereas closing the gap to deterministic worst-case optimal $O(\log n / \log \log n)$ updates and $O(1)$ queries without randomization remains an active STOC/FOCS frontier.

---

## Stage O — Authoritative Verified Bibliography

1. **Aho, A. V., & Corasick, M. J. (1975)**. *Efficient String Matching: An Aid to Bibliographic Search*. Communications of the ACM, 18(6):333–340. DOI: `10.1145/360825.360855` (`[aho1975efficient]`).
2. **Knuth, D. E., Morris Jr., J. H., & Pratt, V. R. (1977)**. *Fast Pattern Matching in Strings*. SIAM Journal on Computing, 6(2):323–350. DOI: `10.1137/0206024` (`[knuth1977fast]`).
3. **Karp, R. M., & Rabin, M. O. (1987)**. *Efficient Randomized Pattern-Matching Algorithms*. IBM Journal of Research and Development, 31(2):249–260. DOI: `10.1147/rd.312.0249` (`[karp1987efficient]`).
4. **Burrows, M., & Wheeler, D. J. (1994)**. *A Block-sorting Lossless Data Compression Algorithm*. Digital Equipment Corporation Systems Research Center Technical Report 124 (SRC-RR-124). URL: `https://www.hpl.hp.com/techreports/Compaq-DEC/SRC-RR-124.pdf` (`[burrows1994block]`).
5. **Ukkonen, E. (1995)**. *On-line Construction of Suffix Trees*. Algorithmica, 14(3):249–260. DOI: `10.1007/BF01206331` (`[ukkonen1995online]`).
6. **Gusfield, D. (1997)**. *Algorithms on Strings, Trees, and Sequences: Computer Science and Computational Biology*. Cambridge University Press. DOI: `10.1017/CBO9780511574931` (`[gusfield1997algorithms]`).
7. **Bender, M. A., & Farach-Colton, M. (2000)**. *The LCA Problem Revisited*. In LATIN 2000 (LNCS 1776), pp. 88–94. DOI: `10.1007/10719839_9` (`[bender2000lca]`).
8. **Ferragina, P., & Manzini, G. (2000)**. *Opportunistic Data Structures with Applications*. In FOCS 2000, pp. 390–398. DOI: `10.1109/SFCS.2000.892127` (`[ferragina2000opportunistic]`).
9. **Kasai, T., Lee, G., Arimura, H., Arikawa, S., & Park, K. (2001)**. *Linear-Time Longest-Common-Prefix Computation in Suffix Arrays and Its Applications*. In CPM 2001 (LNCS 2089), pp. 181–192. DOI: `10.1007/3-540-48194-X_17` (`[kasai2001linear]`).
10. **Kärkkäinen, J., Sanders, P., & Burkhardt, S. (2006)**. *Linear Work Suffix Array Construction*. Journal of the ACM, 53(6):918–936. DOI: `10.1145/1217856.1217858` (`[karkkainen2006linear]`).
11. **Nong, G., Zhang, S., & Chan, W. H. (2011)**. *Two Efficient Algorithms for Linear Time Suffix Array Construction*. IEEE Transactions on Computers, 60(10):1471–1484. DOI: `10.1109/TC.2010.188` (`[nong2011two]`).
12. **Backurs, A., & Indyk, P. (2015)**. *Edit Distance Cannot Be Computed in Strongly Subquadratic Time (Unless SETH Fails)*. In STOC 2015, pp. 51–58. DOI: `10.1145/2746539.2746612` (`[backurs2015edit]`).
13. **Equi, M., Grossi, R., Mäkinen, V., & Tomescu, A. I. (2019)**. *On the Complexity of String Matching for Graphs*. In ICALP 2019, pp. 55:1–55:15. DOI: `10.4230/LIPIcs.ICALP.2019.55` (`[equi2019complexity]`).
14. **Gagie, T., Navarro, G., & Prezza, N. (2020)**. *Fully Functional Suffix Trees and Optimal Text Searching in BWT-Runs Bounded Space*. Journal of the ACM, 67(1), Article 2. DOI: `10.1145/3375890` (`[gagie2020fully]`).

---

## Stage P — Mastery Verification Checklist

- [ ] Compute KMP prefix function $\pi$, Z-array $Z$, and Aho–Corasick `fail`/`dict_link` pointers by hand and prove the $\le 2n$ amortized comparison potential bound (Theorems 1–2).
- [ ] Trace Ukkonen's active point `(node, edge, length)`, Rule 2 splits, Rule 3 showstoppers, and suffix links on `"banana$"` and prove the $\le 2n-1$ node bound (Theorem 3).
- [ ] Classify L/S and LMS positions by hand, trace all 3 induced-sorting passes of SA-IS, and explain why $n_{\text{LMS}} \le \lfloor n/2 \rfloor$ implies $O(n)$ total time (Theorem 4).
- [ ] Prove Kasai's $h_{i+1} \ge h_i - 1$ invariant and construct the $\langle O(n), O(1) \rangle$ `LCEIndex` pipeline via Cartesian trees, Euler tour $\pm 1$ depths, and Four Russians RMQ (Theorem 5).
- [ ] Derive Chen–Fox–Lyndon uniqueness, trace Duval's $O(n)$-time / $O(1)$-space algorithm, and prove the BWT rank-preserving `LF`-mapping inversion lemma (Theorems 6–7).
- [ ] Complete all 15 graded exercises in [`problems.md`](./exercises/problems.md) and verify [`string_algorithms.py`](./string_algorithms.py).
