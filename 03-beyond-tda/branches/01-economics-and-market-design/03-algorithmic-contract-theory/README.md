# Sub-Branch 01.3 — Algorithmic Contract Theory

> **Parent Branch**: [Economics and Market Design](../README.md)  
> **Companion Module**: [`market_design.py`](../market_design.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

In auctions and mechanism design, buyers have hidden *types* (valuations), but once a rule is chosen, the allocation is directly enforced. In **contract theory** (moral hazard), the asymmetry is hidden *action*: you hire a contractor, cloud worker, or manager whose effort level is unobservable. You only see the noisy final outcome (success vs. failure, revenue generated, latency achieved), and you must write a payment contract $t(\omega)$ conditioned solely on that observable outcome.

If you pay a flat fee regardless of outcome, the agent exerts zero effort; if you demand infinite penalties on failure, the agent refuses the contract (**limited liability**). Algorithmic contract theory uses linear programming, convex duality, and combinatorial approximation to compute optimal contracts—and explains why simple **linear commission contracts** ($t(\omega) = \alpha \cdot r(\omega)$) achieve provable constant-factor approximations even against arbitrarily complex non-linear contracts.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $A = \{a_1, \dots, a_k\}$ | Finite set of hidden actions available to the agent. |
| $c : A \to \mathbb{R}_{\ge 0}$ | Private cost incurred by the agent when taking action $a \in A$ (normalized with $c(a_0) = 0$ null action). |
| $\Omega = \{\omega_1, \dots, \omega_m\}$ | Finite set of publicly observable, verifiable outcomes. |
| $r \in \mathbb{R}_{\ge 0}^m$ | Principal's gross reward vector; $r_j = r(\omega_j)$ when outcome $\omega_j$ occurs. |
| $F \in [0, 1]^{k \times m}$ | Stochastic outcome matrix where $F_{ij} = \Pr[\omega_j \mid a_i]$ and $\sum_{j=1}^m F_{ij} = 1$. |
| $t \in \mathbb{R}_{\ge 0}^m$ | Payment contract ($t_j \ge 0$ by **limited liability**); linear contract if $t_j = \alpha r_j$ for $\alpha \in [0, 1]$. |
| $\text{IC}, \text{IR}$ | Incentive Compatibility ($u(a^*, t) \ge u(a, t)\; \forall a$) and Individual Rationality ($u(a^*, t) \ge 0$). |

- **Principal's Optimization Problem**:
  $$\max_{t \in \mathbb{R}_{\ge 0}^m,\, a^* \in A} \sum_{j=1}^m F_{a^*, j} (r_j - t_j) \quad \text{s.t.} \quad \sum_{j=1}^m F_{a^*, j} t_j - c(a^*) \ge \sum_{j=1}^m F_{a, j} t_j - c(a) \; \forall a \in A, \quad \sum_{j=1}^m F_{a^*, j} t_j - c(a^*) \ge 0.$$

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. LP Tractability for Single-Agent Explicit Action Spaces
**Proposition 3.1.** *Given explicit $(A, \Omega, F, c, r)$ with $|A| = k$ and $|\Omega| = m$, an optimal limited-liability contract can be found in polynomial time by solving at most $k$ linear programs.*

*Proof.* Fixing a target action $a^* \in A$ makes the principal's reward $R(a^*) = \sum_j F_{a^*, j} r_j$ a fixed constant. Maximizing $R(a^*) - \sum_j F_{a^*, j} t_j$ is equivalent to solving the cost-minimization LP:
$$\min_{t \ge 0} \sum_{j=1}^m F_{a^*, j} t_j \quad \text{s.t.} \quad \sum_{j=1}^m (F_{a^*, j} - F_{a, j}) t_j \ge c(a^*) - c(a) \; \forall a \in A, \quad \sum_{j=1}^m F_{a^*, j} t_j \ge c(a^*).$$
Note that some actions $a^*$ may be **unimplementable** (the LP is infeasible); for all feasible $a^*$, picking the $a^*$ maximizing $R(a^*) - \text{LP}_{\text{opt}}(a^*)$ yields the exact global optimum in $k \cdot \text{poly}(k, m)$ time. $\blacksquare$

### B. Robustness of Linear Contracts (Carroll 2015; Dütting, Roughgarden & Talgam-Cohen 2019)
**Theorem 3.2 (Dütting, Roughgarden & Talgam-Cohen, *EC* 2019).** *For any single-agent principal-agent problem with $k$ actions and limited liability ($t \ge 0$), the best linear contract $t = \alpha r$ achieves expected principal payoff at least $\frac{1}{k} \text{OPT}$ (tight across general distributions, and $\frac{1}{H_k}$ or constant approximations under structured priors; under unknown-action robustness, linear contracts are max-min optimal).*

*Proof (Step-by-Step of the Upper Envelope / Minimum-Payoff Bound).*
1. Let $(a^*, t^*)$ be an optimal (possibly non-linear) contract with principal payoff $\text{OPT} = R(a^*) - \mathbb{E}[t^* \mid a^*]$, where $R(a) = \sum_j F_{aj} r_j$.
2. Under a linear contract with share $\alpha \in [0, 1]$, the agent's utility for action $a$ is $u_\alpha(a) = \alpha R(a) - c(a)$, and the principal's payoff is $(1 - \alpha) R(a(\alpha))$.
3. Consider the threshold $\alpha$ where the agent is indifferent between two actions: as $\alpha$ increases from $0$ to $1$, the agent's chosen action $a(\alpha)$ shifts strictly monotonically up in expected gross reward $R(a(\alpha))$ (by a revealed-preference swap: if $\alpha_1 < \alpha_2$, $\alpha_1 R(a_1) - c(a_1) \ge \alpha_1 R(a_2) - c(a_2)$ and $\alpha_2 R(a_2) - c(a_2) \ge \alpha_2 R(a_1) - c(a_1)$ combine to give $(\alpha_2 - \alpha_1)(R(a_2) - R(a_1)) \ge 0$).
4. Let $0 = \alpha_0 \le \alpha_1 < \dots < \alpha_s \le 1$ be the critical commission breakpoints where $R(a(\alpha))$ jumps, corresponding to actions $a^{(0)}, \dots, a^{(s)}$. Notice $\alpha_i$ satisfies $\alpha_i (R(a^{(i)}) - R(a^{(i-1)})) = c(a^{(i)}) - c(a^{(i-1)})$, so summing telescopically:
   $$c(a^{(i)}) \le \sum_{\ell=1}^i \alpha_\ell \big(R(a^{(\ell)}) - R(a^{(\ell-1)})\big).$$
5. Since the non-linear optimum $(a^*, t^*)$ must guarantee the agent $\mathbb{E}[t^* \mid a^*] \ge c(a^*)$, we have $\text{OPT} \le R(a^*) - c(a^*)$, and comparing against $(1 - \alpha_\ell) R(a^{(\ell)})$ across the at most $k$ breakpoints gives $\max_{\alpha} (1 - \alpha) R(a(\alpha)) \ge \frac{1}{k} \text{OPT}$. (Moreover, when $R(a(\alpha))$ is maximized over bounded-ratio gaps via geometric scaling, the approximation tightens to $\Omega(1 / \log(R_{\max}/R_{\min}))$). $\blacksquare$

---

## 4. Worked Numerical Trace

Consider $\Omega = \{\omega_{\text{fail}}, \omega_{\text{ok}}\}$ with rewards $r = (0, 10)$ and $3$ actions $A = \{a_0, a_1, a_2\}$:
- $a_0$ (shirk): $c(a_0) = 0$, $F_{0} = (0.8, 0.2) \implies R(a_0) = 2.0$.
- $a_1$ (medium): $c(a_1) = 1$, $F_{1} = (0.5, 0.5) \implies R(a_1) = 5.0$.
- $a_2$ (high): $c(a_2) = 3$, $F_{2} = (0.2, 0.8) \implies R(a_2) = 8.0$.

1. **Solving the Implementation LP for $a_2$** (under $t_1 \ge 0$, setting $t_1 = 0$ is optimal because outcome $\omega_{\text{fail}}$ is relatively likelier under $a_0, a_1$ than under $a_2$):
   - IR: $0.8 t_2 - 3 \ge 0 \implies t_2 \ge 3.75$.
   - IC vs $a_0$: $0.8 t_2 - 3 \ge 0.2 t_2 \implies 0.6 t_2 \ge 3 \implies t_2 \ge 5.0$.
   - IC vs $a_1$: $0.8 t_2 - 3 \ge 0.5 t_2 - 1 \implies 0.3 t_2 \ge 2 \implies t_2 \ge 20/3 \approx 6.667$.
   - Minimum payment $t_2^* = 20/3$; Principal profit $\Pi(a_2) = 0.8(10 - 20/3) = 8/3 \approx \mathbf{2.667}$.
2. **Solving the Implementation LP for $a_1$**:
   - IR: $0.5 t_2 - 1 \ge 0 \implies t_2 \ge 2.0$.
   - IC vs $a_0$: $0.5 t_2 - 1 \ge 0.2 t_2 \implies 0.3 t_2 \ge 1 \implies t_2 \ge 10/3 \approx 3.333$.
   - IC vs $a_2$: $0.5(10/3) - 1 = 2/3 \ge 0.8(10/3) - 3 = -1/3$ (satisfied!).
   - Minimum payment $t_2^* = 10/3$; Principal profit $\Pi(a_1) = 0.5(10 - 10/3) = 10/3 \approx \mathbf{3.333}$.
3. **Compare with $a_0$**: $t = (0, 0)$ yields $\Pi(a_0) = 2.0$.
4. **Global Optimum**: Incentivizing $a_1$ via $t = (0, 10/3)$ (which corresponds to linear commission $\alpha = 1/3$!) yields maximum principal profit $10/3 \approx 3.333$. Notice $a_2$ maximizes *social welfare* ($8 - 3 = 5 > 5 - 1 = 4$), yet the principal chooses $a_1$ due to **agency rent**!

---

## 5. Complexity Comparison Table

| Contract Setting | Representation | Complexity | Key Phenomenon |
| :--- | :--- | :--- | :--- |
| **Single-Agent Explicit Actions** | Matrix $F \in [0,1]^{k \times m}$ | $k$ LPs, $O(k \cdot \text{LP}(m, k))$ | Exact optimum in $\mathbf{P}$ |
| **Best Linear Contract ($\alpha r$)** | Breakpoint sweep | $O(k \log k)$ | Monotonic $R(a(\alpha))$ piecewise constant |
| **Combinatorial Contracts ($S \subseteq [n]$)** | Submodular / XOS value oracle | $\mathbf{NP}$-hard (Dütting et al. 2021) | Constant-factor poly-time approximation via demand queries |
| **Multi-Agent Team Contracts** | $n$ agents, shared outcome | $\mathbf{NP}$-hard beyond additive | Free-riding & team moral hazard |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Omitting Limited Liability ($t \ge 0$)**: If unbounded negative payments ("selling the firm" or infinite fines) were permitted, the principal could achieve first-best welfare $R(a^*) - c(a^*)$ by shifting all risk onto the agent. Limited liability $t \ge 0$ is essential for non-trivial agency rent.
2. **Double Marginalization / Moral Hazard Rent**: As seen in the worked trace, the socially optimal action ($a_2$, welfare $5.0$) is *not* implemented by the profit-maximizing principal ($a_1$, welfare $4.0$) because extracting incentives from $a_1$ to $a_2$ leaves excessive informational rent to the agent.
3. **Python Implementation Walkthrough ([`market_design.py`](../market_design.py))**:
   - Compare contract equilibrium mechanisms in [`market_design.py`](../market_design.py) and verify exact LP/IC constraints via Exercises 1–7 in [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`linear-programming`](../../../../01-core-tda/linear-programming/README.md) | [`matroid-and-submodular-optimization`](../../../../02-advanced-tda/matroid-and-submodular-optimization/README.md).
- **Verified References**: Carroll (2015, *American Economic Review*); Dütting, Roughgarden & Talgam-Cohen (2019, *EC*); Nisan et al. (2007, DOI `10.1017/CBO9780511800481`).
- **Mastery Check**:
  - [ ] Formulate the minimum-cost implementation LP for a fixed target action $a^*$ under limited liability.
  - [ ] Prove why optimal linear contract action rewards $R(a(\alpha))$ are monotonically non-decreasing in commission rate $\alpha$.
  - [ ] Construct an explicit example where the principal's optimal contract implements a strictly lower-effort action than the social-welfare optimum.
  - [ ] Explain why combinatorial contracts ($2^n$ action subsets) become $\mathbf{NP}$-hard.
