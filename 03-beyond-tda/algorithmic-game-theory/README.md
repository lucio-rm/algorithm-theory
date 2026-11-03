# Algorithmic Game Theory: Equilibria, Complexity, and Mechanism Design

> **Stage 03 — Adjacent Theoretical Fields (`03-beyond-tda/`)**  
> **Prerequisites**: [Linear Programming & Duality (`01-core-tda/linear-programming/`)](../../01-core-tda/linear-programming/README.md), [Reductions and Complexity (`01-core-tda/reductions-and-complexity/`)](../../01-core-tda/reductions-and-complexity/README.md), [Network Flows (`01-core-tda/network-flows/`)](../../01-core-tda/network-flows/README.md).  
> **Unlocks**: [Modern Online Optimization (`04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md`)](../../04-research-frontier/research-areas/modern-data-structures-and-online-optimization.md).

---

## 1. Classical Optimization Extended to Strategic Environments

In standard combinatorial optimization, an algorithm controls all variables and parameters to maximize a single global objective function (such as total flow, minimum cut, or shortest path) over a passive environment.

**Algorithmic Game Theory (AGT)** analyzes systems where:
1. **Decentralized Self-Interested Agents**: Multiple autonomous agents (players $i \in \{1, \dots, n\}$) each control their own strategy $s_i \in S_i$ to optimize their personal payoff $u_i(s_i, s_{-i})$, where $s_{-i}$ denotes the strategy profile of all other players.
2. **Strategic Interdependence**: No player can unilaterally optimize their outcome in isolation; the payoff of every agent depends on the simultaneous collective choices of all agents.
3. **Inefficiency of Selfishness**: Selfish behavior does not generally optimize the social welfare $\text{SW}(s) = \sum_{i=1}^n u_i(s)$. The loss of efficiency is quantified by the **Price of Anarchy (PoA)** and **Price of Stability (PoS)**.
4. **Mechanism Design (Inverse Game Theory)**: Designing the rules of an interaction, auction, or matching protocol such that self-interested strategic agents are mathematically incentivized to reveal their true private information and achieve a socially optimal or revenue-maximizing outcome.

```mermaid
flowchart TD
    subgraph Classical["Classical Optimization (Single Objective)"]
        A["Global Central Controller"] --> B["Compute Global Argmax f(x)"]
        B --> C["Passive Inputs & Fixed Constraints"]
    end
    subgraph AGT["Algorithmic Game Theory (Multi-Agent Interaction)"]
        P1["Agent 1: Maximize u_1(s_1, s_-1)"] <--> P2["Agent 2: Maximize u_2(s_2, s_-2)"]
        P1 <--> PN["Agent n: Maximize u_n(s_n, s_-n)"]
        P2 <--> PN
        AGT_Goal["Central Questions: Equilibrium Existence, PPAD Intractability, PoA, Incentive Compatibility"]
    end
```

---

## 2. Strategic Form Games and Nash Equilibrium

### 2.1 Formal Definition of a Finite Game
A **finite game in normal form** is a tuple $\Gamma = (N, (S_i)_{i \in N}, (u_i)_{i \in N})$:
- $N = \{1, 2, \dots, n\}$ is the finite set of players.
- $S_i$ is the finite set of pure strategies available to player $i$. The set of pure strategy profiles is $S = \prod_{i=1}^n S_i$.
- $u_i: S \to \mathbb{R}$ is the utility (payoff) function of player $i$.

A **mixed strategy** $\sigma_i \in \Delta(S_i)$ is a probability distribution over $S_i$:
$$\Delta(S_i) = \left\{ \sigma_i \in \mathbb{R}^{|S_i|}_{\ge 0} : \sum_{s_i \in S_i} \sigma_i(s_i) = 1 \right\}$$
The expected payoff under independent mixed profile $\sigma = (\sigma_1, \dots, \sigma_n) \in \prod_{i=1}^n \Delta(S_i)$ is:
$$u_i(\sigma) = \sum_{s \in S} \left( \prod_{j=1}^n \sigma_j(s_j) \right) u_i(s)$$

### 2.2 Nash Equilibrium
A mixed strategy profile $\sigma^* = (\sigma_1^*, \dots, \sigma_n^*)$ is a **Nash Equilibrium (NE)** if no player can strictly increase their expected utility through a unilateral deviation:
$$\forall i \in N, \quad \forall \sigma_i \in \Delta(S_i): \quad u_i(\sigma_i^*, \sigma_{-i}^*) \ge u_i(\sigma_i, \sigma_{-i}^*)$$

> **Theorem (Nash 1950, 1951 — Nobel Prize 1994)**:  
> *Every finite normal-form game $\Gamma$ possesses at least one mixed strategy Nash equilibrium.*

**Proof Mechanism**:  
Nash's theorem is proved by applying the **Kakutani Fixed Point Theorem** (or Brouwer's Fixed Point Theorem) to the best-response correspondence:
$$\text{BR}_i(\sigma_{-i}) = \arg\max_{\sigma_i \in \Delta(S_i)} u_i(\sigma_i, \sigma_{-i})$$
The product correspondence $\text{BR}(\sigma) = \prod_{i=1}^n \text{BR}_i(\sigma_{-i})$ maps the compact, convex strategy space $\Sigma = \prod_{i=1}^n \Delta(S_i)$ into non-empty, convex subsets of itself. Since utility functions are multilinear in mixed strategies, Kakutani's conditions hold, guaranteeing a fixed point $\sigma^* \in \text{BR}(\sigma^*)$, which is precisely a Nash equilibrium. $\blacksquare$

---

## 3. Computational Complexity: The PPAD Class and Lemke-Howson

While Nash's theorem guarantees equilibrium existence, finding one computationally is a profound algorithmic challenge.

### 3.1 The Complexity Class PPAD (Polynomial Parity Argument on Directed Graphs)
Defined by **Christos Papadimitriou (1994)**, **PPAD** captures total search problems where a solution is mathematically guaranteed to exist by a parity argument, but no polynomial-time algorithm is known:
- **Canonical Problem (`END-OF-LINE`)**: Given an exponentially large directed graph where every vertex has in-degree $\le 1$ and out-degree $\le 1$, specified by polynomial-time successor and predecessor circuits $S(v)$ and $P(v)$, and a known source $v_0$ (in-degree 0, out-degree 1), find *another* sink or source.
- By the Handshaking Lemma on directed graphs of max-degree 1, such an end-of-line vertex must exist.

```mermaid
flowchart LR
    S0["Known Source (v_0)"] --> V1["v_1"] --> V2["v_2"] --> V3["..."] --> L["End-of-Line Sink (Solution)"]
    U1["Unreachable Cycle"] --> U2["..."] --> U1
```

> **Landmark Theorem (Daskalakis, Goldberg & Papadimitriou 2006; Chen & Deng 2006)**:  
> *Computing a Nash equilibrium in a 2-player bimatrix game (even with rational payoffs) is **$\mathbf{PPAD}$-complete**.*  
> *Consequently, finding a Nash equilibrium in polynomial time is unlikely unless $\mathbf{P} = \mathbf{PPAD}$.*

### 3.2 The Lemke-Howson Algorithm (1964)
For 2-player bimatrix games $(A, B) \in \mathbb{R}^{m \times n} \times \mathbb{R}^{m \times n}$, the **Lemke-Howson algorithm** finds a sample Nash equilibrium using a complementary pivoting path-following technique:
1. Normalizes payoffs such that $A > 0$ and $B > 0$.
2. Constructs the pair of best-response polyhedra:
   $$P = \{ x \in \mathbb{R}^m_{\ge 0} : B^T x \le \mathbf{1} \}, \quad Q = \{ y \in \mathbb{R}^n_{\ge 0} : A y \le \mathbf{1} \}$$
3. Assigns labels $1, \dots, m$ to constraints of $P$ and $m+1, \dots, m+n$ to constraints of $Q$.
4. A pair $(x, y) \neq (0, 0)$ is **completely labeled** if every label $k \in \{1, \dots, m+n\}$ is present. Completely labeled points correspond bijectively to Nash equilibria.
5. The algorithm drops a label $k_0$ at the origin $(0, 0)$ and follows a 1-dimensional piecewise linear path of almost-completely labeled vertices until it hits another completely labeled endpoint.

### 3.3 The Mechanics of the PPAD-Completeness Proof (Daskalakis et al. 2006, Chen & Deng 2006)

Why is computing a Nash equilibrium so computationally intractable, even though Nash's Theorem (1950) guarantees that an equilibrium always exists?

The complexity class $\mathbf{PPAD}$ (Polynomial Parity Argument on Directed Graphs), defined by Christos Papadimitriou (1994), captures search problems whose existence is guaranteed by a parity argument: in every directed graph where each vertex has in-degree $\le 1$ and out-degree $\le 1$, if there is a known source (in-degree 0, out-degree 1), there MUST exist at least one other endpoint (sink or source).

The canonical $\mathbf{PPAD}$-complete problem is **$\text{End-of-the-Line}$**:
- Given an exponentially large directed graph implicit in polynomial-time successor/predecessor boolean circuits $S(v)$ and $P(v)$, with a known source $v_0 = 0^n$, find another vertex $v \ne v_0$ that has in-degree 0 or out-degree 0.

#### The Daskalakis–Goldberg–Papadimitriou (2006) / Chen–Deng (2006) Master Reduction
The reduction from $\text{End-of-the-Line}$ to 2-Player Nash Equilibrium follows a cascade of structural reductions:
$$\text{End-of-the-Line} \xrightarrow{\text{Sperner/Hex}} \text{Brouwer Fixed Point} \xrightarrow{\text{Arithmetic}} \text{GCIRCUIT} \xrightarrow{\text{Simulation}} \text{Graphical Games} \xrightarrow{\text{Bimatrix}} \text{2-Player Nash}$$

1. **Brouwer Fixed Point on 3D Simplicial Complex**:  
   Embed the exponential path of $\text{End-of-the-Line}$ into a 3D discretized cube $[0, 1]^3$ colored using Sperner-admissible labels. A pan-chromatic simplex corresponds to an approximate Brouwer fixed point $f(x) \approx x$.
2. **Generalized Circuit ($\text{GCIRCUIT}$)**:  
   Construct an arithmetic circuit over bounded values in $[0, 1]$ composed of arithmetic gates:
   - Addition gate: $z = \min(1, x + y)$
   - Multiplication gate: $z = x \cdot y$
   - Constant gate: $z = \alpha$
   - Comparator gate: $z = 1$ if $x > y$ else $0$
   - Copy gate: $z = x$
3. **Game-Theoretic Simulation of Gates**:  
   Each wire $w$ in the circuit corresponds to a player in a game whose mixed strategy $p_w \in [0, 1]$ represents the numerical signal on the wire.
   - For an addition gate $z = x + y$, payoffs are configured such that player $z$'s unique best response against mixed strategies $p_x$ and $p_y$ sets $p_z = \min(1, p_x + p_y)$.
4. **Reduction to 2-Player Bimatrix Games (Chen & Deng 2006)**:  
   In a graphical game, each player only interacts with neighbors. Chen & Deng created a 2-player game where:
   - Player 1 plays an entire assignment to all odd-indexed players of the graphical game.
   - Player 2 plays an entire assignment to all even-indexed players.
   - Cross-penalties force players to behave as a coordinated simulation of all $n$ gates simultaneously.
   - If an algorithm could compute an $\epsilon$-approximate Nash equilibrium in polynomial time for $\epsilon = 1/\text{poly}(n)$, it would invert the $\text{GCIRCUIT}$, solving $\text{End-of-the-Line}$ and establishing $\mathbf{P} = \mathbf{PPAD}$.

---

## 4. Efficiency of Equilibria: Price of Anarchy and Smoothness

When self-interested players reach an equilibrium, how far is the collective outcome from the social optimum?

### 4.1 Price of Anarchy (PoA) and Price of Stability (PoS)
Let $\mathcal{E}$ be the set of equilibria of game $\Gamma$, and let $\text{Cost}(s)$ be the social cost (minimization):
$$\text{PoA} = \frac{\max_{s \in \mathcal{E}} \text{Cost}(s)}{\min_{s^* \in S} \text{Cost}(s^*)}, \qquad \text{PoS} = \frac{\min_{s \in \mathcal{E}} \text{Cost}(s)}{\min_{s^* \in S} \text{Cost}(s^*)}$$

### 4.2 Pigou's Example (1920)
Consider a network with two parallel edges connecting source $s$ to sink $t$ for 1 unit of traffic:
- Top edge: latency $\ell_1(x) = x$ (congestible).
- Bottom edge: latency $\ell_2(x) = 1$ (uncongestible bypass).

```text
       ---- \ell_1(x) = x ----
     /                         \
(s)                             (t)
     \                         /
       ---- \ell_2(x) = 1 ----
```

- **Nash Equilibrium**: All traffic routes along the top edge because $\ell_1(1) = 1 \le \ell_2(0) = 1$. Total latency $= 1 \cdot 1 = 1$.
- **Social Optimum (OPT)**: Split traffic $x = 1/2$ on top, $1/2$ on bottom.  
  Total latency $= \frac{1}{2}\left(\frac{1}{2}\right) + \frac{1}{2}(1) = \frac{1}{4} + \frac{1}{2} = \frac{3}{4}$.
- **Price of Anarchy**: $\text{PoA} = \frac{1}{3/4} = \frac{4}{3} \approx 1.333$.

### 4.3 Roughgarden's $(\lambda, \mu)$-Smoothness Framework (2009, 2015)
Tim Roughgarden unified PoA bounds across disparate game classes via the concept of **smooth games**.
A cost-minimization game with cost function $\text{Cost}(s) = \sum_{i=1}^n C_i(s)$ is **$(\lambda, \mu)$-smooth** if for every pair of strategy profiles $s, s^* \in S$:
$$\sum_{i=1}^n C_i(s_i^*, s_{-i}) \le \lambda \, \text{Cost}(s^*) + \mu \, \text{Cost}(s) \quad \text{for } \lambda > 0, \; \mu < 1$$

> **Master Theorem (Roughgarden's Robust Price of Anarchy)**:  
> *If a game is $(\lambda, \mu)$-smooth, then its Price of Anarchy satisfies:*
> $$\text{PoA} \le \frac{\lambda}{1 - \mu}$$
> *Moreover, this bound extends automatically beyond pure Nash equilibria to **mixed Nash equilibria**, **correlated equilibria**, and the time-average of **coarse correlated equilibria** (no-regret learning dynamics).*

For atomic congestion games with affine latency functions $\ell_e(x) = a_e x + b_e$, the game is $(5/3, 1/3)$-smooth, yielding the famous Christodoulou-Koutsoupias / Roughgarden bound:
$$\text{PoA} \le \frac{5/3}{1 - 1/3} = \frac{5/3}{2/3} = \frac{5}{2} = 2.5$$

### 4.4 The Full Scope of Roughgarden's $(\lambda, \mu)$-Smoothness Framework

Tim Roughgarden's smoothness framework (Roughgarden 2009, 2015; Syrgkanis & Tardos 2013) is a master theorem for bounding inefficiency across solution concepts:

#### The Robustness Hierarchy
If a game is $(\lambda, \mu)$-smooth, the Price of Anarchy bound $\text{PoA} \le \frac{\lambda}{1 - \mu}$ holds not merely for Pure Nash Equilibria, but across the entire hierarchy of strategic solutions:
$$\text{Pure Nash} \subseteq \text{Mixed Nash} \subseteq \text{Correlated Equilibria (CE)} \subseteq \text{Coarse Correlated Equilibria (CCE)} \subseteq \text{No-Regret Learning Sequences}$$

**Theorem 4.2 (Price of Total Anarchy for CCE)**:  
Let $\sigma$ be a Coarse Correlated Equilibrium of a $(\lambda, \mu)$-smooth cost minimization game:
$$\mathbb{E}_{s \sim \sigma}[\text{Cost}(s)] \le \frac{\lambda}{1 - \mu} \text{Cost}(s^*)$$
*Proof.* In a CCE, no player benefits from unilaterally deviating to a fixed action $s_i^*$ without seeing the recommendation:
$$\mathbb{E}_{s \sim \sigma}[C_i(s)] \le \mathbb{E}_{s \sim \sigma}[C_i(s_i^*, s_{-i})]$$
Summing over all $n$ players and applying linearity of expectation:
$$\mathbb{E}_{s \sim \sigma}[\text{Cost}(s)] = \sum_{i=1}^n \mathbb{E}_{s \sim \sigma}[C_i(s)] \le \sum_{i=1}^n \mathbb{E}_{s \sim \sigma}[C_i(s_i^*, s_{-i})] = \mathbb{E}_{s \sim \sigma}\left[ \sum_{i=1}^n C_i(s_i^*, s_{-i}) \right]$$
By $(\lambda, \mu)$-smoothness:
$$\sum_{i=1}^n C_i(s_i^*, s_{-i}) \le \lambda \text{Cost}(s^*) + \mu \text{Cost}(s)$$
Taking expectation under $\sigma$:
$$\mathbb{E}_{s \sim \sigma}[\text{Cost}(s)] \le \lambda \text{Cost}(s^*) + \mu \mathbb{E}_{s \sim \sigma}[\text{Cost}(s)]$$
Rearranging terms (since $\mu < 1$):
$$(1 - \mu) \mathbb{E}_{s \sim \sigma}[\text{Cost}(s)] \le \lambda \text{Cost}(s^*) \implies \frac{\mathbb{E}_{s \sim \sigma}[\text{Cost}(s)]}{\text{Cost}(s^*)} \le \frac{\lambda}{1 - \mu} \quad \blacksquare$$

#### Extension to Bayesian Games & Combinatorial Auctions (Syrgkanis & Tardos, 2013)
In incomplete-information games, player valuations $v_i \sim F_i$ are drawn from independent distributions.
- **Smoothness in Auctions**: An auction is $(\lambda, \mu)$-smooth if for every valuation profile $v$ and bids $b$, there exists a deviation $b_i^*(v_i)$ such that:
  $$\sum_{i=1}^n u_i(b_i^*(v_i), b_{-i}) \ge \lambda \text{SW}(v) - \mu \sum_{i=1}^n p_i(b)$$
- Syrgkanis & Tardos (STOC 2013) proved that simultaneous first-price and second-price auctions for submodular combinatorial valuations are $(1 - 1/e, 1)$-smooth, establishing that the Price of Anarchy is at most $\frac{e}{e - 1} \approx 1.58$ (first-price) or 2.0 (second-price).

---

## 5. Mechanism Design: VCG and Gale-Shapley Matching

### 5.1 Vickrey-Clarke-Groves (VCG) Mechanism (1961, 1971, 1973)
Consider $n$ agents with private valuation functions $v_i: \Omega \to \mathbb{R}$ over social alternatives $\omega \in \Omega$.
A mechanism asks players to report bids $\hat{v}_i$, selects an outcome $\omega^*(\hat{v}) = \arg\max_{\omega \in \Omega} \sum_{i=1}^n \hat{v}_i(\omega)$, and charges payments $p_i$.

Under the **Clarke Pivot Payment Rule**:
$$p_i(\hat{v}) = \max_{\omega \in \Omega} \sum_{j \neq i} \hat{v}_j(\omega) - \sum_{j \neq i} \hat{v}_j(\omega^*(\hat{v}))$$
The payment equals the **externality** player $i$ imposes on all other players.

> **Theorem**: *The VCG mechanism is strictly **Dominant-Strategy Incentive Compatible (DSIC)**: truthful reporting ($\hat{v}_i = v_i$) is a weakly dominant strategy for every player.*

### 5.2 Two-Sided Matching: Gale-Shapley Deferred Acceptance (1962)
Given $n$ men and $n$ women, each with a strict preference ranking over the opposite sex:
- A matching $\mu$ is **unstable** if there exists a blocking pair $(m, w)$ where $m$ prefers $w$ to $\mu(m)$ and $w$ prefers $m$ to $\mu(w)$.

> **Theorem (Gale & Shapley 1962 — Nobel Prize 2012)**:  
> *The Propose-and-Reject (Deferred Acceptance) algorithm computes a stable matching in $O(n^2)$ time. The resulting matching is **man-optimal** (every man obtains his best possible partner across all stable matchings) and **woman-pessimal**.*  
> *Furthermore, truth-telling is a dominant strategy for all proposing agents (Dubins & Freedman 1981; Roth 1982).*

### 5.3 Myerson's Optimal Auction Design and Ironing (1981 — Nobel Prize 2007)

While VCG maximizes Social Welfare $\sum_i v_i$, it does not maximize the **seller's revenue**. Roger Myerson (1981) completely solved the revenue-maximization problem for single-item auctions.

#### The Revelation Principle and Myerson's Lemma
By the Revelation Principle, any mechanism can be simulated by a direct-revelation mechanism where players truthfully report their valuations.
For a single bidder with private valuation $v \sim F$ on $[0, v_{\max}]$ with density $f(v) > 0$:
Let $x(v) \in [0, 1]$ be the allocation probability, and $p(v)$ be the expected payment.

**Theorem 5.1 (Myerson's Lemma — Incentive Compatibility Characterization).**  
A single-parameter mechanism $(x, p)$ is Dominant-Strategy Incentive Compatible (DSIC) if and only if:
1. The allocation rule $x(v)$ is **monotonically non-decreasing**: $v \ge v' \implies x(v) \ge x(v')$.
2. The payment rule is pinned down by the integral formula:
   $$p(v) = v \cdot x(v) - \int_0^v x(t) dt$$

#### Virtual Valuations and Revenue Equivalence
Integrating by parts over $v \sim F$, Myerson proved that the expected revenue equals the expected **virtual welfare**:
$$\mathbb{E}_{v \sim F}[p(v)] = \int_0^{v_{\max}} p(v) f(v) dv = \int_0^{v_{\max}} \psi(v) x(v) f(v) dv = \mathbb{E}_{v \sim F}[\psi(v) x(v)]$$
where the **virtual valuation** is:
$$\psi(v) = v - \frac{1 - F(v)}{f(v)}$$

- **Regular Distributions**: If $\psi(v)$ is strictly monotonically increasing in $v$ (true for Uniform, Exponential, Normal, Pareto distributions), the optimal auction simply awards the item to the bidder with the highest virtual valuation $\psi_i(v_i)$, provided $\psi_i(v_i) \ge 0$.
- **Optimal Reserve Price**: The seller sets a reserve price $r^* = \psi^{-1}(0)$. Any bid below $r^*$ has negative virtual valuation and is rejected!

#### Non-Regular Distributions & Myerson's Ironing Technique
What if $\psi(v)$ is not monotonic (e.g., bimodal distributions)? Pointwise maximizing $\psi_i(v_i) x_i(v_i)$ would violate the monotonicity of $x(v)$!
Myerson introduced **ironing**:
1. Transform valuation $v$ to quantile / probability space: $q = 1 - F(v) \in [0, 1]$.
2. Define the revenue curve: $R(q) = q \cdot v(q)$.
3. Compute the **concave majorant** (upper convex hull) $\bar{R}(q)$ of $R(q)$.
4. The ironed virtual valuation is the negative derivative of the concave majorant:
   $$\bar{\psi}(v) = -\bar{R}'(1 - F(v))$$
Since $\bar{R}$ is concave, its derivative $\bar{R}'$ is non-increasing, ensuring $\bar{\psi}(v)$ is monotonically non-decreasing. The optimal auction allocates according to $\bar{\psi}_i(v_i)$.

---

### 5.4 Imperfect-Information Extensive-Form Games and Counterfactual Regret Minimization (CFR)

In sequential games with hidden information (e.g., Poker, multi-robot coordination, autonomous negotiation), players move sequentially without knowing the complete history of prior moves or nature's chance decisions.

#### Extensive-Form Game Representation
An imperfect-information extensive-form game consists of:
- A game tree of nodes $\mathcal{H}$, with root $h_0$ and terminal nodes $\mathcal{Z}$.
- Active player function $P(h) \in \{1, \dots, n\} \cup \{c\}$ ($c$ is chance/nature).
- Available actions $A(h)$ at node $h$.
- **Information sets $\mathcal{I}_i$**: A partition of player $i$'s decision nodes such that player $i$ cannot distinguish among nodes $h_1, h_2 \in I$. Consequently, the action set $A(I)$ and behavioral strategy $\sigma_i(\cdot \mid I) \in \Delta(A(I))$ must be identical for all $h \in I$.

#### Counterfactual Value and Regret (Zinkevich et al., NIPS 2007)
Let $\pi^\sigma(h)$ be the probability of reaching node $h$ under joint strategy profile $\sigma$. Let $\pi_{-i}^\sigma(h)$ be the probability attributable to chance and all players except $i$.
The **counterfactual value** of information set $I$ for player $i$ is:
$$v_i(\sigma, I) = \sum_{h \in I} \sum_{z \in \mathcal{Z}, h \sqsubset z} \pi_{-i}^\sigma(h) \pi^\sigma(h \to z) u_i(z)$$
where $h \sqsubset z$ denotes that node $h$ precedes terminal node $z$.

The **counterfactual regret** at iteration $t$ for choosing action $a \in A(I)$ instead of $\sigma_i^t(I)$ is:
$$r_i^t(I, a) = v_i(\sigma_{(I \to a)}^t, I) - v_i(\sigma^t, I)$$
Cumulative counterfactual regret after $T$ iterations:
$$R_i^T(I, a) = \sum_{t=1}^T r_i^t(I, a)$$

#### The CFR Regret-Matching Algorithm
At iteration $T+1$, player $i$'s behavioral strategy at information set $I$ is updated via **regret matching**:
$$\sigma_i^{T+1}(I, a) = \begin{cases} \frac{R_i^{T, +}(I, a)}{\sum_{a' \in A(I)} R_i^{T, +}(I, a')} & \text{if } \sum_{a'} R_i^{T, +}(I, a') > 0 \\ \frac{1}{|A(I)|} & \text{otherwise} \end{cases}$$
where $R_i^{T, +}(I, a) = \max(0, R_i^T(I, a))$.

**Theorem 5.2 (Convergence of CFR — Zinkevich et al., 2007).**  
In any finite two-player zero-sum extensive-form game, the time-averaged strategy profile:
$$\bar{\sigma}_i^T(I, a) = \frac{\sum_{t=1}^T \pi_i^{\sigma^t}(I) \sigma_i^t(I, a)}{\sum_{t=1}^T \pi_i^{\sigma^t}(I)}$$
converges to an exact Nash equilibrium at rate $O\left( \frac{|\mathcal{I}_i| \sqrt{|A|}}{\sqrt{T}} \right)$.
In heads-up limit Texas Hold'em, CFR and its variants (CFR+, Deep CFR) solved the game (Bowling et al., *Science* 2015) and defeated top human poker professionals (Libratus, Brown & Sandholm, *Science* 2018).

---

## 6. Pure Python 3 Reference Implementations

Below is the verified, type-annotated standard-library Python 3 module implementing Gale-Shapley matching, bimatrix support enumeration, and the Pigou congestion PoA.

```python
"""
Algorithmic Game Theory: Core Computational Algorithms.

Module: 03-beyond-tda/algorithmic-game-theory/game_theory.py
Standard Library Only (Python 3).
"""

from __future__ import annotations
from typing import Dict, List, Optional, Set, Tuple
import itertools


# =====================================================================
# 1. Gale-Shapley Deferred Acceptance Algorithm
# =====================================================================

def gale_shapley_matching(
    proposer_prefs: Dict[str, List[str]],
    receiver_prefs: Dict[str, List[str]]
) -> Dict[str, str]:
    """
    Computes the proposer-optimal stable matching via Gale-Shapley Deferred Acceptance.

    Time Complexity: O(n^2) where n is the number of participants.
    Space Complexity: O(n^2) for preference ranking inversions.

    Parameters:
        proposer_prefs: Dict mapping proposer ID -> ordered list of receiver IDs (most preferred first).
        receiver_prefs: Dict mapping receiver ID -> ordered list of proposer IDs.

    Returns:
        Dict mapping receiver ID -> assigned proposer ID.
    """
    # Precompute receiver rank map for O(1) pairwise comparison: receiver -> {proposer: rank}
    receiver_rank: Dict[str, Dict[str, int]] = {
        w: {m: rank for rank, m in enumerate(prefs)}
        for w, prefs in receiver_prefs.items()
    }

    # Track current proposal pointer for each proposer
    proposer_next_idx: Dict[str, int] = {m: 0 for m in proposer_prefs}
    free_proposers: List[str] = list(proposer_prefs.keys())

    # Current engagements: receiver -> proposer
    engagements: Dict[str, str] = {}

    while free_proposers:
        m = free_proposers.pop(0)
        prefs = proposer_prefs[m]

        if proposer_next_idx[m] >= len(prefs):
            continue  # Exhausted choices

        w = prefs[proposer_next_idx[m]]
        proposer_next_idx[m] += 1

        if w not in engagements:
            # Receiver is free; tentatively accept
            engagements[w] = m
        else:
            current_m = engagements[w]
            # Receiver evaluates new proposer vs current fiance
            if receiver_rank[w][m] < receiver_rank[w][current_m]:
                # w prefers m to current_m
                engagements[w] = m
                free_proposers.append(current_m)
            else:
                # w rejects m; m remains free
                free_proposers.append(m)

    return engagements


# =====================================================================
# 2. Support Enumeration for 2-Player Normal-Form Nash Equilibrium
# =====================================================================

def solve_2x2_bimatrix_nash(
    A: List[List[float]],
    B: List[List[float]]
) -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
    """
    Computes all Nash equilibria (pure and mixed) for a 2x2 bimatrix game.
    Row player payoff: A, Column player payoff: B.

    Returns:
        List of equilibria: ((p, 1-p), (q, 1-q)) where p = P(Row 0), q = P(Col 0).
    """
    equilibria = []

    # 1. Check pure equilibria
    for r in [0, 1]:
        for c in [0, 1]:
            # Row player condition: A[r][c] >= A[1-r][c]
            # Col player condition: B[r][c] >= B[r][1-c]
            if A[r][c] >= A[1 - r][c] and B[r][c] >= B[r][1 - c]:
                p = (1.0, 0.0) if r == 0 else (0.0, 1.0)
                q = (1.0, 0.0) if c == 0 else (0.0, 1.0)
                equilibria.append((p, q))

    # 2. Check interior completely mixed equilibrium
    # Row player indifference between Row 0 and Row 1 requires:
    # q * A[0][0] + (1-q) * A[0][1] = q * A[1][0] + (1-q) * A[1][1]
    denom_row = (A[0][0] - A[0][1] - A[1][0] + A[1][1])
    # Col player indifference between Col 0 and Col 1 requires:
    # p * B[0][0] + (1-p) * B[1][0] = p * B[0][1] + (1-p) * B[1][1]
    denom_col = (B[0][0] - B[1][0] - B[0][1] + B[1][1])

    if abs(denom_row) > 1e-9 and abs(denom_col) > 1e-9:
        q_star = (A[1][1] - A[0][1]) / denom_row
        p_star = (B[1][1] - B[1][0]) / denom_col

        if 0.0 < p_star < 1.0 and 0.0 < q_star < 1.0:
            equilibria.append(((p_star, 1.0 - p_star), (q_star, 1.0 - q_star)))

    return equilibria


# =====================================================================
# 3. Pigou Network Price of Anarchy Demonstration
# =====================================================================

def pigou_price_of_anarchy(total_traffic: float = 1.0) -> Dict[str, float]:
    """
    Demonstrates Pigou's Congestion Game:
    Top edge: l_1(x) = x.
    Bottom edge: l_2(x) = 1.

    Returns:
        Dict with Nash cost, Optimal cost, and exact Price of Anarchy.
    """
    # Nash equilibrium: all flow routed on top edge because l_1(1) = 1 <= l_2(0) = 1
    nash_flow_top = total_traffic
    nash_cost = nash_flow_top * (nash_flow_top)  # x * x = 1.0

    # Social Optimum: minimize x^2 + (1-x)*1 = x^2 - x + 1 => d/dx = 2x - 1 = 0 => x = 0.5
    opt_flow_top = total_traffic / 2.0
    opt_flow_bot = total_traffic / 2.0
    opt_cost = opt_flow_top * opt_flow_top + opt_flow_bot * 1.0  # 0.25 + 0.5 = 0.75

    poa = nash_cost / opt_cost

    return {
        "nash_cost": nash_cost,
        "opt_cost": opt_cost,
        "price_of_anarchy": poa
    }


def _run_self_tests() -> None:
    # Test Gale-Shapley Matching
    proposers = {
        "m1": ["w1", "w2"],
        "m2": ["w1", "w2"]
    }
    receivers = {
        "w1": ["m1", "m2"],
        "w2": ["m1", "m2"]
    }
    match = gale_shapley_matching(proposers, receivers)
    assert match == {"w1": "m1", "w2": "m2"}, f"Failed matching: {match}"

    # Test Matching Pennies (Zero-Sum, pure mixed NE at (0.5, 0.5))
    A = [[1.0, -1.0], [-1.0, 1.0]]
    B = [[-1.0, 1.0], [1.0, -1.0]]
    eqs = solve_2x2_bimatrix_nash(A, B)
    assert len(eqs) == 1
    p, q = eqs[0]
    assert abs(p[0] - 0.5) < 1e-6 and abs(q[0] - 0.5) < 1e-6

    # Test Pigou PoA
    pigou = pigou_price_of_anarchy(1.0)
    assert abs(pigou["price_of_anarchy"] - 4.0 / 3.0) < 1e-6

    print("[OK] Algorithmic Game Theory self-tests passed successfully.")


if __name__ == "__main__":
    _run_self_tests()
```

---

## 7. Graded Exercises (Levels 0–5)

### Exercise 1: Support Enumeration in Battle of the Sexes
- **Difficulty**: `Level 0`
- **Topic**: Bimatrix games and mixed Nash equilibria.
- **Statement**:  
  Consider the 2-player game with payoff matrix:
  $$\begin{pmatrix} (3, 2) & (0, 0) \\ (0, 0) & (2, 3) \end{pmatrix}$$
  1. Identify all pure strategy Nash equilibria.
  2. Compute the unique completely mixed strategy Nash equilibrium.
  3. Calculate the expected payoff of each player at the mixed equilibrium, and compare it against both pure equilibria.

<details>
<summary><strong>Hint & Solution</strong></summary>

1. **Pure Equilibria**: $(O, O)$ with payoff $(3, 2)$ and $(F, F)$ with payoff $(2, 3)$.
2. **Mixed Equilibrium**: Let Row play $O$ with prob $p$, Col play $O$ with prob $q$.
   - Col indifference: $2p + 0(1-p) = 0p + 3(1-p) \implies 2p = 3 - 3p \implies p^* = 3/5 = 0.6$.
   - Row indifference: $3q + 0(1-q) = 0q + 2(1-q) \implies 3q = 2 - 2q \implies q^* = 2/5 = 0.4$.
3. **Payoffs**: Row expected payoff $= 3(2/5) = 6/5 = 1.2$. Col expected payoff $= 2(3/5) = 6/5 = 1.2$.  
   *Takeaway*: The mixed equilibrium yields $1.2$ to each player, strictly inferior to both pure equilibria ($3$ and $2$).
</details>

---

### Exercise 2: Braess's Paradox in Network Routing
- **Difficulty**: `Level 2`
- **Topic**: Congestion games and network flow equilibria.
- **Statement**:  
  A directed network connects $s$ to $t$ with 1 unit of traffic via two paths: $s \to u \to t$ and $s \to v \to t$.
  Edge latencies: $\ell(s, u) = x$, $\ell(u, t) = 1$, $\ell(s, v) = 1$, $\ell(v, t) = x$.
  1. Compute the Nash equilibrium flow and user travel time.
  2. Suppose a zero-latency highway $u \to v$ with $\ell(u, v) = 0$ is added to the network. Compute the new Nash equilibrium flow and show that user travel time strictly increases (Braess's Paradox).

<details>
<summary><strong>Hint & Solution</strong></summary>

1. **Initial Network**: Symmetry requires routing $0.5$ on $s \to u \to t$ (latency $0.5 + 1 = 1.5$) and $0.5$ on $s \to v \to t$ (latency $1 + 0.5 = 1.5$). Travel time is $1.5$.
2. **With Highway $u \to v$**: Consider path $s \to u \to v \to t$. For any split, even if all 1 unit traverses $s \to u$, latency on $(s, u)$ is $1$. The path $s \to u \to v \to t$ has total latency $1 + 0 + 1 = 2$.
   - If a player tries $s \to u \to t$, latency is $1 + 1 = 2$.
   - At the unique Nash equilibrium, all 1 unit of traffic takes $s \to u \to v \to t$, experiencing latency $1 + 0 + 1 = 2.0$.
   - Adding a high-capacity road has increased travel time for all agents from $1.5$ to $2.0$.
</details>

---

### Exercise 3: VCG Truthfulness and Budget Imbalance
- **Difficulty**: `Level 4`
- **Topic**: Mechanism Design and Incentive Compatibility.
- **Statement**:  
  Prove that in the VCG mechanism, truthful bidding is a weakly dominant strategy even if all other agents bid arbitrarily or collusively. Then, construct a concrete public goods setting where the VCG mechanism generates a running deficit (requires outside subsidy).

<details>
<summary><strong>Hint & Solution</strong></summary>

**Proof of Dominant Strategy**:  
Player $i$'s net utility when reporting $\hat{v}_i$ is:
$$u_i(\hat{v}_i, \hat{v}_{-i}) = v_i(\omega^*(\hat{v})) - p_i(\hat{v}) = v_i(\omega^*(\hat{v})) + \sum_{j \neq i} \hat{v}_j(\omega^*(\hat{v})) - \max_{\omega \in \Omega} \sum_{j \neq i} \hat{v}_j(\omega)$$
The subtracted term $\max_{\omega} \sum_{j \neq i} \hat{v}_j(\omega)$ is completely independent of $\hat{v}_i$. Thus, player $i$ maximizes the remaining sum:
$$\arg\max_{\hat{v}_i} \left[ v_i(\omega^*(\hat{v}_i, \hat{v}_{-i})) + \sum_{j \neq i} \hat{v}_j(\omega^*(\hat{v}_i, \hat{v}_{-i})) \right]$$
The mechanism chooses $\omega^*$ to maximize $\hat{v}_i(\omega) + \sum_{j \neq i} \hat{v}_j(\omega)$. By setting $\hat{v}_i = v_i$, the mechanism's objective coincides exactly with player $i$'s objective, ensuring that $\omega^*$ maximizes player $i$'s true payoff regardless of $\hat{v}_{-i}$. $\blacksquare$
</details>

---

### Exercise 4: Myerson's Virtual Valuation and Monopoly Reserve Price
- **Difficulty**: `Level 3`
- **Topic**: Optimal Mechanism Design and Revenue Maximization.
- **Statement**:  
  Consider a single bidder whose private valuation follows an exponential distribution with parameter $\lambda > 0$: $F(v) = 1 - e^{-\lambda v}$ for $v \ge 0$.
  1. Compute the bidder's virtual valuation function $\psi(v)$.
  2. Prove that the distribution is regular.
  3. Determine the seller's optimal monopoly reserve price $r^*$.

<details>
<summary><strong>Hint & Solution</strong></summary>

1. **Virtual Valuation Calculation**:
   The probability density function is $f(v) = \lambda e^{-\lambda v}$.
   The tail probability is $1 - F(v) = e^{-\lambda v}$.
   By Definition 5.1:
   $$\psi(v) = v - \frac{1 - F(v)}{f(v)} = v - \frac{e^{-\lambda v}}{\lambda e^{-\lambda v}} = v - \frac{1}{\lambda}$$
2. **Regularity**:
   The derivative is $\psi'(v) = 1 > 0$ for all $v$. Since $\psi(v)$ is strictly monotonically increasing, the exponential distribution is regular.
3. **Optimal Reserve Price**:
   The optimal reserve price solves $\psi(r^*) = 0$:
   $$r^* - \frac{1}{\lambda} = 0 \implies r^* = \frac{1}{\lambda}$$
   The optimal monopoly reserve price equals the mean of the exponential distribution! $\blacksquare$
</details>

---

### Exercise 5: Counterfactual Regret Minimization Convergence
- **Difficulty**: `Level 5`
- **Topic**: Extensive-Form Games with Imperfect Information.
- **Statement**:  
  In a finite two-player zero-sum extensive-form game, let $R_i^T(I, a)$ be the cumulative counterfactual regret of player $i$ at information set $I$.
  Prove that if for all information sets $I \in \mathcal{I}_i$ and actions $a \in A(I)$, the regret growth is sublinear, $\max_{a} R_i^T(I, a) \le C \sqrt{T}$, then player $i$'s overall external regret across the entire game satisfies $R_i^T \le C |\mathcal{I}_i| \sqrt{|A|} \sqrt{T}$, and conclude that the time-averaged strategy profile $\bar{\sigma}^T = (\bar{\sigma}_1^T, \bar{\sigma}_2^T)$ converges to an exact Nash equilibrium as $T \to \infty$.

<details>
<summary><strong>Hint & Solution</strong></summary>

**Proof Sketch**:  
1. **Regret Decomposition**: Zinkevich et al. (2007, Theorem 3) established that the total average regret of a player in an extensive-form game decomposes as a sum of weighted counterfactual regrets over all information sets:
   $$R_i^T \le \sum_{I \in \mathcal{I}_i} \max_{a \in A(I)} R_i^{T, +}(I, a)$$
2. **Local Regret-Matching Bound**: By Blackwell's Approachability Theorem applied to local regret matching at information set $I$, the cumulative regret vector satisfies:
   $$\sum_{a \in A(I)} (R_i^{T, +}(I, a))^2 \le |A(I)| \cdot \Delta^2 T$$
   where $\Delta$ is the maximum payoff range. By Cauchy-Schwarz:
   $$\max_{a \in A(I)} R_i^{T, +}(I, a) \le \sqrt{|A(I)|} \Delta \sqrt{T}$$
3. **Global Bound & Folk Theorem**: Summing over all information sets:
   $$\frac{R_i^T}{T} \le \frac{\Delta \sum_{I \in \mathcal{I}_i} \sqrt{|A(I)|}}{\sqrt{T}} \le \frac{\Delta |\mathcal{I}_i| \sqrt{|A|}}{\sqrt{T}} \longrightarrow 0 \quad \text{as } T \to \infty$$
   In a 2-player zero-sum game, if both players achieve zero average regret ($\frac{R_i^T}{T} \to 0$ for $i \in \{1, 2\}$), the Minimax Theorem guarantees that the joint empirical strategy distribution converges to the set of minimax optimal strategies, which are identical to the Nash Equilibria of the game. $\blacksquare$
</details>

---

## 8. Primary Bibliographic References

1. **Nash, J. F. (1950)**. Equilibrium points in $n$-person games. *Proceedings of the National Academy of Sciences*, 36(1), 48–49. DOI: `10.1073/pnas.36.1.48`.
2. **Nash, J. F. (1951)**. Non-cooperative games. *Annals of Mathematics*, 54(2), 286–295. DOI: `10.2307/1969529`.
3. **Myerson, R. B. (1981)**. Optimal auction design. *Mathematics of Operations Research*, 6(1), 58–73. DOI: `10.1287/moor.6.1.58`.
4. **Papadimitriou, C. H. (1994)**. On the complexity of the parity argument and other problems on the border of NP. *Journal of Computer and System Sciences*, 48(3), 498–532. DOI: `10.1016/S0022-0000(05)80063-7`.
5. **Daskalakis, C., Goldberg, P. W., & Papadimitriou, C. H. (2009)**. The complexity of computing a Nash equilibrium. *SIAM Journal on Computing*, 39(1), 195–259. DOI: `10.1137/070699652`.
6. **Chen, X., & Deng, X. (2006)**. Settling the complexity of two-player Nash-equilibrium. *47th Annual IEEE Symposium on Foundations of Computer Science (FOCS)*, 261–272. DOI: `10.1109/FOCS.2006.69`.
7. **Zinkevich, M., Johanson, M., Bowling, M., & Piccione, C. (2007)**. Regret minimization in games with incomplete information. *Advances in Neural Information Processing Systems (NIPS)*, 20, 1729–1736.
8. **Roughgarden, T. (2015)**. Intrinsic robustness of the price of anarchy. *Journal of the ACM*, 62(5), 1–42. DOI: `10.1145/2806883`.
9. **Syrgkanis, V., & Tardos, É. (2013)**. Composable and efficient mechanisms. *45th Annual ACM Symposium on Theory of Computing (STOC)*, 211–220. DOI: `10.1145/2488608.2488635`.
10. **Gale, D., & Shapley, L. S. (1962)**. College admissions and the stability of marriage. *The American Mathematical Monthly*, 69(1), 9–15. DOI: `10.2307/2312726`.
11. **Nisan, N., Roughgarden, T., Tardos, E., & Vazirani, V. V. (Eds.) (2007)**. *Algorithmic Game Theory*. Cambridge University Press. ISBN: `978-0521872829`.
