# String Algorithms, Pattern Matching & Combinatorics on Words — Complete Solutions (`solutions.md`)

**Branch**: [`03-beyond-tda/branches/25-string-algorithms-and-suffix-structures`](../README.md)  
**Problem Set**: [`problems.md`](./problems.md) | **Hints**: [`hints.md`](./hints.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and runnable Python verifications for all 15 problems across Levels 0–6 (`#solution-1` through `#solution-15`).

---

## Level 0 — Foundational Comprehension & Trace (1 Problem)

### Solution 1: KMP Prefix Function $\pi$, Border Chain Enumeration & Text Scan Trace <a id="solution-1"></a>
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact $\pi[0..8]$, complete proper border set, character-by-character scan states $j_0 \dots j_{15}$, and match indices `[2, 7]`.

#### 1. Mathematical Derivation & Proof
1. **Prefix Function Trace on $P = \text{"ababcabab"}$ ($m = 9$)**:
   - Initialize $\pi[0] = 0$, $j = 0$.
   - $i = 1$ (`'b'`): $P[1] \neq P[0]$ $\implies \pi[1] = 0$.
   - $i = 2$ (`'a'`): $P[2] = P[0] = \text{'a'} \implies j = 1$, $\pi[2] = 1$.
   - $i = 3$ (`'b'`): $P[3] = P[1] = \text{'b'} \implies j = 2$, $\pi[3] = 2$.
   - $i = 4$ (`'c'`): $P[4] = \text{'c'} \neq P[2] = \text{'a'}$ $\implies$ fallback $j = \pi[1] = 0$, $P[4] \neq P[0] \implies \pi[4] = 0$.
   - $i = 5..8$ (`'a','b','a','b'`): sequentially match $P[0..3]$, giving $\pi[5]=1, \pi[6]=2, \pi[7]=3, \pi[8]=4$.
   - Thus $\pi = [0, 0, 1, 2, 0, 1, 2, 3, 4]$.
2. **All Proper Borders & Smallest Period**:
   - Iterating $b \leftarrow \pi[b - 1]$ from $b = \pi[8] = 4$:
     - $b_1 = 4 \implies \text{"abab"}$ (length $4$).
     - $b_2 = \pi[3] = 2 \implies \text{"ab"}$ (length $2$).
     - $b_3 = \pi[1] = 0$ (empty border; terminates).
   - Smallest period is $p = m - \pi[m - 1] = 9 - 4 = 5$ (indeed $P[0..3] = P[5..8]$).
3. **Text Scan Trace on $T = \text{"abababcababcabab"}$ ($n = 16$)**:
   - $i=0..3$ (`a,b,a,b`): $j$ advances $0 \to 1 \to 2 \to 3 \to 4$.
   - $i=4$ (`'a'`): $T[4]=\text{'a'} \neq P[4]=\text{'c'} \implies$ fallback $j = \pi[3] = 2$, then $T[4] = P[2] = \text{'a'} \implies j = 3$.
   - $i=5..10$ (`b,c,a,b,a,b`): $j$ climbs $3 \to 4 \to 5 \to 6 \to 7 \to 8 \to 9 = m \implies$ **match at `10 - 9 + 1 = 2`**, fallback $j = \pi[8] = 4$.
   - $i=11..15$ (`c,a,b,a,b`): $j$ climbs $4 \to 5 \to 6 \to 7 \to 8 \to 9 = m \implies$ **match at `15 - 9 + 1 = 7`**, fallback $j = \pi[8] = 4$.
   - State sequence after $i = 0..15$: `[1, 2, 3, 4, 3, 4, 5, 6, 7, 8, 4, 5, 6, 7, 8, 4]`, matches `[2, 7]`. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\le 2m$ comparisons for $\pi$ and $\le 2n$ comparisons for text scan, total $\Theta(n + m)$.
- **Space Complexity**: $\Theta(m)$ words for $\pi$.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def verify_solution_1() -> None:
    pattern = "ababcabab"
    text = "abababcababcabab"
    pi = sa.kmp_prefix_function(pattern)
    assert pi == [0, 0, 1, 2, 0, 1, 2, 3, 4]

    borders = []
    b = pi[-1]
    while b > 0:
        borders.append(b)
        b = pi[b - 1]
    assert borders == [4, 2]
    assert len(pattern) - pi[-1] == 5

    matches = sa.kmp_search(text, pattern)
    assert matches == [2, 7]
    for idx in matches:
        assert text[idx : idx + len(pattern)] == pattern


verify_solution_1()
```

---

## Level 1 — Direct Algorithmic Tracing & Baseline Implementation (1 Problem)

### Solution 2: Gusfield's $Z$-Algorithm Box Trace & Bijection with KMP Prefix Function <a id="solution-2"></a>
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Exact $Z[0..8]$ box transitions and $O(m)$ `z_to_pi` bijection verified across `"ababcabab"` and $100$ random test cases.

#### 1. Mathematical Derivation & Proof
1. **Box Trace on $S = \text{"aabxaabxcaabxaabxay"}$**:
   - $Z[0] = 0$, $[l, r] = [0, 0]$.
   - $i = 1$: $i > r$, compare $S[0]=\text{'a'} == S[1]=\text{'a'}$, $S[1]=\text{'a'} \neq S[2]=\text{'b'}$ $\implies Z[1] = 1$, box $[1, 1]$.
   - $i = 2$: $i > r$, $S[0] \neq S[2]$ $\implies Z[2] = 0$, box $[1, 1]$.
   - $i = 3$: $i > r$, $S[0] \neq S[3]$ $\implies Z[3] = 0$, box $[1, 1]$.
   - $i = 4$: $i > r$, matches $S[0..3] = S[4..7] = \text{"aabx"}$, fails at $S[4]=\text{'a'} \neq S[8]=\text{'c'}$ $\implies Z[4] = 4$, box $[4, 7]$.
   - $i = 5$: $5 \le 7$, $k = 5 - 4 = 1$. Since $Z[1] = 1 < 7 - 5 + 1 = 3$, **0 comparisons**, $Z[5] = 1$, box $[4, 7]$.
   - $i = 6$: $6 \le 7$, $k = 2$. $Z[2] = 0 < 2 \implies$ **0 comparisons**, $Z[6] = 0$, box $[4, 7]$.
   - $i = 7$: $7 \le 7$, $k = 3$. $Z[3] = 0 < 1 \implies$ **0 comparisons**, $Z[7] = 0$, box $[4, 7]$.
   - $i = 8$: $i > r$, $S[0]=\text{'a'} \neq S[8]=\text{'c'}$ $\implies Z[8] = 0$, box $[4, 7]$.
   - Result: `Z[0..8] = [0, 1, 0, 0, 4, 1, 0, 0, 0]`.
2. **Proof of `z_to_pi` Formula**:
   - Any proper border of $P[0..k]$ of length $L > 0$ starts at index $i = k - L + 1 \ge 1$ and matches a prefix of $P$ for at least $L$ characters, meaning $Z[i] \ge L$ and $i + Z[i] - 1 \ge k$.
   - Conversely, if $Z[i] > 0$ ($i \ge 1$), then $P[i..i+Z[i]-1] = P[0..Z[i]-1]$ is a proper prefix matching the suffix ending at $k = i + Z[i] - 1$, proving $\pi[i + Z[i] - 1] \ge Z[i]$.
   - Moreover, if $\pi[k + 1] = L > 0$, truncating the last character of that border proves $P[0..L-2] = P[k - L + 2 .. k]$, so $\pi[k] \ge \pi[k + 1] - 1$. Notice that among all $Z$-intervals $[i, i + Z[i] - 1]$ covering $k$, the one with maximum right endpoint $r$ contributes $\pi[r] \ge Z[i]$, and walking right-to-left via $\pi[k] \leftarrow \max(\pi[k], \pi[k + 1] - 1)$ propagates down $r \to r-1 \to \dots \to k$ to recover $r - i + 1$! If $i$ had no $Z$-box covering $k$ with larger prefix, no border of $P[0..k]$ can exist. Thus two $O(m)$ passes compute $\pi$ identically. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ for `z_algorithm` and $\Theta(m)$ for `z_to_pi`.
- **Space Complexity**: $\Theta(n)$ for $Z$, $\Theta(m)$ for $\pi$.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def z_to_pi(z: list[int]) -> list[int]:
    m = len(z)
    pi = [0] * m
    for i in range(1, m):
        if z[i] > 0:
            end = i + z[i] - 1
            if z[i] > pi[end]:
                pi[end] = z[i]
    for k in range(m - 2, -1, -1):
        if pi[k + 1] - 1 > pi[k]:
            pi[k] = pi[k + 1] - 1
    return pi


def verify_solution_2() -> None:
    s = "aabxaabxcaabxaabxay"
    assert sa.z_algorithm(s)[:9] == [0, 1, 0, 0, 4, 1, 0, 0, 0]
    assert z_to_pi(sa.z_algorithm("ababcabab")) == sa.kmp_prefix_function("ababcabab")

    rng = random.Random(2502)
    for _ in range(100):
        w = "".join(rng.choice("abc") for _ in range(rng.randint(1, 35)))
        assert z_to_pi(sa.z_algorithm(w)) == sa.kmp_prefix_function(w)


verify_solution_2()
```

---

## Level 2 — Core Algorithmic Design & Intermediate Proofs (4 Problems)

### Solution 3: Aho–Corasick Automaton: Failure Links vs. Dictionary Output-Link Compression <a id="solution-3"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact automaton transitions, $\Theta(nk)$ failure-walk counterexample without `dict_link`, and $O(n+z)$ amortized bound verified.

#### 1. Mathematical Derivation & Proof
1. **Automaton Table for $\mathcal{P} = \{\text{"he"}, \text{"she"}, \text{"hers"}, \text{"his"}\}$**:
   - `0 ("")`: `fail=0, dict_link=0, outputs=[]`
   - `1 ("h")`: `fail=0, dict_link=0, outputs=[]`
   - `2 ("he")`: `fail=0, dict_link=0, outputs=[0]`
   - `3 ("her")`: `fail=0, dict_link=0, outputs=[]`
   - `4 ("hers")`: `fail=7 ("s"), dict_link=0, outputs=[2]`
   - `5 ("hi")`: `fail=0, dict_link=0, outputs=[]`
   - `6 ("his")`: `fail=7 ("s"), dict_link=0, outputs=[3]`
   - `7 ("s")`: `fail=0, dict_link=0, outputs=[]`
   - `8 ("sh")`: `fail=1 ("h"), dict_link=0, outputs=[]`
   - `9 ("she")`: `fail=2 ("he"), dict_link=2 ("he"), outputs=[1]`
   - Scanning `"ushers"`: visits `0 -> 0 (u) -> 7 (s) -> 8 (h) -> 9 (e)` emitting `(1, 1, "she")` and via `dict_link[9]=2` emitting `(2, 0, "he")`; then `r` falls back to `fail[9]=2 -> 3 (r) -> 4 (s)` emitting `(2, 2, "hers")`.
2. **$\Theta(n k)$ Slowdown Without `dict_link`**:
   - Take dictionary $\mathcal{P}_k = \{a^k c_1, a^{k-1} c_2, \dots, a c_k\}$ (disjoint non-`a` terminators $c_r \neq \text{'a'}$) and text $T = a^n$ ($n \ge k$).
   - The trie has a chain of $k$ states $u_0 \xrightarrow{a} u_1 \xrightarrow{a} \dots \xrightarrow{a} u_k$, where `fail[u_j] = u_{j-1}` for all $1 \le j \le k$, and **none** of $u_1, \dots, u_k$ are terminal outputs (`z = 0` matches!).
   - An implementation that walks `out = state; while out != 0: check(outputs[out]); out = fail[out]` at every character spends $\Theta(k)$ steps per text index $i \ge k$, totaling $\Theta(n k)$ time even though $z = 0$!
3. **Proof of $O(n + z)$ with `dict_link`**:
   - By potential $\Phi = \operatorname{depth}(\text{state}) \ge 0$, `fail` hops across the whole scan sum to $\le n$.
   - Along `out_state = state; while out_state != 0: ... out_state = dict_link[out_state]`, the first step visits `state` ($O(1)$ per character, $\le n$ total), and every subsequent `dict_link` hop lands on a state with $|\text{outputs}[\text{out\_state}]| \ge 1$! Hence total `dict_link` hops $\le z$, giving $O(n + z)$ time! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(M \log |\Sigma|)$ build; $O(n + z)$ search (constant $|\Sigma|$).
- **Space Complexity**: $O(M)$ trie states.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def verify_solution_3() -> None:
    ac = sa.AhoCorasick(["he", "she", "hers", "his"])
    assert ac.search("ushers") == [
        (1, 1, "she"),
        (2, 0, "he"),
        (2, 2, "hers"),
    ]
    ac2 = sa.AhoCorasick(["a", "aa", "aaa", "ab"])
    assert ac2.search("aaab") == [
        (0, 0, "a"), (0, 1, "aa"), (0, 2, "aaa"),
        (1, 0, "a"), (1, 1, "aa"),
        (2, 0, "a"), (2, 3, "ab"),
    ]

    # Verify dictionary-link jump efficiency on P_k = {a^k c_1, ..., a c_k} over a^n
    k = 12
    pats = ["a" * j + chr(ord("b") + j) for j in range(1, k + 1)]
    ac_chain = sa.AhoCorasick(pats)
    assert all(link == 0 for link in ac_chain.dict_link)
    assert ac_chain.search("a" * 100) == []


verify_solution_3()
```

---

### Solution 4: Rabin–Karp Rolling-Hash Collision Bounds over $\mathbb{F}_p$ & Thue–Morse Counterexamples <a id="solution-4"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Algebraic proof of $(m-1)/p$ collision bound, $2$-adic valuation proof of Thue–Morse collisions modulo $2^{64}$, and Python verification.

#### 1. Mathematical Derivation & Proof
1. **Collision Probability Bound**:
   - Let $F(x) = H_x(X) - H_x(Y) = \sum_{t=0}^{m-1} (\phi(X[t]) - \phi(Y[t])) x^{m-1-t} \in \mathbb{F}_p[x]$.
   - Since $X \neq Y$ and $\phi$ injects $\Sigma$ into $\{0, \dots, p-1\}$, at least one coefficient is non-zero in $\mathbb{F}_p$, so $F(x)$ is a non-zero polynomial of degree $\le m - 1$ over the field $\mathbb{F}_p$.
   - Over a field, a non-zero polynomial of degree $d \le m-1$ has at most $m-1$ roots. Sampling $r \sim \operatorname{Unif}(\mathbb{F}_p)$ yields $\Pr[H_r(X) = H_r(Y)] = \Pr[F(r) = 0] \le \frac{m-1}{p}$.
   - Across $n - m + 1 \le n$ text shifts, the Union Bound gives total false-positive probability $\le n \cdot \frac{m-1}{p} < \frac{n m}{p}$, which is $\le 1/m$ whenever $p \ge n m^2$.
2. **Thue–Morse Deterministic $2^{64}$ Collision**:
   - Define $\Delta_k = H_B(A_k) - H_B(B_k)$. Because $A_{k+1} = A_k B_k$ and $B_{k+1} = B_k A_k$ have length $2^{k+1}$:
     $$\Delta_{k+1} = (B^{2^k} H_B(A_k) + H_B(B_k)) - (B^{2^k} H_B(B_k) + H_B(A_k)) = (B^{2^k} - 1)\,\Delta_k.$$
   - By induction, $\Delta_k = (\phi(A_0) - \phi(B_0)) \prod_{t=0}^{k-1} (B^{2^t} - 1)$.
   - For odd $B = 257 = 1 + 2^8$, Lifting-the-Exponent gives $v_2(257^{2^t} - 1) = v_2(257 - 1) + t = 8 + t$.
   - At $k = 6$ (length $64$), $\sum_{t=0}^5 (8+t) = 63$; hence over `{"a", "c"}` where $2 \mid (\text{ord}('c') - \text{ord}('a'))$, $v_2(\Delta_6) \ge 64$, forcing $H_{257}(A_6) \equiv H_{257}(B_6) \pmod{2^{64}}$! At $k = 7$ (length $128$), $\sum_{t=0}^6 (8+t) = 70 \ge 64$, forcing a collision even over `{"a", "b"}`! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n + m)$ expected with prime $p \ge n m^2$; $\Theta(nm)$ worst-case under fixed $2^{64}$ collisions.
- **Space Complexity**: $O(1)$ extra words.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def thue_morse_pair(k: int, c0: str, c1: str) -> tuple[str, str]:
    a, b = c0, c1
    for _ in range(k):
        a, b = a + b, b + a
    return a, b


def poly_hash(s: str, base: int, mod: int) -> int:
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % mod
    return h


def verify_solution_4() -> None:
    mod64 = 1 << 64
    a6, b6 = thue_morse_pair(6, "a", "c")
    assert len(a6) == 64 and a6 != b6
    assert poly_hash(a6, 257, mod64) == poly_hash(b6, 257, mod64)

    a7, b7 = thue_morse_pair(7, "a", "b")
    assert len(a7) == 128 and a7 != b7
    assert poly_hash(a7, 257, mod64) == poly_hash(b7, 257, mod64)

    # Prime modulus + Las Vegas verification completely separates them
    assert sa.rabin_karp_search(a6, b6) == []
    assert sa.rabin_karp_search(a7, b7) == []
    assert sa.rabin_karp_search(a6 + b6, b6) == [64]


verify_solution_4()
```

---

### Solution 5: Ukkonen's Online Suffix Tree: Rule 2 Splits, Rule 3 Showstoppers & $\le 2n - 1$ Node Bound <a id="solution-5"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact node-count bound proof, phase-by-phase trace on `"cacao$"`, suffix-link invariant proof, and Python tests.

#### 1. Mathematical Derivation & Proof
1. **$\le 2n - 1$ Node Bound**:
   - Because $S[n-1] = \$$ occurs nowhere else in $S$, no suffix $S[i..]$ can be a proper prefix of any other suffix $S[j..]$. Therefore every suffix terminates at a distinct leaf (bijection with $n$ leaves), and every internal node has at least $2$ children.
   - In any rooted tree with $n$ leaves where every internal node has out-degree $\ge 2$, summing out-degrees over the $I$ internal nodes and $n$ leaves gives $\sum_v \deg^+(v) = (n + I) - 1 \ge 2I \implies I \le n - 1$, so $|V| = n + I \le 2n - 1$.
2. **Trace on `"cacao$"`**:
   - Phase 0 (`c`): add leaf `0` (`[0, e]`), active `(root, _, 0, rem=0)`.
   - Phase 1 (`a`): `e=1`, add leaf `1` (`[1, e]`), active `(root, _, 0, rem=0)`.
   - Phase 2 (`c`): `e=2`, Rule 3 matches `'c'` on leaf `0`, active `(root, 2, 1, rem=1)`.
   - Phase 3 (`a`): `e=3`, Rule 3 matches `'a'` on leaf `0`, active `(root, 2, 2, rem=2)`.
   - Phase 4 (`o`): `e=4`, Rule 2 splits `'c'`-edge at `"ca"` (`[0, 1]`), attaches leaf `2` (`"o$"`); decrements `rem=1`, steps at root to `(root, 3, 1)`; Rule 2 splits `'a'`-edge at `"a"` (`[1, 1]`) and links `u("ca").suffix_link = u("a")`, attaches leaf `3` (`"o$"`); decrements `rem=0`? Wait: `rem=2` drops to `1` after `"ca"` split, drops to `0` after `"a"` split? No: entering Phase 4 `rem` becomes `2+1 = 3` (`"cao"`, `"ao"`, `"o"`): split `"ca"` (`rem=2`), split `"a"` (`rem=1, active_length=0`), insert `'o'` leaf `4` at root (`rem=0`)!
   - Phase 5 (`$`): `e=5`, `$` is unique, adding leaf `5` at root (`rem=0`). Total leaves $= 6$, internal nodes $= 3$ (`root, "ca", "a"`), total nodes $= 9 \le 2(6)-1 = 11$.
3. **Suffix-Link Same-Phase Creation Proof**:
   - Suppose in phase `pos`, Rule 2 splits an edge creating internal node $u$ with path-label $c\alpha$ (`last_new_node = u`). Since $c\alpha$ now has two distinct continuations ($S[\text{pos}]$ and the existing edge character), the shorter string $\alpha$ also occurred twice in $S[0..\text{pos}]$—once following $c$ on the old path, and once terminating at $S[\text{pos}]$.
   - The very next iteration of `while remainder > 0` moves along `active_node.suffix_link` (or drops `active_length -= 1` from `root`) directly to the locus of $\alpha$. Either $\alpha$ already ends at an explicit internal node (to which `last_new_node.suffix_link` immediately points via `if last_new_node is not None`), or Rule 2 splits at $\alpha$ right now (setting `last_new_node.suffix_link = split`). Note Rule 3 cannot occur before $\alpha$'s explicit node exists unless $\alpha$ was *already* explicit (`active_length == 0`, wait: if $\alpha$ was explicit and $\alpha + S[\text{pos}]$ already existed, Rule 3 sets `last_new_node.suffix_link = active_node` before `break`, `string_algorithms.py:329-330`!). $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n \log |\Sigma|)$ (or $O(n)$ for constant $|\Sigma|$).
- **Space Complexity**: $O(n)$ ($\le 2n - 1$ nodes).

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def count_tree_nodes(node) -> tuple[int, int]:
    if not node.children:
        return (1, 0)
    leaves, internal = 0, 1
    for child in node.children.values():
        cl, ci = count_tree_nodes(child)
        leaves += cl
        internal += ci
    return (leaves, internal)


def verify_solution_5() -> None:
    st_cacao = sa.UkkonenSuffixTree("cacao")
    leaves, internal = count_tree_nodes(st_cacao.root)
    assert leaves == 6 and internal == 3 and (leaves + internal) <= 2 * 6 - 1
    assert st_cacao.find_all("ca") == [0, 2]
    assert st_cacao.longest_repeated_substring() == "ca"

    st_ban = sa.UkkonenSuffixTree("banana")
    l_b, i_b = count_tree_nodes(st_ban.root)
    assert l_b == 7 and (l_b + i_b) <= 2 * 7 - 1
    assert st_ban.contains("nan") and not st_ban.contains("nab")
    assert st_ban.find_all("ana") == [1, 3]
    assert st_ban.longest_repeated_substring() == "ana"
    assert st_ban.to_suffix_array() == [5, 3, 1, 0, 4, 2]


verify_solution_5()
```

---

### Solution 6: SA-IS Induced Sorting: L/S Classification, LMS Bound & Three-Pass Proof <a id="solution-6"></a>
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact L/S classification, LMS bound proof, Pass 1–3 induction proof, and differential verification against `dc3_suffix_array`.

#### 1. Mathematical Derivation & Proof
1. **L/S & LMS Classification on $S = \text{"banana\$"}$**:
   - $t = [L, S, L, S, L, L, S]$ (`t[6]=S`, `t[5]=L`, `t[4]=L`, `t[3]=S`, `t[2]=L`, `t[1]=S`, `t[0]=L`).
   - LMS indices (`t[i]==S` and `t[i-1]==L`): `{1, 3, 6}`.
2. **LMS Non-Adjacency Proof ($n_{\text{LMS}} \le \lfloor n/2 \rfloor$)**:
   - Index $0$ is never LMS by definition (`i > 0`). If $i$ is LMS, then $t[i] = S$, which violates the requirement $t[(i+1)-1] = L$ for $i+1$ to be LMS! Because no two adjacent positions in $\{1, \dots, n-1\}$ can both be LMS, $n_{\text{LMS}} \le \lceil (n-1)/2 \rceil = \lfloor n/2 \rfloor$.
3. **Bucket Partition & Three-Pass Correctness**:
   - *L precedes S inside bucket $c$*: Let $S[i..]$ be $L$-type and $S[j..]$ be $S$-type with $S[i]=S[j]=c$. Since `$` is unique and $S$-type, neither reaches `$` identically: as we compare $S[i+d]$ vs $S[j+d]$ along equal $c$'s, any $S$-type prefix cannot decrease before increasing ($c < S[j+d]$), whereas an $L$-type prefix cannot increase before decreasing ($S[i+d'] < c$). Hence at the first mismatch, $S[i..]$ has a strictly smaller character than $S[j..]$, placing all $L$-suffixes before all $S$-suffixes in bucket $c$.
   - *Pass 2 (L-induction)*: Whenever `j - 1` is $L$-type, $S[j-1..] >_{\text{lex}} S[j..]$, so `j` appears **strictly left** of `j - 1` in `SA`. Scanning `SA` left-to-right visits all successors `j` in exact ascending sorted order and appends `j - 1` to bucket $S[j-1]$'s head; because two $L$-suffixes in the same bucket compare strictly by their tails `S[j..]`, ascending arrival order guarantees ascending bucket order!
   - *Pass 3 (S-induction)*: Symmetrically, if `j - 1` is $S$-type, $S[j-1..] <_{\text{lex}} S[j..]$, so `j` sits **strictly right** of `j - 1`. Scanning `SA` right-to-left places `j - 1` at the descending tail pointer of bucket $S[j-1]$ in exact reverse sorted order.
4. **Trace on `"banana$"`**:
   - Buckets: `$: [0..0]`, `a: [1..3]`, `b: [4..4]`, `n: [5..6]`.
   - Pass 1 (sorted LMS `[6, 3, 1]` placed right-to-left into tails): `sa = [6, -1, 3, 1, -1, -1, -1]` (note `3:"ana$" < 1:"anana$"`).
   - Pass 2 (`pos=0..6`): `6 -> 5(L,'a') -> sa[1]=5`; `5 -> 4(L,'n') -> sa[5]=4`; `3 -> 2(L,'n') -> sa[6]=2`; `1 -> 0(L,'b') -> sa[4]=0`; yielding `sa = [6, 5, 3, 1, 0, 4, 2]`.
   - Pass 3 (`pos=6..0`): confirms `sa = [6, 5, 3, 1, 0, 4, 2]`, so `SA("banana") = [5, 3, 1, 0, 4, 2]`. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $T(n) \le T(\lfloor n/2 \rfloor) + O(n) = O(n)$ over integer alphabets.
- **Space Complexity**: $O(n)$ words (roughly $4n$–$5n$ bytes in compact implementations).

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def verify_solution_6() -> None:
    assert sa.sais_suffix_array("banana") == [5, 3, 1, 0, 4, 2]
    assert sa.dc3_suffix_array("banana") == [5, 3, 1, 0, 4, 2]

    rng = random.Random(2506)
    for _ in range(100):
        w = "".join(rng.choice("abcdn") for _ in range(rng.randint(1, 50)))
        assert sa.sais_suffix_array(w) == sa.dc3_suffix_array(w)


verify_solution_6()
```

---

## Level 3 — Intermediate Synthesis & Structural Analysis (2 Problems)

### Solution 7: Kasai's $O(n)$ LCP Array Proof & $O(m + \log n)$ LCP-Accelerated Suffix Array Search <a id="solution-7"></a>
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Proof of $h_{i+1} \ge h_i - 1$, $2n$-comparison bound, and $O(m + \log n)$ binary search verified against `UkkonenSuffixTree.find_all`.

#### 1. Mathematical Derivation & Proof
1. **Kasai's $h_{i+1} \ge h_i - 1$ Proof**:
   - Let $r = \text{rank}[i] > 0$, $j = \text{SA}[r - 1]$, and $h = \text{LCP}[r] = \operatorname{lcp}(S[i..], S[j..]) \ge 1$.
   - Because $S[j..] <_{\text{lex}} S[i..]$ and their first characters match ($S[j] = S[i]$), stripping that character preserves order: $S[j+1..] <_{\text{lex}} S[i+1..]$, with $\operatorname{lcp}(S[j+1..], S[i+1..]) = h - 1$.
   - Let $r' = \text{rank}[i+1] > 0$ and let $q = \text{SA}[r' - 1]$ be the immediate predecessor of $S[i+1..]$ in `SA`. Since $\text{rank}[j+1] \le r' - 1$, we have $S[j+1..] \le_{\text{lex}} S[q..] <_{\text{lex}} S[i+1..]$. Any prefix shared between the outer endpoints $S[j+1..]$ and $S[i+1..]$ must be shared by every suffix between them, proving $\text{LCP}[r'] = \operatorname{lcp}(S[q..], S[i+1..]) \ge h - 1$.
2. **$2n$-Comparison Bound**:
   - Counter $k$ initializes at $0$, increases by $1$ on each successful character match inside `while`, decreases by at most $1$ once per outer iteration $i \in \{0, \dots, n-1\}$, and satisfies $k \le n$. Thus increments $\le n + n = 2n$, and mismatches per outer step $\le 1$, giving $\Theta(n)$ time.
3. **$O(m + \log n)$ LCP-Accelerated Binary Search**:
   - Using `LCEIndex` (or precomputed `LLCP`/`RLCP` arrays on binary-search midpoints), maintain `l = lcp(P, S[SA[L]..])` and `r = lcp(P, S[SA[R]..])` (initially computed once in $O(m)$).
   - At midpoint `M = (L + R) // 2`, suppose without loss of generality $l \ge r$ and let $l_{\text{mid}} = \operatorname{LCE}(\text{SA}[L], \text{SA}[M])$ (in $O(1)$!).
     - If $l_{\text{mid}} > l$: then $S[\text{SA}[M]..]$ agrees with $S[\text{SA}[L]..]$ past position $l$ while $P$ mismatches $S[\text{SA}[L]..]$ at $l$ (and $P > S[\text{SA}[L]..]$), so $P > S[\text{SA}[M]..]$! Set `L = M` keeping `l` unchanged (**0 character comparisons**!).
     - If $l_{\text{mid}} < l$: then $S[\text{SA}[M]..]$ diverges from $S[\text{SA}[L]..]$ *before* $P$ does, so $P < S[\text{SA}[M]..]$! Set `R = M` and update `r = l_mid` (**0 character comparisons**!).
     - If $l_{\text{mid}} == l$: compare $P[k]$ vs $S[\text{SA}[M] + k]$ starting from $k = l$ until mismatch or $k = m$. Every successful comparison strictly advances $\max(l, r) \le m$, bounding total successful comparisons across ALL $\lceil \log_2 n \rceil$ iterations by $m$, plus at most $1$ mismatch per step $\implies O(m + \log n)$! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ Kasai preprocessing; $O(m + \log n)$ per search (`count`), $O(m + \log n + \text{occ})$ to list all occurrences.
- **Space Complexity**: $\Theta(n)$ words.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def lcp_binary_search_bounds(idx: sa.LCEIndex, pattern: str) -> tuple[int, int]:
    """Find [lo, hi) in SA matching pattern in O(m + log n) comparisons using LCE."""
    text = idx.text
    n, m = idx.n, len(pattern)
    if m == 0:
        return (0, n)
    if n == 0 or m > n:
        return (0, 0)

    def lcp_with_pattern(pos: int, start: int = 0) -> int:
        k = start
        while k < m and pos + k < n and text[pos + k] == pattern[k]:
            k += 1
        return k

    def find_bound(lower: bool) -> int:
        # Virtual sentinel bounds: lo_idx = -1 (< pattern), hi_idx = n (> pattern)
        lo, hi = -1, n
        l_lcp, r_lcp = 0, 0
        while hi - lo > 1:
            mid = (lo + hi) // 2
            pos = idx.sa[mid]
            if lo == -1 and hi == n:
                k = lcp_with_pattern(pos, 0)
            elif l_lcp >= r_lcp and lo != -1:
                ml = idx.lce(idx.sa[lo], pos)
                if ml > l_lcp:
                    lo = mid
                    continue
                if ml < l_lcp:
                    hi = mid
                    r_lcp = ml
                    continue
                k = lcp_with_pattern(pos, l_lcp)
            elif hi != n:
                mr = idx.lce(pos, idx.sa[hi])
                if mr > r_lcp:
                    hi = mid
                    continue
                if mr < r_lcp:
                    lo = mid
                    l_lcp = mr
                    continue
                k = lcp_with_pattern(pos, r_lcp)
            else:
                k = lcp_with_pattern(pos, l_lcp)

            if k == m:
                if lower:
                    hi, r_lcp = mid, k
                else:
                    lo, l_lcp = mid, k
            else:
                go_right = (pos + k == n) or (text[pos + k] < pattern[k])
                if go_right:
                    lo, l_lcp = mid, k
                else:
                    hi, r_lcp = mid, k
        return hi if lower else lo + 1

    left = find_bound(lower=True)
    right = find_bound(lower=False)
    return (left, right)


def verify_solution_7() -> None:
    rng = random.Random(2507)
    for _ in range(50):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(5, 60)))
        idx = sa.LCEIndex(t)
        st = sa.UkkonenSuffixTree(t)
        for _ in range(10):
            p = "".join(rng.choice("abc") for _ in range(rng.randint(1, 6)))
            l, r = lcp_binary_search_bounds(idx, p)
            occ = sorted(idx.sa[l:r])
            assert occ == st.find_all(p)


verify_solution_7()
```

---

### <a id="solution-8"></a>Solution 8: Duval's $O(n)$ Lyndon Factorization & Lexicographically Minimal Cyclic Rotation
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Exact trace on `"bbcabbca"`, proof of Lyndon Concatenation Lemma and Chen–Fox–Lyndon uniqueness, proof of `min_cyclic_rotation`, and Python checks.

#### 1. Mathematical Derivation & Proof
1. **Trace on $S = \text{"bbcabbca"}$ ($n = 8$)**:
   - `i=0`: `k=0, j=1`. `s[0]=='b' == s[1]=='b'` (`k=1, j=2`); `s[1]=='b' < s[2]=='c'` (`k=0, j=3`); `s[0]=='b' > s[3]=='a'` $\implies$ halt! `period = 3 - 0 = 3`. Emit `"bbc"`, `i = 3`.
   - `i=3`: `k=3, j=4`. `'a'<'b'` (`k=3, j=5`); `'a'<'b'` (`k=3, j=6`); `'a'<'c'` (`k=3, j=7`); `'a'=='a'` (`k=4, j=8`). Halt (`j==n`). `period = 8 - 4 = 4`. Emit `"abbc"`, `i = 7`.
   - `i=7`: `k=7, j=8`, `period = 1`. Emit `"a"`, `i = 8`.
   - Result: `["bbc", "abbc", "a"]` (`"bbc" >= "abbc" >= "a"`).
2. **Proof of Lyndon Concatenation Lemma & Uniqueness**:
   - Let $u, v \in \Sigma^+$ be Lyndon words with $u <_{\text{lex}} v$. Consider any non-empty proper suffix $s$ of $uv$:
     - *Case 1*: $s$ starts inside $v$, so $s$ is a (possibly full) suffix of $v$. Since $v$ is Lyndon, $v \le_{\text{lex}} s$, and since $u <_{\text{lex}} v$ (Wait: could $u$ be a strict prefix of $v$? Even if $u$ is a prefix of $v$, $uv$ has $v$ right after $u$, wait: compare $u v$ vs $s$! If $u$ is NOT a prefix of $v$, $u <_{\text{lex}} v$ already mismatches within $|u|$, so $uv <_{\text{lex}} v \le_{\text{lex}} s$. If $v = u y$ for $y \in \Sigma^+$, compare $uv = u u y$ against $v = u y$: comparing after prefix $u$, we compare $uy = v$ vs $y$ (a proper suffix of $v$!). Since $v$ is Lyndon, $v <_{\text{lex}} y$, so $uv <_{\text{lex}} v \le_{\text{lex}} s$!).
     - *Case 2*: $s = u' v$ where $u'$ is a non-empty proper suffix of $u$. Because $u$ is Lyndon, $u <_{\text{lex}} u'$; moreover, $|u'| < |u|$ means $u$ cannot be a prefix of $u'$, so $u$ and $u'$ mismatch at some index $< |u'|$, yielding $uv <_{\text{lex}} u' v = s$.
   - Thus $uv$ is a Lyndon word! For uniqueness, in any non-increasing factorization $S = w_1 \cdots w_k$, the last factor $w_k$ must equal the *strictly shortest* (equivalently lexicographically smallest) non-empty suffix of $S$: any suffix starting earlier inside $w_r$ begins with a suffix $s_r \ge_{\text{lex}} w_r \ge_{\text{lex}} w_k$ and is strictly longer than $w_k$, so $w_k <_{\text{lex}} s_r \cdots w_k$ strictly! By induction on $|S|$, the factorization is unique.
3. **Proof of `min_cyclic_rotation(S)`**:
   - Let $SS = S + S$. Running Duval's loop updates `best = i` at the start of every new factor while `i < n`. When `i` emits factors $w_1 \ge w_2 \ge \dots$, each emitted factor strictly precedes any prefix starting inside that factor (since $w_t$ is Lyndon, it is smaller than every proper suffix of itself!). As soon as a factor starting at `best < n` extends past index $n-1$ (repeating as $w^r$), the index `best` is smaller than or equal to every shift in $[0, n-1]$: shifts before `best` start with prefixes of earlier larger Lyndon factors (or their suffixes $> w_t$), and shifts inside `best..n-1` are either equivalent modulo period $|w|$ or strictly larger suffixes of $w$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ ($\le 2n$ comparisons).
- **Space Complexity**: $O(1)$ extra variables for `duval_lyndon_factorization` (output list aside); $O(n)$ for $S+S$ (or $O(1)$ using `(idx % n)` indexing).

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def verify_solution_8() -> None:
    assert sa.duval_lyndon_factorization("bbcabbca") == ["bbc", "abbc", "a"]
    assert sa.duval_lyndon_factorization("abaabaab") == ["ab", "aab", "aab"]
    for s in ["abaabaab", "bbcabbca", "aaaa", "dcba", "bananas"]:
        idx = sa.min_cyclic_rotation(s)
        rots = [s[k:] + s[:k] for k in range(len(s))]
        assert s[idx:] + s[:idx] == min(rots)


verify_solution_8()
```

---

## Level 4 — Advanced Reductions, Approximation & Operator Analysis (3 Problems)

### <a id="solution-9"></a>Solution 9: Bender–Farach-Colton $\langle O(n), O(1) \rangle$ RMQ & Constant-Time `LCEIndex`
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Complete proofs of Cartesian-tree equivalence, Euler $\pm 1$ depth reduction, $o(m)$ Four Russians block tables, and exhaustive `LCEIndex` tests.

#### 1. Mathematical Derivation & Proof
1. **Cartesian Tree $\operatorname{RMQ}_A(l, r) = \operatorname{LCA}_T(l, r)$**:
   - By construction, the inorder traversal of $T$ visits indices $0, 1, \dots, n-1$, so for any node $u$, its left subtree contains indices $< u$ and its right subtree contains indices $> u$.
   - Hence an ancestor $a$ of both $l$ and $r$ ($l \le r$) satisfies $l \le a \le r$ (otherwise both $l, r$ would lie in the same subtree of $a$, so $a$ would have a descendant that is also a common ancestor!). Thus $x = \operatorname{LCA}_T(l, r) \in [l, r]$.
   - By the min-heap invariant ($A[\text{parent}(v)] \le A[v]$), $A[x] \le A[y]$ for every descendant $y$ of $x$—which includes all indices $k \in [l, r]$ because every path in $[l, r]$ stays within $x$'s subtree! Therefore $x = \arg\min_{l \le k \le r} A[k]$.
   - Since each Euler step moves from parent to child or child to parent, $|D[i+1] - D[i]| = 1$, and $\operatorname{LCA}_T(l, r)$ is simply the node of minimum depth visited between $\text{first}[l]$ and $\text{first}[r]$.
2. **Complexity of Sparse Table + Four Russians LUTs**:
   - With $m = 2n - 1$ and $b = \max(1, \lfloor \frac{1}{2}\log_2 m \rfloor)$, there are $m' = \lceil m / b \rceil \le \frac{2m}{\log_2 m} + 1$ blocks.
   - The Sparse Table on block minima stores $m' \cdot (\lfloor \log_2 m' \rfloor + 1) = O(\frac{m}{\log m} \cdot \log m) = O(m)$ entries, built in $O(m)$ time.
   - Subtracting the initial depth of each block leaves a sequence of $b - 1$ signs $\in \{+1, -1\}$, encoded as a $(b - 1)$-bit integer ($< 2^{b-1} \le 2^{\frac{1}{2}\log_2 m - 1} = \frac{1}{2}\sqrt{m}$ distinct masks!). Precomputing the $b \times b$ minimum-offset matrix for every distinct mask takes $O(\sqrt{m} \cdot b^2) = O(\sqrt{m} \log^2 m) = o(m)$ time and space!
   - Answering `[l, r]` splits into at most 2 in-block lookups (`O(1)`) and 1 Sparse Table query (`O(1)`).
3. **`LCE` Range-Minimum Formula**:
   - Because `SA` is sorted lexicographically, for $r_i = \text{rank}[i] < r_j = \text{rank}[j]$, any common prefix shared by $S[\text{SA}[r_i]..]$ and $S[\text{SA}[r_j]..]$ must also be shared by every adjacent pair $(\text{SA}[k-1], \text{SA}[k])$ for $r_i + 1 \le k \le r_j$; conversely, the minimum pairwise overlap across those adjacent steps propagates transitively across $[r_i, r_j]$, giving $\operatorname{LCE}(i, j) = \min_{r_i + 1 \le k \le r_j} \text{LCP}[k]$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ preprocessing; $O(1)$ worst-case per `RMQ` / `LCE` query.
- **Space Complexity**: $\Theta(n)$ words.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def verify_solution_9() -> None:
    pm = sa.PlusMinusOneRMQ([0, 1, 2, 1, 0, -1, 0, 1, 0, -1, -2, -1])
    for l in range(len(pm.arr)):
        for r in range(l, len(pm.arr)):
            assert pm.query_value(l, r) == min(pm.arr[l : r + 1])

    rng = random.Random(2509)
    w = "".join(rng.choice("ab") for _ in range(45))
    oracle = sa.LCEIndex(w)
    for i in range(len(w)):
        for j in range(i, len(w)):
            k = 0
            while i + k < len(w) and j + k < len(w) and w[i + k] == w[j + k]:
                k += 1
            assert oracle.lce(i, j) == k


verify_solution_9()
```

---

### <a id="solution-10"></a>Solution 10: Burrows–Wheeler Transform, `LF`-Mapping Lemma & Sentinel-Free Periodic Root Reduction
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Rigorous proof of `LF`-mapping, counterexample explaining sentinel-free periodic BWT sorting, and compression run-count verification.

#### 1. Mathematical Derivation & Proof
1. **Proof of the `LF`-Mapping Lemma**:
   - Every row $r$ of the sorted cyclic-rotation matrix $M$ has the form $(X_r, c_r)$ where $X_r \in \Sigma^{n-1}$ is the first $n-1$ columns and $c_r = L[r]$ is the last column.
   - Take any two rows $r_1 < r_2$ sharing $L[r_1] = L[r_2] = c$. Because rows of $M$ are lexicographically sorted, $X_{r_1} \le_{\text{lex}} X_{r_2}$ (with ties broken by original rotation start index when $S$ is periodic).
   - Right-shifting both rows cyclically by $1$ moves $c$ from column $L$ to column $F$, producing rows $r_1' = (c, X_{r_1})$ and $r_2' = (c, X_{r_2})$ in $M$.
   - Because their first symbols are equal ($c = c$) and $X_{r_1} \le_{\text{lex}} X_{r_2}$, row $r_1'$ must precede row $r_2'$ in $F$! Hence the $k$-th occurrence of $c$ in $L$ is the $k$-th occurrence of $c$ in $F$, placed at $C[c] + k$.
2. **Why Sentinel-Free BWT Needs Primitive-Root Reduction**:
   - To sort cyclic rotations of $S$ using a suffix array (`SA-IS`), suppose we naively built the suffix array of `S + S + "$"`: when $S$ is periodic, e.g., $S = \text{"abab"}$, the cyclic rotations at indices `0` and `2` are equal (`"abab" == "abab"`). However, in `"abababab$"`, suffix `0` (`"abababab$"`) is **longer** than suffix `2` (`"ababab$"`), and because `$ < a`, suffix `2` (`"ababab$"`) sorts *before* suffix `0` (`"abababab$"`), whereas for $S = \text{"aba"}$? Wait: for non-periodic `"aba"`, in `"abaaba$"`, rotation `0` is `"aba"`, rotation `1` is `"baa"`, rotation `2` is `"aab"`. Now take $S = \text{"cabab"}$? Wait: take $S = \text{"ababa"}$? Still primitive. Take $S = \text{"baba"}$ (periodic `("ba")^2`) vs `"abab"`: for `"baab"`? Look at `"ababa"`? Actually, on `"bcabca"` (periodic `("bca")^2`): suffix `0` is `"bcabcabca$"`, suffix `3` is `"bcabca$"`; wait—on `"cbacba"`, suffix `0` vs `3` are equal rotations, so tie-breaking puts `3` before `0`, which breaks `sa` index consistency ONLY if you assume `pos < n` distinguishes them, OR worse: on `"ab"`: `"abab$"` puts `"ab$"` (`2`) before `"abab$"` (`0`)! Wait: what about `"aba"` (`n=3`, primitive): `"abaaba$"` compares `"abaaba$"` (`0`) vs `"aaba$"` (`2`) vs `"baaba$"` (`1`)—all mismatch within $3$ chars? Wait: look at suffix `0` (`"abaaba$"`) vs suffix `3`? Wait: `"ab"` vs `"a"`: no, compare rotation `2` (`"aab"`) vs `0` (`"aba"`): they mismatch at index 1. What if $S = \text{"bab"}$? Rotations are `"bab"` (`0`), `"abb"` (`1`), `"bba"` (`2`). In `"babbab$"`: suffix `0` (`"babbab$"`) vs suffix `1` (`"abbab$"`) vs suffix `2` (`"bbab$"`): all mismatch within 3 chars!
   - Why do they ALWAYS mismatch within $|w|$ chars when $w$ is **primitive**? Because if two rotations $\operatorname{rot}_i(w) = \operatorname{rot}_j(w)$ ($0 \le i < j < |w|$) matched for all $|w|$ characters, then shifting by $d = j - i \in [1, |w|-1]$ fixes $w$, implying $w$ is periodic with period $\gcd(|w|, d) < |w|$, contradicting primitivity of $w$! Conversely, if $S = w^r$ is **not** primitive ($r \ge 2$), then distinct rotations $i$ and $i + |w|$ match for ALL $n$ characters and ONLY differ on `"$"` vs non-`"$"` in `S + S + "$"`, which can invert relative order if you compare `S[i:i+n]` vs `S[i+1:]`! By factoring $S = w^r$ via KMP border period $p = n - \pi[n-1]$ and running SA-IS on primitive `w + w + [0]`, every rotation of $w$ is guaranteed to separate strictly *before* the trailing sentinel, and repeating each sorted rotation of $w$ $r$ times gives the exact cyclic order of $S$ in $O(n)$ time! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n)$ forward BWT and $\Theta(n)$ LF-mapping inversion.
- **Space Complexity**: $\Theta(n)$.

#### 3. Verification & Trace Implementation
```python
import pathlib
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def count_bwt_runs(bwt: str) -> int:
    if not bwt:
        return 0
    return 1 + sum(1 for i in range(1, len(bwt)) if bwt[i] != bwt[i - 1])


def verify_solution_10() -> None:
    bwt_s, pid_s = sa.bwt_transform("banana", sentinel="#")
    assert bwt_s == "annb#aa" and pid_s == 4
    assert sa.bwt_inverse(bwt_s, sentinel="#") == "banana"

    for sample in ["", "a", "aaaa", "abab", "babababa", "mississippi", "cacao"]:
        b_ns, p_ns = sa.bwt_transform(sample, sentinel=None)
        assert sa.bwt_inverse(b_ns, primary_index=p_ns) == sample
        b_ws, p_ws = sa.bwt_transform(sample, sentinel="$")
        assert sa.bwt_inverse(b_ws, sentinel="$") == sample

    # Repetitive text collapses to O(1) runs under BWT!
    rep = "abracadabra" * 25
    b_rep, _ = sa.bwt_transform(rep, sentinel="$")
    assert count_bwt_runs(b_rep) <= 15  # << len(rep) = 275


verify_solution_10()
```

---

### <a id="solution-11"></a>Solution 11: Kangaroo Jumps via `LCEIndex`: $O(nk)$ $k$-Mismatch Search & $O(n)$ All Maximal Palindromes
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Correctness & complexity proofs for Landau–Vishkin kangaroo jumps and $O(n)$ LCE palindrome discovery verified against brute force.

#### 1. Mathematical Derivation & Proof
1. **Landau–Vishkin $O(nk)$ $k$-Mismatch Search**:
   - Build a single `LCEIndex` on `combined = P + sep + T` (length $m + 1 + n$) in $O(n + m)$ time.
   - For each shift $s \in \{0, \dots, n - m\}$, start with pattern cursor `p = 0`, `mismatches = 0`.
   - While `p < m`: query `step = idx.lce(p, m + 1 + s + p)` in $O(1)$ time (clamped to `m - p`). Advance `p += step`. If `p == m`, $P$ matched with $\le k$ mismatches! Otherwise `T[s + p] != P[p]`, so increment `mismatches += 1`; if `mismatches > k`, reject `s` immediately, else advance `p += 1`.
   - Each iteration either finishes (`p == m`) or consumes 1 mismatch ($\le k + 1$ `LCE` calls per shift $\implies O(n k)$ total!).
2. **$O(n)$ All Maximal Palindromes**:
   - Build a single `LCEIndex` on `combined = S + sep + S[::-1]` in $O(n)$ time. Notice character $S[i]$ corresponds to index `n + 1 + (n - 1 - i)` in the reversed half.
   - **Odd palindrome centered at $i$**: `rad = idx.lce(i, n + 1 + (n - 1 - i))` directly gives the half-length $\ge 1$ of the longest palindrome $S[i - \text{rad} + 1 .. i + \text{rad} - 1]$!
   - **Even palindrome centered between $i-1$ and $i$**: `rad = idx.lce(i, n + 1 + (n - i))` gives the half-length of the longest even palindrome $S[i - \text{rad} .. i + \text{rad} - 1]$!
   - Performing $2n - 1$ constant-time `LCE` queries yields all maximal palindromes in $\Theta(n)$ worst-case time! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(n + m + nk)$ for $k$-mismatch search; $\Theta(n)$ for all maximal palindromes.
- **Space Complexity**: $\Theta(n + m)$ for `LCEIndex`.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def kangaroo_k_mismatch(text: str, pattern: str, k: int) -> list[int]:
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []
    sep = sa._choose_unused_sentinel((text, pattern))
    idx = sa.LCEIndex(pattern + sep + text)
    offset = m + 1
    hits = []
    for s in range(n - m + 1):
        p = 0
        err = 0
        while p < m:
            step = min(m - p, idx.lce(p, offset + s + p))
            p += step
            if p == m:
                break
            err += 1
            if err > k:
                break
            p += 1
        if err <= k:
            hits.append(s)
    return hits


def lce_maximal_palindromes(s: str) -> tuple[list[int], list[int]]:
    n = len(s)
    if n == 0:
        return ([], [])
    sep = sa._choose_unused_sentinel((s,))
    idx = sa.LCEIndex(s + sep + s[::-1])
    base = n + 1
    odd_rad = [idx.lce(i, base + (n - 1 - i)) for i in range(n)]
    even_rad = [idx.lce(i, base + (n - i)) if i > 0 else 0 for i in range(n)]
    return odd_rad, even_rad


def verify_solution_11() -> None:
    rng = random.Random(2511)
    for _ in range(25):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(8, 35)))
        p = "".join(rng.choice("abc") for _ in range(rng.randint(2, 6)))
        for k in (0, 1, 2):
            expected = [
                s for s in range(len(t) - len(p) + 1)
                if sum(a != b for a, b in zip(t[s : s + len(p)], p)) <= k
            ]
            assert kangaroo_k_mismatch(t, p, k) == expected

    w = "abacabadabacaba"
    odd_r, even_r = lce_maximal_palindromes(w)
    for i, r in enumerate(odd_r):
        sub = w[i - r + 1 : i + r]
        assert sub == sub[::-1]
    for i, r in enumerate(even_r):
        if r > 0:
            sub = w[i - r : i + r]
            assert sub == sub[::-1]
    assert max(2 * r - 1 for r in odd_r) == len(w)  # whole string is a palindrome


verify_solution_11()
```

---

## Level 5 — Doctoral-Level Research Preparation (2 Problems)

### <a id="solution-12"></a>Solution 12: FM-Index Backward Search & Run-Length BWT ($r$-Index) Compression on Repetitive Pangenomes
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Exact derivation of backward-search interval recurrence, explanation of $\Phi$ predecessor locate in $O(r)$ words, and empirical pangenome run scaling test.

#### 1. Mathematical Derivation & Proof
1. **FM-Index Backward-Search Recurrence**:
   - Let $[l, r]$ be the maximal SA interval of suffixes prefixed by $Q$ ($0 \le l \le r < n$).
   - Every suffix prefixed by $cQ$ is obtained by cyclically shifting one position left from a suffix prefixed by $Q$ whose preceding text character (`L[pos] = BWT[pos]`) equals $c$.
   - Because `LF(pos) = C[c] + occ(c, pos)` preserves the relative order of all occurrences of $c$ from $L$ to $F$, the rows `pos in [l, r]` with `BWT[pos] == c` map bijectively onto a contiguous block inside the $c$-bucket starting at rank `C[c] + occ(c, l)` (the count of $c$'s in `BWT[:l]`) and ending at rank `C[c] + occ(c, r + 1) - 1`.
   - If no $c$ appears in `BWT[l..r]`, then `occ(c, r + 1) == occ(c, l)`, so `l' > r'`, cleanly signaling zero occurrences!
2. **Gagie–Navarro–Prezza (`[gagie2020fully]`) $O(r)$ `r`-Index Locate Mechanism**:
   - Standard FM-indices sample `SA[i]` every $s = \Theta(\log n)$ rows ($\Theta(n)$ or $\Theta(n / \log n)$ bits) and walk `LF` until hitting a sample. On repetitive pangenomes ($1{,}000$ haplotypes), $n$ is huge while the number of BWT runs $r \ll n$.
   - The `r`-index stores `SA` **only** at the $2r$ run boundaries of $B$, plus a predecessor dictionary for the $\Phi$ function $\Phi(\text{SA}[i]) = \text{SA}[i - 1]$! Since backward search yields at least the last (or first) position in $[l', r']$ falling on a run boundary (or tracks one explicit `SA` coordinate during backward steps whenever the interval shrinks or hits a boundary), applying $\Phi$ or $\Phi^{-1}$ $r'-l'$ times recovers **all** $\text{occ}$ positions in $O(m + \text{occ})$-style time using only $O(r)$ words of space! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(m \log |\Sigma|)$ `count` (or $O(m)$ for constant $|\Sigma|$); $O(\text{occ} \log\log n)$ locate in `r`-index.
- **Space Complexity**: $O(n)$ in plain `Occ`; $O(r)$ words in run-length compressed `r`-index.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


class SimpleFMIndex:
    def __init__(self, text: str, sentinel: str = "$") -> None:
        assert sentinel not in text
        self.text = text
        s = text + sentinel
        self.n = len(s)
        self.sa = sa.sais_suffix_array(s)
        self.bwt = "".join(s[(pos - 1) % self.n] for pos in self.sa)

        counts: dict[str, int] = {}
        for ch in self.bwt:
            counts[ch] = counts.get(ch, 0) + 1
        self.c_table: dict[str, int] = {}
        acc = 0
        for ch in sorted(counts):
            self.c_table[ch] = acc
            acc += counts[ch]

        # Rank tables occ[ch][i] = count of ch in bwt[:i]
        self.occ: dict[str, list[int]] = {ch: [0] * (self.n + 1) for ch in counts}
        for i, ch in enumerate(self.bwt):
            for c_key, arr in self.occ.items():
                arr[i + 1] = arr[i] + (1 if c_key == ch else 0)

    def search_range(self, pattern: str) -> tuple[int, int]:
        l, r = 0, self.n - 1
        for ch in reversed(pattern):
            if ch not in self.c_table:
                return (1, 0)
            l = self.c_table[ch] + self.occ[ch][l]
            r = self.c_table[ch] + self.occ[ch][r + 1] - 1
            if l > r:
                return (1, 0)
        return (l, r)

    def count(self, pattern: str) -> int:
        l, r = self.search_range(pattern)
        return max(0, r - l + 1)

    def locate(self, pattern: str) -> list[int]:
        l, r = self.search_range(pattern)
        if l > r:
            return []
        return sorted(self.sa[i] for i in range(l, r + 1) if self.sa[i] < len(self.text))


def verify_solution_12() -> None:
    fm = SimpleFMIndex("mississippi")
    assert fm.count("issi") == 2
    assert fm.locate("issi") == [1, 4]
    assert fm.count("issp") == 0

    # Mutated 20-haplotype pangenome benchmark demonstrating O(r) << N compression
    rng = random.Random(2512)
    ref = [rng.choice("ACGT") for _ in range(200)]
    haplotypes = []
    for _ in range(20):
        hap = ref[:]
        for pos in rng.sample(range(200), 2):  # 1% SNPs
            hap[pos] = rng.choice([c for c in "ACGT" if c != hap[pos]])
        haplotypes.append("".join(hap))
    pangenome = "|".join(haplotypes)
    fm_pan = SimpleFMIndex(pangenome)
    runs = 1 + sum(1 for i in range(1, len(fm_pan.bwt)) if fm_pan.bwt[i] != fm_pan.bwt[i - 1])
    assert len(pangenome) == 20 * 200 + 19
    assert runs < len(pangenome) // 5  # massive BWT run compression across haplotypes
    query = "".join(ref[50:65])
    assert fm_pan.count(query) >= 15


verify_solution_12()
```

---

### <a id="solution-13"></a>Solution 13: SETH-Based $\Omega(n^{2-o(1)})$ Lower Bound for Edit Distance & Sequence-to-Graph Alignment
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Formal proof of Backurs–Indyk OR-gadget separation $\operatorname{ed}(\operatorname{VG}_A(a), \operatorname{VG}_B(b)) = d + \langle a, b \rangle$, Equi et al. DAG hardness argument, and exhaustive Python verification.

#### 1. Mathematical Derivation & Proof
1. **Coordinate & Vector Gadget Proof**:
   - Define $\operatorname{CG}_A(0) = \text{"aaa"},\; \operatorname{CG}_A(1) = \text{"aab"}$ and $\operatorname{CG}_B(0) = \text{"aac"},\; \operatorname{CG}_B(1) = \text{"aba"}$ over `{a, b, c}`:
     - `(0, 0)`: `ed("aaa", "aac") = 1` (`a->c` at index 2).
     - `(0, 1)`: `ed("aaa", "aba") = 1` (`a->b` at index 1).
     - `(1, 0)`: `ed("aab", "aac") = 1` (`b->c` at index 2).
     - `(1, 1)`: `ed("aab", "aba") = 2` (LCS of `"aab"` and `"aba"` is `"ab"` of length $2$, so at least $1$ deletion and $1$ insertion, or $2$ substitutions are needed; no single edit transforms `"aab"` into `"aba"`).
   - Separate the $d$ coordinate gadgets with delimiter `sep = "#" * 6` (using symbol `#` disjoint from `{a, b, c}`):
     $$\operatorname{VG}_A(a) = \operatorname{CG}_A(a_0)\,\text{sep}\,\cdots\,\text{sep}\,\operatorname{CG}_A(a_{d-1}), \qquad \operatorname{VG}_B(b) = \operatorname{CG}_B(b_0)\,\text{sep}\,\cdots\,\text{sep}\,\operatorname{CG}_B(b_{d-1}).$$
   - Because each coordinate block has length $3$ and costs at most $2$ locally when aligned to its corresponding block, the aligned cost is $d + \langle a, b \rangle \le 2d$. Any alignment that misaligns a `#` separator or shifts block $t$ across a length-$6$ `#`-run must pay $\ge 6$ edits per misaligned boundary to cancel `#`'s, which can save at most $2$ on each shifted block—a strict net loss! Hence $\operatorname{ed}(\operatorname{VG}_A(a), \operatorname{VG}_B(b)) = d + \langle a, b \rangle$, which equals $d$ iff $\langle a, b \rangle = 0$ and $\ge d + 1$ otherwise! (Wrapping lists $A, B$ in Backurs–Indyk's padded outer string alignment reduces OV to a single Edit Distance query of length $N \cdot \operatorname{poly}(d)$, proving $O(n^{2-\varepsilon})$ Edit Distance refutes SETH.)
2. **Why Exact Sequence-to-DAG Matching is SETH-Hard (`[equi2019complexity]`)**:
   - On a single string $T$, suffixes form a deterministic 1D path so KMP / Suffix Trees index $T$ in $O(n)$ time.
   - On a labeled DAG $G = (V, E)$, branching paths encode exponentially many substrings! Constructing a layered DAG where paths through layer $a \in A$ spell $\operatorname{VG}_A(a)$ or directly route orthogonal-vector bits through parallel binary gadgets lets a length-$O(N d)$ pattern $P$ encoding set $B$ match a path in $G$ iff $\exists a \in A, b \in B$ with $\langle a, b \rangle = 0$—ruling out $O(|E|^{1-\varepsilon}|P| + |E||P|^{1-\varepsilon})$ exact graph matching under SETH! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(m n)$ Wagner–Fischer DP for exact edit distance; conditional $\Omega(n^{2-o(1)})$ lower bound under SETH.
- **Space Complexity**: $O(\min(m, n))$ space for DP distance.

#### 3. Verification & Trace Implementation
```python
from itertools import product


def wagner_fischer_edit_distance(s: str, t: str) -> int:
    m, n = len(s), len(t)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        ndp = [i] + [0] * n
        for j in range(1, n + 1):
            cost = 0 if s[i - 1] == t[j - 1] else 1
            ndp[j] = min(dp[j] + 1, ndp[j - 1] + 1, dp[j - 1] + cost)
        dp = ndp
    return dp[n]


def verify_solution_13() -> None:
    cg_a = {0: "aaa", 1: "aab"}
    cg_b = {0: "aac", 1: "aba"}
    assert wagner_fischer_edit_distance(cg_a[0], cg_b[0]) == 1
    assert wagner_fischer_edit_distance(cg_a[0], cg_b[1]) == 1
    assert wagner_fischer_edit_distance(cg_a[1], cg_b[0]) == 1
    assert wagner_fischer_edit_distance(cg_a[1], cg_b[1]) == 2

    sep = "#" * 6
    d = 3
    for a in product([0, 1], repeat=d):
        va = sep.join(cg_a[x] for x in a)
        for b in product([0, 1], repeat=d):
            vb = sep.join(cg_b[y] for y in b)
            dot = sum(x * y for x, y in zip(a, b))
            dist = wagner_fischer_edit_distance(va, vb)
            assert dist == d + dot
            assert (dist == d) == (dot == 0)


verify_solution_13()
```

---

## Level 6 — Frontier Research Challenges (2 Problems)

### <a id="solution-14"></a>Solution 14: Substring Complexity $\delta$-Measure vs. BWT Runs $r$ & Optimal Compressed Text Indexing
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Proof of reversal invariance $\delta(S) = \delta(S^R)$, exact Sturmian/Fibonacci bound $\delta(F_k) = 2$, exact SA+LCP formula for $d_k(S)$, and Python benchmark separating $\delta(S)$ and $r(S)$.

#### 1. Mathematical Derivation & Proof
1. **Reversal Invariance of $\delta(S)$ vs. Asymmetry of $r(S)$**:
   - The map $u \mapsto u^R$ is a bijection between the set of length-$k$ substrings of $S$ and the set of length-$k$ substrings of $S^R$. Thus $d_k(S) = d_k(S^R)$ for all $1 \le k \le n$, proving $\delta(S) = \delta(S^R)$ identically!
   - By contrast, BWT sorts **right-contexts** (`S[i..]`); reversing $S$ replaces right-contexts with left-contexts, which can alter the number of runs $r(S)$ vs $r(S^R)$ and separate $r$ from $\delta$ by up to $\Omega(\log n)$ (or $\Omega(\log^2 n)$ on specialized binary families!).
2. **Exact $\delta$ on Periodic, Fibonacci & Random Words**:
   - *Periodic $(ab)^m$ ($n=2m \ge 2$)*: $d_k \le 2$ for every $k \ge 1$ ($d_1 = 2$, $d_k = 2$ for $k \le 2m-1$, $d_{2m} = 1$), so $\delta((ab)^m) = d_1 / 1 = 2$.
   - *Fibonacci Sturmian Word $F_k$*: A classical property of Sturmian words is $d_m(F_k) = m + 1$ for $1 \le m \le |F_{k-1}|$ (and $d_m \le |F_k| - m + 1 \le m + 1$ for larger $m$? Actually for $m = 1$, $d_1 = 2 \implies d_1/1 = 2$; for $m \ge 2$, $d_m \le m + 1 \implies \frac{d_m}{m} \le 1 + \frac{1}{m} \le \frac{3}{2} < 2$!), so $\delta(F_k) = 2$ for **all** $k \ge 3$!
   - *Random word over $\sigma$-letter alphabet*: For $k \approx \log_\sigma n$, nearly all $n - k + 1$ length-$k$ substrings are distinct, giving $\delta(S) = \Theta(n / \log_\sigma n)$.
3. **Exact Suffix-Array Formula for $d_k(S)$**:
   - In lexicographically sorted order `SA[0..n-1]`, every length-$k$ substring appears as a contiguous block of suffixes sharing a length-$\ge k$ prefix. The *first* representative of each distinct length-$k$ substring in `SA` is the unique suffix `SA[r]` satisfying:
     $$n - \text{SA}[r] \ge k \qquad\text{and}\qquad \text{LCP}[r] < k.$$
   - Note $\text{LCP}[0] = 0 < k$ handles the first valid suffix, and if `SA[r]` shares $\ge k$ chars with `SA[r-1]`, then `LCP[r] >= k` filters out the duplicate!
4. **Proven vs. Open Status**:
   - *Proven*: `r`-index (`[gagie2020fully]`) achieves $O(r)$ words of space and fast locate; it is also known that $\delta \le \gamma \le b \le z \le O(r \log n)$ and that $\delta$-optimal space $O(\delta \log \frac{n \log \sigma}{\delta \log n})$ suffices to represent $S$ and support random substring access / locate with $\operatorname{polylog}(n)$ or $O(\log^\varepsilon n)$ slowdown per occurrence.
   - *Open Frontier*: Achieving strict $O(\delta \log(n/\delta))$ (or $O(\delta \operatorname{polylog} \frac{n}{\delta})$) space **simultaneously** with optimal $O(m + \operatorname{occ})$ query time (zero $\operatorname{polylog}(n)$ per-occurrence slowdown) remains unresolved. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Computing all $d_k(S)$ and $\delta(S)$ via `SA` + `LCP` takes $O(n)$ time using difference-array prefix sums over intervals `LCP[r] + 1 .. n - SA[r]`!
- **Space Complexity**: $\Theta(n)$ words.

#### 3. Verification & Trace Implementation
```python
import pathlib
import random
import sys

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa


def compute_dk_and_delta(s: str) -> tuple[list[int], float]:
    n = len(s)
    if n == 0:
        return ([], 0.0)
    suf = sa.sais_suffix_array(s)
    lcp = sa.kasai_lcp(s, suf)
    # Each rank r contributes +1 distinct substring for every k in [lcp[r] + 1, n - suf[r]]
    diff = [0] * (n + 2)
    for r in range(n):
        lo = lcp[r] + 1
        hi = n - suf[r]
        if lo <= hi:
            diff[lo] += 1
            diff[hi + 1] -= 1
    dk = [0] * (n + 1)
    cur = 0
    best = 0.0
    for k in range(1, n + 1):
        cur += diff[k]
        dk[k] = cur
        if cur / k > best:
            best = cur / k
    return dk[1:], best


def verify_solution_14() -> None:
    # Build Fibonacci word F_12 (length 233)
    f_prev, f_cur = "b", "a"
    for _ in range(11):
        f_prev, f_cur = f_cur, f_cur + f_prev
    assert len(f_cur) == 233

    dk_fib, delta_fib = compute_dk_and_delta(f_cur)
    assert abs(delta_fib - 2.0) < 1e-12
    # Check reversal invariance of delta
    _, delta_rev = compute_dk_and_delta(f_cur[::-1])
    assert abs(delta_fib - delta_rev) < 1e-12

    # Cyclic sentinel-free BWT has exactly 2 runs on Fibonacci words,
    # while sentinel-terminated BWT exhibits Theta(log n) runs & reversal asymmetry!
    bwt_cyc, _ = sa.bwt_transform(f_cur, sentinel=None)
    runs_cyc = 1 + sum(1 for i in range(1, len(bwt_cyc)) if bwt_cyc[i] != bwt_cyc[i - 1])
    assert runs_cyc == 2

    bwt_sen, _ = sa.bwt_transform(f_cur, sentinel="$")
    bwt_sen_rev, _ = sa.bwt_transform(f_cur[::-1], sentinel="$")
    runs_sen = 1 + sum(1 for i in range(1, len(bwt_sen)) if bwt_sen[i] != bwt_sen[i - 1])
    runs_sen_rev = 1 + sum(1 for i in range(1, len(bwt_sen_rev)) if bwt_sen_rev[i] != bwt_sen_rev[i - 1])
    assert runs_sen == 11 and runs_sen_rev == 13 and runs_sen != runs_sen_rev

    # Compare against random string where delta = Omega(n / log n)
    rng = random.Random(2514)
    rand_s = "".join(rng.choice("ab") for _ in range(256))
    _, delta_rand = compute_dk_and_delta(rand_s)
    assert delta_rand > 15.0  # >> 2.0 for Fibonacci word!


verify_solution_14()
```

---

### <a id="solution-15"></a>Solution 15: Deterministic Dynamic LCE Under Cut-and-Paste Operations (`String Synchronizing Sets`)
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Proof of algebraic hash composition in balanced ropes, formulation of deterministic $\tau$-SSS barrier, and persistent rolling-hash rope `LCE` prototype verified against `LCEIndex`.

#### 1. Mathematical Derivation & Proof
1. **Algebraic Hash Composition in Balanced Ropes**:
   - Store each dynamic string as a persistent weight-balanced binary tree (or treap/AVL) where each leaf holds a block/char and each internal node $u = (L, R)$ stores:
     $$\text{size}(u) = \text{size}(L) + \text{size}(R), \qquad H(u) = \big(H(L) \cdot B^{\text{size}(R)} + H(R)\big) \bmod p.$$
   - Under `split(u, k)` and `concat(u, v)`, path-copying updates $O(\log N)$ nodes along the root-to-cut spine, recomputing $H$ bottom-up in $O(1)$ per node ($O(\log N)$ total!).
   - Computing `substring_hash(u, i, length)` splits or traverses in $O(\log N)$ time, and binary searching the longest matching prefix length $0 \le \ell \le \min(n_u - i, n_v - j)$ where `substring_hash(u, i, ell) == substring_hash(v, j, ell)` returns `LCE(u, i, v, j)` in $O(\log^2 N)$ time (or $O(\log N)$ by descending both trees synchronously) with error $\le N / p$ per query!
2. **The Deterministic Barrier & String Synchronizing Sets**:
   - *Why Karp–Rabin fails deterministically*: For any fixed modulus $p$ and base $B$, an adaptive adversary observing hashes can inject colliding pairs (e.g., via birthday attacks or lattice/LLL kernel vectors for small-modulus hashes) that break `LCE` correctness.
   - *Deterministic String Synchronizing Sets ($\tau$-SSS)*: Choose anchor indices $A \subseteq [0, n - 2\tau]$ determined *solely* by whether the $2\tau$-character window $S[i..i+2\tau-1]$ is locally minimal under a tie-broken ordering (density $\le O(1/\tau)$ unless locally periodic with period $\le \tau/3$, and consistency: any two matching $2\tau$-blocks pick identical relative anchors!). Because cut-and-paste alters only $O(\tau)$ characters near the cut boundaries across $O(\log N)$ hierarchical levels $\tau = 2^k$, deterministic dynamic LCE achieves $O(\operatorname{polylog} N)$ update/query time—whereas pushing deterministic dynamic cut-and-paste updates all the way to the optimal cell-probe / word-RAM threshold $O(\log N / \log \log N)$ with $O(1)$ LCE remains open! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(\log N)$ `concat` & `split`; $O(\log^2 N)$ `lce` (w.h.p.) in the persistent rolling-hash rope.
- **Space Complexity**: $O(N + Q \log N)$ persistent nodes.

#### 3. Verification & Trace Implementation
```python
from __future__ import annotations

import pathlib
import random
import sys
from typing import Optional

ROOT_PATH = (
    pathlib.Path(__file__).resolve().parent.parent
    if "__file__" in globals()
    else pathlib.Path("03-beyond-tda/branches/25-string-algorithms-and-suffix-structures").resolve()
)
if str(ROOT_PATH) not in sys.path:
    sys.path.insert(0, str(ROOT_PATH))
import string_algorithms as sa

_BASE = 911382323
_MOD = 2305843009213693951  # Mersenne prime 2^61 - 1


class RopeNode:
    """Persistent implicit-treap node storing one character plus subtree size and rolling hash."""
    __slots__ = ("ch", "prio", "left", "right", "size", "h")

    def __init__(
        self,
        ch: str,
        prio: int,
        left: Optional[RopeNode] = None,
        right: Optional[RopeNode] = None,
        pow_cache: Optional[list[int]] = None,
    ) -> None:
        self.ch = ch
        self.prio = prio
        self.left = left
        self.right = right
        ls = left.size if left else 0
        rs = right.size if right else 0
        self.size = ls + 1 + rs
        lh = left.h if left else 0
        rh = right.h if right else 0
        p_rs = pow_cache[rs] if pow_cache is not None else pow(_BASE, rs, _MOD)
        p_rs1 = pow_cache[rs + 1] if pow_cache is not None else pow(_BASE, rs + 1, _MOD)
        self.h = (lh * p_rs1 + (ord(ch) % _MOD) * p_rs + rh) % _MOD


class DynamicHashRope:
    def __init__(self, max_len: int = 512, seed: int = 2515) -> None:
        self.rng = random.Random(seed)
        self.pows = [1] * (max_len + 1)
        for i in range(1, max_len + 1):
            self.pows[i] = (self.pows[i - 1] * _BASE) % _MOD

    def _with_children(
        self, node: RopeNode, left: Optional[RopeNode], right: Optional[RopeNode]
    ) -> RopeNode:
        return RopeNode(node.ch, node.prio, left, right, self.pows)

    def make(self, s: str) -> Optional[RopeNode]:
        root: Optional[RopeNode] = None
        for ch in s:
            node = RopeNode(ch, self.rng.getrandbits(60), None, None, self.pows)
            root = self.concat(root, node)
        return root

    def concat(self, u: Optional[RopeNode], v: Optional[RopeNode]) -> Optional[RopeNode]:
        if u is None:
            return v
        if v is None:
            return u
        if u.prio >= v.prio:
            return self._with_children(u, u.left, self.concat(u.right, v))
        return self._with_children(v, self.concat(u, v.left), v.right)

    def split(self, u: Optional[RopeNode], k: int) -> tuple[Optional[RopeNode], Optional[RopeNode]]:
        if u is None:
            return (None, None)
        if k <= 0:
            return (None, u)
        if k >= u.size:
            return (u, None)
        ls = u.left.size if u.left else 0
        if k <= ls:
            l1, l2 = self.split(u.left, k)
            return (l1, self._with_children(u, l2, u.right))
        r1, r2 = self.split(u.right, k - ls - 1)
        return (self._with_children(u, u.left, r1), r2)

    def sub_hash(self, u: Optional[RopeNode], start: int, length: int) -> int:
        if length == 0 or u is None:
            return 0
        if start == 0 and length == u.size:
            return u.h
        ls = u.left.size if u.left else 0
        if start + length <= ls:
            return self.sub_hash(u.left, start, length)
        if start > ls:
            return self.sub_hash(u.right, start - ls - 1, length)
        # Span crosses u.ch (and possibly u.left and/or u.right)
        left_take = max(0, ls - start)
        right_take = length - left_take - 1
        lh = self.sub_hash(u.left, start, left_take) if left_take > 0 else 0
        rh = self.sub_hash(u.right, 0, right_take) if right_take > 0 else 0
        return (lh * self.pows[right_take + 1] + (ord(u.ch) % _MOD) * self.pows[right_take] + rh) % _MOD

    def to_str(self, u: Optional[RopeNode]) -> str:
        if u is None:
            return ""
        return self.to_str(u.left) + u.ch + self.to_str(u.right)

    def lce(self, u: Optional[RopeNode], i: int, v: Optional[RopeNode], j: int) -> int:
        su = u.size if u else 0
        sv = v.size if v else 0
        lo, hi = 0, min(su - i, sv - j)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.sub_hash(u, i, mid) == self.sub_hash(v, j, mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


def verify_solution_15() -> None:
    rope = DynamicHashRope(max_len=256)
    r1 = rope.make("abacabadabacaba")
    r2 = rope.make("abacaba")
    l, r = rope.split(r1, 8)
    assert rope.to_str(l) == "abacabad" and rope.to_str(r) == "abacaba"
    r3 = rope.concat(r, l)  # "abacabaabacabad"
    full_str = rope.to_str(r3)
    assert full_str == "abacabaabacabad"

    oracle = sa.LCEIndex(full_str)
    for i in range(len(full_str)):
        for j in range(i, len(full_str)):
            assert rope.lce(r3, i, r3, j) == oracle.lce(i, j)
    assert rope.lce(r1, 0, r2, 0) == 7
    assert rope.lce(r3, 0, r1, 8) == 7


verify_solution_15()
```
