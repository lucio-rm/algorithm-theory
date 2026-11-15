# Sub-Branch 18.2: Compressed Text Indexing and the FM-Index

**Parent Branch**: [`../`](../README.md) (Computational Biology and Genomics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
Mapping hundreds of millions of sequencing reads to reference genomes ($3 \times 10^9$ bp) requires exact and inexact substring search in sub-millisecond time. Standard suffix trees require $\approx 40$ GB of RAM for the human genome. Succinct data structures based on the Burrows-Wheeler Transform compress the genome into less than 1.5 GB while allowing pattern matching directly on the compressed string.

---

## 2. Mathematical Formalization & Theorems
### 2.1 The FM-Index (Ferragina & Manzini 2000)
Combines the Burrows-Wheeler Transform ($BWT$) with rank and select bitvector dictionaries.
The **Last-to-First (LF) Mapping** property establishes that the $i$-th occurrence of character $c$ in the last column ($BWT$) corresponds to the $i$-th occurrence of character $c$ in the first column ($F$).

### 2.2 Backward Search
Counts all occurrences of pattern $P$ of length $m$ in exactly $m$ LF-mapping iterations:
$$\text{count}(P) = \text{end} - \text{start} + 1$$
without traversing the entire text.

---

## 3. Algorithmic Applications
- **Read Aligner Engines**: BWA, Bowtie2, and HISAT2 utilize FM-indexes for seed-and-extend genome alignment.
- **Microbiome Metagenomic Classification**: Matching short sequencing reads against multi-gigabyte bacterial reference catalogs.
