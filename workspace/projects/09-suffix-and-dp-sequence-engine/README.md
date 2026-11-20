# Project 09: Multi-Pattern Aho–Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine

**Stage Alignment**: Candidate Branch 25 (String Algorithms & Suffix Structures) $\times$ Stage 01 Topic 04 / Branch 18 (Dynamic Programming & Computational Genomics) $\times$ Candidate Branch 24 (Cache-Conscious & Block-Tiled Execution)  
**Implementation Language**: Pure Python 3 Standard Library (`array`, `bisect`, `collections`, `dataclasses`, `typing`)  
**Verification Entrypoint**: `python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v`

---

## 1. System Architecture & Algorithmic Synthesis

Modern high-throughput sequence analysis engines — from multi-pattern intrusion detection and code search (`ripgrep`) to comparative genomics (`BWA-MEM2`, `Minimap2`) — cannot afford $O(N \cdot M)$ dynamic programming across full reference corpora or $O(N \log^2 N)$ naive string sorting. This capstone synthesizes three foundational algorithmic paradigms into a single cohesive engine:

```text
+-----------------------------------------------------------------------------------+
|                   Sequence Indexing & Alignment Pipeline                          |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  1. Exact Multi-Pattern Automaton      2. Compressed Full-Text Self-Index         |
|  +-------------------------------+     +---------------------------------------+  |
|  | AhoCorasickMatcher            |     | SuffixArrayIndex (Radix Prefix Doubl) |  |
|  | - Trie + BFS failure links    |     | - O(n log n) two-pass counting sort   |  |
|  | - Dictionary/exit links       |     | - O(n) Kasai LCP array construction   |  |
|  | - O(|T| + sum|P_i| + z) scan  |     | FMIndex (BWT + Occ Checkpoints + SA/s)|  |
|  +-------------------------------+     +-------------------+-------------------+  |
|                                                            |                      |
|                                            Exact k-mer seed anchors (r_i, q_i)    |
|                                                            v                      |
|  3. Seed-and-Extend Cache-Blocked Affine-Gap Alignment                            |
|  +-----------------------------------------------------------------------------+  |
|  | SeedAndExtendAligner                                                        |  |
|  | - 1D Collinear Chaining DP: S[i] = max_{j < i} (S[j] + gain - 0.5*|diag|)   |  |
|  | - Cache-Blocked Banded Gotoh DP (blocked_banded_align):                     |  |
|  |   B x B tile traversal over |i - j| <= w with O(B) active tile boundaries   |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

---

## 2. Mathematical Foundations & Formal Guarantees

### 2.1 Aho–Corasick Automaton with Dictionary Links
Given a pattern dictionary $\mathcal{P} = \{P_1, \dots, P_k\} \subset \Sigma^+$, the trie states $V$ are augmented with:
- **Failure function** $f(u)$: the state corresponding to the longest proper suffix of $\mathrm{str}(u)$ that is a prefix of some pattern in $\mathcal{P}$.
- **Dictionary (exit) link** $d(u)$: the nearest state reachable along the failure chain $f(u), f(f(u)), \dots$ that represents a complete pattern in $\mathcal{P}$.

**Theorem 1 (Linear Amortized Multi-Pattern Complexity)**. *Using BFS-constructed failure links and precomputed dictionary links, scanning text $T$ of length $n$ performs at most $2n$ state transitions and reports all $z$ pattern occurrences in $O(n + \sum_{i=1}^k |P_i| + z)$ worst-case time.*

### 2.2 Prefix-Doubling Suffix Array, Kasai's LCP Invariant & FM-Index Bijection
Let $T_{\$} = T \cdot \$$ where $\$ = 0$ is strictly smaller than every alphabet symbol.
- **Suffix Array ($\mathrm{SA}$)**: The permutation of $\{0, \dots, n-1\}$ sorting suffixes $T[\mathrm{SA}[0]:] <_{\text{lex}} \dots <_{\text{lex}} T[\mathrm{SA}[n-1]:]$, constructed via $O(\log n)$ rounds of two-pass stable counting sort in $O(n \log n)$ time.
- **Kasai's Theorem ($O(n)$ LCP Construction)**: If $\mathrm{LCP}(\mathrm{SA}[\mathrm{rank}[i]], \mathrm{SA}[\mathrm{rank}[i]-1]) = h > 0$, then for the next text position $i+1$, the common prefix with its lexicographic predecessor in $\mathrm{SA}$ has length at least $h - 1$. Thus the height pointer $h$ decreases at most $n$ times and increments at most $n$ times across $i = 0, \dots, n-1$, yielding $O(n)$ total character comparisons.
- **Burrows–Wheeler Transform ($\mathrm{BWT}$) & Last-to-First ($\mathrm{LF}$) Bijection**:
  $$\mathrm{BWT}[i] = \begin{cases} T[\mathrm{SA}[i] - 1] & \text{if } \mathrm{SA}[i] > 0 \\ \$ & \text{if } \mathrm{SA}[i] = 0 \end{cases}, \qquad \mathrm{LF}(i) = C[\mathrm{BWT}[i]] + \mathrm{Occ}(\mathrm{BWT}[i], i)$$
  where $C[c]$ counts characters in $T_{\$}$ strictly smaller than $c$, and $\mathrm{Occ}(c, i)$ counts occurrences of $c$ in $\mathrm{BWT}[0..i-1]$. Sampling $\mathrm{SA}[i]$ whenever $\mathrm{SA}[i] \equiv 0 \pmod s$ guarantees that every `locate` walk reaches a sampled suffix position in at most $s - 1$ $\mathrm{LF}$-steps while reducing suffix array storage by factor $1/s$.

### 2.3 Gotoh Affine-Gap Dynamic Programming & $B \times B$ Cache-Blocked Tiling
For gap penalty $W(k) = g_{\text{open}} + k \cdot g_{\text{ext}}$ ($k \ge 1, g_{\text{open}} \le 0, g_{\text{ext}} \le 0$), Gotoh (1982) maintains three coupled recurrences $(H, E, F)$:
$$E_{i,j} = \max(H_{i,j-1} + g_{\text{open}} + g_{\text{ext}}, \; E_{i,j-1} + g_{\text{ext}})$$
$$F_{i,j} = \max(H_{i-1,j} + g_{\text{open}} + g_{\text{ext}}, \; F_{i-1,j} + g_{\text{ext}})$$
$$H_{i,j} = \max(H_{i-1,j-1} + \sigma(A_i, B_j), \; E_{i,j}, \; F_{i,j})$$
In `blocked_banded_align`, evaluation is restricted to the diagonal band $|i - j| \le w_{\text{eff}}$ and partitioned into $B \times B$ cache tiles. Tiles completely outside the band are skipped, and inter-tile state is streamed across 1D horizontal and vertical tile boundaries of size $O(B)$.

---

## 3. Verified Industrial Deployments

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **Broad Institute / Heng Li (`BWA-MEM2`, `Minimap2`)** | FM-Index backward search, minimizer $k$-mer seeding, 1D collinear chaining DP, banded affine-gap extension | Aligning high-throughput sequencing reads against gigabase reference genomes in milliseconds per read instead of hours of quadratic Smith–Waterman | Ferragina & Manzini (*FOCS* 2000); Li (*Bioinformatics* 2018) |
| **Andrew Gallant (`ripgrep` / Rust `aho-corasick`)** | Aho–Corasick automaton with failure & exit links | Multi-literal code search and log telemetry scanning across gigabyte repositories in a single linear pass | Aho & Corasick (*CACM* 1975) |
| **Cloudflare WAF / Snort / Suricata IDS** | Multi-pattern Aho–Corasick state machines | Deep packet inspection and signature matching at line rate without per-pattern regex backtracking | Aho & Corasick (*CACM* 1975) |
| **SeqAn / Parasail / SIMD Banded Aligners** | Cache-blocked and banded Gotoh $(H, E, F)$ DP | Eliminating LLC cache thrashing during long-read and protein homology alignment | Gotoh (*J. Mol. Biol.* 1982); Kasai et al. (*CPM* 2001) |

---

## 4. Package Structure & Verification Commands

```text
workspace/projects/09-suffix-and-dp-sequence-engine/
├── README.md
├── src/
│   ├── __init__.py
│   └── suffix_dp_engine.py
├── tests/
│   └── test_suffix_dp_engine.py
└── benchmarks/
    └── benchmark.py
```

```bash
# Run Project 09 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v

# Run Project 09 empirical scaling and memory benchmark
python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py
```
