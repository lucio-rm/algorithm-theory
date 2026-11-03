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

## 4. Approximation Ratios & Inapproximability Barriers

| Problem | Best Polynomial Algorithm | Guarantee | Hardness Barrier |
| :--- | :--- | :--- | :--- |
| **Metric TSP** | Christofides (1976) / Karlin-Klein-Oveis Gharan (2020) | $3/2$ (improved to $3/2 - 10^{-36}$) | NP-hard to approximate within $123/122 \approx 1.008$ (Karpinski et al. 2015) |
| **Vertex Cover** | Maximal Matching / LP Rounding | $2.0$ | UGC-hard for $2 - \epsilon$ (Khot-Regev 2008); NP-hard for $1.3606$ (Dinur-Safra 2005) |
| **Set Cover** | Greedy Frequency-Weight Ratio | $H_n = \ln n + 1$ | NP-hard to approximate within $(1 - o(1)) \ln n$ (Dinur-Steurer 2014) |
| **Max-Cut** | Goemans-Williamson (1995) SDP Rounding | $\alpha_{\text{GW}} \approx 0.87856$ | UGC-optimal: NP-hard to beat $0.87856$ under Unique Games (Khot et al. 2007) |
| **Knapsack** | Dynamic Programming on Value Domain | FPTAS: $(1 - \epsilon)$ in $O(n^3/\epsilon)$ | Strongly NP-hard to admit EPTAS in $1/\epsilon^{O(1)}$ without value scaling |

---

## 5. Tail Bounds & Concentration Inequalities

- **Markov's Inequality** (Non-negative random variable $X \ge 0$, $a > 0$):
  $$\Pr[X \ge a] \le \frac{\mathbb{E}[X]}{a}$$
- **Chebyshev's Inequality** (Random variable with finite variance $\sigma^2$):
  $$\Pr[|X - \mu| \ge k\sigma] \le \frac{1}{k^2}$$
- **Chernoff Multiplicative Bounds** (Sum of independent Poisson trials $X = \sum_{i=1}^n X_i$, $\mu = \mathbb{E}[X]$):
  $$\text{Upper: } \Pr[X \ge (1+\delta)\mu] \le \left(\frac{e^\delta}{(1+\delta)^{1+\delta}}\right)^\mu \le \exp\left(-\frac{\mu \delta^2}{3}\right) \quad (\forall \delta \in (0, 1])$$
  $$\text{Lower: } \Pr[X \le (1-\delta)\mu] \le \exp\left(-\frac{\mu \delta^2}{2}\right) \quad (\forall \delta \in (0, 1))$$
- **Karger's Min-Cut Success Bound**:
  $$\Pr[\text{Cut } C \text{ survives contraction to 2 nodes}] \ge \frac{2}{n(n-1)}$$
  $$\implies N = \binom{n}{2} \ln(1/\delta) \text{ independent runs amplify success to } 1 - \delta.$$

---

## 6. Dynamic Programming Speedup Checklist

- **Divide & Conquer DP ($O(K N^2) \to O(K N \log N)$)**:
  - *Condition*: Cost function satisfies Monge quadrangle inequality $C[a][c] + C[b][d] \le C[a][d] + C[b][c]$ for $a \le b \le c \le d$.
  - *Property*: Optimal split point is totally monotone: $\text{opt}[k][j] \le \text{opt}[k][j+1]$.
- **Knuth's Optimization ($O(N^3) \to O(N^2)$)**:
  - *Condition*: Quadrangle inequality + monotonicity on interval costs.
  - *Telescoping Bound*: $\text{opt}[i][j-1] \le \text{opt}[i][j] \le \text{opt}[i+1][j]$.
- **Convex Hull Trick (CHT)**:
  - *Form*: $DP[i] = \min_{j < i} \{ DP[j] + m_j x_i + c_j \}$.
  - *Complexity*: $O(N)$ with monotone slopes using deque; $O(N \log \text{Range})$ arbitrary slopes using Li Chao Segment Tree.
- **Aliens Trick / WQS Binary Search**:
  - Eliminates exact cardinality constraint $k$ via Lagrangian penalty $\lambda$: $\min_{|S|=k} f(S) = \max_\lambda \{ \min_S [f(S) + \lambda |S|] - \lambda k \}$.
- **Broken-Profile (Plug) Grid Tilings**:
  - Cell-by-cell frontier bitmask transitions in $O(N \cdot M \cdot 2^N)$. Exact domino tilings on $4 \times 4 \to 36$, $4 \times 6 \to 281$.

---

## 7. Post-PhD Theoretical Frontier Cheatsheet

- **Algorithmic Game Theory**:
  - *Roughgarden's $(\lambda, \mu)$-Smoothness*: $\sum_i C_i(s_i^*, s_{-i}) \le \lambda \text{OPT} + \mu \text{Cost}(s) \implies \text{PoA} \le \frac{\lambda}{1 - \mu}$ holds robustly across Pure Nash, Mixed Nash, Correlated, and Coarse Correlated Equilibria.
  - *Myerson's Virtual Valuation*: $\psi(v) = v - \frac{1 - F(v)}{f(v)}$. Reserve price is $r^* = \psi^{-1}(0)$. Ironing uses concave majorant in quantile space for non-regular distributions.
- **Evolutionary & Metaheuristic Theory**:
  - *Holland's Schema Theorem*: $\mathbb{E}[m(H, t+1)] \ge m(H, t) \frac{f(H)}{\bar{f}} \left[ 1 - p_c \frac{\delta(H)}{l-1} - o(H) p_m \right]$.
  - *Hajek's Cooling Schedule*: $T_k \ge \frac{d^*}{\ln(k+1)}$ is necessary and sufficient for asymptotic convergence to global minima in Simulated Annealing.
  - *CMA-ES Invariance*: Strict rotational invariance and rank-based invariance under monotonic fitness transformations $g(f(x))$.

---

## 8. Personal Exam Notes & Memory Hooks

*(Add your high-priority mnemonic reminders here!)*
- 
