# Practical Project 09: Multi-Pattern Aho–Corasick, Suffix Array / FM-Index & Cache-Blocked Sequence Engine

**Identifier**: `09-suffix-and-dp-sequence-engine`  
**Project Tier**: `Intermediate`  
**Difficulty**: `Level 3`  
**Estimated Hours**: `10 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 25 — String Algorithms & Suffix Structures (`03-strings`)](../../../03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/README.md) × [Stage 01 — Dynamic Programming (`01-dp`)](../../../01-core-tda/dynamic-programming/README.md) × [Stage 03 Branch 18 — Computational Biology & Genomics (`03-compbio`)](../../../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md) × [Stage 03 Branch 24 — Parallel & Cache-Oblivious Algorithms (`03-parallel`)](../../../03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 9–12)`  
**Language**: Pure Python 3.10+ standard library only (`array`, `bisect`, `collections`, `dataclasses`, `typing`)

---

## 1. Problem Statement & Motivation

High-throughput sequence analysis engines—from multi-pattern intrusion detection and literal code search (`ripgrep`) to comparative genomics read aligners (`BWA-MEM2`, `Minimap2`)—cannot afford $\Theta(N \cdot M)$ dynamic programming across full reference corpora or $O(N \log^2 N)$ naive suffix sorting.

This capstone synthesizes three algorithmic paradigms in [`src/suffix_dp_engine.py`](src/suffix_dp_engine.py):
1. **Multi-Pattern Dictionary Automaton (`AhoCorasickMatcher`)**: Linear-time matching of all patterns $\mathcal{P} = \{P_1, \dots, P_k\}$ simultaneously via BFS failure links and precomputed dictionary exit links.
2. **Suffix Array, Kasai LCP & Compressed Full-Text Self-Index (`SuffixArrayIndex`, `FMIndex`)**: Constructs the suffix array via $O(n \log n)$ two-pass counting-sort prefix doubling (`_build_sa_with_sentinel`, complementing the $O(n)$ SA-IS routine in Branch 25's [`string_algorithms.py`](../../../03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/string_algorithms.py)), computes Kasai's $O(n)$ LCP array, and builds an `FMIndex` over the Burrows–Wheeler Transform with checkpointed `Occ` tables and sampled suffix positions.
3. **Seed-and-Extend Cache-Blocked Affine-Gap Alignment (`gotoh_affine_align`, `blocked_banded_align`, `SeedAndExtendAligner`)**: Chains FM-index $k$-mer seeds via 1D collinear DP and executes $B \times B$ cache-tiled banded Gotoh DP keeping active tile boundary working memory in $O(B)$.

### System Architecture

```text
+-----------------------------------------------------------------------------------+
|                   Sequence Indexing & Alignment Pipeline                          |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  1. Exact Multi-Pattern Automaton      2. Compressed Full-Text Self-Index         |
|  +-------------------------------+     +---------------------------------------+  |
|  | AhoCorasickMatcher            |     | SuffixArrayIndex (Prefix Doubling)    |  |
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

## 2. Mathematical Foundations & Algorithms

### 2.1 Aho–Corasick Automaton with Dictionary Links
Given pattern dictionary $\mathcal{P} = \{P_1, \dots, P_k\} \subset \Sigma^+$, trie states $V$ are augmented with:
- **Failure function** $f(u)$: state representing the longest proper suffix of $\mathrm{str}(u)$ that is a prefix of some pattern in $\mathcal{P}$.
- **Dictionary (exit) link** $d(u)$: nearest state reachable along $f(u), f(f(u)), \dots$ representing a complete pattern in $\mathcal{P}$.

**Theorem 1 (Linear Amortized Multi-Pattern Complexity)**: *Using BFS-constructed failure links and precomputed dictionary links, scanning text $T$ of length $n$ performs at most $2n$ state transitions and reports all $z$ pattern occurrences in $O(n + \sum_{i=1}^k |P_i| + z)$ worst-case time.*

### 2.2 Prefix-Doubling Suffix Array, Kasai's LCP Invariant & FM-Index Bijection
Let $T_{\$} = T \cdot \$$ where $\$ = 0$ is strictly smaller than every alphabet character.
- **Suffix Array ($\mathrm{SA}$)**: Sorted permutation of suffix indices $\{0, \dots, n-1\}$ built via $\lceil \log_2 n \rceil$ rounds of stable two-pass counting sort in $O(n \log n)$ time (`SuffixArrayIndex`).
- **Kasai's Theorem ($O(n)$ LCP Construction)**: If $\mathrm{LCP}(\mathrm{SA}[\mathrm{rank}[i]], \mathrm{SA}[\mathrm{rank}[i]-1]) = h > 0$, then suffix $T[i+1:]$ shares at least $h - 1$ characters with its lexicographic predecessor in $\mathrm{SA}$. Because height pointer $h$ decreases at most $n$ times and increments at most $n$ times across $i = 0, \dots, n-1$, LCP construction executes $O(n)$ total character comparisons.
- **Burrows–Wheeler Transform ($\mathrm{BWT}$) & Last-to-First ($\mathrm{LF}$) Bijection**:
  $$\mathrm{BWT}[i] = \begin{cases} T[\mathrm{SA}[i] - 1] & \text{if } \mathrm{SA}[i] > 0 \\ \$ & \text{if } \mathrm{SA}[i] = 0 \end{cases}, \qquad \mathrm{LF}(i) = C[\mathrm{BWT}[i]] + \mathrm{Occ}(\mathrm{BWT}[i], i)$$
  where $C[c]$ counts characters in $T_{\$}$ strictly smaller than $c$, and $\mathrm{Occ}(c, i)$ counts occurrences of $c$ in $\mathrm{BWT}[0..i-1]$. Sampling $\mathrm{SA}[i]$ whenever $\mathrm{SA}[i] \equiv 0 \pmod s$ guarantees every `locate` walk reaches a sampled suffix position in at most $s - 1$ $\mathrm{LF}$-steps while compressing SA storage by factor $1/s$.

### 2.3 Gotoh Affine-Gap Dynamic Programming & $B \times B$ Cache-Blocked Tiling
For affine gap penalty $W(k) = g_{\text{open}} + k \cdot g_{\text{ext}}$ ($k \ge 1, g_{\text{open}} \le 0, g_{\text{ext}} \le 0$), Gotoh (1982) maintains three coupled recurrences $(H, E, F)$:
$$E_{i,j} = \max(H_{i,j-1} + g_{\text{open}} + g_{\text{ext}}, \; E_{i,j-1} + g_{\text{ext}})$$
$$F_{i,j} = \max(H_{i-1,j} + g_{\text{open}} + g_{\text{ext}}, \; F_{i-1,j} + g_{\text{ext}})$$
$$H_{i,j} = \max(H_{i-1,j-1} + \sigma(A_i, B_j), \; E_{i,j}, \; F_{i,j})$$
`blocked_banded_align` restricts evaluation to the diagonal band $|i - j| \le w_{\text{eff}}$ and partitions execution into $B \times B$ tiles, skipping out-of-band tiles and streaming inter-tile boundary strips of size $O(B)$.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Deployed Algorithmic Component | Production Engineering Problem Solved | Primary Reference |
| :--- | :--- | :--- | :--- |
| **Broad Institute / Heng Li (`BWA-MEM2`, `Minimap2`)** | FM-Index backward search, $k$-mer seeding, 1D collinear chaining DP, banded affine-gap extension | Aligning high-throughput DNA reads against gigabase reference genomes in milliseconds per read rather than quadratic Smith–Waterman | Ferragina & Manzini (*FOCS* 2000); Li (*Bioinformatics* 2018) |
| **Andrew Gallant (`ripgrep` / Rust `aho-corasick`)** | Aho–Corasick automaton with failure & exit links | Multi-literal code search and log telemetry scanning across gigabyte repositories in a single linear pass | Aho & Corasick (*CACM* 1975) |
| **Cloudflare WAF / Snort / Suricata IDS** | Multi-pattern Aho–Corasick state machines | Deep packet inspection and signature matching at line rate without per-pattern regex backtracking | Aho & Corasick (*CACM* 1975) |
| **SeqAn / Parasail / SIMD Banded Aligners** | Cache-blocked and banded Gotoh $(H, E, F)$ DP | Eliminating last-level cache thrashing during long-read and protein homology alignment | Gotoh (*J. Mol. Biol.* 1982); Kasai et al. (*CPM* 2001) |

**Systems Engineering Trade-Offs**: Pure Python uses `array.array` and checkpointed Python dicts (`Occ`) to illustrate sub-linear FM-index storage scaling cleanly; production C/Rust bioinformatics pipelines (`BWA-MEM2`, `Minimap2`) additionally pack 2-bit DNA alphabets into 64-bit `POPCNT` bitvectors and vectorize inner DP anti-diagonals using AVX2/AVX-512 SIMD lanes.

---

## 4. Testing Strategy

Automated verification in [`tests/test_suffix_dp_engine.py`](tests/test_suffix_dp_engine.py) (`TestSuffixAndDpEngine`) explicitly exercises all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) tiers:

1. **Smoke / Minimal Inputs**: `test_01_smoke_and_boundary_inputs` checks empty pattern lists (and empty-pattern `ValueError` guard), empty text and single-character text in `SuffixArrayIndex` and `FMIndex`, pattern longer than text, and empty alignment inputs in `gotoh_affine_align` / `blocked_banded_align`.
2. **Differential / Oracle Baseline Comparison**: `test_02_oracles_aho_corasick_sa_and_fm_index` compares `AhoCorasickMatcher`, `SuffixArrayIndex`, and `FMIndex` against `_naive_multi_search` and `_naive_locate` across random DNA and a 10th Fibonacci word; `test_03_alignment_oracles_and_seed_and_extend` verifies `gotoh_affine_align` and `blocked_banded_align` (`block_size in {1,2,4,16}`) against an exhaustive recursive brute-force oracle (`_brute_force_affine_score`) and multi-tile `SeedAndExtendAligner` on a 1,500-bp DNA reference.
3. **Boundary & Pathological Cases**: `test_04_pathological_cases_and_invariants` validates overlapping Aho–Corasick dictionaries (`["a", "ab", "abc", "bc", "aa", "aaa"]`), monochromatic (`"A"*160`), periodic (`"AB"*80`), and null-byte (`"banana\x00bandana"`) strings.
4. **Structural Invariants**: `test_04` verifies exact suffix permutation sorting, Kasai `lcp[i]` against brute common-prefix computation, bijective `fm.lf(i)` mapping over `0..n`, non-retention of full `sa` inside `FMIndex`, and strictly monotonic `tracemalloc` memory shrinkage as `sa_sample_rate` grows across `{1, 2, 4, 8, 16}`.

```bash
python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v
```

---

## 5. Benchmark Protocol

[`benchmarks/benchmark.py`](benchmarks/benchmark.py) executes three scaling evaluations using `time.perf_counter()` and `tracemalloc`:
- **Part 1 — Suffix Array + Kasai LCP & Aho–Corasick Scan**: $N \in \{1000, 2000, 4000, 8000, 16000\}$ over 32 DNA patterns, confirming steady `Time / (N log2 N)` convergence, `SA Peak KB`, and Aho–Corasick MB/s throughput.
- **Part 2 — FM-Index Sampling Trade-Off ($N = 12{,}000$)**: Sweeps `sa_sample_rate in {1, 2, 4, 8, 16}` across 20 exact 9-mer queries, measuring monotonic retained memory shrinkage (`KB`) vs. `Queries/sec`.
- **Part 3 — Seed-and-Extend Blocked DP vs. Full Gotoh DP**: Evaluates $N_{\text{ref}} \in \{400, 800, 1600, 3200\}$ ($M = 80$), demonstrating $>100\times$ DP cell reduction, $>60\times$ runtime speedup, and $>1{,}000\times$ `tracemalloc` peak memory savings at $N = 3200$.

```bash
python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`4/4` test groups) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | Exact match against `_naive_*` and `_brute_force_affine_score` oracles; Kasai LCP invariant; `fm.lf` bijection; zero full-SA retention in `FMIndex`. |
| **Asymptotic & Empirical Scaling** | 25 | Steady `Time / (N log2 N)` suffix sorting; monotonic FM-Index memory shrinkage with sampling rate; $>50\times$ cell reduction and $>1{,}000\times$ peak memory reduction on Seed-and-Extend at $N = 3200$. |
| **Mathematical Documentation & Proofs** | 20 | Accurate proof sketches for Aho–Corasick linear transitions, Kasai's $h \ge h_{\text{prev}} - 1$ amortization, LF bijection, and Gotoh 3-state affine recurrence. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, empty/monochromatic/periodic/null-byte string safety, fallback alignment when no $k$-mer seeds hit, and clean package layout. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`src/suffix_dp_engine.py`](src/suffix_dp_engine.py): Complete `AhoCorasickMatcher`, `SuffixArrayIndex`, `FMIndex`, `gotoh_affine_align`, `blocked_banded_align`, and `SeedAndExtendAligner`.
- [ ] [`tests/test_suffix_dp_engine.py`](tests/test_suffix_dp_engine.py): Passing `unittest` suite covering all 4 verification tiers.
- [ ] [`benchmarks/benchmark.py`](benchmarks/benchmark.py): Clean exit-0 scaling log across all 3 parts.
- [ ] Short analytical note comparing $O(n \log n)$ prefix-doubling (implemented in `suffix_dp_engine.py`) vs. $O(n)$ induced sorting (`SA-IS` in Branch 25) and explaining the FM-index `sa_sample_rate` space–latency trade-off.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: Automaton failure/exit linking, counting-sort prefix doubling, Kasai LCP amortization, Burrows–Wheeler LF backward search, collinear chaining, cache-blocked affine-gap DP.
- **Systems Engineering Skills**: Compact `array` representation, checkpointed bit/frequency tables, `B x B` tile boundary management, differential oracle verification, `tracemalloc` memory profiling.
- **Related Engineering Domains**: Computational genomics aligners, high-throughput text indexing and literal search tools, intrusion-detection pattern engines.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track — Phase 1 (Weeks 9–12, Intermediate Tier)** — builds directly on Stage 01 Dynamic Programming and Stage 03 Branches 18, 24, and 25.
- **Prerequisites**: [`01-core-tda/dynamic-programming/`](../../../01-core-tda/dynamic-programming/README.md) (`01-dp`), [`03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/`](../../../03-beyond-tda/branches/25-string-algorithms-and-suffix-structures/README.md) (`03-strings`), [`03-beyond-tda/branches/18-computational-biology-and-genomics/`](../../../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md) (`03-compbio`), [`03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/`](../../../03-beyond-tda/branches/24-parallel-and-cache-oblivious-algorithms/README.md) (`03-parallel`).

| File | Description |
| :--- | :--- |
| [`src/__init__.py`](src/__init__.py) | Package marker exporting Project 09 sequence modules. |
| [`src/suffix_dp_engine.py`](src/suffix_dp_engine.py) | `AhoCorasickMatcher`, `SuffixArrayIndex` ($O(n \log n)$ prefix doubling + Kasai LCP), `FMIndex`, `gotoh_affine_align`, `blocked_banded_align`, `SeedAndExtendAligner`. |
| [`tests/test_suffix_dp_engine.py`](tests/test_suffix_dp_engine.py) | 4-tier `unittest` suite with exhaustive brute-force DP/string oracles and pathological tests. |
| [`benchmarks/benchmark.py`](benchmarks/benchmark.py) | 3-part scaling & `tracemalloc` benchmark suite. |

```bash
# Run Project 09 unit tests standalone
python3 -B -m unittest discover -s workspace/projects/09-suffix-and-dp-sequence-engine/tests -p "test_*.py" -v

# Run Project 09 empirical scaling and memory benchmark
python3 -B workspace/projects/09-suffix-and-dp-sequence-engine/benchmarks/benchmark.py
```
