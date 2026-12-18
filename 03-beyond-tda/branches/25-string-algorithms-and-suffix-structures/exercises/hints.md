# String Algorithms, Pattern Matching & Combinatorics on Words — Pedagogical Hints (`hints.md`)

**Branch**: [`03-beyond-tda/branches/25-string-algorithms-and-suffix-structures`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Solutions**: [`solutions.md`](./solutions.md)

---

## Hint 1: KMP Prefix Function $\pi$, Border Chain Enumeration & Text Scan Trace <a id="hint-1"></a>
- **Tier 1 (Conceptual)**: $\pi[i]$ records the length of the longest *proper* prefix of $P[0..i]$ that equals a suffix of $P[0..i]$. Whenever the next character fails to extend the current border length $j$, fallback steps to the next shorter border $\pi[j-1]$.
- **Tier 2 (Structural)**: Every proper border of $P[0..q]$ that is shorter than $\pi[q]$ must also be a proper border of $P[0..\pi[q]-1]$ itself! Hence iterating $b \leftarrow \pi[b-1]$ starting at $b = \pi[m-1]$ visits *all* proper borders in descending order.
- **Tier 3 (Analytical)**: On `"ababcabab"`, $\pi = [0, 0, 1, 2, 0, 1, 2, 3, 4]$. The non-empty borders of `"ababcabab"` have lengths $\pi[8]=4$ (`"abab"`) and $\pi[3]=2$ (`"ab"`), giving smallest period $p = 9 - 4 = 5$. When `j == 9` matches in `T`, resetting `j = pi[8] = 4` immediately detects overlapping matches!
- **Links**: [Problem 1](./problems.md#problem-1) | [Solution 1](./solutions.md#solution-1)

---

## Hint 2: Gusfield's $Z$-Algorithm Box Trace & Bijection with KMP Prefix Function <a id="hint-2"></a>
- **Tier 1 (Conceptual)**: When index $i$ falls inside the active $Z$-box $[l, r]$ (where $S[l..r] = S[0..r-l]$), comparing $S[i..]$ with $S[0..]$ is identical to comparing $S[i-l..]$ with $S[0..]$ up to the right boundary $r$.
- **Tier 2 (Structural)**: If $Z[i-l] < r - i + 1$, the mismatch stopping $Z[i-l]$ occurs strictly *before* index $r$, so $Z[i] = Z[i-l]$ without any character comparisons! Only when $Z[i-l] \ge r - i + 1$ can $Z[i]$ extend past $r$ via the `while` loop.
- **Tier 3 (Analytical)**: For `z_to_pi`, any $Z[i] > 0$ certifies that the substring of length $Z[i]$ ending at index $k = i + Z[i] - 1$ matches the prefix $P[0..Z[i]-1]$, so $\pi[k] \ge Z[i]$. Furthermore, if $\pi[k+1] = L$, dropping the last character gives a border of length $L - 1$ ending at $k$, so $\pi[k] \ge \pi[k+1] - 1$.
- **Links**: [Problem 2](./problems.md#problem-2) | [Solution 2](./solutions.md#solution-2)

---

## Hint 3: Aho–Corasick Automaton: Failure Links vs. Dictionary Output-Link Compression <a id="hint-3"></a>
- **Tier 1 (Conceptual)**: `fail[u]` points to the deepest state in the trie representing a proper suffix of state $u$'s string. If `fail[u]` is not an accepting pattern state, scanning up `fail` chains at every text position wastes time visiting empty nodes.
- **Tier 2 (Structural)**: Set `dict_link[v] = fail[v]` when `outputs[fail[v]]` is non-empty, and `dict_link[v] = dict_link[fail[v]]` otherwise during BFS.
- **Tier 3 (Analytical)**: On dictionary $\mathcal{P}_k = \{a^k c_1, a^{k-1} c_2, \dots, a c_k\}$ (disjoint sentinel suffixes $c_r \neq a$) and text $T = a^n$, the automaton stays near depth $k-1$ and traverses `fail` links `k-1 -> k-2 -> ... -> 0` at every character if `search` walks the full failure chain instead of using `dict_link`, paying $\Theta(n k)$ time even when $z = 0$ matches exist.
- **Links**: [Problem 3](./problems.md#problem-3) | [Solution 3](./solutions.md#solution-3)

---

## Hint 4: Rabin–Karp Rolling-Hash Collision Bounds over $\mathbb{F}_p$ & Thue–Morse Counterexamples <a id="hint-4"></a>
- **Tier 1 (Conceptual)**: Two distinct strings $X \neq Y$ of length $m$ define two distinct polynomials of degree $\le m - 1$ over $\mathbb{F}_p$. Their difference is a non-zero polynomial of degree $\le m - 1$.
- **Tier 2 (Structural)**: By Lagrange's theorem, a non-zero polynomial of degree $\le m-1$ over a field $\mathbb{F}_p$ has at most $m-1$ roots, bounding $\Pr[H_r(X) = H_r(Y)] \le (m-1)/p$.
- **Tier 3 (Analytical)**: For Thue–Morse words $A_k, B_k$ of length $2^k$, write $\Delta = \phi(A_0) - \phi(B_0)$. Then $H_B(A_k) - H_B(B_k) = \Delta \prod_{t=0}^{k-1} (1 - B^{2^t})$. Because $v_2(257 - 1) = 8$ and $v_2(1 - B^{2^t}) = 8 + t$, the $2$-adic valuation sums to $\sum_{t=0}^{k-1}(8+t) = 63$ at $k = 6$ (hitting $64$ whenever $2 \mid \Delta$, e.g. `{"a", "c"}`, and hitting $70 \ge 64$ at $k = 7$, length $128$, for any characters including `{"a", "b"}`).
- **Links**: [Problem 4](./problems.md#problem-4) | [Solution 4](./solutions.md#solution-4)

---

## Hint 5: Ukkonen's Online Suffix Tree: Rule 2 Splits, Rule 3 Showstoppers & $\le 2n - 1$ Node Bound <a id="hint-5"></a>
- **Tier 1 (Conceptual)**: Because the sentinel $\$$ is unique and occurs only at the end, no suffix can be a prefix of another suffix, forcing a strict 1-to-1 bijection between the $n$ suffixes and the $n$ tree leaves.
- **Tier 2 (Structural)**: Every internal node has at least $2$ children. Merging two leaves under an internal node eliminates $2$ leaves and creates $1$ leaf-like unit; inductively, a tree with $n$ leaves and internal branching $\ge 2$ has at most $n - 1$ internal nodes.
- **Tier 3 (Analytical)**: During phase `pos`, when Rule 2 splits edge $c\alpha$ at `split_new`, `remainder` decrements and the active point follows `suffix_link` (or drops length by $1$ at `root`) to the locus of $\alpha$. On the very next loop step, the locus of $\alpha$ is either already an explicit internal node or gets split right then (or Rule 3 triggers because $\alpha + \text{ch}$ already existed under an existing internal node!), so `last_new_node.suffix_link` is always assigned within the same phase.
- **Links**: [Problem 5](./problems.md#problem-5) | [Solution 5](./solutions.md#solution-5)

---

## Hint 6: SA-IS Induced Sorting: L/S Classification, LMS Bound & Three-Pass Proof <a id="hint-6"></a>
- **Tier 1 (Conceptual)**: $t[i]$ compares $S[i..]$ vs $S[i+1..]$ using only $S[i]$ vs $S[i+1]$ (and $t[i+1]$ when $S[i] == S[i+1]$).
- **Tier 2 (Structural)**: Two LMS positions cannot be consecutive because $i$ is LMS iff $t[i-1]=L$ and $t[i]=S$; if $i$ is LMS then $t[i] = S \neq L$, disqualifying $i+1$.
- **Tier 3 (Analytical)**: Inside bucket $c$, let $S[i..]$ be $L$-type and $S[j..]$ be $S$-type ($S[i]=S[j]=c$). Following equal characters $c^r$, the $L$-suffix must eventually drop to a smaller char $< c$ while the $S$-suffix must climb to a larger char $> c$ (if one runs out of $c$'s first, that immediately separates them, forcing $S[i..] <_{\text{lex}} S[j..]$!). In Pass 2, any $L$-type $j-1$ satisfies $S[j-1..] > S[j..]$, so `j` already sits to the left of where `j-1` lands!
- **Links**: [Problem 6](./problems.md#problem-6) | [Solution 6](./solutions.md#solution-6)

---

## Hint 7: Kasai's $O(n)$ LCP Array Proof & $O(m + \log n)$ LCP-Accelerated Suffix Array Search <a id="hint-7"></a>
- **Tier 1 (Conceptual)**: Look at $S[i..]$ and its predecessor $S[j..]$ in `SA`. Removing their shared first character shifts them to $S[i+1..]$ and $S[j+1..]$ while preserving their relative lexicographic order!
- **Tier 2 (Structural)**: Because $S[j+1..] <_{\text{lex}} S[i+1..]$, every suffix positioned between them in `SA`—including $S[i+1..]$'s immediate predecessor $\text{SA}[\text{rank}[i+1]-1]$—shares at least $\operatorname{lcp}(S[j+1..], S[i+1..]) = h - 1$ characters with $S[i+1..]$.
- **Tier 3 (Analytical)**: During binary search `[L, R]` over `SA` for pattern $P$, keep `l = lcp(P, SA[L])` and `r = lcp(P, SA[R])`. At `M = (L + R) // 2`, if `l >= r` and we have `LLCP[M] = LCE(SA[L], SA[M])`: if `LLCP[M] > l`, `SA[M]` shares more with `SA[L]` than `P` does, so $P$ lies strictly right of `M` in $O(1)$ comparisons! If `LLCP[M] < l`, $P$ lies strictly left of `M` in $O(1)$ comparisons! Only when `LLCP[M] == l` do we advance comparisons starting from offset `l`, strictly increasing $\max(l, r) \le m$!
- **Links**: [Problem 7](./problems.md#problem-7) | [Solution 7](./solutions.md#solution-7)

---

## Hint 8: Duval's $O(n)$ Lyndon Factorization & Lexicographically Minimal Cyclic Rotation <a id="hint-8"></a>
- **Tier 1 (Conceptual)**: To prove $u v$ is Lyndon when $u <_{\text{lex}} v$ are both Lyndon, test any non-empty proper suffix $s$ of $uv$ in two cases: starting inside $u$, or starting inside $v$.
- **Tier 2 (Structural)**: If $s$ starts inside $u$ ($s = u' v$ with $u'$ proper suffix of $u$), since $u$ is Lyndon, $u <_{\text{lex}} u'$ and $u$ cannot be a prefix of $u'$ (as $|u| > |u'|$), so $uv <_{\text{lex}} u' v$ already mismatches inside the first $|u'|$ symbols! If $s$ starts inside $v$, $u <_{\text{lex}} v \le_{\text{lex}} s$ directly gives $uv <_{\text{lex}} s$.
- **Tier 3 (Analytical)**: In `min_cyclic_rotation(S)`, running Duval's scan on $S + S$ identifies the unique Lyndon factor starting at `best < n` that reaches or crosses index $n$: any rotation starting inside a non-initial period of that factor cannot beat `best`, while earlier emitted factors were strictly $\ge_{\text{lex}}$ later ones.
- **Links**: [Problem 8](./problems.md#problem-8) | [Solution 8](./solutions.md#solution-8)

---

## Hint 9: Bender–Farach-Colton $\langle O(n), O(1) \rangle$ RMQ & Constant-Time `LCEIndex` <a id="hint-9"></a>
- **Tier 1 (Conceptual)**: In a min-Cartesian tree $T$, every ancestor of both $l$ and $r$ has index in $[l, r]$ (by BST inorder property) and smaller value than its descendants (by min-heap property). Hence $\operatorname{LCA}_T(l, r)$ is the unique minimum in $A[l..r]$!
- **Tier 2 (Structural)**: In an Euler tour recording each edge traversal up and down $T$, consecutive nodes differ by one edge in depth, guaranteeing $|D[i+1] - D[i]| = 1$.
- **Tier 3 (Analytical)**: With $b = \lfloor \frac{1}{2}\log_2 m \rfloor$, the number of blocks is $m' \le \frac{2m}{\log_2 m}$, so the Sparse Table uses $m' \log_2 m' = O(m)$ space and time. Meanwhile, each normalized block is encoded by $b - 1$ sign bits ($\le 2^{b-1} \le \sqrt{m}$ masks), and building a $b \times b$ lookup table per distinct mask costs $O(\sqrt{m} \log^2 m) = o(m)$.
- **Links**: [Problem 9](./problems.md#problem-9) | [Solution 9](./solutions.md#solution-9)

---

## Hint 10: Burrows–Wheeler Transform, `LF`-Mapping Lemma & Sentinel-Free Periodic Root Reduction <a id="hint-10"></a>
- **Tier 1 (Conceptual)**: When two rows end with the same character $c$ in $L$, moving $c$ from the last column to the first column places $c$ in front of the *exact same* length-$(n-1)$ prefixes that already sorted those two rows in $M$!
- **Tier 2 (Structural)**: Because $c = c$, the relative top-to-bottom order of those rows in $F$ equals their relative top-to-bottom order in $L$, proving the $k$-th $c$ in $L$ is the $k$-th $c$ in $F$.
- **Tier 3 (Analytical)**: On periodic $S = w^r$ (`"abab"` $= (\text{"ab"})^2$), a primitive word $w$ has $r = 1$ distinct rotations (all $p = |w|$ rotations of $w$ are distinct!), so no two rotations of $w$ match across $|w|$ characters. Thus sorting suffixes of `w + w + [0]` separates every pair in $[0, |w|-1]$ *before* seeing `[0]`, giving exact cyclic order in $O(n)$ time!
- **Links**: [Problem 10](./problems.md#problem-10) | [Solution 10](./solutions.md#solution-10)

---

## Hint 11: Kangaroo Jumps via `LCEIndex`: $O(nk)$ $k$-Mismatch Search & $O(n)$ All Maximal Palindromes <a id="hint-11"></a>
- **Tier 1 (Conceptual)**: When aligning $P$ at $T[s..s+m-1]$, instead of checking every character one-by-one, ask `LCE` how far $P[p..]$ and $T[s+p..]$ match, then jump directly over the matching block in $O(1)$ time!
- **Tier 2 (Structural)**: Each mismatch advances `p` past the mismatch character and increments `mismatches += 1`. After at most $k + 1$ `LCE` calls, either `p >= m` (valid $\le k$-mismatch hit!) or `mismatches > k` (abort immediately!).
- **Tier 3 (Analytical)**: For odd-length palindromes centered at index $i$ in $S$ ($|S| = n$), a radius $r$ matches iff $S[i..]$ and $S^R[(n-1-i)..]$ share a common prefix of length $r$! Concatenate $S + \text{sep} + S^R$ (using an unused separator) into `LCEIndex`: odd center $i$ checks `lce(i, n + 1 + (n - 1 - i))`, and even gap between $i-1$ and $i$ checks `lce(i, n + 1 + (n - i))`.
- **Links**: [Problem 11](./problems.md#problem-11) | [Solution 11](./solutions.md#solution-11)

---

## Hint 12: FM-Index Backward Search & Run-Length BWT ($r$-Index) Compression on Repetitive Pangenomes <a id="hint-12"></a>
- **Tier 1 (Conceptual)**: All suffixes prefixed by $cQ$ start with $c$ in column $F$ and are immediately preceded by $Q$ in cyclic shifts—meaning they correspond via `LF`-mapping to the rows in $[l, r]$ (suffixes prefixed by $Q$) whose `L` character equals $c$!
- **Tier 2 (Structural)**: By the `LF`-mapping lemma, the indices of $c$ in $L[l..r]$ map to a contiguous block inside the $c$-bucket $[C[c], C[c+1]-1]$ starting at $C[c] + \operatorname{occ}(c, l)$ and ending at $C[c] + \operatorname{occ}(c, r+1) - 1$.
- **Tier 3 (Analytical)**: When $H$ nearly identical genomes of length $L$ are concatenated, identical contexts align adjacent in `SA`, so $B = \text{BWT}$ keeps the same run structure as a single genome plus only $O(\text{mutations} \cdot \log N)$ or $O(\text{SNPs})$ new runs! In `r`-index, given $\text{SA}[i]$, $\text{SA}[i-1]$ is computed in $O(\log\log n)$ from the nearest BWT run-boundary sample without storing the full `SA`.
- **Links**: [Problem 12](./problems.md#problem-12) | [Solution 12](./solutions.md#solution-12)

---

## Hint 13: SETH-Based $\Omega(n^{2-o(1)})$ Lower Bound for Edit Distance & Sequence-to-Graph Alignment <a id="hint-13"></a>
- **Tier 1 (Conceptual)**: An Orthogonal Vectors instance $(a, b) \in \{0, 1\}^d \times \{0, 1\}^d$ wants $\exists (a, b)$ with $\forall t, (a_t, b_t) \neq (1, 1)$. Design small constant-length strings $\operatorname{CG}_A(x)$ and $\operatorname{CG}_B(y)$ whose edit distance is strictly larger when $(x, y) = (1, 1)$ than in the other three cases $(0,0), (0,1), (1,0)$.
- **Tier 2 (Structural)**: Over alphabet `{a, b, c}`, evaluate the 3-character coordinate gadgets $\operatorname{CG}_A(0) = \text{"aaa"}, \operatorname{CG}_A(1) = \text{"aab"}$ and $\operatorname{CG}_B(0) = \text{"aac"}, \operatorname{CG}_B(1) = \text{"aba"}$: notice $(0,0), (0,1), (1,0)$ each have edit distance $1$, whereas $(1,1)$ requires $2$ edits!
- **Tier 3 (Analytical)**: Once coordinate gadgets satisfy $\operatorname{ed}(\operatorname{CG}_A(x), \operatorname{CG}_B(y)) = c_0$ for $x \cdot y = 0$ and $c_1 > c_0$ for $x = y = 1$, separating coordinates with heavy delimiter blocks (`"#" * W`) forces optimal alignments to match coordinate $t$ to coordinate $t$, turning $\operatorname{ed}(\operatorname{VG}_A(a), \operatorname{VG}_B(b))$ into a strict threshold detector for $\langle a, b \rangle = 0$!
- **Links**: [Problem 13](./problems.md#problem-13) | [Solution 13](./solutions.md#solution-13)

---

## Hint 14: Substring Complexity $\delta$-Measure vs. BWT Runs $r$ & Optimal Compressed Text Indexing <a id="hint-14"></a>
- **Tier 1 (Conceptual)**: Reversing a string $S \mapsto S^R$ reverses every length-$k$ substring bijectively, so $d_k(S) = d_k(S^R)$ for every $k \ge 1$.
- **Tier 2 (Structural)**: On a Fibonacci word $F_k$, Sturmian theory gives $d_m(F_k) = m + 1$ for $1 \le m \le |F_{k-1}|$ (and $d_m \le m + 1$ globally), yielding $\delta(F_k) = 2$ (constant!). Remarkably, the *cyclic* sentinel-free BWT of $F_k$ collapses to exactly $2$ runs (`b^... a^...`), whereas appending a terminal sentinel `$` breaks cyclic Sturmian symmetry to produce $\Theta(\log n)$ runs—and on specialized reversed de Bruijn / Kempa–Kociumaka constructions, $r(S)$ and $r(S^R)$ diverge even more sharply relative to $\delta$.
- **Tier 3 (Analytical)**: A suffix $S[\text{SA}[r]..]$ starts a *distinct* length-$k$ substring not appearing earlier in `SA` if and only if it has length $n - \text{SA}[r] \ge k$ AND its shared prefix with $\text{SA}[r-1]$ satisfies $\text{LCP}[r] < k$! Counting all such $r \in \{0, \dots, n-1\}$ computes $d_k(S)$ exactly in $O(n)$ time (and sweeping $k$ with a frequency histogram computes $\delta(S)$ in $O(n)$ total time!).
- **Links**: [Problem 14](./problems.md#problem-14) | [Solution 14](./solutions.md#solution-14)

---

## Hint 15: Deterministic Dynamic LCE Under Cut-and-Paste Operations (`String Synchronizing Sets`) <a id="hint-15"></a>
- **Tier 1 (Conceptual)**: A binary rope (balanced tree over string pieces) stores at every internal node its subtree length `size` and polynomial hash `hash = (left.hash * B^{right.size} + right.hash) mod p`.
- **Tier 2 (Structural)**: Because polynomial hashes compose algebraically under concatenation, extracting the hash of *any* substring `[l, r]` takes $O(\log N)$ rope descent, and binary searching the maximum matching prefix length $L$ of `S[i..]` and `T[j..]` takes $O(\log^2 N)$ total time!
- **Tier 3 (Analytical)**: Deterministic String Synchronizing Sets ($\tau$-SSS) choose anchor positions based purely on a $2\tau$-character neighborhood, ensuring that concatenating or splitting two ropes changes only $O(\tau)$ anchors near the cut boundary—forming a deterministic alternative to randomized Karp–Rabin fingerprints across logarithmic scale hierarchies $\tau = 2^0, 2^1, 2^2, \dots$.
- **Links**: [Problem 15](./problems.md#problem-15) | [Solution 15](./solutions.md#solution-15)
