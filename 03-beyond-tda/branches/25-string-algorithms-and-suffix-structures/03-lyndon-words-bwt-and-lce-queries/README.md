# Sub-Branch 25.3 — Combinatorics on Words, Burrows–Wheeler Transform & $\langle O(n), O(1) \rangle$ LCE Queries

> **Parent Treatise**: [Branch 25 Hub (`25-string-algorithms-and-suffix-structures`)](../README.md)  
> **Interactive Lecture Deck**: [`25-string-algorithms-and-suffix-structures.html`](../../../../slides/beyond-tda/25-string-algorithms-and-suffix-structures.html)  
> **Companion Module**: [`string_algorithms.py`](../string_algorithms.py) (`duval_lyndon_factorization`, `is_lyndon_word`, `min_cyclic_rotation`, `bwt_transform`, `bwt_inverse`, `PlusMinusOneRMQ`, `BenderFarachColtonRMQ`, `LCEIndex`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 8–15](../exercises/problems.md#problem-8)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## Stage A — Plain-Language Intuition: Canonical Word Factors, Reversible Permutation & $O(1)$ Substring Comparison

Three fundamental questions govern combinatorics on words, data compression, and string-query engines:

1. **Can we break any string uniquely into atomic minimal building blocks without storing a table (Lyndon Words & Duval)?** Yes! A **Lyndon word** is a string strictly smaller than every non-empty proper suffix (hence strictly smaller than every non-trivial cyclic shift). The **Chen–Fox–Lyndon theorem** proves every string decomposes uniquely into non-increasing Lyndon words $w_1 \ge_{\text{lex}} w_2 \ge_{\text{lex}} \cdots \ge_{\text{lex}} w_k$, and **Duval's algorithm** finds this decomposition in $O(n)$ time and **$O(1)$ auxiliary variables**—immediately yielding the lexicographically minimal cyclic rotation as well!
2. **Can we permute a string to group similar contexts together for compression and still reverse the permutation losslessly (BWT)?** Yes! If you sort all cyclic rotations of $S$ into a matrix and keep only the *last* column $L$, characters preceding identical contexts (like `'n'` before `"ana"` in `"banana#"`) cluster into contiguous runs (`"annb#aa"`). Remarkably, **LF-mapping** proves that the $k$-th `'a'` in the last column $L$ corresponds to the *exact same position in $S$* as the $k$-th `'a'` in the sorted first column $F$, allowing $O(n)$ exact inversion—and powering both `bzip2` and the FM-Index!
3. **Can we answer Longest Common Extension `LCE(i, j) = lcp(S[i:], S[j:])` for ANY two indices in strict $O(1)$ worst-case time (`LCEIndex`)?** Yes! `LCE(i, j)` equals the minimum entry in `LCP` strictly between ranks `rank[i]` and `rank[j]`. By transforming `LCP` into a **Cartesian Tree**, recording its **Euler Tour** depths (adjacent steps differ by $\pm 1$!), and preprocessing tiny blocks via the **Method of Four Russians**, **Bender–Farach-Colton RMQ** answers any range minimum in $O(1)$ time with only $O(n)$ preprocessing!

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1958–1983 (Lyndon Words & Duval's Algorithm)**: K.-T. Chen, R. H. Fox, and R. C. Lyndon (1958) established the unique non-increasing Lyndon factorization; Jean-Pierre Duval (1983) designed the $O(n)$-time, $O(1)$-space three-pointer factorization algorithm (synthesized in `[gusfield1997algorithms]`).
- **1994 (Burrows–Wheeler Transform)**: Michael Burrows and David J. Wheeler (`[burrows1994block]`, DEC SRC-RR-124) invented the reversible block-sorting transform for lossless compression via Move-to-Front coding and `LF`-mapping.
- **2000 (FM-Index & Bender–Farach-Colton LCA/RMQ)**: Paolo Ferragina and Giovanni Manzini (`[ferragina2000opportunistic]`, *FOCS 2000*) turned BWT + `LF`-mapping into the compressed FM-Index. Simultaneously, Michael A. Bender and Martin Farach-Colton (`[bender2000lca]`, *LATIN 2000*) simplified Harel–Tarjan's $\langle O(n), O(1) \rangle$ LCA into Cartesian Tree + Euler Tour $\pm 1$ RMQ.
- **2020 (Run-Length BWT `r`-Index)**: Travis Gagie, Gonzalo Navarro, and Nicola Prezza (`[gagie2020fully]`, *J. ACM* 2020) proved that full suffix-tree and locate queries run in $O(r)$ words of space proportional only to BWT runs $r$.

---

## Stage C — Concrete Motivating Problem

Given string $S \in \Sigma^n$:
1. Compute the unique Chen–Fox–Lyndon factorization $S = w_1 w_2 \cdots w_k$ ($w_1 \ge_{\text{lex}} \cdots \ge_{\text{lex}} w_k$) and minimal cyclic rotation in $O(n)$ time and $O(1)$ auxiliary memory.
2. Compute the reversible Burrows–Wheeler Transform `(bwt, primary_index)` in $O(n)$ time (both sentinel-terminated and sentinel-free for arbitrary periodic or non-periodic $S$) and invert it in $O(n)$ time.
3. Build an `LCEIndex(S)` oracle in $O(n)$ time and space answering arbitrary `lce(i, j)` queries in $O(1)$ worst-case time.

---

## Stage D — Worked Numerical & Symbolic Examples

### 1. Duval Factorization & Minimal Cyclic Rotation on `"abaabaab"`
Trace `duval_lyndon_factorization("abaabaab")` ($n = 8$):
- Start $i = 0$: `k = 0`, `j = 1`.
  - `j=1`: `s[0]='a' < s[1]='b'` $\implies$ `k = 0`, `j = 2`.
  - `j=2`: `s[0]='a' == s[2]='a'` $\implies$ `k = 1`, `j = 3`.
  - `j=3`: `s[1]='b' > s[3]='a'` $\implies$ inner loop halts! `period = j - k = 3 - 1 = 2`. Emit `"ab"`, advance `i = 2`.
- Start $i = 2$ (`"aabaab"`): `k = 2`, `j = 3`.
  - `j=3`: `s[2]='a' == s[3]='a'` $\implies$ `k=3, j=4`.
  - `j=4`: `s[3]='a' < s[4]='b'` $\implies$ `k=2, j=5` (period resets to `3`, candidate `"aab"`).
  - `j=5..7` (`"aab"`): matches $s[2..4]$ completely (`k=5, j=8`), halts at `j=8` with `period = 8 - 5 = 3`. Emits `"aab"` twice (`i=2`, `i=5`).
- Output: `["ab", "aab", "aab"]`, where `"ab" >= "aab" >= "aab"`!
- Minimal rotation via `min_cyclic_rotation("abaabaab")`: runs Duval logic on `"abaabaab" + "abaabaab"`, tracking `best = i` whenever starting a new factor with $i < n$, returning index `1` (`"aabaabab"`? Wait: index `1` gives `"baabaaba"`, wait—at $i=2$, `"aabaab"` starts at `2`: rotations are `0:"abaabaab"`, `1:"baabaaba"`, `2:"aabaabab"`, `5:"aabaabab"`! In `min_cyclic_rotation`, `i=0` sets `best=0` then emits `"ab"` advancing `i=2`; `i=2` sets `best=2` and spans `"aabaabaab"` crossing $n=8$? Let's trace: on `ss="abaabaababaabaab"`, from $i=2$, `"aab"` repeats 3 times (`2, 5, 8`) until `ss[11]='a'` vs `ss[2]='a'`... and finally `"aab"` at $i=2$ is strictly minimal, returning `2`, `"aabaabab"`!).

### 2. BWT Matrix & LF-Mapping on `"banana#"` ($n = 7$, `# < a < b < n`)
Sorted rotations:
- Row `0`: `# b a n a n a` $\implies L[0] = \text{'a'}$ ($a_0$)
- Row `1`: `a # b a n a n` $\implies L[1] = \text{'n'}$ ($n_0$)
- Row `2`: `a n a # b a n` $\implies L[2] = \text{'n'}$ ($n_1$)
- Row `3`: `a n a n a # b` $\implies L[3] = \text{'b'}$ ($b_0$)
- Row `4`: `b a n a n a #` $\implies L[4] = \text{'#'}$ ($\#_0$, `primary_index = 4`)
- Row `5`: `n a # b a n a` $\implies L[5] = \text{'a'}$ ($a_1$)
- Row `6`: `n a n a # b a` $\implies L[6] = \text{'a'}$ ($a_2$)
Notice $\text{BWT} = \text{"annb\#aa"}$, $C = \{\#:0, a:1, b:4, n:5\}$. Applying $\text{LF}(r) = C[L[r]] + \text{rank\_before}[r]$ from `row = 4` traces `4 ('#') -> 0 ('a') -> 1 ('n') -> 5 ('a') -> 2 ('n') -> 6 ('a') -> 3 ('b') -> 4`, reconstructing `"banana#"` backwards!

### 3. Bender–Farach-Colton RMQ & `LCEIndex` on `"abacabadabacaba"`
On `"abacabadabacaba"` ($n = 15$):
- `lce_oracle.lce(0, 8)` compares `"abacabadabacaba"` with `"abacaba"`, returning `7`.
- `lce_oracle.lce(0, 4)` compares `"abac..."` with `"abad..."`, returning `3` (`"aba"`).
- Internally, `LCP` is converted into a 15-node Cartesian tree; its Euler tour has $29$ nodes with adjacent depths changing by $\pm 1$, partitioned into blocks of size $b = \lfloor \frac{1}{2} \log_2 29 \rfloor = 2$, queried in $O(1)$ via in-block bitmask tables and inter-block Sparse Table!

---

## Stage E — Visual Walkthrough & State Trace

```
  BENDER-FARACH-COLTON <O(n), O(1)> RMQ PIPELINE (LCEIndex)
  ─────────────────────────────────────────────────────────
  LCP[0..n-1] ──► Monotone Increasing Stack ──► Cartesian Tree T (root = min LCP)
                                                        │
                                              Euler Tour (length 2n-1)
                                                        ▼
  RMQ(l, r) = EULER[ PM1_RMQ(first[l], first[r]) ] ◄── Depth Array D (+/-1 steps)
       │                                                     │
       └── Splits into <= 2 edge blocks (Bitmask LUT) + 1 inner Sparse Table (m/b blocks)
```

---

## Stage F — Necessary Mathematical Foundations

1. **Lyndon Equivalent Characterizations**: A word $w \in \Sigma^+$ is Lyndon iff:
   - $w <_{\text{lex}} v$ for every non-empty proper suffix $v$ of $w$, **equivalently** iff
   - $w$ is primitive (not a power $u^k$ for $k \ge 2$) and $w <_{\text{lex}} \operatorname{rot}_d(w)$ for all $1 \le d < |w|$.
2. **Cartesian Tree Min-Heap Property**: Given $A[0..n-1]$, the Cartesian tree $T$ places $\arg\min A[0..n-1]$ at root $r$, recursively placing $A[0..r-1]$ in $r.\text{left}$ and $A[r+1..n-1]$ in $r.\text{right}$ (preserving inorder traversal $= 0, 1, \dots, n-1$).
3. **Method of Four Russians Normalization**: In a $\pm 1$ array of block length $b = \lfloor \frac{1}{2} \log_2 m \rfloor$, subtracting the block's first value leaves a sequence of $b - 1$ steps in $\{+1, -1\}$, yielding at most $2^{b - 1} \le \sqrt{m}$ distinct bitmask patterns!

---

## Stage G — Formal Definitions & Notation

| Symbol | Formal Definition |
| :--- | :--- |
| $w_1 \ge_{\text{lex}} \cdots \ge_{\text{lex}} w_k$ | Unique Chen–Fox–Lyndon factorization of $S \in \Sigma^+$ into non-increasing Lyndon words. |
| $\operatorname{rot}_k(S)$ | Cyclic rotation $S[k..n-1] + S[0..k-1]$. |
| $M$, $F$, $L = \text{BWT}(S)$ | $n \times n$ matrix of lexicographically sorted cyclic rotations, its first column $F$, and last column $L$. |
| $\text{LF}(r)$ | $C[L[r]] + \lvert \{0 \le t < r : L[t] = L[r]\} \rvert$. |
| $\operatorname{LCA}_T(u, v)$ | Lowest Common Ancestor of nodes $u, v$ in rooted tree $T$. |
| $\operatorname{LCE}(i, j)$ | $\min\{\text{LCP}[k] : \min(\text{rank}[i], \text{rank}[j]) + 1 \le k \le \max(\text{rank}[i], \text{rank}[j])\}$ (for $i \neq j$). |

---

## Stage H — Algorithm Construction & Loop Invariants

1. **Duval Pre-Lyndon Invariant**: At every iteration of the inner loop, $S[i..j-1] = w^r v$ where $w = S[i..i+(j-k)-1]$ is Lyndon, $r \ge 1$, and $v$ is a proper prefix of $w$. Wait: in `string_algorithms.py:956-967`, `k` lags `j` by `period = j - k`:
   - `s[k] < s[j]`: `k = i` (absorbs prefix into one larger Lyndon word).
   - `s[k] == s[j]`: `k += 1` (continues repeating period `j - k`).
   - `s[k] > s[j]`: loop exits, emitting `s[i : i + period]` while `i <= k`!
2. **Monotone Stack Cartesian Tree**: Maintain a stack of indices on the rightmost spine of the partial tree over $A[0..i-1]$. For $A[i]$, pop all indices with $A[\text{top}] > A[i]$; the last popped node becomes `left_child[i]`, and the remaining stack top (if any) adopts `i` as `right_child`. Each index pushes once and pops at most once $\implies O(n)$!
3. **Sentinel-Free BWT on Periodic Words**: Find shortest period $p = n - \pi[n-1]$; if $p \mid n$, let $w = S[0..p-1]$ (primitive root!) with $r = n/p$, else $w = S, r = 1$. Sort rotations of primitive $w$ via SA-IS on `w + w + [0]`, filtering indices $< |w|$; because $w$ is primitive, no two rotations are equal and all mismatch before position $|w|$, so trailing `[0]` never breaks cyclic order! Each sorted rotation of $w$ expands into $r$ identical rows of $S$.

---

## Stage I — Formal Theorem Statements with Explicit Assumptions

- **Theorem 25.3.1 (Chen–Fox–Lyndon Uniqueness & Duval $O(n)$ Time)**: Every $S \in \Sigma^+$ has a unique non-increasing Lyndon factorization computable by `duval_lyndon_factorization(S)` in $\le 2n$ comparisons and $O(1)$ extra space.
- **Theorem 25.3.2 (BWT LF-Mapping Bijection & Lossless Inversion, `[burrows1994block]`)**: For any $S \in \Sigma^n$, `LF` maps the $k$-th occurrence of $c$ in $L$ to the $k$-th occurrence of $c$ in $F$, and `bwt_inverse(bwt, primary_index)` recovers $S$ in $O(n)$ time.
- **Theorem 25.3.3 (Bender–Farach-Colton $\langle O(n), O(1) \rangle$ RMQ & `LCEIndex`, `[bender2000lca]`)**: For any array of length $n$, `BenderFarachColtonRMQ` builds in $O(n)$ time and space and answers arbitrary `query_index(l, r)` in $O(1)$ time; consequently `LCEIndex(S)` preprocesses $S$ in $O(n)$ time and answers any `lce(i, j)` in $O(1)$ worst-case time.

---

## Stage J — Step-by-Step Rigorous Proofs

1. **Proof of Theorem 25.3.1 (Duval Pre-Lyndon Merging Lemma)**:
   - *Key Lemma*: If $w$ is a Lyndon word and $v$ is a proper prefix of $w$ such that $S[j] > S[k]$ where $k$ matches the next character of $w$ after $v$ (i.e., $w^r v c$ with $c > v'$'s character), then $w^r v c$ is itself a Lyndon word! Proof: take any non-empty proper suffix $u$ of $w^r v c$.
     - If $u$ starts at the start of one of the $w$ copies (say $w^t v c$, $t < r$), comparing $w^t v c$ with $w^r v c$ aligns $w^t$ with $w^t$, then compares $v c$ against $w$: since $v$ is a prefix of $w$ and $c > w[|v|]$, $w^r v c <_{\text{lex}} w^t v c$.
     - If $u$ starts strictly inside some $w$, say $s w^{t'} v c$ where $s$ is a proper suffix of $w$, then because $w$ is Lyndon, $w <_{\text{lex}} s$ (and $s$ cannot be a prefix of $w$ unless $|s| < |w|$, wait: by Lyndon definition, $w <_{\text{lex}} s$ strictly, and can $s$ be a prefix of $w$? No! If $w = s y$, then $w <_{\text{lex}} s$ is impossible since $s$ is shorter than $s y$! Hence $s$ mismatches $w$ *before* $|s|$ ends, so $w^r v c <_{\text{lex}} s w^{t'} v c$!).
     - If $u$ starts inside $v c$, then $u = s' c$ where $s'$ is a suffix of $v$ (a prefix of $w$); since $w$ is Lyndon, either $s'$ already beats $w$ or $s'$ is a prefix of $w$? Wait: since $v$ is a prefix of $w$, $s'$ is a *substring* of $w$; if $s'$ is a proper suffix of some prefix of $w$ that starts inside $w$, compare with $w$ directly—the exact same prefix mismatch or $c > w[|v|]$ forces $w^r v c <_{\text{lex}} u$!
   - Thus resetting `k = i` maintains the Lyndon invariant, and when `s[k] > s[j]` terminates the inner loop, every $w$ factor is final. Each comparison either advances `j` permanently or falls within a partial remainder absorbed once per emitted period $\implies \le 2n$ comparisons. $\blacksquare$
2. **Proof of Theorem 25.3.2 (LF-Mapping Lemma)**:
   - Let $r_1 < r_2$ satisfy $L[r_1] = L[r_2] = c$. Row $r_1$ is the rotation `c X` (Wait: column `L` is the *last* character, so row $r_1$ is `Y_1 c` and row $r_2$ is `Y_2 c` where $Y_1 \le_{\text{lex}} Y_2$). Shifting the last character $c$ to the front yields cyclic rotations `c Y_1` and `c Y_2`. Since their first character $c$ is identical, their relative lexicographic order depends solely on $Y_1$ vs $Y_2$: hence `c Y_1` precedes `c Y_2` in $F$! Thus relative order among all $c$-rows is preserved identically from $L$ to $F$. $\blacksquare$
3. **Proof of Theorem 25.3.3 (BFC $\pm 1$ RMQ $O(n)$ Space & Time)**:
   - On Euler tour length $m = 2n - 1$, block size $b = \max(1, \lfloor \frac{1}{2} \log_2 m \rfloor)$ produces $m' = \lceil m / b \rceil$ blocks.
   - **Inter-block Sparse Table**: Stores $m' \log_2 m' = O(\frac{m}{\log m} \log m) = O(m)$ entries, built in $O(m)$ time, answering any span of complete blocks via $2$ overlapping power-of-2 lookups in $O(1)$.
   - **In-block Four Russians Lookup Tables**: At most $2^{b - 1} \le \sqrt{m}$ distinct bitmasks exist; precomputing all $b^2$ sub-interval minima per distinct mask takes $O(\sqrt{m} \cdot b^2) = O(\sqrt{m} \log^2 m) = o(m)$ time and space! Querying `(l, r)` splits into at most 2 edge blocks + 1 Sparse Table span in $O(1)$ total time. $\blacksquare$

---

## Stage K — Complexity Derivations

| Operation | Preprocessing | Query / Execution | Extra Space |
| :--- | :--- | :--- | :--- |
| **Duval Lyndon Factorization** | — | $\Theta(n)$ ($\le 2n$ comps) | $O(1)$ auxiliary words |
| **Min Cyclic Rotation** | — | $\Theta(n)$ | $O(n)$ (or $O(1)$ via index arithmetic on $S$) |
| **BWT & LF-Map Inverse** | $\Theta(n)$ (via SA-IS) | $\Theta(n)$ | $\Theta(n)$ |
| **BFC $\pm 1$ RMQ & `LCEIndex`** | $\Theta(n)$ ($O(m)$ Sparse Table + $o(m)$ LUT) | **$O(1)$ worst-case** | $\Theta(n)$ words |

---

## Stage L — Edge Cases, Pathological Inputs & Counterexamples

1. **Sentinel-Free BWT on Periodic Words (`"abab"`)**: Naively appending a minimum sentinel to `text + text` (`"abababab$"`) compares `"ab$..."` vs `"abab$..."`, misordering periodic shifts; reducing to the primitive root `"ab"` first guarantees exact cyclic ordering!
2. **Duplicate Equal Values in Cartesian Tree**: Ties in `LCP` (`A[i] == A[j]`) do not break `RMQ`: using strict `>` in `while stack and self.arr[stack[-1]] > val:` (`string_algorithms.py:847`) breaks ties deterministically by leftmost index while preserving min-heap order.
3. **`LCEIndex.lce(i, i)` Edge Case**: When $i = j$, no range minimum over `LCP` is well-defined (`ri + 1 > rj`), so `lce(i, i)` explicitly returns `n - i` (`string_algorithms.py:927-928`).

---

## Stage M — Runnable Python Correspondence (`string_algorithms.py`)

- `is_lyndon_word(word)`, `duval_lyndon_factorization(s)`, `min_cyclic_rotation(s)`
- `bwt_transform(text, sentinel=None)`, `bwt_inverse(bwt, primary_index=None, sentinel=None)`
- `PlusMinusOneRMQ(arr)`, `BenderFarachColtonRMQ(arr)`, `LCEIndex(text)`

---

## Stage N — Graded Exercises

- See [`exercises/problems.md`](../exercises/problems.md):
  - [Problem 8 (Level 3)](../exercises/problems.md#problem-8): Duval Lyndon Factorization & $O(n)$ Minimum Cyclic Rotation.
  - [Problem 9 (Level 4)](../exercises/problems.md#problem-9): Bender–Farach-Colton $\langle O(n), O(1) \rangle$ RMQ & `LCEIndex`.
  - [Problem 10 (Level 4)](../exercises/problems.md#problem-10): BWT LF-Mapping Lemma & Sentinel-Free Periodic Root Reduction.
  - [Problem 11 (Level 4)](../exercises/problems.md#problem-11): Kangaroo $k$-Mismatch Search via `LCEIndex`.
  - [Problems 12–15 (Levels 5–6)](../exercises/problems.md#problem-12): FM-Index & $r$-Index, SETH Edit-Distance Hardness, $\delta$-Measure Indexing, and Dynamic LCE.

---

## Stage O — Multiverse Connections & Verified Bibliography

- **Industrial Systems**: `bzip2` (BWT + Move-to-Front + Huffman), `BWA-MEM2` / `Bowtie2` / `MONI` (FM-index & $r$-index pangenomics), and suffix-tree / RMQ-based tandem-repeat & variant callers.
- **Curriculum Connections**:
  - [`03-beyond-tda/branches/08-information-theory-and-coding`](../../08-information-theory-and-coding/README.md): Shannon entropy coding & BWT context compression.
  - [`03-beyond-tda/branches/18-computational-biology-and-genomics`](../../18-computational-biology-and-genomics/README.md): FM-Index backward search and pangenome alignment.
  - [`02-advanced-tda/fine-grained-complexity`](../../../../02-advanced-tda/fine-grained-complexity/README.md): SETH barriers on edit distance & sequence-to-graph alignment.
- **Verified Primary Literature**:
  - Burrows & Wheeler (1994, `[burrows1994block]`, DEC SRC-RR-124).
  - Gusfield (1997, `[gusfield1997algorithms]`, DOI `10.1017/CBO9780511574931`).
  - Bender & Farach-Colton (2000, `[bender2000lca]`, DOI `10.1007/10719839_9`).
  - Ferragina & Manzini (2000, `[ferragina2000opportunistic]`, DOI `10.1109/SFCS.2000.892127`).
  - Gagie, Navarro & Prezza (2020, `[gagie2020fully]`, DOI `10.1145/3375890`).

---

## Stage P — Research Frontier & Mastery Checklist

- **Frontier Connection**: Achieving $O(\delta \log(n/\delta))$ substring-complexity compressed space **without** $\operatorname{polylog}(n)$ locate overhead, and closing the gap between Karp–Rabin randomized $O(\log n)$ dynamic LCE and deterministic worst-case optimal dynamic LCE under cut-and-paste operations.
- **Mastery Check**:
  - [ ] Prove Chen–Fox–Lyndon uniqueness and trace Duval's three pointers `(i, j, k)` on `"abaabaab"` and `"bbcabbca"`.
  - [ ] Prove the BWT `LF`-mapping lemma and explain why sentinel-free periodic strings require primitive-root reduction.
  - [ ] Trace the full `LCEIndex` pipeline (`SA-IS -> Kasai LCP -> Cartesian Tree -> Euler Tour +/-1 -> Four Russians RMQ`) and verify all tests in [`string_algorithms.py`](../string_algorithms.py).
