# Computational Biology & Genomics — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/18-computational-biology-and-genomics`  
**Companion Implementation**: `../computational_genomics.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: $k$-mer Spectrum & De Bruijn Graph Vertex-Edge Construction
- **Difficulty**: `Level 0`
- **Problem Focus**: Extract the $k$-mer spectrum from a genomic sequence and construct the corresponding De Bruijn graph with $(k-1)$-mer vertices and directed edges.
- **Audit Criteria**: Spectrum size $|S| = L - k + 1$, prefix-suffix vertex mapping, in-degree and out-degree balance calculations.
- **Statement**:
  Let $S = \text{"GATTACA"}$ be a sequence of length $L = 7$, and set $k = 3$.
  1. Extract all $k$-mers from $S$ in order.
  2. For each $k$-mer, define its $(k-1)$-mer prefix and suffix.
  3. Construct the directed De Bruijn graph $G = (V, E)$ and list its vertices and directed edges with multiplicities.
  4. Verify that $|E| = 5$ and $|V| = 6$.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Eulerian Path Genome Assembly via Hierholzer's Algorithm
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement Hierholzer's algorithm to compute an Eulerian path through a De Bruijn graph and reconstruct the original genomic sequence.
- **Audit Criteria**: Start node identification ($\text{out} - \text{in} = 1$), end node identification ($\text{in} - \text{out} = 1$), stack-based traversal, and linear reconstruction.
- **Statement**:
  Given a collection of 4-mers from a target DNA fragment $S$:
  1. Prove that finding a sequence containing each read as a subword corresponds to an Eulerian path in the De Bruijn graph, rather than an NP-hard Hamiltonian path in the Overlap-Layout-Consensus (OLC) graph.
  2. Implement Hierholzer's linear-time Eulerian path algorithm on the De Bruijn graph.
  3. Reconstruct the assembled genome and verify that its 4-mer multiset matches the input reads.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Burrows-Wheeler Transform (BWT) Cyclic Rotation Sort
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate and compute the forward Burrows-Wheeler Transform $L = \text{BWT}(T)$ with terminal sentinel $\$$.
- **Audit Criteria**: Lexicographical rotation sorting, terminal sentinel ordering $\$ < \text{any char}$, and last-column extraction.
- **Statement**:
  Let $T = \text{"BANANA"}$ with sentinel $\$$ appended: $T' = \text{"BANANA\$"}$.
  1. Generate all $n = 7$ cyclic shifts of $T'$.
  2. Sort the cyclic shifts lexicographically, establishing $\$ < A < B < N$.
  3. Extract the last column $L$ and prove that $\text{BWT}(\text{"BANANA"}) = \text{"ANNB\$AA"}$.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Exact Inverse BWT via Last-to-First (LF) Mapping
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement exact linear-time inversion of the Burrows-Wheeler Transform using the LF-mapping property.
- **Audit Criteria**: Character rank equivalence, first column $F = \text{sort}(L)$, backward permutation traversal, and $O(n)$ reconstruction.
- **Statement**:
  Given the transformed text $L = \text{BWT}(T)$:
  1. State the LF-mapping principle: the $i$-th occurrence of character $c$ in the last column $L$ corresponds to the $i$-th occurrence of $c$ in the sorted first column $F$.
  2. Implement `inverse_bwt(L)` recovering the original string $T$ in $O(n)$ time.
  3. Verify that $\text{inverse\_bwt}(\text{BWT}(T)) = T$ for arbitrary DNA strings.

---

## Level 4 — Advanced Reductions & Approximation Algorithms (1 Problem)

### Exercise 5: FM-Index (Ferragina-Manzini) Exact String Matching
- **Difficulty**: `Level 4`
- **Problem Focus**: Implement the FM-Index with Count array $C[c]$ and Occurrence table $\text{Occ}[c][i]$ for exact backward pattern matching in $O(m)$ time.
- **Audit Criteria**: Backward search range update $[sp, ep) \leftarrow [C[c] + \text{Occ}[c][sp], C[c] + \text{Occ}[c][ep])$, suffix array coordinate location, and empty range detection.
- **Statement**:
  Let $T = \text{"ACGTACGTTAGCTAACGT"}$:
  1. Construct the FM-Index data structures $C$ and $\text{Occ}$.
  2. Formulate the backward search algorithm matching pattern $P = P_0 \dots P_{m-1}$ from character $P_{m-1}$ down to $P_0$.
  3. Query pattern $\text{"ACGT"}$ and verify that the count is 3 and the starting locations match $[0, 4, 14]$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Pangenome Variation Graphs & Bidirected Suffix Indexing
- **Difficulty**: `Level 5`
- **Problem Focus**: Formulate variation graphs $G = (V, E, \mathcal{P})$ for pangenome representation and bidirected string matching (Garrison et al., Nature Biotech 2018).
- **Audit Criteria**: Bidirected node orientation, single-nucleotide variant (SNV) and structural variation (SV) bubble topologies, and genome path indexing.
- **Statement**:
  1. Explain why linear reference genomes introduce severe reference bias in high-throughput read alignment.
  2. Define a variation graph where vertices represent sequence segments and directed edges encode shared alleles and structural variants.
  3. Formulate the path tracing problem through a variation graph bubble representing an SNV ($C \leftrightarrow G$).

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Fine-Grained Quadratic Barriers for Pairwise Sequence Alignment
- **Difficulty**: `Level 6`
- **Problem Focus**: Analyze the conditional lower bound for exact global and local sequence alignment under the Strong Exponential Time Hypothesis (SETH).
- **Audit Criteria**: Backurs & Indyk (STOC 2015) reduction from CNF-SAT to Edit Distance / LCS, and quadratic time barrier $(n \cdot m)^{1 - \varepsilon}$.
- **Statement**:
  For two DNA sequences of length $n$ and $m$, Needleman-Wunsch and Smith-Waterman compute optimal alignments in $O(n \cdot m)$ time.
  1. State the Backurs-Indyk theorem: assuming SETH, edit distance and LCS cannot be computed in $O(n^{2 - \varepsilon})$ time for any $\varepsilon > 0$.
  2. Explain the barrier that prevents purely combinatorial sub-quadratic exact sequence alignment.
  3. Formulate how modern heuristic aligners (BWA-MEM, Minimap2) bypass this barrier via seeded chaining.
