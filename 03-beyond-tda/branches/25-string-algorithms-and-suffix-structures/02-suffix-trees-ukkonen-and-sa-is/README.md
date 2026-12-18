# Sub-Branch 25.2 — Full-Text Indexing: Ukkonen Suffix Trees, SA-IS / DC3 Suffix Arrays & Kasai LCP

> **Parent Treatise**: [Branch 25 Hub (`25-string-algorithms-and-suffix-structures`)](../README.md)  
> **Interactive Lecture Deck**: [`25-string-algorithms-and-suffix-structures.html`](../../../../slides/beyond-tda/25-string-algorithms-and-suffix-structures.html)  
> **Companion Module**: [`string_algorithms.py`](../string_algorithms.py) (`UkkonenSuffixTree`, `sais_suffix_array`, `dc3_suffix_array`, `kasai_lcp`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 5, 6, 7](../exercises/problems.md#problem-5)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## Stage A — Plain-Language Intuition: Indexing Every Substring in Linear Space and Time

KMP and Aho–Corasick preprocess the *patterns* and scan the text in $O(n)$ per query. What if the text $T$ is a 3-gigabase human genome or a multi-gigabyte code repository, and millions of arbitrary query patterns $P$ arrive interactively? Scanning $T$ each time is impossible—we must index $T$ once so every query $P$ runs in $O(|P|)$ time regardless of $|T|$.

Because every substring of $T$ is a **prefix of some suffix** of $T$, storing all $n$ suffixes in a single radix tree answers substring queries by simply walking from the root along characters of $P$. Immediately, a spatial explosion threatens: an uncompressed trie of all suffixes of $T = a^{n/2} b^{n/2}$ requires $\Theta(n^2)$ nodes! Three landmark breakthroughs collapse both construction time and space down to $O(n)$:

1. **Path Compression + Suffix Links (Ukkonen's Suffix Tree)**: Collapse every non-branching chain of characters into a single edge labeled by a pair of indices `[start, end]` into $T$ (shrinking node count to $\le 2n$), keep a shared global leaf end so leaves grow for free, and add **suffix links** jumping from string $c\alpha$ to $\alpha$ in $O(1)$ amortized hops.
2. **Eliminating Tree Pointers (DC3 & SA-IS Suffix Arrays)**: Even a compact suffix tree consumes $20n$–$40n$ bytes of pointer overhead. A **Suffix Array (`SA`)** simply stores the $n$ starting indices of sorted suffixes in a flat integer array ($4n$ bytes!). Both **DC3/Skew** (divide into $2/3$ vs $1/3$ residues) and **SA-IS** (classify $L/S$ suffixes and induce full sorted order from $\le n/2$ Leftmost S-type markers) build `SA` in deterministic $O(n)$ time.
3. **Restoring Tree Height (Kasai's LCP Array)**: Storing adjacent Longest Common Prefixes (`LCP[r] = lcp(T[SA[r]:], T[SA[r-1]:])`) alongside `SA` recovers the full topology of the Suffix Tree in $O(n)$ extra time via Kasai's $h \ge h - 1$ invariant!

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1995 (Online Suffix Trees)**: Building on Weiner (1973) and McCreight (1976), **Esko Ukkonen** (`[ukkonen1995online]`, *Algorithmica*) gave a left-to-right online $O(n)$-time construction algorithm using open leaf ends and suffix links.
- **2001 (Linear-Time LCP Extraction)**: **Toru Kasai, Gunho Lee, Hiroki Arimura, Setsuo Arikawa, and Kunsoo Park** (`[kasai2001linear]`, *CPM 2001*) proved that `LCP` can be derived from `SA` in $O(n)$ worst-case time by iterating in text order rather than rank order.
- **2006 (DC3 / Skew Algorithm)**: **Juha Kärkkäinen, Peter Sanders, and Stefan Burkhardt** (`[karkkainen2006linear]`, *J. ACM*) gave a clean recursive divide-and-conquer $O(n)$ suffix array construction (`T(n) = T(2n/3) + O(n)`) suitable for parallel and external-memory settings.
- **2011 (SA-IS Induced Sorting)**: **Ge Nong, Sen Zhang, and Wai Hong Chan** (`[nong2011two]`, *IEEE Trans. Comput.*) invented **SA-IS**, proving that sorting at most $n/2$ **LMS** substrings recursively and running two linear bucket-induction passes builds `SA` in $O(n)$ time with minimal memory footprint.

---

## Stage C — Concrete Motivating Problem

Given an input string $T \in \Sigma^n$ over an integer alphabet $\Sigma = \{1, \dots, \sigma\}$ ($\sigma \le n^{O(1)}$) terminated by a unique lexicographically smallest sentinel $\$ \notin \Sigma$:
1. Construct the explicit Suffix Tree $\mathcal{T}(T\$)$ online in $O(n \log |\Sigma|)$ time ($O(n)$ for constant $|\Sigma|$).
2. Construct the lexicographically sorted Suffix Array $\text{SA}[0..n-1]$ in deterministic $O(n)$ time via SA-IS and DC3.
3. Compute Kasai's Longest Common Prefix array $\text{LCP}[0..n-1]$ in $O(n)$ time, enabling $O(m)$-time suffix-tree queries (`contains`, `find_all`, `longest_repeated_substring`) and $O(m + \log n)$-time suffix-array binary search.

---

## Stage D — Worked Numerical & Symbolic Examples

### 1. Ukkonen Phase-by-Phase Trace on `"cacao$"`
Appending unique sentinel `$` yields $S = \text{"cacao\$"}$ (indices $0..5$):
- **Phase 0 (`c`)**: Active point `(root, _, 0)`. Add leaf `0` on edge `'c' -> [0, e]`.
- **Phase 1 (`a`)**: `e = 1`. Leaf `0` auto-grows to `"ca"`. Add leaf `1` on edge `'a' -> [1, e]`.
- **Phase 2 (`c`)**: `e = 2`. Suffix `"c"` already starts edge `[0, 2]` (`"cac"`): **Rule 3 showstopper!** `active_node = root, active_edge = 2 ('c'), active_length = 1, remainder = 1`.
- **Phase 3 (`a`)**: `e = 3`. Suffix `"ca"` matches edge `"caca"` at offset $1$: **Rule 3 showstopper!** `active_length = 2, remainder = 2`.
- **Phase 4 (`o`)**: `e = 4`. Remainder $2$:
  1. `active_length = 2` on `'c'`-edge (`"cacao"`): mismatch `'c' != 'o'`! **Rule 2 split**: create internal node $u_1$ for `"ca"` (`[0, 1]`), attach new leaf `2` (`"o$"` at `[4, e]`), old leaf `0` (`"cao$"` at `[2, e]`). Decrement `remainder = 1`. Since `active_node == root`, set `active_length = 1, active_edge = 3 ('a')`.
  2. Next in loop: at `root`, `'a'`-edge (`"acao"` at `[1, e]`): at offset $1$ (`'c' != 'o'`), **Rule 2 split**: create internal node $u_2$ for `"a"` (`[1, 1]`), set `u_1.suffix_link = u_2`, attach leaf `3` (`"o$"` at `[4, e]`) and old leaf `1` (`"cao$"` at `[2, e]`). Remainder hits $0$ (`'o'` at root adds leaf `4`? Wait: decrement `remainder` on `'a'` split leaves `remainder = 1` with `active_length = 0`, which adds `'o'` leaf `4` from `root`!).
- **Phase 5 (`$`)**: `e = 5`. Unique sentinel `$` cannot match any edge (Rule 3 never fires), forcing all pending suffixes to split or sprout leaves labeled with `$`. Every suffix $0..5$ now maps 1-to-1 to a leaf!

### 2. SA-IS & Kasai Trace on `"banana$"` (Indices $0..6$, `$ < a < b < n`)
- **Step 1 (Right-to-left L/S classification)**: `t[6] = S` (`$`), `t[5] = L` (`a > $`), `t[4] = L` (`n > a`), `t[3] = S` (`a < n`), `t[2] = L` (`n > a`), `t[1] = S` (`a < n`), `t[0] = L` (`b > a`).
- **Step 2 (LMS indices where `t[i]==S` and `t[i-1]==L`)**: `{1, 3, 6}` (note $n_{\text{LMS}} = 3 \le \lfloor 7/2 \rfloor = 3$).
- **Step 3 (Buckets)**: `$`: `[0, 0]`, `a`: `[1, 3]`, `b`: `[4, 4]`, `n`: `[5, 6]`.
- **Step 4 (Pass 1 Seed LMS at S-tails)**: Place `6` in `$` (`sa[0]=6`), `1, 3` at tail of `a` (`sa[2]=1, sa[3]=3`).
- **Step 5 (Pass 2 Left-to-Right L-Induction)**:
  - `pos=0`: `sa[0]=6` $\implies j-1=5$ (`t[5]=L`, `'a'`) $\to$ head of `a`: `sa[1]=5`.
  - `pos=1`: `sa[1]=5` $\implies j-1=4$ (`t[4]=L`, `'n'`) $\to$ head of `n`: `sa[5]=4`.
  - `pos=2`: `sa[2]=1` $\implies j-1=0$ (`t[0]=L`, `'b'`) $\to$ head of `b`: `sa[4]=0`.
  - `pos=3`: `sa[3]=3` $\implies j-1=2$ (`t[2]=L`, `'n'`) $\to$ head of `n`: `sa[6]=2`.
- **Step 6 (Pass 3 Right-to-Left S-Induction)**: Scans `pos = 6..0`, re-seeding S-types `3` (from `4`), `1` (from `2`), `6` (from sentinel), settling exact `SA = [6, 5, 3, 1, 0, 4, 2]`.
- **Step 7 (Kasai LCP on `"banana"` with `SA = [5, 3, 1, 0, 4, 2]`)**:
  - `rank = [3, 2, 5, 1, 4, 0]`.
  - `i=0` (`banana`): `r=3`, predecessor `SA[2]=1` (`anana`), mismatch at `k=0` $\implies \text{LCP}[3] = 0$.
  - `i=1` (`anana`): `r=2`, predecessor `SA[1]=3` (`ana`), matches `"ana"` $\implies k=3$, $\text{LCP}[2] = 3$, decay $k \leftarrow 2$!
  - `i=2` (`nana`): `r=5`, predecessor `SA[4]=4` (`na`), starts at $k=2$ directly comparing `S[4]` vs `S[6]` (out of bounds) $\implies \text{LCP}[5] = 2$, decay $k \leftarrow 1$!
  - `i=3` (`ana`): `r=1`, predecessor `SA[0]=5` (`a`), starts at $k=1 \implies \text{LCP}[1] = 1$, decay $k \leftarrow 0$.
  - `i=4` (`na`): `r=4`, predecessor `SA[3]=0` (`banana`), $\text{LCP}[4] = 0$.
  - `i=5` (`a`): `r=0`, $\text{LCP}[0] = 0$.
  - Final `LCP = [0, 1, 3, 0, 0, 2]`.

---

## Stage E — Visual Walkthrough & State Trace

```
  UKKONEN SUFFIX TREE FOR "banana$"        SA-IS BUCKET INDUCTION ARCHITECTURE
  ─────────────────────────────────        ──────────────────────────────────
               (root)                      Bucket c: [ L-head --> | <-- S-tail ]
         /     |       \      \
       "$"    "a"     "na"  "banana$"[0]   1. Seed LMS indices (t[i-1]=L, t[i]=S) at S-tails
       [6]    /  \     / \                 2. Scan SA 0 -> n-1: if t[SA[p]-1] == L -> L-head++
            "$" "na" "$" "na$"             3. Scan SA n-1 -> 0: if t[SA[p]-1] == S -> S-tail--
            [5]  /\  [4]  [2]              4. Name LMS substrings -> recurse if names not unique!
               "$""na$"
               [3] [1]                     (Suffix links in Ukkonen: "ana" --> "na" --> "a")
```

---

## Stage F — Necessary Mathematical Foundations

1. **Compact Radix Trees**: A path-compressed trie of $n$ prefix-free strings has exactly $n$ leaves and every internal node has out-degree $\ge 2$; by tree-degree counting $\sum_{v \in V_{\text{int}}} (\deg^+(v) - 1) = n - 1$, total internal nodes $\le n - 1$.
2. **Right-to-Left Type Recurrence**: For $S$ with $S[n-1] = \$$:
   $$t[n-1] = S, \qquad t[i] = \begin{cases} S & \text{if } S[i] < S[i+1], \\ L & \text{if } S[i] > S[i+1], \\ t[i+1] & \text{if } S[i] = S[i+1]. \end{cases}$$
3. **Difference Cover Modulo 3 (DC3)**: Set $D = \{1, 2\} \pmod 3$ satisfies that for *every* shift $d \in \mathbb{Z}$, at least one of $(i+0, j+0), (i+1, j+1), (i+2, j+2)$ has both indices congruent to $1$ or $2 \pmod 3$! Specifically: if $i \equiv 0, j \equiv 1 \pmod 3$, inspect $(i+1, j+1) \in (1, 2) \pmod 3$; if $i \equiv 0, j \equiv 2 \pmod 3$, inspect $(i+2, j+2) \in (2, 1) \pmod 3$.

---

## Stage G — Formal Definitions & Notation

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{T}(S)$ | Explicit Suffix Tree of sentinel-terminated $S$ ($\lvert S \rvert = n$). |
| $s(u)$ | Suffix link from internal node $u$ with path-label $c\alpha$ ($c \in \Sigma$) to internal node with path-label $\alpha$ (or `root` if $\alpha = \varepsilon$). |
| $\text{LMS substring}$ | Substring $S[i..j]$ where $i, j$ are consecutive LMS positions (or $S[n-1..n-1] = \$$). |
| $\text{SA}[r]$, $\text{rank}[i]$ | Suffix array permutation of $\{0, \dots, n-1\}$ sorted by $S[\text{SA}[r]..]$; inverse permutation $\text{rank}[\text{SA}[r]] = r$. |
| $\text{LCP}[r]$ | $\operatorname{lcp}(S[\text{SA}[r]..], S[\text{SA}[r-1]..])$ for $r \ge 1$, with $\text{LCP}[0] = 0$. |

---

## Stage H — Algorithm Construction & Loop Invariants

1. **Ukkonen Invariant**: At the end of phase `pos`, the tree implicitly contains all suffixes $S[0..\text{pos}], \dots, S[\text{pos}..\text{pos}]$. During phase `pos`, `remainder` equals the number of suffixes not yet explicitly present, and `(active_node, active_edge, active_length)` locates the suffix of length `remainder - 1` inside the tree via `skip/count` hops. Whenever Rule 2 splits an edge inside the loop, `last_new_node.suffix_link` is wired to the newly split (or existing visited) node, maintaining the invariant that at most one newly created internal node lacks a suffix link at any instant, and it receives its link before the phase moves past depth $1$.
2. **SA-IS LMS-Order Invariant**: In Pass 1, placing LMS positions in arbitrary order still induces the correct **relative sorted order of all LMS substrings** after Pass 2 + Pass 3! Naming those sorted LMS substrings produces a reduced integer string `reduced_s` of length $n_{\text{LMS}} \le \lfloor n/2 \rfloor$ whose suffix array `sa1` yields the **exact global sorted order** of LMS suffixes. Re-running Passes 1–3 seeded with `ordered_lms` produces the exact full `SA`.
3. **Kasai Invariant**: In `kasai_lcp`, when iterating $i = 0, \dots, n-1$, $k$ never exceeds $n - i$ and prior to step $i+1$, $k = \max(0, \text{LCP}[\text{rank}[i]] - 1)$ serves as a valid lower bound on $\text{LCP}[\text{rank}[i+1]]$.

---

## Stage I — Formal Theorem Statements with Explicit Assumptions

- **Theorem 25.2.1 (Ukkonen $O(n)$ Online Construction, `[ukkonen1995online]`)**: On a sentinel-terminated string $S$ of length $n$, `UkkonenSuffixTree(S)` constructs the exact explicit suffix tree ($\le 2n - 1$ nodes) in $O(n \log |\Sigma|)$ worst-case time ($O(n)$ for constant $|\Sigma|$) and $O(n)$ space.
- **Theorem 25.2.2 (SA-IS & DC3 Deterministic Linear Suffix Sorting, `[nong2011two]`, `[karkkainen2006linear]`)**: Over an integer alphabet $\Sigma \subseteq \{1, \dots, \sigma\}$ with $\sigma \le n^{O(1)}$, both `dc3_suffix_array` and `sais_suffix_array` construct the exact Suffix Array in deterministic $\Theta(n)$ time and $\Theta(n)$ words of working space.
- **Theorem 25.2.3 (Kasai's $O(n)$ LCP Theorem, `[kasai2001linear]`)**: Given text $S$ of length $n$ and its Suffix Array $\text{SA}$, `kasai_lcp(S, SA)` computes $\text{LCP}[0..n-1]$ in $\Theta(n)$ worst-case time and at most $2n$ character comparisons.

---

## Stage J — Step-by-Step Rigorous Proofs

1. **Proof of Theorem 25.2.1 (Ukkonen Active-Depth Potential)**:
   - Every phase increments `remainder` by $1$. Each Rule 2 insertion decrements `remainder` by $1$, and Rule 3 breaks out of the loop (at most $1$ break per phase). Thus total `while` iterations across all $n$ phases are $\le 2n$.
   - For `skip/count` edge jumps: let `active_depth` $= \text{pos} - \text{remainder}$ be the starting position of the active suffix? More precisely, let $d = \text{start\_of\_active\_suffix} = \text{pos} - \text{remainder} + 1$. When `active_node == root` and `active_length > 0`, Rule 2 sets `active_length -= 1` and `active_edge += 1`, increasing $d$ by $+1$. When `active_node != root`, following `active_node = active_node.suffix_link` drops the path depth of `active_node` by $1$, moving $d$ forward by $+1$. Each `skip/count` step moves `active_node` strictly down by `elen >= 1` characters, **decreasing** `active_length` by `elen >= 1`, yet cannot push `active_node` past depth $\text{pos} - d$. Wait: track `active_edge`: `active_edge` starts at $0$ and is only incremented (`active_edge += elen` during `skip/count`, or `active_edge = pos - remainder + 1` at root) while remaining $\le n - 1$! Therefore, total `skip/count` traversals across all $n$ phases are bounded by $O(n)$! Combined with $O(\log |\Sigma|)$ (or $O(1)$ array) child lookup, total time is $O(n \log |\Sigma|)$. $\blacksquare$
2. **Proof of Theorem 25.2.2 (LMS Substring Ordering & $n_{\text{LMS}} \le \lfloor n/2 \rfloor$)**:
   - Why does seeding **unsorted** LMS indices in Pass 1 followed by Pass 2 + Pass 3 correctly sort all **LMS substrings**? Because each LMS substring $S[i..j]$ starts at an LMS index $i$ and ends at the next LMS index $j$ (inclusive of character $S[j]$ and type $t[j]$). During Pass 2 + Pass 3, induction propagates rank purely backward by $1$ character at a time from the end of each LMS block until hitting the next LMS boundary $i$! Notice two different LMS substrings compare identically up to their shared prefix; the first differing `(char, type)` pair settles their relative order before reaching $i$, proving Pass 2 + Pass 3 induces exact lexicographic order on all LMS substrings!
   - Since an LMS index satisfies $t[i-1] = L$ and $t[i] = S$, adjacent indices $i, i+1$ cannot both be LMS, so $n_{\text{LMS}} \le \lfloor n/2 \rfloor$, yielding $T(n) = T(n_{\text{LMS}}) + O(n) \le T(\lfloor n/2 \rfloor) + O(n) = O(n)$. $\blacksquare$
3. **Proof of Theorem 25.2.3 (Kasai's $h - 1$ Lower Bound)**:
   - Let $r = \text{rank}[i] > 0$ and $j = \text{SA}[r - 1]$. If $k = \text{LCP}[r] > 0$, then $S[i] = S[j]$ and $\operatorname{lcp}(S[i+1..], S[j+1..]) = k - 1$. Because $S[j..] <_{\text{lex}} S[i..]$ and $S[j] = S[i]$, removing the leading character preserves order: $S[j+1..] <_{\text{lex}} S[i+1..]$, so $\text{rank}[j+1] < r' = \text{rank}[i+1]$. Every suffix sitting between $\text{rank}[j+1]$ and $r'$ in `SA` shares at least their common prefix of length $k - 1$; in particular, the immediate predecessor $\text{SA}[r' - 1]$ satisfies $\text{LCP}[r'] \ge k - 1$. Since $k$ decreases by $1$ at most $n$ times and $k \le n$, total increments of $k$ across the entire algorithm are at most $2n$. $\blacksquare$

---

## Stage K — Complexity Derivations

| Structure / Algorithm | Time | Space | Substring Query $P$ ($\lvert P \rvert=m$) |
| :--- | :--- | :--- | :--- |
| **Ukkonen Suffix Tree** | $O(n \log \lvert \Sigma \rvert)$ | $O(n)$ ($\le 2n-1$ nodes) | $O(m \log \lvert \Sigma \rvert + \text{occ})$ |
| **DC3 / Skew SA** | $T(n) = T(\frac{2}{3}n) + O(n) = O(n)$ | $\sim 12n$ bytes | $O(m \log n + \text{occ})$ |
| **SA-IS SA** | $T(n) \le T(\frac{1}{2}n) + O(n) = O(n)$ | $\sim 4n$–$5n$ bytes | $O(m + \log n + \text{occ})$ w/ LCP |
| **Kasai LCP Array** | $\Theta(n)$ ($\le 2n$ comps) | $4n$ bytes | Enables $O(m + \log n)$ SA search & $O(1)$ LCE |

- **LCP-Accelerated Binary Search**: Naive binary search over `SA` performs $O(m \log n)$ character comparisons. Tracking `lcp_lo = LCE(mid, query)` and `lcp_hi` via precomputed `LCP_LR` interval minima avoids re-comparing already-matched prefixes, cutting query time to $O(m + \log n)$!

---

## Stage L — Edge Cases, Pathological Inputs & Counterexamples

1. **No Explicit Sentinel Breaks Suffix Tree Bijection**: On `"aaaa"` without a terminal sentinel, every suffix `"a"`, `"aa"`, `"aaa"` is a proper prefix of `"aaaa"`; without `$` only 1 leaf exists! Always append an unused sentinel (`_choose_unused_sentinel`) before building Ukkonen or SA-IS.
2. **Omitting `is_s[a] != is_s[b]` in SA-IS LMS Naming**: Consider two LMS substrings `"aba"` where one `'a'` is followed by `'b'` ($S$-type) and the other `'a'` is followed by `'$'` ($L$-type). Their characters match (`"aba"` == `"aba"`), yet their `(char, S/L-type)` sequences differ! Merging their reduced names produces an invalid Suffix Array.
3. **DC3 Boundary Padding When $n \bmod 3 == 1$**: In DC3, if $n \equiv 1 \pmod 3$, a dummy index $n$ ($0 \pmod 3$? No, $n \equiv 1 \pmod 3$ needs index $n$ included in $S_{12}$ so triplet $n-1$ has a valid $S_0$-vs-$S_{12}$ tie-breaker rank!) must be inserted and later skipped via `t = n0 - n1` (`string_algorithms.py:597,634`).

---

## Stage M — Runnable Python Correspondence (`string_algorithms.py`)

- `UkkonenSuffixTree(text)`: Online $O(n)$ suffix tree supporting `.contains(pattern)`, `.find_all(pattern)`, `.longest_repeated_substring()`, and `.to_suffix_array()`.
- `sais_suffix_array(text)` & `dc3_suffix_array(text)`: Linear-time deterministic Suffix Array builders over Unicode strings compressed to integer alphabets `[1..sigma]`.
- `kasai_lcp(text, sa)`: Returns length-$n$ array where `lcp[0] = 0` and `lcp[r] = LCP(text[sa[r]:], text[sa[r-1]:])`.

---

## Stage N — Graded Exercises

- See [`exercises/problems.md`](../exercises/problems.md):
  - [Problem 5 (Level 2)](../exercises/problems.md#problem-5): Ukkonen Edge-Split, Rule 3 Showstopper & $\le 2n - 1$ Node Bound.
  - [Problem 6 (Level 2)](../exercises/problems.md#problem-6): SA-IS L/S Classification, LMS Non-Adjacency & Three-Pass Induction Proof.
  - [Problem 7 (Level 3)](../exercises/problems.md#problem-7): Kasai's $O(n)$ LCP Proof & $O(m + \log n)$ LCP-Accelerated Suffix Array Binary Search.

---

## Stage O — Multiverse Connections & Verified Bibliography

- **Industrial Systems**: `libdivsufsort` & `libsais` (high-throughput SA-IS), `bsdiff` / Chromium `Courgette` (binary executable delta patching via suffix sorting), and Google Research LLM pretraining substring deduplication (ACL 2022 over `C4` / `The Pile`).
- **Curriculum Connections**:
  - [`00-prerequisites/elementary-algorithms`](../../../../00-prerequisites/elementary-algorithms/README.md): Counting sort, radix sort, and binary search.
  - [`03-beyond-tda/branches/18-computational-biology-and-genomics`](../../18-computational-biology-and-genomics/README.md): FM-index and pangenome alignment built directly over SA-IS suffix arrays.
  - [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms`](../../24-parallel-and-cache-oblivious-algorithms/README.md): External-memory / parallel DC3 skew sorting.
- **Verified Primary Literature**:
  - Ukkonen (1995, `[ukkonen1995online]`, DOI `10.1007/BF01206331`).
  - Kasai et al. (2001, `[kasai2001linear]`, DOI `10.1007/3-540-48194-X_17`).
  - Kärkkäinen, Sanders & Burkhardt (2006, `[karkkainen2006linear]`, DOI `10.1145/1217856.1217858`).
  - Nong, Zhang & Chan (2011, `[nong2011two]`, DOI `10.1109/TC.2010.188`).

---

## Stage P — Research Frontier & Mastery Checklist

- **Frontier Connection**: For repetitive pangenome collections of $10^3$ haplotypes where raw `SA` ($4n$ bytes) still takes terabytes, Gagie, Navarro, and Prezza (`[gagie2020fully]`) sample `SA` only at BWT run boundaries ($O(r)$ space) while answering `LCP`/locate queries in optimal run-bounded time.
- **Mastery Check**:
  - [ ] Trace Ukkonen's active point and suffix links across a 6-character string with repeated substrings.
  - [ ] Prove why $\le 2n - 1$ nodes suffice for a sentinel-terminated Suffix Tree.
  - [ ] Trace SA-IS L/S classification and all three bucket-induction passes by hand and prove $n_{\text{LMS}} \le \lfloor n/2 \rfloor$.
  - [ ] Prove Kasai's $h_{i+1} \ge h_i - 1$ invariant and verify `UkkonenSuffixTree`, `sais_suffix_array`, `dc3_suffix_array`, and `kasai_lcp` in [`string_algorithms.py`](../string_algorithms.py).
