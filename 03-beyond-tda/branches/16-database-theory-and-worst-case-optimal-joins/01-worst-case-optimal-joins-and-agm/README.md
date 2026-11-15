# Sub-Branch 16.1: Worst-Case Optimal Joins and the AGM Inequality

**Parent Branch**: [`../`](../README.md) (Database Theory and Worst-Case Optimal Joins)  
**Classification**: Central Algorithmic Discipline  
**Difficulty**: Level 4 (Advanced Disciplinary Sub-Branch)

---

## 1. Theoretical Motivation & The AGM Bound
Traditional relational DBMS optimizers evaluate multi-attribute conjunctive queries via sequences of binary joins (e.g. hash joins or sort-merge joins). For cyclic queries such as the triangle query $Q_\Delta = R(A, B) \bowtie S(B, C) \bowtie T(A, C)$, any binary execution plan can generate intermediate relations of size $\Theta(N^2)$ even when the final output is completely empty ($|Q_\Delta| = 0$).

The **Atserias-Grohe-Marx (AGM) Inequality** (2008, 2013) resolves the exact upper bound on the output size of any conjunctive query over relational hypergraph $\mathcal{H} = (\mathcal{V}, \mathcal{E})$:
$$|Q(D)| \le \prod_{e \in \mathcal{E}} |R_e|^{x_e^*}$$
where $x^* = (x_e^*)_{e \in \mathcal{E}}$ is the optimal solution to the **fractional edge cover** linear program:
$$\min \sum_{e \in \mathcal{E}} x_e \quad \text{subject to} \quad \sum_{e: v \in e} x_e \ge 1 \; (\forall v \in \mathcal{V}), \quad x_e \ge 0$$
The value $\rho^*(\mathcal{H}) = \sum_{e} x_e^*$ is the fractional edge cover number. For the triangle query, $\rho^*(\mathcal{H}_\Delta) = 3/2$, proving that $|Q_\Delta| \le N^{3/2}$.

---

## 2. Worst-Case Optimal Join Algorithms
An algorithm is called **worst-case optimal** if its execution time satisfies:
$$O\left(|\mathcal{H}| \cdot N^{\rho^*(\mathcal{H})} \cdot \log N\right)$$
matching the worst-case output bound up to polylogarithmic factors.

### 2.1 Leapfrog Triejoin (Veldhuizen 2014)
Leapfrog Triejoin organizes each relation into a sorted prefix trie (B-tree index). At each variable level:
1. Iterators for all relations containing variable $X_i$ are positioned at the root of their subtrees.
2. The algorithm performs a multi-way intersection via "leapfrogging": the iterator pointing to the smallest key leaps ahead to the maximum current key until all iterators either coincide (match found) or overshoot.
3. The leapfrog search advances in $O(k \log N)$ time, avoiding any intermediate non-surviving tuples.

---

## 3. Recommended Readings
- Atserias, Grohe, Marx (2013) — *Size Bounds and Query Plans for Relational Joins*. FOCS 2008 / SIAM J. Comput. 42(4).
- Ngo, Porat, Ré, Rudra (2012) — *Worst-case Optimal Join Algorithms*. PODS 2012 / J. ACM 65(3).
- Veldhuizen (2014) — *Leapfrog Triejoin: a simple, worst-case optimal join algorithm*. ICDT 2014.
