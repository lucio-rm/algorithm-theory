# Sub-Branch 18.3: Genome Assembly and Pan-Genome Variation Graphs

**Parent Branch**: [`../`](../README.md) (Computational Biology and Genomics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
De novo genome assembly reconstructs complete chromosome sequences from fragmented sequencing reads without prior reference knowledge. In addition, linear reference genomes introduce significant reference bias against structural variants. Modern computational genomics models populations as **Variation Graphs**, enabling unbiased read mapping across diverse human populations.

---

## 2. Mathematical Formalization & Theorems
### 2.1 De Bruijn Graphs & Eulerian Tours (Pevzner et al. 2001)
Vertices represent $(k-1)$-mers; directed edges represent observed $k$-mers in sequencing reads. Under perfect coverage, chromosome reconstruction is equivalent to finding an Eulerian path, solvable in $O(|V| + |E|)$ time via Hierholzer's algorithm.

### 2.2 Variation Graphs (Garrison et al. 2018)
A variation graph $G = (V, E)$ represents sequence segments on nodes and individual haplotype paths through the graph. Path indexing via Generalized Compressed Suffix Arrays (GCSA2) allows exact seed matching across all observed genetic variants simultaneously.

---

## 3. Algorithmic Applications
- **Clinical Variant Calling**: Accurately genotyping complex structural variants, inversions, and copy number variations (CNVs).
- **The Human Pangenome Project**: Assembling diverse telomere-to-telomere (T2T) reference maps across global ancestries.
