# Sub-Branch 11.2 — MCMC Sampling and Mixing Times

> **Parent Branch**: [Statistical Physics and Random Structures](../README.md)  
> **Companion Module**: [`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Counting exact combinatorial structures—like proper $q$-colorings of a graph or matchings in a bipartite network—is $\#\mathbf{P}$-hard, meaning exact enumeration takes exponential time. Yet by **Jerrum–Valiant–Vazirani self-reducibility**, if you can *uniformly sample* (within tiny error) from the solution space in polynomial time, you immediately obtain an FPRAS (polynomial-time randomized approximation) for counting!

**Markov Chain Monte Carlo (MCMC)** accomplishes this by running a local random walk (such as Glauber dynamics, flipping one vertex's spin or color at a time) whose stationary distribution is the target Gibbs measure $\pi$. The entire algorithmic question is bounding the **mixing time** $t_{\text{mix}}(\varepsilon)$: how many local steps must elapse before the chain forgets its starting state? **Path Coupling** and **Spectral Independence** turn this global question into a purely local contraction check on neighboring states.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\Omega, P \in [0, 1]^{\Omega \times \Omega}$ | Finite state space and ergodic (irreducible, aperiodic) Markov transition matrix. |
| $\pi$ | Unique stationary distribution satisfying $\pi P = \pi$ (detailed balance: $\pi(x) P(x, y) = \pi(y) P(y, x)$). |
| $\lVert \mu - \nu \rVert_{\text{TV}}$ | Total variation distance: $\frac{1}{2} \sum_{x \in \Omega} \lvert \mu(x) - \nu(x) \rvert = \max_{A \subseteq \Omega} \lvert \mu(A) - \nu(A) \rvert$. |
| $t_{\text{mix}}(\varepsilon)$ | Mixing time: $\min \{ t \ge 0 : \max_{x \in \Omega} \lVert P^t(x, \cdot) - \pi \rVert_{\text{TV}} \le \varepsilon \}$. |
| $(X_t, Y_t)$ | Joint coupling on $\Omega \times \Omega$ whose marginals follow $P$ and satisfy $X_t = Y_t \implies X_{t+1} = Y_{t+1}$. |
| $\lambda_2(P), \gamma = 1 - \lambda_*$ | Second-largest eigenvalue and absolute spectral gap $\gamma = 1 - \max_{i \ge 2} \lvert \lambda_i(P) \rvert$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. The Coupling Lemma & Bubley–Dyer Path Coupling Theorem (1997)
**Lemma 3.1 (Coupling Inequality).** *For any coupling $(X_t, Y_t)$ started from $X_0 = x$ and $Y_0 \sim \pi$:*
$$\|P^t(x, \cdot) - \pi\|_{\text{TV}} \le \Pr[X_t \neq Y_t].$$

*Proof.* For any event $A \subseteq \Omega$, since $X_t \sim P^t(x, \cdot)$ and $Y_t \sim \pi$ marginally:
$$P^t(x, A) - \pi(A) = \Pr[X_t \in A] - \Pr[Y_t \in A] \le \Pr[X_t \in A, Y_t \notin A] \le \Pr[X_t \neq Y_t].$$
Taking the supremum over $A \subseteq \Omega$ proves $\|P^t(x, \cdot) - \pi\|_{\text{TV}} \le \Pr[X_t \neq Y_t]$. $\blacksquare$

**Theorem 3.2 (Bubley & Dyer Path Coupling, *FOCS* 1997).** *Let $\Gamma = (\Omega, E_\Gamma)$ be a connected graph on $\Omega$ with shortest-path metric $d$ (edge weights $\ge 1$, diameter $D$). Suppose that for **every edge** $(x, y) \in E_\Gamma$, there exists a 1-step coupling $(X_1, Y_1)$ from $(x, y)$ satisfying $\mathbb{E}[d(X_1, Y_1)] \le (1 - \kappa) d(x, y)$ for some $\kappa > 0$. Then this extends to a global coupling on all pairs $(x, y) \in \Omega^2$ with $\mathbb{E}[d(X_1, Y_1)] \le (1 - \kappa) d(x, y)$, and:*
$$t_{\text{mix}}(\varepsilon) \le \left\lceil \frac{\ln(D / \varepsilon)}{\kappa} \right\rceil.$$

*Proof (Step-by-Step).*
1. Given arbitrary $x, y \in \Omega$ at distance $d(x, y) = \ell$, take a shortest path $x = z_0 - z_1 - \dots - z_r = y$ in $\Gamma$ such that $\sum_{i=0}^{r-1} d(z_i, z_{i+1}) = d(x, y)$.
2. Using the gluing lemma for Markov couplings, sequentially couple $(z_i, z_{i+1}) \mapsto (Z_i', Z_{i+1}')$ conditionally on $Z_i'$ so that each adjacent pair satisfies $\mathbb{E}[d(Z_i', Z_{i+1}')] \le (1 - \kappa) d(z_i, z_{i+1})$.
3. By the triangle inequality on metric $d$ and Linearity of Expectation:
   $$\mathbb{E}[d(Z_0', Z_r')] \le \sum_{i=0}^{r-1} \mathbb{E}[d(Z_i', Z_{i+1}')] \le (1 - \kappa) \sum_{i=0}^{r-1} d(z_i, z_{i+1}) = (1 - \kappa) d(x, y).$$
4. Iterating $t$ steps yields $\mathbb{E}[d(X_t, Y_t)] \le (1 - \kappa)^t d(x, y) \le e^{-\kappa t} D$. Since $X_t \neq Y_t \implies d(X_t, Y_t) \ge 1$, Markov's inequality gives $\Pr[X_t \neq Y_t] \le \mathbb{E}[d(X_t, Y_t)] \le e^{-\kappa t} D \le \varepsilon$ whenever $t \ge \frac{\ln(D/\varepsilon)}{\kappa}$. $\blacksquare$

### B. Application: Glauber Dynamics for $q$-Colorings ($q > 2\Delta$)
On an $n$-vertex graph $G$ of maximum degree $\Delta$, Glauber dynamics picks a vertex $u \sim V$ uniformly at random and recolors $u$ uniformly from valid colors $C(u) = [q] \setminus \{\text{colors of } N(u)\}$ (note $|C(u)| \ge q - \Delta$).
For two proper colorings $X, Y$ differing at **exactly one** vertex $v$ ($d_{\text{Hamming}}(X, Y) = 1$):
- If $u = v$ (prob $1/n$): both chains have identical neighbor colors $N(v)$, so maximally couple them to pick the **same** color $\implies d$ drops from $1$ to $0$ ($\Delta d = -1$).
- If $u \in N(v)$ (at most $\Delta$ vertices, prob $1/n$ each): $C_X(u)$ and $C_Y(u)$ differ by at most $1$ color ($X(v)$ vs. $Y(v)$), so maximally coupling uniform distributions of size $\ge q - \Delta$ disagrees with probability at most $\frac{1}{q - \Delta}$ ($\Delta d = +1$).
- Otherwise $u \notin \{v\} \cup N(v)$: $C_X(u) = C_Y(u)$, so $\Delta d = 0$.
Thus:
$$\mathbb{E}[d(X_1, Y_1) - 1] \le -\frac{1}{n} + \frac{\Delta}{n(q - \Delta)} = -\frac{q - 2\Delta}{n(q - \Delta)} \implies \kappa = \frac{q - 2\Delta}{n(q - \Delta)} > 0 \quad \forall q > 2\Delta!$$
With diameter $D = n$, Theorem 3.2 yields $t_{\text{mix}}(\varepsilon) = O(n \log(n/\varepsilon))$!

---

## 4. Worked Numerical Trace

Compute the exact **Path Coupling Mixing Bound** for Glauber $q$-coloring on a graph with $n = 100$ vertices, maximum degree $\Delta = 4$, and $q = 10$ colors ($10 > 2 \cdot 4 = 8$), targeting $\varepsilon = 0.01$:
1. **Per-Step Contraction $\kappa$**:
   - Probability of coupling at the differing vertex $v$: $\frac{1}{100} = 0.01$.
   - Maximum disagreement probability across $\le 4$ neighbors: $|C(u)| \ge q - \Delta = 10 - 4 = 6$, so each neighbor disagrees with prob $\le \frac{1}{6}$, contributing at most $4 \times \frac{1}{100} \times \frac{1}{6} = \frac{1}{150} \approx 0.00667$.
   - Net contraction: $\kappa = \frac{1}{100} - \frac{1}{150} = \frac{1}{300}$ (matching $\frac{10 - 8}{100(10 - 4)} = \frac{2}{600} = \frac{1}{300}$).
2. **Mixing Time Bound** (Hamming diameter $D = n = 100$):
   $$t_{\text{mix}}(0.01) \le \left\lceil 300 \ln\!\left(\frac{100}{0.01}\right) \right\rceil = \lceil 300 \ln(10^4) \rceil = \lceil 300 \times 9.2103 \rceil = \mathbf{2{,}764 \text{ steps}}.$$

---

## 5. Complexity Comparison Table

| Sampling / Counting Method | Target Model / Regime | Mixing Time / Complexity | Key Technique |
| :--- | :--- | :--- | :--- |
| **Glauber Dynamics ($q$-Colorings)** | $q > 2\Delta$ (Jerrum 1995) | $O(n \log n)$ | Path coupling on Hamming metric |
| **Glauber Dynamics ($q$-Colorings)** | $q > \frac{11}{6}\Delta$ (Vigoda 2000; Chen et al.) | $\operatorname{poly}(n)$ ($O(n \log n)$ via SI) | Flip dynamics + Spectral Independence |
| **Hardcore / Independent Set** | Fugacity $\lambda < \lambda_c(\Delta) = \frac{(\Delta-1)^{\Delta-1}}{(\Delta-2)^\Delta}$ | $O(n \log n)$ (Anari–Liu–Oveis Gharan 2020) | High-dimensional expanders & Spectral Independence |
| **Hardcore / Independent Set** | $\lambda > \lambda_c(\Delta)$ | $2^{\Omega(n)}$ ($\mathbf{NP}$-hard to approx) | Sly (2010) bipartite expander gadget |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Ergodicity Trap (Disconnected Chain)**: If $q \le \Delta + 1$ (e.g., $3$-coloring a $K_4$ or a $3$-regular graph with frozen local cycles), single-vertex Glauber dynamics can become **reducible** (unable to transition between valid colorings without simultaneous multi-vertex Kempe-chain swaps), violating convergence to $\pi$!
2. **Torpid Mixing Below Uniqueness Threshold**: For the Ising model at low temperature ($\beta > \beta_c$) or Hardcore model at $\lambda > \lambda_c(\Delta)$, bipartite bottlenecks trap Glauber dynamics in one phase for $e^{\Omega(n)}$ steps (exponential conductance bottleneck $\Phi(S) = e^{-\Omega(n)}$).
3. **Python Correspondence**: Compare MCMC sampling dynamics against analytical Gibbs partitions in [`statistical_physics_and_random_structures.py`](../statistical_physics_and_random_structures.py) and [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`sublinear-algorithms-and-property-testing`](../../../../02-advanced-tda/sublinear-algorithms-and-property-testing/README.md).
- **Verified References**: Bubley & Dyer (1997, *FOCS*); Levin, Peres & Wilmer (2017, *Markov Chains and Mixing Times*, 2nd ed.); Anari, Liu & Oveis Gharan (2021, *STOC*).
- **Mastery Check**:
  - [ ] Prove the Coupling Lemma $\|P^t(x,\cdot) - \pi\|_{\text{TV}} \le \Pr[X_t \neq Y_t]$.
  - [ ] Prove Theorem 3.2 (Path Coupling) using shortest paths and the triangle inequality.
  - [ ] Derive $\kappa = \frac{q - 2\Delta}{n(q - \Delta)}$ for Glauber $q$-coloring dynamics and compute $t_{\text{mix}}(\varepsilon)$.
  - [ ] Explain why Glauber dynamics becomes non-ergodic when $q \le \Delta + 1$ and torpidly mixing above $\lambda_c(\Delta)$.
