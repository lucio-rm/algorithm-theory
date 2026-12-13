# Sub-Branch 25.1 — Exact Single- & Multi-Pattern Matching: KMP, Z-Algorithm, Aho–Corasick & Rabin–Karp

> **Parent Treatise**: [Branch 25 Hub (`25-string-algorithms-and-suffix-structures`)](../README.md)  
> **Interactive Lecture Deck**: [`25-string-algorithms-and-suffix-structures.html`](../../../../slides/beyond-tda/25-string-algorithms-and-suffix-structures.html)  
> **Companion Module**: [`string_algorithms.py`](../string_algorithms.py) (`kmp_prefix_function`, `kmp_search`, `z_algorithm`, `z_search`, `AhoCorasick`, `rabin_karp_search`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) ([Problems 1, 2, 3, 4](../exercises/problems.md#problem-1)) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## Stage A — Plain-Language Intuition: Never Re-Read What You Already Know

Suppose you are scanning a 100-gigabyte network stream or genome file looking for the pattern $P = \text{"ababaca"}$. You align $P$ at position $0$ of the text $T$, match the first six characters `"ababa"`, and hit a mismatch on the seventh character `'c'` against $T[6] = \text{'b'}$.

A naive matcher throws away everything it just read, shifts $P$ right by $1$ position, and re-inspects $T[1], T[2], \dots$ from scratch—consuming $\Theta(nm)$ time on inputs like $T = a^n$, $P = a^{m-1}b$. Yet you *already know* the six text characters behind your cursor are `"ababab"`! Why re-read them?

1. **Border-Driven Fallback (KMP)**: Because the matched prefix `"ababa"` ends with `"aba"`, which is *also* a prefix of $P$, the next viable shift can immediately keep `"aba"` aligned and compare $P[3] = \text{'b'}$ against $T[6]$ without ever moving the text pointer backward.
2. **Z-Boxes ($Z$-Algorithm)**: Instead of storing proper borders for every prefix, record the longest substring starting at each position $i$ that matches a prefix of the whole string. Remembering the rightmost matched window $[l, r]$ lets us copy earlier prefix comparisons in $O(1)$ time until $i$ passes $r$.
3. **Dictionary Failure + Output Links (Aho–Corasick)**: When searching for $k$ patterns simultaneously—as in intrusion detection or antivirus engines—merge all patterns into one prefix trie and attach KMP-style failure edges plus compressed dictionary output links so one pass scans the text for *all* $k$ patterns at once.
4. **Polynomial Fingerprinting (Rabin–Karp)**: Map every length-$m$ window to an integer modulo a prime $p$ via Horner's rule so shifting the window updates the hash in $O(1)$ operations, performing exact comparison only when fingerprints collide.

---

## Stage B — Historical Genesis & Intellectual Lineage

- **1975 (Multi-Pattern Automaton)**: Alfred V. Aho and Margaret J. Corasick (`[aho1975efficient]`) built the finite-state dictionary matching machine for bibliographic keyword search, generalizing single-pattern border fallback to tries and introducing output chains.
- **1977 (Single-Pattern Linear Worst-Case Bound)**: Donald E. Knuth, James H. Morris Jr., and Vaughan R. Pratt (`[knuth1977fast]`) formalized the prefix function $\pi$ and proved the tight $\le 2n$ comparison bound independently of alphabet size.
- **1987 (Rolling Polynomial Fingerprints)**: Richard M. Karp and Michael O. Rabin (`[karp1987efficient]`) invented randomized rolling-hash pattern matching, showing how modular polynomial evaluation extends effortlessly to multi-pattern matching of equal length and 2D submatrix search.
- **1997 (Z-Box Fundamental Preprocessing)**: Dan Gusfield (`[gusfield1997algorithms]`) popularized the $Z$-algorithm as a single unifying linear-time primitive for exact matching, KMP-equivalent border calculation, and string period detection.

---

## Stage C — Concrete Motivating Problem

Given:
- Text $T \in \Sigma^n$ and either a single pattern $P \in \Sigma^m$ or a dictionary $\mathcal{P} = \{P_1, \dots, P_k\}$ of non-empty patterns with $M = \sum_{r=1}^k |P_r|$.
- **Exact Single-Pattern Matching**: Output all sorted indices $s \in \{0, \dots, n - m\}$ such that $T[s..s+m-1] = P$ in $O(n + m)$ deterministic worst-case time (KMP / Z) or $O(n + m)$ expected time with exact verification (Las Vegas Rabin–Karp).
- **Multi-Pattern Dictionary Matching**: Output all $(s, r, P_r)$ such that $T[s..s+|P_r|-1] = P_r$ in $O(n + M + z)$ time where $z$ is the number of reported occurrences.

---

## Stage D — Worked Numerical & Symbolic Examples

### 1. KMP Prefix Function Trace on $P = \text{"ababcabab"}$ ($m = 9$)
Initialize $\pi[0] = 0$, $j = 0$:
- $i = 1$ (`b`): $P[1]=\text{'b'} \neq P[0]=\text{'a'} \implies \pi[1] = 0$.
- $i = 2$ (`a`): $P[2]=P[0]=\text{'a'} \implies j = 1, \pi[2] = 1$.
- $i = 3$ (`b`): $P[3]=P[1]=\text{'b'} \implies j = 2, \pi[3] = 2$.
- $i = 4$ (`c`): $P[4]=\text{'c'} \neq P[2]=\text{'a'} \implies j = \pi[1] = 0$, and $P[4] \neq P[0] \implies \pi[4] = 0$.
- $i = 5..8$ (`a, b, a, b`): sequentially match $P[0..3]$, giving $\pi[5]=1, \pi[6]=2, \pi[7]=3, \pi[8]=4$.
- Result: $\pi = [0, 0, 1, 2, 0, 1, 2, 3, 4]$. The proper borders of $P$ are $\pi[8] = 4$ (`"abab"`), $\pi[3] = 2$ (`"ab"`), and $\pi[1] = 0$ (empty).

### 2. Z-Array Trace on $S = \text{"aabxaabxcaabxaabxay"}$
- $Z[0] = 0$, $l = r = 0$.
- $i = 1$ (`a`): matches $S[0]=\text{'a'}$, mismatch at $S[1]=\text{'a'} \neq S[2]=\text{'b'} \implies Z[1] = 1$, $[l, r] = [1, 1]$.
- $i = 2, 3$ (`b, x`): mismatch at offset $0 \implies Z[2] = Z[3] = 0$.
- $i = 4$ (`a`): $i > r$, explicitly compares $S[0..3]=\text{"aabx"}$ with $S[4..7]=\text{"aabx"}$, mismatches at $S[4]=\text{'a'} \neq S[8]=\text{'c'} \implies Z[4] = 4$, $[l, r] = [4, 7]$.
- $i = 5$ (`a`): inside $[4, 7]$! $k = i - l = 1$, $Z[1] = 1 < r - i + 1 = 3 \implies Z[5] = 1$ in **zero comparisons**!
- $i = 6, 7$: $k = 2, 3$, $Z[2] = Z[3] = 0 < r - i + 1 \implies Z[6] = Z[7] = 0$ in **zero comparisons**!
- Prefix: `Z[:9] == [0, 1, 0, 0, 4, 1, 0, 0, 0]`.

### 3. Aho–Corasick Trace on $\mathcal{P} = \{\text{"he"}, \text{"she"}, \text{"hers"}, \text{"his"}\}$ and $T = \text{"ushers"}$
- Trie states: `0=root`, `1="h"`, `2="he"*`, `3="her"`, `4="hers"*`, `5="hi"`, `6="his"*`, `7="s"`, `8="sh"`, `9="she"*`.
- BFS failure & dictionary links:
  - Depth 1: `fail[1]=0`, `fail[7]=0`.
  - Depth 2: `fail[2]=0`, `fail[5]=0`, `fail[8]=1 ("h")` (`dict_link[8]=0`).
  - Depth 3: `fail[3]=0`, `fail[6]=7 ("s")`, `fail[9]=2 ("he")`! Since `outputs[2]` is non-empty, `dict_link[9] = 2`!
- Scanning `"ushers"`:
  - `u` $\to 0$, `s` $\to 7$, `h` $\to 8$, `e` $\to 9$ (outputs `"she"` at index `1` and via `dict_link[9]=2` outputs `"he"` at index `2`!), `r`: `r` not in `children[9]` $\to$ `fail[9]=2` $\to$ `children[2]['r']=3`, `s` $\to 4$ (outputs `"hers"` at index `2`).

---

## Stage E — Visual Walkthrough & State Trace

```
  AHO-CORASICK AUTOMATON FOR {"he", "she", "hers", "his"}
  ───────────────────────────────────────────────────────
            'h'           'e'           'r'           's'
     (0) ────────► (1) ────────► (2*) ────────► (3) ────────► (4*)
      │             ▲ \                         "her"        "hers"
      │'s'          │  \'i'
      ▼             │   ▼
     (7)           fail (5) ──'s'──► (6*)
      │             │                "his"
      │'h'          │
      ▼             │   'e'
     (8) ───────────┴──────────► (9*) ══[dict_link / fail]══► (2*)
     "sh"                        "she"                        "he"
```

---

## Stage F — Necessary Mathematical Foundations

1. **Borders and Periods**: A string $u$ is a *proper border* of $X$ ($|u| < |X|$) iff $u$ is both a prefix and a suffix of $X$. Every border of length $b$ induces a period $p = |X| - b$: $X[t] = X[t + p]$ for all $0 \le t < b$.
2. **Fine–Wilf Periodicity Lemma**: If $X$ has periods $p$ and $q$ and $|X| \ge p + q - \gcd(p, q)$, then $\gcd(p, q)$ is also a period of $X$.
3. **Polynomial Ring Hashing over $\mathbb{F}_p$**: Identify characters $c \in \Sigma$ with integers $\phi(c) \in \{0, \dots, p-1\}$ for a prime $p$. Define the fingerprint polynomial of $X[0..m-1]$ at base $r \in \mathbb{F}_p$:
   $$H_r(X) = \sum_{t=0}^{m-1} \phi(X[t])\, r^{m - 1 - t} \pmod p.$$

---

## Stage G — Formal Definitions & Notation

| Symbol | Formal Definition |
| :--- | :--- |
| $\pi[q]$ | $\max\{k \in [0, q] : P[0..k-1] = P[q-k+1..q]\}$ for $0 \le q < m$. |
| $Z[i]$ | $\max\{k \in [0, n-i] : S[0..k-1] = S[i..i+k-1]\}$ for $1 \le i < n$; $Z[0] = 0$. |
| $Z$-box $[l, r]$ | Interval $[i, i + Z[i] - 1]$ with $Z[i] > 0$ maximizing right endpoint $r$ among indices $< \text{cur}$. |
| $\delta_{\text{AC}}(u, c)$ | Trie transition `children[u][c]` if present, else `fail[u]` recursively until reaching `0`. |
| `dict_link[u]` | Longest strict suffix state of $u$ on the `fail` chain having `outputs != []` (else `0`). |

---

## Stage H — Algorithm Construction & Loop Invariants

1. **KMP Prefix & Search Loop Invariant**:
   - *Initialization*: $j = 0$ before $i = 0$ ($0$ matched characters).
   - *Maintenance*: Before reading $T[i]$, $j$ equals the length of the longest prefix of $P$ matching a suffix of $T[0..i-1]$. While $j > 0$ and $T[i] \neq P[j]$, setting $j \leftarrow \pi[j-1]$ moves strictly down the complete ordered list of borders of $P[0..j-1]$ until finding the longest border extendable by $T[i]$ (or $j = 0$). If $T[i] = P[j]$, $j$ increments by $1$; if $j = m$, record match $i - m + 1$ and fall back $j \leftarrow \pi[m-1]$ to preserve the proper-prefix invariant.
2. **Z-Algorithm Box Invariant**:
   - *Maintenance*: Before index $i \ge 1$, $[l, r]$ satisfies $l < i$, $S[l..r] = S[0..r-l]$, and $r$ is maximal among all previous indices with $Z > 0$. If $i \le r$, then $S[i..r] = S[i-l..r-l]$, so $Z[i] \ge \min(r - i + 1, Z[i-l])$. Moreover, if $Z[i-l] < r - i + 1$, then the mismatch at $S[Z[i-l]] \neq S[i - l + Z[i-l]]$ proves $Z[i] = Z[i-l]$ immediately without entering the `while` loop!
3. **Rabin–Karp Sliding Update**:
   - With precomputed $B^{m-1} \bmod p$, advancing from $T[i..i+m-1]$ to $T[i+1..i+m]$ executes:
     $$H(T[i+1..i+m]) \equiv \big(H(T[i..i+m-1]) - \phi(T[i]) B^{m-1}\big) \cdot B + \phi(T[i+m]) \pmod p.$$

---

## Stage I — Formal Theorem Statements with Explicit Assumptions

- **Theorem 25.1.1 (KMP Completeness & $\le 2n$ Comparisons, `[knuth1977fast]`)**: Over any equality-test alphabet $\Sigma$, `kmp_prefix_function(P)` runs in $\le 2m$ comparisons and `kmp_search(T, P)` finds all exact occurrences in $\le 2n$ comparisons and $O(m)$ space.
- **Theorem 25.1.2 (Z-Algorithm Linearity & KMP Equivalence, `[gusfield1997algorithms]`)**: `z_algorithm(S)` computes $Z[0..n-1]$ in at most $2n$ character comparisons and $O(n)$ time; moreover, $Z$ and $\pi$ are inter-convertible in $O(n)$ deterministic time.
- **Theorem 25.1.3 (Aho–Corasick Dictionary Bound, `[aho1975efficient]`)**: For $k$ non-empty patterns of total length $M$ over constant $|\Sigma|$ (or $O(\log |\Sigma|)$ ordered map transitions), `AhoCorasick.build()` runs in $O(M)$ time and `search(T)` emits all $z$ occurrences in $O(n + z)$ time.
- **Theorem 25.1.4 (Rabin–Karp Polynomial Collision Bound, `[karp1987efficient]`)**: If $X \neq Y \in \Sigma^m$ ($\Sigma \subseteq \{0, \dots, p-1\}$, $p$ prime) and base $r$ is chosen uniformly at random from $\mathbb{F}_p$, then $\Pr_r[H_r(X) = H_r(Y)] \le \frac{m-1}{p}$.

---

## Stage J — Step-by-Step Rigorous Proofs

1. **Proof of Theorem 25.1.1 (KMP $\le 2n$ Potential)**: Let $\Phi_i = j \ge 0$ be the state before step $i \in \{0, \dots, n-1\}$. Every mismatch inside the `while` loop updates $j \leftarrow \pi[j-1] \le j - 1$, strictly decreasing $\Phi$ by $\ge 1$. The single `if T[i] == P[j]` branch increases $\Phi$ by at most $+1$ (and on $j = m$, resetting $j \leftarrow \pi[m-1] \le m-1$ decreases $\Phi$). Since $\Phi_0 = 0$ and $\Phi_n \ge 0$, total `while` iterations across the scan are at most $n - \Phi_n \le n$, plus $n$ outer tests $\implies \le 2n$ comparisons. $\blacksquare$
2. **Proof of Theorem 25.1.2 (Z-Algorithm $O(n)$ Bound)**: Whenever the `while` loop advances $Z[i]$ past $r$, the new box satisfies $r_{\text{new}} = i + Z[i] - 1 > r_{\text{old}}$. Every successful comparison inside `while` strictly increments the maximum seen right endpoint $r$ (which starts at $0$ and never exceeds $n-1$), so successful character comparisons are at most $n$. Each outer step $i$ suffers at most $1$ terminating mismatch in `while`, giving $\le 2n$ comparisons total! $\blacksquare$
3. **Proof of Theorem 25.1.3 (Aho–Corasick Output-Link $O(n + z)$)**: Exactly as in KMP, state depth $\Phi = \text{depth}(\text{state})$ grows by at most $+1$ per input character and drops by $\ge 1$ per `fail` traversal, bounding failure hops by $n$. At each step, `out_state = state` jumps along `dict_link` only to states with $|\text{outputs}[\text{out\_state}]| \ge 1$ (except possibly the initial check on `state` itself, which costs $O(1)$ per character). Therefore total `dict_link` hops across the entire text cannot exceed $n + z$. $\blacksquare$
4. **Proof of Theorem 25.1.4 (Rabin–Karp Schwartz–Zippel Bound)**: View $F(x) = H_x(X) - H_x(Y) = \sum_{t=0}^{m-1} (\phi(X[t]) - \phi(Y[t])) x^{m-1-t} \in \mathbb{F}_p[x]$. Because $X \neq Y$ and $\phi$ is injective on $\{0, \dots, p-1\}$, $F(x)$ is a non-zero polynomial of degree $\le m - 1$ over the field $\mathbb{F}_p$. By Lagrange's root theorem (univariate Schwartz–Zippel), $F$ has at most $m-1$ roots in $\mathbb{F}_p$, so $\Pr_r[F(r) = 0] \le \frac{m-1}{p}$. $\blacksquare$

---

## Stage K — Complexity Derivations

| Method | Preprocessing | Search Time | Extra Space | Worst-Case Guarantee |
| :--- | :--- | :--- | :--- | :--- |
| **KMP** | $\Theta(m)$ | $\Theta(n)$ ($\le 2n$ comps) | $\Theta(m)$ | Deterministic |
| **Z-Algorithm** | — (runs on $P\#T$) | $\Theta(n + m)$ ($\le 2(n+m)$ comps) | $\Theta(n + m)$ (or $\Theta(m)$ streamed) | Deterministic |
| **Aho–Corasick** | $\Theta(M \log \lvert \Sigma \rvert)$ | $\Theta(n + z)$ | $\Theta(M)$ | Deterministic |
| **Rabin–Karp (Las Vegas)** | $\Theta(m)$ | $O(n + m)$ expected; $\Theta(nm)$ worst | $O(1)$ | Randomized (exact output) |

- **Streaming Memory Trade-off**: Notice that `z_search(T, P)` concatenates $P + \text{sep} + T$ using $\Theta(n + m)$ memory, whereas `kmp_search(T, P)` only builds $\pi$ on $P$ and scans $T$ in **$O(m)$ working space**—critical when $T$ is a multi-gigabyte disk or network stream.

---

## Stage L — Edge Cases, Pathological Inputs & Counterexamples

1. **Empty Pattern $P = \text{""}$**: By convention, `kmp_search(T, "")`, `z_search(T, "")`, and `rabin_karp_search(T, "")` match at all $n + 1$ cursor positions `[0, 1, ..., n]`; `AhoCorasick.add_pattern("")` raises `ValueError` to prevent infinite empty matches at every character.
2. **Aho–Corasick Failure-Chain Bottleneck**: Omitting `dict_link` and scanning `fail[state]` to `root` on dictionary $\{a^k, a^{k-1}b\}$ over $T = a^n$ triggers $\Theta(nk)$ wasted failure-chain walks even when zero matches occur!
3. **Sentinel Collision in `z_search`**: Concatenating `P + "$" + T` silently produces false matches if `'$'` occurs inside $T$ or $P$; `string_algorithms.py` uses `_choose_unused_sentinel((text, pattern))` to select a character absent from both strings.
4. **Rabin–Karp Fixed Modulus Vulnerability**: With fixed base and $2^{64}$ arithmetic, Thue–Morse words collide deterministically at every offset, forcing $\Theta(nm)$ equality checks. Randomized prime moduli or double hashing mitigate collisions w.h.p.

---

## Stage M — Runnable Python Correspondence (`string_algorithms.py`)

- `kmp_prefix_function(pattern)` and `kmp_search(text, pattern)`: Exact border table and streaming $O(n+m)$ matcher.
- `z_algorithm(s)` and `z_search(text, pattern)`: $[l, r]$ Z-box computation and sentinel-safe search.
- `AhoCorasick(patterns)`: Dictionary trie with BFS `fail` and `dict_link` output-chain shortcuts returning sorted `(start_index, pattern_id, pattern)` tuples.
- `rabin_karp_search(text, pattern, base=257, mod=2_147_483_647)`: Rolling-hash matcher with exact substring verification.

---

## Stage N — Graded Exercises

- Practice tracing, proofs, and implementations in [`exercises/problems.md`](../exercises/problems.md):
  - [Problem 1 (Level 0)](../exercises/problems.md#problem-1): KMP Prefix Function $\pi$, Border Chain Enumeration & Text Scan Trace.
  - [Problem 2 (Level 1)](../exercises/problems.md#problem-2): Z-Algorithm Box Trace & Bijection with KMP Prefix Function.
  - [Problem 3 (Level 2)](../exercises/problems.md#problem-3): Aho–Corasick Failure Links vs. Output-Link Compression ($\Theta(nm)$ Counterexample).
  - [Problem 4 (Level 2)](../exercises/problems.md#problem-4): Rabin–Karp Polynomial Collision Bound over $\mathbb{F}_p$ & Thue–Morse Pathology.

---

## Stage O — Multiverse Connections & Verified Bibliography

- **Industrial Systems**: Network Intrusion Detection Systems (`Snort`, `Suricata`), antivirus engines (`ClamAV`), and WAF firewalls (`Cloudflare`, Intel `Hyperscan`) compile multi-pattern signature rules into Aho–Corasick DFAs to avoid catastrophic backtracking (`ReDoS`).
- **Curriculum Connections**:
  - [`01-core-tda/randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md): Las Vegas vs. Monte Carlo amplification & Schwartz–Zippel polynomial testing.
  - [`00-prerequisites/data-structures`](../../../../00-prerequisites/data-structures/README.md): Trie structures and amortized potential analysis.
- **Verified Primary Literature**:
  - Aho & Corasick (1975, `[aho1975efficient]`, DOI `10.1145/360825.360855`).
  - Knuth, Morris & Pratt (1977, `[knuth1977fast]`, DOI `10.1137/0206024`).
  - Karp & Rabin (1987, `[karp1987efficient]`, DOI `10.1147/rd.312.0249`).
  - Gusfield (1997, `[gusfield1997algorithms]`, DOI `10.1017/CBO9780511574931`).

---

## Stage P — Research Frontier & Mastery Checklist

- **Frontier Connection**: While exact linear-time pattern matching is completely settled ($O(n+m)$, matching Rivest's $\Omega(n)$ worst-case character-inspection bound), *approximate* matching (edit distance, Sequence-to-DAG matching) faces SETH $\Omega(n^{2-o(1)})$ conditional barriers (`[backurs2015edit]`, `[equi2019complexity]`).
- **Mastery Check**:
  - [ ] Compute $\pi[0..m-1]$ and $Z[0..n-1]$ by hand and convert between $\pi$ and $Z$ in $O(n)$ time.
  - [ ] Prove the $\le 2n$ amortized comparison bound for both KMP and the Z-algorithm.
  - [ ] Construct an Aho–Corasick automaton with `fail` and `dict_link` pointers and show why `dict_link` prevents $\Theta(nm)$ blowup.
  - [ ] Prove the $(m-1)/p$ rolling-hash collision bound over $\mathbb{F}_p$ and test all functions in [`string_algorithms.py`](../string_algorithms.py).
