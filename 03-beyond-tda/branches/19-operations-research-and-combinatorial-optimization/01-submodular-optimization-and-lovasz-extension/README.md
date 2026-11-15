# Sub-Branch 19.1: Submodular Optimization and the Lovász Extension

> **Parent Treatise**: [Branch 19 Monograph](../../19-operations-research-and-combinatorial-optimization.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`submodular_optimization.py`](../submodular_optimization.py) (`LovaszExtension`, `MinouxLazyGreedy`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 1, 2) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Discrete Convexity

In continuous optimization, convex functions $\min_{x} g(x)$ are computationally tractable because every local minimum is a global minimum, and gradient descent reliably finds the optimal solution. In discrete optimization, however, searching among the $2^n$ subsets of a ground set $V$ usually leads to combinatorial intractability.

The mathematical miracle of **Submodularity** is that it is the exact discrete equivalent of convexity:
$$\forall A, B \subseteq V: \quad f(A) + f(B) \ge f(A \cap B) + f(A \cup B).$$
In 1983, **László Lovász** proved that any submodular set function $f$ can be continuously extended to the entire continuous unit hypercube $[0, 1]^n$ via the **Lovász Extension** $\hat{f}(x)$:
1. $\hat{f}(x)$ interpolates $f$ at all binary corners: $\hat{f}(\mathbf{1}_S) = f(S)$.
2. **$\hat{f}(x)$ is convex if and only if $f$ is submodular!**
3. Minimizing the continuous convex function $\hat{f}(x)$ over $[0, 1]^n$ yields the exact global minimum of the discrete set function $f(S)$!

Thanks to the Lovász extension and polyhedral duality, **Submodular Function Minimization (SFM)** is solvable in **strongly polynomial time** (Schrijver 2000; Iwata, Fleischer, Fujishige 2001)—an extraordinary theoretical property in combinatorial optimization.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $V = \{1, \dots, n\}$ | Finite ground set of elements ($|V| = n$). |
| $f: 2^V \to \mathbb{R}$ | Submodular set function ($f(\emptyset) = 0$). |
| $P(f) = \{x \in \mathbb{R}^n : x(S) \le f(S) \; \forall S \subseteq V\}$ | Submodular polyhedron. |
| $B(f) = \{x \in P(f) : x(V) = f(V)\}$ | Base polytope of $f$ (bounded, compact convex set). |
| $\pi = (\pi_1, \dots, \pi_n)$ | Permutation of $V$ sorting coordinates descending: $x_{\pi_1} \ge \dots \ge x_{\pi_n}$. |
| $S_i = \{\pi_1, \dots, \pi_i\}$ | Chain of nested subsets formed by prefix elements of permutation $\pi$. |
| $\hat{f}: [0, 1]^n \to \mathbb{R}$ | Lovász extension: $\hat{f}(x) = \sum_{i=1}^n x_{\pi_i} (f(S_i) - f(S_{i-1}))$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Edmonds' Polymatroid Greedy Theorem; Edmonds 1970)
For any weight vector $c \in \mathbb{R}^n$, the linear optimization problem over the base polytope:
$$\max_{x \in B(f)} \langle c, x \rangle$$
is solved exactly by sorting coordinates $c_{\pi_1} \ge c_{\pi_2} \ge \dots \ge c_{\pi_n}$ and setting:
$$x^*_{\pi_i} = f(S_i) - f(S_{i-1}), \quad \text{where } S_i = \{\pi_1, \dots, \pi_i\}.$$
The vector $x^*$ is an extreme vertex of $B(f)$, computed in $O(n \log n)$ time.

**Step-by-Step Proof**:
1. *Dual Linear Program*: The linear program $\max c^T x$ s.t. $x(S) \le f(S)$ ($\forall S \subset V$) and $x(V) = f(V)$ has dual variables $y_S \ge 0$ for $S \subset V$ and $y_V \in \mathbb{R}$:
   $$\min \sum_{S \subseteq V} y_S f(S) \quad \text{subject to} \quad \sum_{S: i \in S} y_S = c_i \; (\forall i \in V), \; y_S \ge 0 \; (S \ne V).$$
2. *Construct Dual Candidate*: Define dual assignment along the chain $S_i$:
   $$y^*_{S_i} = c_{\pi_i} - c_{\pi_{i+1}} \ge 0 \quad (i = 1, \dots, n-1), \qquad y^*_V = c_{\pi_n}.$$
   All other dual variables are set to $0$.
3. *Dual Feasibility*: For any element $\pi_k$, the sum of dual variables covering $\pi_k$ is $\sum_{i=k}^n y^*_{S_i} = (c_{\pi_k} - c_{\pi_{k+1}}) + \dots + c_{\pi_n} = c_{\pi_k}$. Dual feasibility holds!
4. *Primal-Dual Value Equivalence*:
   $$\sum_{S} y^*_S f(S) = \sum_{i=1}^{n-1} (c_{\pi_i} - c_{\pi_{i+1}}) f(S_i) + c_{\pi_n} f(V) = \sum_{i=1}^n c_{\pi_i} \big(f(S_i) - f(S_{i-1})\big) = \langle c, x^* \rangle.$$
5. By LP Strong Duality, primal vector $x^*$ and dual assignment $y^*$ are simultaneously optimal. $\blacksquare$

### Theorem 2 (Lovász Convexity Equivalence)
$\hat{f}: [0, 1]^n \to \mathbb{R}$ is convex on $[0, 1]^n$ if and only if $f$ is submodular. Moreover, $\min_{S \subseteq V} f(S) = \min_{x \in [0, 1]^n} \hat{f}(x)$.

---

## 4. Worked Numerical Trace: Lovász Extension and Subgradient Vector

Let ground set $V = \{1, 2, 3\}$.  
Submodular cut function:
- $f(\emptyset) = 0$
- $f(\{1\}) = 5, \; f(\{2\}) = 4, \; f(\{3\}) = 6$
- $f(\{1, 2\}) = 7, \; f(\{1, 3\}) = 8, \; f(\{2, 3\}) = 7$
- $f(\{1, 2, 3\}) = 9$

Evaluate $\hat{f}(x)$ at $x = (0.3, 0.8, 0.5) \in [0, 1]^3$:
1. **Sort coordinates descending**:
   $$x_2 = 0.8 \ge x_3 = 0.5 \ge x_1 = 0.3 \ge 0.0.$$
   Permutation: $\pi = (2, 3, 1)$.
2. **Form Nested Subsets**:
   - $S_0 = \emptyset \implies f(S_0) = 0$
   - $S_1 = \{2\} \implies f(S_1) = 4$
   - $S_2 = \{2, 3\} \implies f(S_2) = 7$
   - $S_3 = \{2, 3, 1\} = V \implies f(S_3) = 9$
3. **Compute Extreme Subgradient $g \in B(f)$**:
   - $g_2 = f(S_1) - f(S_0) = 4 - 0 = 4$
   - $g_3 = f(S_2) - f(S_1) = 7 - 4 = 3$
   - $g_1 = f(S_3) - f(S_2) = 9 - 7 = 2$
   Subgradient vector: $g = (g_1, g_2, g_3)^T = (2, 4, 3)^T$.  
   Check base polytope equality: $g(V) = 2 + 4 + 3 = 9 = f(V)$.
4. **Evaluate Extension Value**:
   $$\hat{f}(x) = \langle g, x \rangle = 2(0.3) + 4(0.8) + 3(0.5) = 0.6 + 3.2 + 1.5 = 5.3.$$

---

## 5. Complexity Comparison Table

| Algorithm | Model | Operation Type | Worst-Case Complexity | Optimality |
| :--- | :--- | :--- | :--- | :--- |
| **Grötschel-Lovász-Schrijver (1981)** | Ellipsoid Method | Continuous separation oracle | $O(n^5 \operatorname{polylog} n)$ | Exact (Weakly Poly) |
| **Schrijver (2000)** | Combinatorial Push-Relabel | Discrete active sets | $O(n^8)$ | Exact (Strongly Poly) |
| **Iwata-Fleischer-Fujishige (2001)** | Combinatorial Scaling | Augmenting paths on $B(f)$ | $O(n^7 \log^2 n)$ | Exact (Strongly Poly) |
| **Orlin (2009)** | Fast Combinatorial SFM | Distance-labeled flow graphs | $O(n^5 T_f + n^6)$ | Exact (State of the Art) |
| **Fujishige Min-Norm Point** | Projected Quadratic Program | Minimum norm on $B(f)$ | Finite (heuristic fast) | Exact |

---

## 6. Pseudocode with Invariant Assertions

```python
def evaluate_lovasz_extension(f: SubmodularFunction, x: list[float]) -> tuple[float, list[float]]:
    """Evaluate Lovasz extension f_hat(x) and compute an exact subgradient g in B(f).
    
    Invariant: Coordinates sorted descending define a chain of nested sets S_i.
    Edmonds' greedy increments g_pi[i] = f(S_i) - f(S_{i-1}) produce a vertex of B(f).
    Postcondition: Returns (f_hat(x), subgradient_vector).
    """
    n = len(x)
    # Sort indices descending by coordinate value
    sorted_indices = sorted(range(n), key=lambda i: x[i], reverse=True)
    
    g = [0.0] * n
    current_set = set()
    prev_val = f(current_set)
    f_hat_val = 0.0
    
    for idx in sorted_indices:
        current_set.add(idx)
        curr_val = f(current_set)
        marginal_gain = curr_val - prev_val
        g[idx] = marginal_gain
        f_hat_val += x[idx] * marginal_gain
        prev_val = curr_val
        
    return f_hat_val, g
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Non-Submodular Function Failure**: If $f$ is non-submodular (e.g. $f(\{1\}) = 1, f(\{2\}) = 1, f(\{1, 2\}) = 3$), then $\hat{f}(x)$ fails convexity. A subgradient descent or ellipsoid algorithm will oscillate or terminate at a false local minimum.
2. **Degenerate Equal Coordinates**: When multiple coordinates share identical values ($x_i = x_j$), the permutation $\pi$ is not unique. However, any tie-breaking choice produces an identical extension value $\hat{f}(x)$ because $\hat{f}$ is continuous.

---

## 8. Verified Primary Bibliography

1. **Edmonds, J.** (1970). *Submodular functions, matroids, and certain polyhedra*. In Combinatorial Structures and Their Applications, Gordon and Breach, New York, 69–87.
2. **Lovász, L.** (1983). *Submodular functions and convexity*. In Mathematical Programming: The State of the Art, Springer, 235–257. DOI: `10.1007/978-3-642-68874-4_10`.
3. **Schrijver, A.** (2000). *A combinatorial algorithm minimizing submodular functions in strongly polynomial time*. Journal of Combinatorial Theory, Series B, 80(2), 346–355. DOI: `10.1006/jctb.2000.1989`.
4. **Iwata, S., Fleischer, L., & Fujishige, S.** (2001). *A combinatorial strongly polynomial algorithm for minimizing submodular functions*. Journal of the ACM, 48(4), 761–777. DOI: `10.1145/502090.502096`.
