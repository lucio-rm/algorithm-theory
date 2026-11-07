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
For $T(x) = g(x) + \sum_{i=1}^k a_i T(b_i x + h_i(x))$ where $\sum_{i=1}^k a_i b_i^p = 1$ and $|h_i(x)| = O(x / \log^2 x)$:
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

## 7. Multiverse Nexus & Frontier Area Cheatsheet

### Branch 01: Economics & Algorithmic Game Theory
- **Roughgarden's $(\lambda, \mu)$-Smoothness**: $\sum_i C_i(s_i^*, s_{-i}) \le \lambda \text{OPT} + \mu \text{Cost}(s) \implies \text{PoA} \le \frac{\lambda}{1 - \mu}$ holds robustly across Pure Nash, Mixed Nash, Correlated, and Coarse Correlated Equilibria.
- **Myerson's Virtual Valuation**: $\psi(v) = v - \frac{1 - F(v)}{f(v)}$. Optimal reserve price is $r^* = \psi^{-1}(0)$. Ironing uses concave majorant in quantile space for non-regular distributions.
- **PPAD Class**: Defined by End-of-Line on directed parity graphs; 2-player Nash is PPAD-complete.

### Branch 02: Biology & Evolutionary Metaheuristics
- **Holland's Schema Theorem**: $\mathbb{E}[m(H, t+1)] \ge m(H, t) \frac{f(H)}{\bar{f}} \left[ 1 - p_c \frac{\delta(H)}{l-1} - o(H) p_m \right]$.
- **Hajek's Cooling Schedule**: $T_k \ge \frac{d^*}{\ln(k+1)}$ is necessary and sufficient for asymptotic convergence to global minima in Simulated Annealing.
- **Drift Theorems**: Additive drift gives $E[T] \le X_0 / \delta$; Multiplicative drift gives $E[T] \le \frac{1 + \ln(X_0/s_{\min})}{c}$.

### Branch 03: Physics & Quantum Computation
- **Quantum Fourier Transform (QFT)**: Evaluates roots of unity in $O(\log^2 N)$ gates; basis of Shor's period finding in $\mathbf{BQP}$.
- **Grover's Amplitude Amplification**: Rotates state vector by $\theta \approx 2/\sqrt{N}$ per step; quadratic speedup in $\frac{\pi}{4}\sqrt{N}$ iterations.
- **BBBV Lower Bound**: Unstructured quantum search requires $\Omega(\sqrt{N})$ queries; quantum computers cannot solve NP-complete problems in polynomial time via generic oracles.

### Branch 04: Cognitive Science & Reinforcement Learning
- **Bellman Contraction**: $(T^* V)(s) = \max_a [R(s, a) + \gamma \sum P(s' \mid s, a) V(s')]$; contraction factor $\gamma < 1$ under $\ell_\infty$ norm guarantees unique fixed point $V^*$.
- **Deadly Triad**: Unbounded divergence occurs when combining function approximation, bootstrapping, and off-policy training.
- **Continuous Modern Hopfield Energy**: $E(x) = -\beta^{-1} \operatorname{lse}(\beta X^T x) + \frac{1}{2} x^T x$; single-step minimization yields the Transformer Attention map $\operatorname{softmax}(\beta X^T x) X$.

### Branch 05: Algebra, Number Theory & Cryptography
- **LLL Lattice Reduction**: Computes reduced basis in $O(n^5 m \log^3 C)$ time; shortest vector satisfies $\|b_1\| \le 2^{(n-1)/2} \det(\mathcal{L})^{1/n}$.
- **Babai's Nearest Plane**: Solves Closest Vector Problem (CVP) within factor $2^{n/2}$; fails when basis vectors are skewed or nearly collinear.
- **Learning With Errors (LWE)**: Finding $s$ from $(A, A s + e \bmod q)$ is as hard as quantum worst-case lattice problems (SVP, SIVP).

### Branch 06: Information Theory & Data Compression
- **Shannon Source Coding Theorem**: Expected prefix code length satisfies $H(X) \le L < H(X) + 1$.
- **Asymptotic Equipartition Property (AEP)**: Typical set $A_\epsilon^{(n)}$ has probability $\ge 1 - \epsilon$ and cardinality $2^{n(H(X) \pm \epsilon)}$.
- **Arıkan Polar Codes**: Channel polarization $W \mapsto (W^-, W^+)$ achieves symmetric channel capacity with deterministic $O(N \log N)$ successive cancellation decoding.

### Branch 07: Distributed Systems & Consensus
- **Fischer-Lynch-Paterson (FLP) Impossibility**: No deterministic consensus protocol can guarantee safety and liveness in asynchronous networks with even a single crash failure.
- **Byzantine Fault Tolerance**: Synchronous consensus requires $n \ge 3m + 1$; asynchronous PBFT requires quorum intersections of size $2f + 1$ out of $3f + 1$ nodes.
- **Lamport Happened-Before**: Partial order $(E, \prec)$ generated by local sequence and message delivery.

### Branch 08: Computational Geometry & Topological Data Analysis
- **Persistent Homology Reduction**: Column-reduction on filtered boundary matrix $\partial$ in $O(m^3)$ time (practically near-linear with clearing).
- **Bottleneck Stability**: $d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g)) \le \|f - g\|_\infty$ protects persistence diagrams against continuous perturbations.
- **Johnson-Lindenstrauss Lemma**: $O(\epsilon^{-2} \log n)$ dimensions preserve all pairwise Euclidean distances within $(1 \pm \epsilon)$.

### Branch 09: Proof Complexity & Interactive Proofs
- **Cook-Reckhow Duality**: There exists a polynomially bounded propositional proof system $\iff \mathbf{NP} = \mathbf{co\text{-}NP}$.
- **Ben-Sasson-Wigderson Tradeoff**: Resolution proof size satisfies $S(F \vdash \bot) \ge \exp\left(\frac{(W(F \vdash \bot) - k)^2}{2n}\right)$.
- **Shamir's Theorem**: $\mathbf{IP} = \mathbf{PSPACE}$; interactive verification with sum-check protocols over low-degree polynomials.

### Branch 10: Statistical Physics & Random Structures
- **Gibbs Measure**: $\mu(\sigma) = \frac{1}{Z(\beta)} e^{-\beta H(\sigma)}$; captures thermal equilibrium and ground states as $\beta \to \infty$.
- **Replica Symmetry Breaking (1RSB)**: Satisfiability space clusters into exponentially many isolated components at threshold $\alpha_d$.
- **Overlap Gap Property (OGP)**: Forbidden pairwise distance gap $[\epsilon_1 n, \epsilon_2 n]$ unconditionally bars local search and low-degree algorithms.

### Branch 11: Continuous Optimization & Information Geometry
- **Self-Concordance**: $|D^3 F(x)[u, u, u]| \le 2 (D^2 F(x)[u, u])^{3/2}$; guarantees affine-invariant quadratic Newton convergence.
- **Nesterov Acceleration**: Accelerates smooth convex gradient descent from $O(1/k)$ to optimal $O(1/k^2)$, or from $O(\kappa)$ to $O(\sqrt{\kappa})$.
- **Natural Gradient**: Steepest descent along the Riemannian probability manifold under the Fisher information metric $g_{ij}(\theta)$.

### Branch 12: Formal Verification & Automated Reasoning
- **Floyd-Hoare Frame Rule**: $\frac{\{P\} C \{Q\}}{\{P * R\} C \{Q * R\}}$; separation logic spatial conjunction allows modular heap reasoning without global alias tracking.
- **Abstract Interpretation**: Galois connection $(\mathcal{P}(\Sigma), \alpha, \gamma, \mathcal{A})$ ensures sound over-approximation; widening $\nabla$ accelerates fixed-point convergence.
- **DPLL(T) Architecture**: Cooperating CDCL SAT solver and theory solvers via equality exchange and conflict clause generation.

---

## 8. High-Priority Mnemonic Reminders & Pitfalls to Avoid in Qualifying Exams

1. **Master Theorem Gap Trap**:
   - $f(n)$ must be *polynomially* larger or smaller than $n^{\log_b a}$, not merely asymptotically larger.
   - For example, $T(n) = 2T(n/2) + n \log n$ has $n^{\log_2 2} = n^1$, and $f(n) = n \log n$. Since $n \log n$ is not $O(n^{1-\epsilon})$ or $\Omega(n^{1+\epsilon})$, standard Case 1 and Case 3 do not apply! Case 2 with $p=1$ yields $\Theta(n \log^2 n)$.

2. **Potential Method Non-Negativity Trap**:
   - Always verify that the final potential satisfies $\Phi(D_m) \ge \Phi(D_0)$ for *all* valid states $D_m$.
   - If $\Phi(D_m) < \Phi(D_0)$, the telescoping sum leaves a negative deficit that underestimates true physical runtime.

3. **Dijkstra Negative Edge Trap**:
   - Never execute Dijkstra on graphs with negative-weight edges, even if no negative cycles exist.
   - Dijkstra's greedy settlement invariant relies on path lengths monotonically increasing along search branches; a single negative edge breaks this invariant. Use Bellman-Ford or Johnson potential reweighting $\hat{w}(u, v) = w(u, v) + h(u) - h(v)$.

4. **Network Flow Capacity Integrality**:
   - Total Unimodularity guarantees integer flow solutions *if and only if* edge capacities $c(e)$ are integers.
   - If capacities are irrational numbers, Ford-Fulkerson with arbitrary augmenting paths can fail to terminate and converge to an incorrect value strictly smaller than the true maximum flow.

5. **NP-Hardness Reduction Direction Trap**:
   - To prove problem $B$ is NP-hard, reduce **from** a known NP-hard problem $A$ **to** $B$ ($A \le_p B$).
   - Reducing $B \le_p A$ only proves $B \in \mathbf{NP}$, providing zero evidence of NP-hardness.

6. **Metric TSP Approximation Requires Triangle Inequality**:
   - Christofides' $3/2$ guarantee strictly requires $c(u, w) \le c(u, v) + c(v, w)$ to ensure shortcutting intermediate vertices cannot increase total tour cost.
   - General TSP without triangle inequality cannot be approximated within $2^{n^c}$ in polynomial time unless $\mathbf{P} = \mathbf{NP}$.

7. **Chernoff vs. Chebyshev Assumptions**:
   - Chebyshev's inequality requires only pairwise independent random variables and finite variance $\sigma^2$.
   - Chernoff multiplicative bounds require *mutual independence* of bounded Poisson trials to evaluate the moment generating function $\mathbb{E}[e^{t X}]$.

8. **Matroid Intersection Boundaries**:
   - Optimization over 1 Matroid is solvable greedily in $O(n \log n)$ time.
   - Optimization over 2 Matroids (Matroid Intersection) is solvable in polynomial time via alternating augmenting paths.
   - Optimization over 3 Matroids (e.g., 3-Dimensional Matching) is **NP-hard**!

9. **Submodular Greedy Monotonicity Requirement**:
   - Nemhauser-Wolsey's $(1 - 1/e)$ approximation bound strictly requires the objective function $f(S)$ to be both **submodular** and **monotone non-decreasing**.
   - If $f(S)$ is non-monotone (e.g., Max Directed Cut), standard greedy choice can pick elements with negative future marginal gains, yielding an approximation ratio of zero.

10. **Cell-Probe Model Independence**:
    - Yao's cell-probe lower bounds (e.g., $\Omega(\log n)$ for dynamic connectivity) count *only* the number of memory reads and writes of $w$-bit words.
    - Cell-probe lower bounds are completely independent of internal processor computational power, holding even if the algorithm is permitted infinite unmetered computation between probes.
