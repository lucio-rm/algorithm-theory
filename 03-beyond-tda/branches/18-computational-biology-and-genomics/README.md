# Branch 18: Computational Biology & Genomics

> **Disciplinary Code**: `03.18`  
> **Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
> **Classification**: Application Domain  
> **Divergence Origin**: Core TDA Topic `01.04` (Dynamic Programming & Sequence Alignment), `01.07` (Randomized Algorithms), and Stage 02 `02.05` (Fine-Grained Complexity)  
> **Primary Treatise**: [`../18-computational-biology-and-genomics.md`](../18-computational-biology-and-genomics.md)  
> **Companion Implementation**: [`computational_genomics.py`](computational_genomics.py)  
> **Verification Suite**: `tests/test_all_algorithms.py::TestStage03BeyondTDA::test_computational_genomics`

---

## 1. Disciplinary Overview & Pedagogical Architecture

Branch 18 explores the foundational algorithms and data structures powering modern high-throughput computational biology and bioinformatics. Confronted with petabytes of noisy DNA reads, classical paradigms collapse under exponential barriers: Overlap-Layout-Consensus (OLC) assembly is NP-hard (Hamiltonian Path), and exact edit distance requires quadratic time $\Theta(n^2)$, provably unimprovable under the Strong Exponential Time Hypothesis (Backurs & Indyk 2015).

Modern genomics overcomes these bottlenecks through two landmark algorithmic revolutions:
1. **Eulerian De Bruijn Graph Assembly (Pevzner et al. 2001)**: Decomposes reads into $(k-1)$-mer nodes and $k$-mer edges, transforming NP-hard Hamiltonian vertex visits into a linear-time $O(|V| + |E|)$ Eulerian edge traversal.
2. **Compressed Full-Text Indexing via the FM-Index (Ferragina & Manzini 2000)**: Exploits the Burrows-Wheeler Transform to execute exact backward searches in $O(m)$ time within empirical entropy space, enabling whole-human-genome alignment in gigabytes of RAM.

```mermaid
flowchart TD
    Reads["Raw Sequencing Reads"] --> Kmers["1. Extract k-mers"]
    Kmers --> DBG["2. De Bruijn Graph: (k-1)-mer vertices, k-mer edges"]
    DBG --> Hierholzer["3. Hierholzer's Eulerian Path: Linear Time O(|V| + |E|)"]
    Hierholzer --> Assembly["Assembled Chromosome Sequence"]

    Assembly --> BWT["4. Burrows-Wheeler Transform & Suffix Array"]
    BWT --> FM["5. FM-Index (C array + Occ table)"]
    Query["Query Read P (|P| = 150 bp)"] --> BackwardSearch["6. Backward Search: O(|P|) time"]
    FM --> BackwardSearch
    BackwardSearch --> Matches["Exact Genomic Coordinates in Reference"]
```

---

## 2. Sub-Branches Directory & Study Roadmap

The study of Computational Biology and Genomics is structured into three progressive sub-branches:

| Sub-Branch | Directory | Core Mathematical Objects | Flagship Theorems & Algorithms |
| :--- | :--- | :--- | :--- |
| **18.1 Sequence Alignment & Hidden Markov Models** | [`01-sequence-alignment-and-hidden-markov-models/`](01-sequence-alignment-and-hidden-markov-models/README.md) | Gotoh 3-state DP, Profile HMMs, Viterbi / Forward-Backward | Gotoh $O(mn)$ affine alignment, SETH $\Omega(n^{2-o(1)})$ conditional edit distance hardness |
| **18.2 Compressed Text Indexing & FM-Index** | [`02-compressed-text-indexing-and-fm-index/`](02-compressed-text-indexing-and-fm-index/README.md) | Burrows-Wheeler Transform, Suffix Arrays, LF-mapping, Occ tables | $O(m)$ exact pattern matching in $n H_k(T) + o(n)$ space without decompression |
| **18.3 Genome Assembly & Pangenome Graphs** | [`03-genome-assembly-and-pangenome-graphs/`](03-genome-assembly-and-pangenome-graphs/README.md) | De Bruijn multigraphs, Eulerian paths, Bidirected Variation Graphs | Linear-time assembly $O(|V| + |E|)$, reference-bias-free pangenome alignment |

---

## 3. Companion Implementation & Benchmark Harness

The companion module [`computational_genomics.py`](computational_genomics.py) provides verified pure Python standard-library implementations:
- **`FMIndex`**: Complete Suffix Array construction, BWT permutation, $C$ array, and $O(m)$ backward search with exact occurrence localization.
- **`DeBruijnAssembler`**: $k$-mer decomposition, multi-graph construction, in/out degree imbalance auditing, and Hierholzer's cycle splicing for linear-time chromosome reconstruction.
- **`GotohAlignment`**: 3-matrix affine gap dynamic programming with path backtracing.

Run the test suite:
```bash
python3 -m unittest tests/test_all_algorithms.py -k test_computational_genomics -v
```

---

## 4. Multi-Level Exercise Curriculum

The branch includes a dedicated multi-level exercise suite spanning Levels 0 through 5:
- **Problem Statements**: [`exercises/problems.md`](exercises/problems.md)
- **Progressive Hints**: [`exercises/hints.md`](exercises/hints.md)
- **Complete Verified Solutions**: [`exercises/solutions.md`](exercises/solutions.md)
- **Student Workspace**: [`workspace/my-solutions/03-beyond-tda/03.18-computational-biology-and-genomics.md`](../../../workspace/my-solutions/03-beyond-tda/03.18-computational-biology-and-genomics.md)
