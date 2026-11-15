# Sub-Branch 15.1: Sketching and Dimension Reduction

**Parent Branch**: [`../`](../README.md) (Randomized Numerical Linear Algebra)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
High-dimensional datasets frequently present tens of thousands or millions of features, making exact metric comparisons, regression solves, and distance computations prohibitively expensive. Dimension reduction techniques project high-dimensional data points $x \in \mathbb{R}^d$ into a much smaller compressed space $\mathbb{R}^k$ ($k \ll d$) while preserving Euclidean pairwise distances within $(1 \pm \varepsilon)$ factor.

---

## 2. Mathematical Formalization & Theorems
### 2.1 The Johnson-Lindenstrauss Lemma
For any set $X \subset \mathbb{R}^d$ of $n$ points and any $\varepsilon \in (0, 1/2)$, there exists a linear mapping $S: \mathbb{R}^d \to \mathbb{R}^k$ with $k = O(\varepsilon^{-2} \log n)$ such that for all $u, v \in X$:
$$(1 - \varepsilon) \|u - v\|_2^2 \le \|Su - Sv\|_2^2 \le (1 + \varepsilon) \|u - v\|_2^2$$

### 2.2 Sub-sampled Randomized Hadamard Transform (SRHT)
Computes $S x = \sqrt{d/k} \cdot R \cdot H \cdot D x$ in $O(d \log k)$ time, speeding up dense Gaussian projections by exploiting the recursive structure of the Hadamard matrix.

---

## 3. Algorithmic Applications
- **Fast Least Squares Regression**: Solving $\min_x \|Ax - b\|_2$ to $(1+\varepsilon)$ relative error in $O(\text{nnz}(A) + d^3/\varepsilon^2)$ time.
- **Approximate Nearest Neighbor Search**: Preserving Euclidean $L_2$ metrics for vector search in logarithmic dimensions.
