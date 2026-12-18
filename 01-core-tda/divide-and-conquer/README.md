# 01.01 — Divide and Conquer (`01-core-tda/divide-and-conquer/`)

**Module ID**: `01.01`  
**Stage**: [`01-core-tda`](../README.md)  
**Prerequisites**: [`00.1 Mathematical Foundations`](../../00-prerequisites/mathematical-foundations/README.md), [`00.4 Elementary Algorithms & Sorting`](../../00-prerequisites/elementary-algorithms/README.md)  
**Unlocks**: [`01.04 Dynamic Programming`](../dynamic-programming/README.md), [`02.09 Sublinear Algorithms`](../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md), [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md)

---

## 1. Module Overview

**Divide and Conquer (D&C)** is the foundational recursive paradigm that decomposes an instance of size $n$ into $a \ge 1$ independent subproblems of size $n/b$ (or unbalanced fractions $\alpha_i n$), solves each subproblem recursively, and synthesizes their outputs in $f(n)$ work. Beyond logarithmic binary search variants and $O(n \log n)$ sorting, Divide and Conquer achieves algebraic and geometric breakthroughs that shatter naive quadratic and cubic barriers:

- **Asymptotic Analysis of Recurrences**: Recursion trees, the substitution method, the **Master Theorem** (with complete mathematical proof of all three regimes and the logarithmic $\log^k n$ extension), and the **Akra–Bazzi Theorem** for unbalanced partitions.
- **Non-Local Combinatorial & Geometric Aggregation**: **Counting Inversions** in $O(n \log n)$ via Merge-and-Count, and **Closest Pair of Points in $\mathbb{R}^2$** in $O(n \log n)$ via the $7$-neighbor strip packing lemma.
- **Algebraic Sub-Quadratic & Sub-Cubic Multiplication**: **Karatsuba** integer/polynomial multiplication in $\Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$, Toom–Cook ($k$-way interpolation), **Strassen's Matrix Multiplication** in $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$, and the **Fast Fourier Transform (FFT)** in $\Theta(n \log n)$ via primitive roots of unity.
- **Unbalanced Prune-and-Search**: **Blum–Floyd–Pratt–Rivest–Tarjan (BFPRT)** deterministic median-of-medians selection in worst-case $\Theta(n)$ time, and $O(n)$ 2D grid local peak/minimum finding.

```mermaid
flowchart LR
    P["Problem of size n"] --> D["Divide into a subproblems\nof size n/b"]
    D --> C1["Subproblem 1\nT(n/b)"]
    D --> C2["Subproblem 2\nT(n/b)"]
    D --> Ca["Subproblem a\nT(n/b)"]
    C1 --> M["Combine in f(n) work"]
    C2 --> M
    Ca --> M
    M --> S["Global Solution\nT(n) = a T(n/b) + f(n)"]
```

---

## 2. File Guide

| File | Description |
| :--- | :--- |
| [`theory/fundamentals.md`](theory/fundamentals.md) | Complete 15-part theoretical treatise covering the Master Theorem proof, Akra–Bazzi, Counting Inversions, 2D Closest Pair (7-neighbor box geometry proof), Karatsuba, Strassen, BFPRT Median-of-Medians, and Cooley–Tukey FFT. |
| [`exercises/problems.md`](exercises/problems.md) | 15 graded exercises spanning **Levels 0–5**, integrating FIUBA TDA guide/exam problems with classical textbook and research challenges, equipped with progressive `<details>` hints. |
| [`exercises/solutions.md`](exercises/solutions.md) | Full mathematical derivations, induction/invariant proofs, Master/Akra–Bazzi complexity analyses, and runnable Python 3 implementations for all 18 exercises. |
| [`python/divide_and_conquer.py`](python/divide_and_conquer.py) | Pure-Python standard-library implementations of Merge-and-Count Inversions, 2D Closest Pair, Karatsuba, Strassen ($2^k \times 2^k$), BFPRT Median-of-Medians, Recursive/Iterative FFT polynomial multiplication, and 1D/2D Peak Finding with built-in self-tests. |
| [`references.md`](references.md) | Annotated bibliography of primary papers (Karatsuba 1962, Cooley–Tukey 1965, Strassen 1969, Bentley–Shamos 1976, BFPRT 1973, Akra–Bazzi 1998) and canonical textbooks. |
| [`gaps.md`](gaps.md) | Analysis of theoretical gaps in the undergraduate FIUBA coverage of Divide and Conquer and how this module and Stage 02 (`02.11 Fine-Grained Complexity`) bridge them. |

---

## 3. Mastery Checklist

Before advancing to [`01.04 Dynamic Programming`](../dynamic-programming/README.md) or [`02.11 Fine-Grained Complexity`](../../02-advanced-tda/fine-grained-complexity/README.md), verify that you can perform every item below from memory in your physical notebook:

- [ ] **Master Theorem Derivation**: Sketch the recursion tree of depth $\log_b n$ with $a^k$ nodes at depth $k$, write the geometric series $\sum_{k=0}^{\log_b n - 1} a^k f(n/b^k)$, and state the exact conditions (including the **polynomially smaller/larger $\epsilon > 0$ requirement** and the **regularity condition** $a f(n/b) \le c f(n)$) for Cases 1, 2, and 3.
- [ ] **Non-Master Recurrences**: Recognize when the Master Theorem fails (e.g., $T(n) = 2T(n/2) + n/\log n$, $T(n) = T(n-1) + O(1)$, or $T(n) = T(n/5) + T(7n/10) + O(n)$) and solve via recursion trees, substitution, or the Akra–Bazzi integral $\int_1^n u^{-p-1} f(u)\,du$ where $\sum \alpha_i^p = 1$.
- [ ] **Counting Inversions**: Prove that every inversion $(i, j)$ falls into exactly one of three disjoint classes (left-left, right-right, split) and that advancing the right pointer $j$ during merge discovers exactly $|L| - i$ split inversions in $O(1)$ time.
- [ ] **2D Closest Pair Strip Geometry**: Draw the $\delta \times 2\delta$ bounding box divided into eight $(\delta/2) \times (\delta/2)$ squares, apply the Pigeonhole Principle to show at most one point lies in each square, and conclude that scanning at most **7 subsequent points** in $y$-sorted order suffices.
- [ ] **Algebraic Bilinear Rank Reduction**: Derive Karatsuba's 3-multiplication identity $(A_1 B_0 + A_0 B_1) = (A_1 + A_0)(B_1 + B_0) - A_1 B_1 - A_0 B_0$ and explain why replacing $4$ recursive calls by $3$ shifts the critical exponent $\log_2 a$ from $2$ to $\log_2 3 \approx 1.585$.
- [ ] **BFPRT $3n/10$ Partition Guarantee**: Explain why groups of $5$ yield $T(n) \le T(\lceil n/5 \rceil) + T(7n/10 + 6) + O(n) = \Theta(n)$ because $1/5 + 7/10 = 9/10 < 1$, whereas groups of $3$ yield $1/3 + 2/3 = 1 \implies \Theta(n \log n)$.
- [ ] **FFT Evaluation–Interpolation Duality**: State the Cancellation and Halving Lemmas for $n$-th roots of unity $\omega_n = e^{2\pi i / n}$ and prove that the inverse Vandermonde matrix satisfies $V(\omega_n)^{-1} = \frac{1}{n} V(\omega_n^{-1})$.
- [ ] **2D Grid Peak Finding Pitfall**: Explain why binary searching both rows and columns naively without tracking the global maximum of the boundary window fails correctness, and why recursing on the half containing the larger neighbor of the central column's maximum satisfies $T(n, n) = T(n, n/2) + O(n) = \Theta(n)$.
