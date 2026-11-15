# Sub-Branch 18.1: Sequence Alignment and Profile HMMs

**Parent Branch**: [`../`](../README.md) (Computational Biology and Genomics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
Comparative genomics relies on identifying evolutionary homology between DNA, RNA, and protein sequences. Sequence alignment formulates this problem as finding an optimal edit sequence (matches, mismatches, insertions, and deletions) maximizing an alignment score. In biological systems, contiguous gaps (insertions/deletions) are biologically more likely than isolated single-character indels, necessitating affine gap penalty models.

---

## 2. Mathematical Formalization & Theorems
### 2.1 Gotoh's Affine Gap Model
The affine penalty for a gap of length $k$ is $g(k) = g_{\text{open}} + (k - 1) g_{\text{extend}}$.
Gotoh (1982) computes local alignment in $O(n m)$ time using three mutually recursive dynamic programming matrices:
- $M(i, j)$: score of aligning $s_1[i]$ with $s_2[j]$.
- $I_x(i, j)$: score ending with a gap in sequence $s_2$.
- $I_y(i, j)$: score ending with a gap in sequence $s_1$.

### 2.2 Profile Hidden Markov Models (pHMMs)
Models conserved protein families and structural domains as probabilistic state machines. The Viterbi algorithm computes the most probable path through match, insert, and delete states in $O(L \cdot |M|)$ time.

---

## 3. Algorithmic Applications
- **Database Search (BLAST / HMMER)**: Querying newly sequenced genes against UniProt and GenBank repositories.
- **CRISPR Off-Target Analysis**: Evaluating potential cleavage sites with mismatch and bulge tolerances.
