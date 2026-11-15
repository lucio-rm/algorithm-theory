# Sub-Branch 18.1: Sequence Alignment and Profile HMMs

> **Parent Treatise**: [Branch 18 Monograph](../../18-computational-biology-and-genomics.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`computational_genomics.py`](../computational_genomics.py) (`GotohAlignment`, `ProfileHMM`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 1, 2) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: The Grammar of Mutation

Biological macromolecules (DNA, RNA, proteins) evolve over millions of years through point mutations (substitutions) and structural variations (insertions and deletions, or *indels*). When comparing two genetic sequences from different organisms, we seek an **optimal alignment** that reconstructs their shared evolutionary history.

In naive edit distance models (Levenshtein), every gap carries a constant cost. Biologically, however, DNA replication slippage or transposon insertions typically insert or delete an entire chunk of $k$ nucleotides in a single mutational event. A single gap of length $10$ is far more likely than $10$ isolated gaps of length $1$.

To model this, computational biology uses **Affine Gap Penalties**:
$$g(k) = \alpha + k \cdot \beta,$$
where $\alpha > 0$ is the **gap open penalty** (the high cost of initiating an insertion or deletion) and $\beta > 0$ is the **gap extension penalty** (the smaller cost of lengthening the gap). 

A naive dynamic programming implementation of affine gap penalties must check all possible previous gap lengths, taking $O(mn(m+n)) = O(n^3)$ time. In 1982, **Osamu Gotoh** showed that by decomposing the recurrence into three mutually recursive dynamic programming matrices, affine gap alignment can be computed in strictly quadratic time $O(mn)$.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $X \in \Sigma^m, Y \in \Sigma^n$ | Query and target sequences over alphabet $\Sigma$ (nucleotides or amino acids). |
| $s(a, b)$ | Substitution scoring matrix (e.g. BLOSUM62 for proteins, match/mismatch for DNA). |
| $\alpha > 0$ | Gap opening penalty. |
| $\beta > 0$ | Gap extension penalty ($\beta < \alpha$). |
| $M[i, j]$ | Optimal alignment score for prefixes $X[0 \dots i-1]$ and $Y[0 \dots j-1]$ ending with a match/mismatch. |
| $I_x[i, j]$ | Optimal score ending with $X[i-1]$ aligned to a gap in $Y$ (deletion in $Y$). |
| $I_y[i, j]$ | Optimal score ending with $Y[j-1]$ aligned to a gap in $X$ (insertion in $Y$). |
| $\lambda = (A, B, \pi)$ | Hidden Markov Model parameters: transition probabilities $A$, emission probabilities $B$, initial distribution $\pi$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Gotoh's Quadratic Affine Alignment Recurrence; Gotoh 1982)
The optimal global sequence alignment under an affine gap penalty $g(k) = \alpha + k\beta$ can be computed in $O(mn)$ time and $O(\min(m, n))$ space via the three-state dynamic programming system:
$$\begin{aligned}
M[i, j] &= \max\big(M[i-1, j-1], \; I_x[i-1, j-1], \; I_y[i-1, j-1]\big) + s(X[i-1], Y[j-1]) \\
I_x[i, j] &= \max\big(M[i-1, j] - (\alpha + \beta), \; I_x[i-1, j] - \beta\big) \\
I_y[i, j] &= \max\big(M[i, j-1] - (\alpha + \beta), \; I_y[i, j-1] - \beta\big).
\end{aligned}$$

**Step-by-Step Proof**:
1. *Optimal Substructure with State Memory*: In an optimal alignment of $X[0 \dots i-1]$ and $Y[0 \dots j-1]$, the final column must be one of three mutually exclusive possibilities:
   - Case 1: $X[i-1]$ aligns with $Y[j-1]$ (character-character alignment).
   - Case 2: $X[i-1]$ aligns with a gap (vertical move).
   - Case 3: $Y[j-1]$ aligns with a gap (horizontal move).
2. *Gap Continuation vs Initiation*: For Case 2, if the preceding column was also a gap in $Y$, the gap is simply extended, incurring cost $\beta$. If the preceding column was a match, a new gap opens, incurring cost $\alpha + \beta$.
3. *Sufficiency of Local Memory*: Because an optimal alignment never contains immediately consecutive opposing gaps (which cancel out to substitutions: $\begin{pmatrix} X_i \\ - \end{pmatrix} \begin{pmatrix} - \\ Y_j \end{pmatrix} \to \begin{pmatrix} X_i \\ Y_j \end{pmatrix}$), $I_x$ only needs to consider opening a gap from $M$ or extending an existing gap in $I_x$.
4. *Time and Space Bounds*: Each entry of $M, I_x, I_y$ depends only on the current and previous rows/columns, computable in $O(1)$ operations per cell. Total time is $3 \times O(mn) = O(mn)$. Storing only the current and previous row reduces space to $O(\min(m, n))$. $\blacksquare$

### Theorem 2 (Backurs & Indyk SETH Hardness of Edit Distance)
Assuming the Strong Exponential Time Hypothesis (SETH), exact edit distance cannot be computed in $O(n^{2-\varepsilon})$ time for any $\varepsilon > 0$.

---

## 4. Worked Numerical Trace: Gotoh DP Alignment

Align $X = \text{"AC"}$ against $Y = \text{"AGC"}$.  
Scores: Match $= +2$, Mismatch $= -1$, Gap open $\alpha = 2$, Gap extend $\beta = 1$.  
Gap cost: $g(k) = 2 + k$.

### Initialized Matrices ($i=0$ and $j=0$):
- $M[0, 0] = 0$; $I_x[0, 0] = I_y[0, 0] = -\infty$.
- Row $i=0$: $I_y[0, 1] = -3$, $I_y[0, 2] = -4$, $I_y[0, 3] = -5$.
- Col $j=0$: $I_x[1, 0] = -3$, $I_x[2, 0] = -4$.

### Computation Step-by-Step:
1. **Cell $(1, 1)$ ($X[0]=\text{'A'}, Y[0]=\text{'A'}$, Match $+2$)**:
   - $M[1, 1] = M[0, 0] + 2 = 2$.
   - $I_x[1, 1] = \max(M[0, 1] - 3, I_x[0, 1] - 1) = \max(-\infty - 3, -\infty) = -\infty$.
   - $I_y[1, 1] = \max(M[1, 0] - 3, I_y[1, 0] - 1) = \max(-\infty - 3, -\infty) = -\infty$.
2. **Cell $(1, 2)$ ($X[0]=\text{'A'}, Y[1]=\text{'G'}$, Mismatch $-1$)**:
   - $I_y[1, 2] = \max(M[1, 1] - 3, I_y[1, 1] - 1) = \max(2 - 3, -\infty) = -1$. (Gap opened!)
   - $M[1, 2] = \max(M[0, 1], I_y[0, 1]) - 1 = -3 - 1 = -4$.
3. **Cell $(2, 3)$ ($X[1]=\text{'C'}, Y[2]=\text{'C'}$, Match $+2$)**:
   - $M[2, 3] = \max(M[1, 2], I_x[1, 2], I_y[1, 2]) + 2 = \max(-4, -\infty, -1) + 2 = -1 + 2 = 1$.

**Backtrace**: $(2, 3) \to (1, 2) \to (1, 1) \to (0, 0)$.  
Matches $X[1]$ to $Y[2]$ (Match $+2$), aligns gap in $X$ to $Y[1]$ (Gap $-3$), matches $X[0]$ to $Y[0]$ (Match $+2$).  
Final alignment:
```
A - C
A G C
```
Total score: $2 - 3 + 2 = 1$.

---

## 5. Complexity Comparison Table

| Algorithm | Model | Gap Model | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **Needleman-Wunsch** | Global | Linear ($g(k) = k\beta$) | $O(mn)$ | $O(\min(m, n))$ (Hirschberg) |
| **Smith-Waterman** | Local | Linear | $O(mn)$ | $O(\min(m, n))$ |
| **Gotoh** | Global/Local | Affine ($g(k) = \alpha + k\beta$) | $O(mn)$ | $O(\min(m, n))$ |
| **Naive Affine DP** | Global | Affine | $O(mn(m+n))$ | $O(mn)$ |
| **Profile HMM Viterbi** | Probabilistic | State transitions | $O(L \cdot |M|)$ | $O(|M|)$ |

---

## 6. Pseudocode with Invariant Assertions

```python
def gotoh_align(x: str, y: str, match: int, mismatch: int, gap_open: int, gap_extend: int):
    """Compute optimal affine gap sequence alignment in O(mn) time.
    
    Invariant: At step (i, j), M[i, j] holds optimal score ending with a match/mismatch,
    Ix[i, j] holds optimal score ending with a gap in y, and Iy[i, j] in x.
    """
    m, n = len(x), len(y)
    M = [[float('-inf')] * (n + 1) for _ in range(m + 1)]
    Ix = [[float('-inf')] * (n + 1) for _ in range(m + 1)]
    Iy = [[float('-inf')] * (n + 1) for _ in range(m + 1)]
    
    M[0][0] = 0
    for i in range(1, m + 1):
        Ix[i][0] = -(gap_open + i * gap_extend)
    for j in range(1, n + 1):
        Iy[0][j] = -(gap_open + j * gap_extend)
        
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            score = match if x[i - 1] == y[j - 1] else mismatch
            M[i][j] = max(M[i - 1][j - 1], Ix[i - 1][j - 1], Iy[i - 1][j - 1]) + score
            Ix[i][j] = max(M[i - 1][j] - (gap_open + gap_extend), Ix[i - 1][j] - gap_extend)
            Iy[i][j] = max(M[i][j - 1] - (gap_open + gap_extend), Iy[i][j - 1] - gap_extend)
            
    return max(M[m][n], Ix[m][n], Iy[m][n])
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Floating-Point Underflow in HMMs**: When running the forward-backward algorithm on long genomic sequences ($L > 1000$), multiplying thousands of transition probabilities $p_i \ll 1$ causes IEEE 754 arithmetic underflow to $0.0$. Profile HMMs must execute calculations in the **log-sum-exp** semiring: $\log(a + b) = \max(x, y) + \log(1 + e^{-|x-y|})$.
2. **End-Gap Free Semi-Global Alignment**: When mapping a short read to a long chromosome, gaps before the start or after the end of the read must not be penalized. Setting initial boundary conditions to $0$ converts Gotoh into semi-global alignment.

---

## 8. Verified Primary Bibliography

1. **Needleman, S. B., & Wunsch, C. D.** (1970). *A general method applicable to the search for similarities in the amino acid sequence of two proteins*. Journal of Molecular Biology, 48(3), 443–453. DOI: `10.1016/0022-2836(70)90057-4`.
2. **Smith, T. F., & Waterman, M. S.** (1981). *Identification of common molecular subsequences*. Journal of Molecular Biology, 147(1), 195–197. DOI: `10.1016/0022-2836(81)90087-5`.
3. **Gotoh, O.** (1982). *An improved algorithm for matching biological sequences*. Journal of Molecular Biology, 162(3), 705–708. DOI: `10.1016/0022-2836(82)90398-9`.
4. **Backurs, A., & Indyk, P.** (2015). *Edit distance cannot be computed in strongly subquadratic time (unless SETH is false)*. In Proc. 47th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2015), 51–58. DOI: `10.1145/2746539.2746612`.
