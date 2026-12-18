# Sub-Branch 11.3 — Random Graphs and Percolation

> **Parent Branch**: [Statistical Physics and Random Structures](../README.md)  
> **Companion Module**: [`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py) (`MoserTardosLLL`, `MoserTardosResult`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Add edges uniformly at random to $n$ isolated vertices, one by one. At first you only see tiny trees of size $O(\log n)$. Then, right as the average vertex degree crosses $c = 1$ ($p = 1/n$), a sudden **percolation phase transition** occurs: the isolated clusters abruptly fuse into a single **giant connected component** containing a constant fraction of the entire graph—the exact random-graph analogue of water freezing or epidemics turning supercritical!

A parallel algorithmic miracle appears in **Moser–Tardos Constructive Lovász Local Lemma (2010)**: when random constraints only overlap locally ($e p (d + 1) \le 1$), simply resampling any violated constraint repeatedly is guaranteed to halt in expected linear time—proven via an information-theoretic **entropy compression** argument showing an infinite run would compress random bits below their Shannon entropy!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $G(n, p)$ | Erdős–Rényi random graph on $n$ vertices; each of $\binom{n}{2}$ edges is present i.i.d. with probability $p$. |
| $c = n p$ | Expected average vertex degree in the sparse scaling $p = c/n$. |
| $L_1(G)$ | Size (vertex count) of the largest connected component of $G$. |
| $\theta(c) \in [0, 1)$ | Survival probability of a $\text{Poisson}(c)$ Galton–Watson branching process ($\theta = 1 - e^{-c\theta}$). |
| $\mathcal{A} = \{A_1, \dots, A_m\}$ | Finite collection of bad events over mutually independent random variables $\mathcal{P}$. |
| $\Gamma(A) \subset \mathcal{A}$ | Dependency neighborhood of $A$ (events sharing at least one variable with $A$, excluding $A$). |

- **Constructive LLL**: Given variables $\mathcal{P}$ and bad events $\mathcal{A}$ with $x : \mathcal{A} \to (0, 1)$ satisfying $\Pr[A] \le x(A) \prod_{B \in \Gamma(A)} (1 - x(B))$, find an assignment avoiding all $A \in \mathcal{A}$ in expected polynomial time.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Giant Component Emergence in $G(n, c/n)$ (Erdős & Rényi, 1960)
**Theorem 3.1 (Erdős–Rényi Phase Transition).** *In $G(n, c/n)$:*
1. *If $c < 1$ (subcritical): $L_1(G) = O(\log n)$ with high probability.*
2. *If $c = 1$ (critical window): $L_1(G) = \Theta(n^{2/3})$ w.h.p.*
3. *If $c > 1$ (supercritical): $L_1(G) = (\theta(c) \pm o(1)) n$ w.h.p., where $\theta(c)$ is the unique positive root of $\theta = 1 - e^{-c\theta}$, and the second-largest component has size $O(\log n)$.*

*Proof Sketch of Subcritical Bound & Supercritical Branching Limit.*
1. **Subcritical ($c < 1$)**: Explore component $C_v$ via BFS. Each newly discovered vertex discovers $\operatorname{Binomial}(n_{\text{rem}}, c/n) \preceq \operatorname{Binomial}(n, c/n)$ children. After $k$ steps, the queue size is $1 + \sum_{i=1}^k (X_i - 1)$ with $\mathbb{E}[X_i] \le c$. By a multiplicative Chernoff bound on $\sum_{i=1}^k X_i \sim \operatorname{Binomial}(kn, c/n)$ with mean $c k < k$:
   $$\Pr[|C_v| \ge k] \le \Pr\!\left[\sum_{i=1}^k X_i \ge k\right] \le \exp\!\left(-\frac{(1 - c)^2}{2c + (1-c)} k\right) = e^{-\Omega((1-c)^2 k)}.$$
   Choosing $k = C' \frac{\ln n}{(1-c)^2}$ and union-bounding over all $n$ starting vertices proves $L_1(G) = O(\log n)$ with probability $1 - n^{-2}$!
2. **Supercritical ($c > 1$)**: Early in BFS, $n_{\text{rem}} = (1 - o(1))n$, so the offspring distribution approaches $\text{Poisson}(c)$ with generating function $G(s) = \sum_{k=0}^\infty e^{-c} \frac{c^k}{k!} s^k = e^{c(s - 1)}$. The extinction probability $q$ satisfies the fixed-point equation $q = G(q) = e^{c(q - 1)}$, so the survival probability $\theta = 1 - q$ satisfies $\theta = 1 - e^{-c\theta}$! Concentration of the number of vertices inside components exceeding $\omega(\log n)$ pins $L_1(G) / n \to \theta(c)$. $\blacksquare$

### B. Moser–Tardos Constructive LLL via Witness Trees (2010)
**Theorem 3.2 (Moser & Tardos, *J. ACM* 2010).** *If $\Pr[A] \le x(A) \prod_{B \in \Gamma(A)} (1 - x(B))$ for all $A \in \mathcal{A}$, then repeatedly picking any occurring bad event $A$ and resampling all variables in $\operatorname{vbl}(A)$ terminates with an assignment avoiding all bad events after an expected number of resamplings at most:*
$$\mathbb{E}[\text{Resamplings}] \le \sum_{A \in \mathcal{A}} \frac{x(A)}{1 - x(A)}.$$

*Proof (Step-by-Step via Witness Tree Coupling).*
1. For each resampling step $t$ of event $A_t$, build a **witness tree** $\tau(t)$ backward from $t$ down to $1$: place $A_t$ at the root, and scan $s = t-1, \dots, 1$, attaching event $A_s$ as a child of the *deepest* existing node $v \in \tau$ with $\operatorname{vbl}(A_s) \cap \operatorname{vbl}(A_v) \neq \emptyset$ (discarding $A_s$ if disjoint from the entire tree).
2. **Witness Tree Lemma**: Distinct steps $t_1 \neq t_2$ produce **distinct** witness trees ($\tau(t_1) \neq \tau(t_2)$), because if $A_{t_1} = A_{t_2} = A$ with $t_1 < t_2$, step $t_1$ shares variables with the root of $\tau(t_2)$ and must enter $\tau(t_2)$ at depth $\ge 1$, giving $\tau(t_2)$ strictly more copies of $A$ than $\tau(t_1)$!
3. **Probability of a Fixed Tree $\tau$**: Vertices at the same depth in $\tau$ share no variables, and scanning $\tau$ bottom-up shows each node $v$ must evaluate to bad on *fresh independent* variable samples! Thus $\Pr[\tau \text{ occurs}] \le \prod_{v \in \tau} \Pr[A_v]$.
4. **Galton–Watson Branching Bound**: Couple $\tau$ to a multitype Galton–Watson process where node $A$ independently spawns each neighbor $B \in \Gamma^+(A) = \{A\} \cup \Gamma(A)$ with probability $x(B)$ (and rejects with $1 - x(B)$). The branching probability of tree $\tau$ is $p_{\text{GW}}(\tau) = \frac{1 - x(A_{\text{root}})}{x(A_{\text{root}})} \prod_{v \in \tau} x(A_v) \prod_{B \in \Gamma^+(A_v)} (1 - x(B)) \ge \frac{1 - x(A_{\text{root}})}{x(A_{\text{root}})} \prod_{v \in \tau} \Pr[A_v]$! Summing over all trees rooted at $A$ (whose Galton–Watson total probability is $\le 1$) gives $\mathbb{E}[\text{resamplings of } A] = \sum_{\tau \text{ rooted at } A} \Pr[\tau \text{ occurs}] \le \frac{x(A)}{1 - x(A)}$. $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Giant Component Fraction in $G(n, 2/n)$ ($c = 2$)**:
   Solve $\theta = 1 - e^{-2\theta}$ numerically by fixed-point iteration from $\theta_0 = 0.8$:
   - $\theta_1 = 1 - e^{-2(0.8)} = 1 - e^{-1.6} = 1 - 0.2019 = 0.7981$.
   - $\theta_2 = 1 - e^{-2(0.7981)} = 1 - 0.2027 = 0.7973$.
   - $\theta_3 = 1 - e^{-2(0.7973)} = 0.7968$.
   Check: $1 - e^{-2(0.7968)} = 0.7968$: in $G(n, 2/n)$, **$79.68\%$** of all vertices belong to the giant component, while all remaining components have size $O(\log n)$!
2. **Moser–Tardos Symmetric LLL Budget for $k$-SAT**:
   Suppose a $4$-SAT formula has $m = 100$ clauses, and each clause shares variables with at most $d = 4$ other clauses.
   - Bad event probability: $p = 2^{-4} = 1/16$.
   - Symmetric LLL condition: $e \cdot p \cdot (d + 1) = e \cdot \frac{1}{16} \cdot 5 = \frac{5e}{16} \approx 0.8495 \le 1$ (holds!).
   - Choosing $x(A) = \frac{1}{d + 1} = \frac{1}{5}$ gives $\mathbb{E}[\text{total resamplings}] \le m \cdot \frac{1/5}{4/5} = \frac{100}{4} = \mathbf{25}$ expected resampling steps!

---

## 5. Complexity Comparison Table

| Model / Problem | Threshold / Condition | Structural Result | Algorithmic Bound |
| :--- | :--- | :--- | :--- |
| **$G(n, c/n)$ Subcritical** | $c < 1$ | $L_1(G) = O(\log n)$ | Trivial $O(n)$ component BFS |
| **$G(n, c/n)$ Supercritical** | $c > 1$ | $L_1(G) \approx \theta(c) n$ | Giant emerges at $p = 1/n$ |
| **$G(n, p)$ Connectivity** | $p = \frac{\ln n + c}{n}$ | $\Pr[\text{connected}] \to e^{-e^{-c}}$ | Sharp threshold at $\ln n / n$ |
| **Moser–Tardos LLL** | $e p (d+1) \le 1$ (sym.) | Solution exists & found fast | $\mathbb{E}[\text{steps}] \le \sum \frac{x(A)}{1-x(A)} = O(m)$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Missing Mutual Independence of Variables**: Moser–Tardos requires each bad event $A_i$ to depend on a subset of *mutually independent* random variables; if two events share correlated variables without being linked in $\Gamma(A)$ (e.g., uniform permutation rows in Latin squares require specialized lopsided LLL extensions), naive resampling can loop!
2. **Subcritical vs. Connectivity Threshold Confusion**: A common misconception equates giant-component emergence ($p = 1/n$) with full graph connectivity ($p = \frac{\ln n}{n}$); between $1/n$ and $\ln n / n$, $G(n, p)$ has a giant component **and** $\Theta(n e^{-np})$ isolated vertices!
3. **Python Implementation Walkthrough ([`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py))**:
   - `MoserTardosLLL`, `MoserTardosResult`, `WitnessTreeNode`: Implements constructive LLL resampling on $k$-CNF formulas and tracks exact witness-tree statistics.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`graph-foundations`](../../../../00-prerequisites/graph-foundations/README.md).
- **Verified References**: Erdős & Rényi (1960, *Publ. Math. Inst. Hung. Acad. Sci.*); Moser & Tardos (2010, DOI `10.1145/1667053.1667060`).
- **Mastery Check**:
  - [ ] Prove $L_1(G(n, c/n)) = O(\log n)$ for $c < 1$ via BFS queue domination and Chernoff bounds.
  - [ ] Derive $\theta = 1 - e^{-c\theta}$ for the giant component size in $G(n, c/n)$ when $c > 1$.
  - [ ] Prove why distinct Moser–Tardos resampling steps yield distinct witness trees and bound $\mathbb{E}[\text{steps}] \le \sum \frac{x(A)}{1 - x(A)}$.
  - [ ] Contrast the giant-component threshold ($1/n$) with the connectivity threshold ($\ln n / n$).
