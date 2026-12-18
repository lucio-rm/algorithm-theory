# Divide and Conquer — Curriculum Gap Analysis (`gaps.md`)

**Module**: `01.01` — Divide and Conquer

---

## 1. What the Standard FIUBA TDA Course Covers vs. Omissions

In the undergraduate *Teoría de Algoritmos* course at FIUBA (`tda/clases/prePRIMERparcial/2_DyC.pptx` through `4_DyC - Puntos mas cercanos.pptx`), Divide and Conquer is taught across roughly two lectures focusing on:
- The three basic Master Theorem cases (without the generalized $\log^k n$ Case 2, the regularity condition in Case 3, or the polynomial-separation gap counterexamples),
- Merge Sort and Counting Inversions,
- Karatsuba multiplication, and
- 2D Closest Pair of Points.

While pedagogically motivating, the standard undergraduate syllabus **omits five major pillars** of modern Divide and Conquer:

| Omitted Topic in FIUBA TDA | Why the Omission Matters | How `01.01` and `02-advanced-tda/` Bridge the Gap |
| :--- | :--- | :--- |
| **1. Unbalanced Recurrences & The Akra–Bazzi Theorem** | Students frequently attempt to apply the Master Theorem to recurrences with unequal subproblem sizes (or where $n$ is held fixed while a secondary parameter $k$ halves, as in Parcial 1 PC1 2026 Ex. 1). | [`theory/fundamentals.md` §2.3](theory/fundamentals.md) and Exercise 16 prove and apply the **Akra–Bazzi Theorem** ($\sum a_i \alpha_i^p = 1$). |
| **2. Deterministic Linear-Time Selection (BFPRT Median-of-Medians)** | The undergraduate course covers Randomized Quickselect in AyED (`O(n)` expected, `O(n^2)` worst-case) but omits the landmark 1973 BFPRT theorem proving that order statistics can be found in deterministic worst-case $\Theta(n)$ time. | Covered with full $7n/10 + 6$ geometric proof in [`theory/fundamentals.md` §8.4 & §10.2](theory/fundamentals.md), implemented in [`python/divide_and_conquer.py`](python/divide_and_conquer.py), and analyzed for group sizes $g \in \{3, 5, 7\}$ in Exercise 16. |
| **3. Fast Fourier Transform (Cooley–Tukey FFT) & Convolution** | Karatsuba $\Theta(n^{\log_2 3})$ is presented as the culmination of fast multiplication, omitting the $\Theta(n \log n)$ evaluation–interpolation paradigm over primitive roots of unity $\omega_n = e^{2\pi i / n}$, which is foundational for signal processing, string matching with wildcards, and sub-quadratic sumset counting. | Covered in depth in [`theory/fundamentals.md` §8.5](theory/fundamentals.md), implemented both recursively and iteratively (with bit-reversal) in [`python/divide_and_conquer.py`](python/divide_and_conquer.py), and applied to bounded-universe 3SUM in Exercise 17. |
| **4. Strassen's Sub-Cubic Matrix Multiplication & Matrix Exponent $\omega$** | Strassen's $\Theta(n^{\log_2 7})$ algorithm is mentioned only as a black-box recurrence in exam problems without deriving the 7 bilinear products, the non-commutativity requirement, or its algorithmic consequences for graph theory. | Derived in [`theory/fundamentals.md` §8.3](theory/fundamentals.md), implemented in [`python/divide_and_conquer.py`](python/divide_and_conquer.py), and connected to triangle finding and APSP in [`02-advanced-tda/fine-grained-complexity/`](../../02-advanced-tda/fine-grained-complexity/README.md). |
| **5. The $O(n)$ vs. $O(n \log n)$ 2D Grid Peak Finding Subtlety** | Guide Exercise 16 asks for an $O(n)$ 2D local maximum algorithm, yet most student solutions implement column-only binary search ($T(n, n) = T(n, n/2) + \Theta(n) = \Theta(n \log n)$) or buggy alternating row/column search without boundary propagation. | Exercise 14 and [`solutions.md`](exercises/solutions.md) dissect the exact boundary-escape counterexample, prove the $\Theta(n)$ window-frame & cross invariant, and prove the matching $\Omega(n)$ adversary lower bound in Exercise 18. |
