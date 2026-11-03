# High-Yield Formula & Proof Cheatsheet (`workspace/notes-and-questions/exam-prep-cheatsheet.md`)

A rapid-reference guide for exam preparation, qualifying exams, and theoretical interviews.

---

## 1. Asymptotics & Recurrences

### Master Theorem
For recurrence $T(n) = a T(n/b) + \Theta(n^k \log^p n)$ with $a \ge 1, b > 1, k \ge 0$:
- **Case 1**: $k < \log_b a \implies T(n) = \Theta(n^{\log_b a})$ (leaves dominate).
- **Case 2**: $k = \log_b a \implies T(n) = \Theta(n^{\log_b a} \log^{p+1} n)$ (balanced work across levels).
- **Case 3**: $k > \log_b a$ and $a f(n/b) \le c f(n)$ for $c < 1 \implies T(n) = \Theta(n^k \log^p n)$ (root dominates).

### Akra-Bazzi Theorem
For $T(x) = g(x) + \sum_{i=1}^k a_i T(b_i x + h_i(x))$ where $\sum a_i b_i^p = 1$:
$$T(x) = \Theta\left(x^p \left(1 + \int_1^x \frac{g(u)}{u^{p+1}} du\right)\right)$$

---

## 2. Paradigms & Invariants

| Paradigm | Core Invariant to Prove | Primary Proof Technique | Canonical Failure Mode |
| :--- | :--- | :--- | :--- |
| **Divide & Conquer** | Subproblems are strictly non-overlapping and partition state space | Induction on problem size $n$ | Overlapping subproblems ($\to$ exponential tree) |
| **Greedy** | Greedy choices never rule out an optimal solution | Exchange argument / Greedy-Stays-Ahead | Local trap / Non-matroid independence system |
| **Dynamic Programming** | Subproblem optimality implies global optimality (Bellman) | Induction over topological order of state DAG | Cycles in state dependencies / non-substructural cost |
| **Linear Programming** | Feasibility + Complementary Slackness $\iff$ Global Optimality | Strong Duality Theorem / Farkas Lemma | Degeneracy cycling (resolve with Bland's rule) |
| **Network Flows** | Conservation $\sum_v f(u, v) = 0$ and Capacity $f(e) \le c(e)$ | Max-Flow Min-Cut Theorem | Irrational capacities with arbitrary path selection |
| **Reductions** | $x \in A \iff f(x) \in B$ in polynomial time $O(n^c)$ | Bidirectional implication ($(\implies)$ and $(\impliedby)$) | Proving the wrong direction ($B \le_p A$ instead of $A \le_p B$) |

---

## 3. Polynomial-Time Reduction Catalog

```mermaid
flowchart TD
    CIRCSAT["Circuit-SAT (Cook 1971 / Levin 1973)"] --> SAT["3-SAT"]
    SAT --> CLIQUE["CLIQUE"]
    SAT --> VC["VERTEX COVER"]
    CLIQUE --> IS["INDEPENDENT SET"]
    VC --> IS
    VC --> DS["DOMINATING SET"]
    SAT --> SUBSET["SUBSET SUM"]
    SUBSET --> KNAP["KNAPSACK"]
    SUBSET --> PART["PARTITION"]
    SAT --> HAM["HAMILTONIAN CYCLE"]
    HAM --> TSP["TRAVELING SALESPERSON (DECISION)"]
```

---

## 4. Personal Exam Notes & Memory Hooks

*(Add your high-priority mnemonic reminders here!)*
- 
