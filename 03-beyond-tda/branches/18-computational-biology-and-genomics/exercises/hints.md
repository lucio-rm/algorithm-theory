# Computational Biology & Genomics — Progressive Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/18-computational-biology-and-genomics`  
**Problem Set**: [`problems.md`](problems.md)

---

### Hint 1: Level 0 — Exercise 1 ($k$-mer Spectrum & De Bruijn Graph)
- For sequence length $L$ and window length $k$, there are exactly $L - k + 1$ contiguous substrings of length $k$.
- A $k$-mer $w$ has prefix $w[0 : k-1]$ and suffix $w[1 : k]$. The edge is directed from the prefix to the suffix.
- In GATTACA with $k = 3$, $k$-mers are GAT, ATT, TTA, TAC, ACA.

---

### Hint 2: Level 1 — Exercise 2 (Hierholzer's Algorithm on De Bruijn Graph)
- A directed graph has an Eulerian path if at most one vertex has $\text{out} - \text{in} = 1$ (the start vertex) and at most one vertex has $\text{in} - \text{out} = 1$ (the end vertex), while all other vertices have $\text{in} = \text{out}$.
- Hierholzer's algorithm uses a depth-first traversal with a stack: advance along unused edges; when a node has no remaining outgoing edges, push it to the path. Reversing the completed path yields the Eulerian traversal.

---

### Hint 3: Level 2 — Exercise 3 (Burrows-Wheeler Transform)
- Always append the terminal sentinel $\$$ to the string before computing cyclic shifts.
- Under standard ASCII order, $\$$ (ASCII 36) is smaller than uppercase letters $A$ (65), $B$ (66), etc.
- In BANANA\$, the sorted cyclic shifts start with \$BANANA and end with NANA\$BA.

---

### Hint 4: Level 3 — Exercise 4 (LF-Mapping)
- The first column $F$ is simply the sorted characters of $L$.
- The $i$-th occurrence of character $c$ in $L$ corresponds to the exact same physical character as the $i$-th occurrence of $c$ in $F$.
- Reconstruct the string backward starting from the position of the sentinel $\$$ in $F$.

---

### Hint 5: Level 4 — Exercise 5 (FM-Index Backward Search)
- Let $C[c]$ be the total number of characters in the text that are strictly smaller than $c$.
- In each step of backward search, for character $c = P[i]$, update the range $[sp, ep)$ to:
  $sp \leftarrow C[c] + \text{Occ}[c][sp]$
  $ep \leftarrow C[c] + \text{Occ}[c][ep]$
- If $sp \ge ep$, the pattern does not occur in the text.

---

### Hint 6: Level 5 — Exercise 6 (Pangenome Variation Graphs)
- In a variation graph, vertices contain DNA sequences. A heterozygous single nucleotide variant (SNV) is represented as two parallel paths (one for reference allele, one for alternative allele) diverging from a parent node and converging at a child node.

---

### Hint 7: Level 6 — Exercise 7 (SETH Quadratic Barrier)
- Backurs and Indyk (2015) proved that an $O(n^{2 - \varepsilon})$ algorithm for edit distance would imply an $(2 - \delta)^N$ algorithm for $k$-SAT, violating the Strong Exponential Time Hypothesis (SETH).
- Practical biological aligners avoid full dynamic programming by using seed-and-extend heuristics: find exact matches via FM-index seeds, chain seeds using dynamic programming, and extend only promising candidate regions.
