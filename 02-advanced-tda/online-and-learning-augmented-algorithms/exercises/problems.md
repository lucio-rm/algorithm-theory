# Online & Learning-Augmented Algorithms — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/online-and-learning-augmented-algorithms`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Ski Rental Problem Manual Break-Even Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace the deterministic break-even strategy (rent until cost equals buy price $B$) on sequence of ski days.
- **Audit Criteria**: Prove strictly $2 - 1/B$ competitive ratio.
- **Statement**:
  In the classical discrete Ski Rental problem, renting skis costs $\$1$ per day and buying skis outright costs $\$B$ (for an integer $B \ge 2$). The total number of skiing days $T \ge 1$ is unknown in advance. A deterministic online algorithm $\text{ALG}_m$ is parameterized by a threshold day $m \in \{1, 2, \dots\}$: it rents on days $1, 2, \dots, m-1$ and buys on day $m$ (if $T \ge m$).
  - **(a)** Write the exact offline optimal cost $\text{OPT}(T) = \min(T, B)$ and the online cost $\text{ALG}_m(T)$ for $T < m$ and $T \ge m$. For $B = 10$ and $m = 10$ (the break-even strategy), compute $\text{ALG}_{10}(T)$, $\text{OPT}(T)$, and the ratio $\frac{\text{ALG}_{10}(T)}{\text{OPT}(T)}$ at $T = 5$, $T = 10$, and $T = 20$.
  - **(b)** Prove that for any integer $B \ge 2$, the strategy $m = B$ (buying on day $B$ after $B - 1$ rental days) achieves a worst-case competitive ratio of exactly $2 - \frac{1}{B}$, attained strictly at $T = B$.
  - **(c)** Prove that *no* deterministic algorithm $\text{ALG}_m$ can achieve a competitive ratio strictly less than $2 - \frac{1}{B}$ against an adaptive or oblivious adversary.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
For part (c), analyze the two cases $1 \le m \le B$ (where the adversary stops skiing on day $T = m$ right after $\text{ALG}_m$ buys, yielding ratio $\frac{m - 1 + B}{m} = 1 + \frac{B - 1}{m} \ge 2 - \frac{1}{B}$) and $m > B$ (where the adversary stops at $T = m$, yielding ratio $\frac{m - 1 + B}{B} \ge 2$).
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Randomized Ski Rental Algorithm (Karlin et al.)
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized ski rental threshold distribution and prove $e/(e-1) \approx 1.58$ competitive ratio.
- **Audit Criteria**: Integration of probability density $p(t) = (e-1)^{-1} (1 - 1/B)^{B-t}$ verified.
- **Statement**:
  Against an oblivious adversary, Karlin, Manasse, McGeoch, and Owicki (1994) designed a randomized ski rental algorithm that selects the buying day $t \in \{1, 2, \dots, B\}$ according to a probability distribution $p_t = \Pr[\text{buy on day } t]$.
  - **(a)** In the continuous relaxation where $B = 1$ and $T \in [0, \infty)$, let $p(t)$ for $t \in [0, 1]$ be the probability density of buying at time $t$. Set up the differential equation equalizing the expected competitive ratio $\frac{\mathbb{E}[\text{ALG}(T)]}{T} = c$ for all $T \in (0, 1]$:
    $$\int_0^T (t + 1) p(t) \, dt + \int_T^1 T p(t) \, dt = c \cdot T$$
    Differentiate twice with respect to $T$ to prove $p'(T) = p(T)$, and use $\int_0^1 p(t)\,dt = 1$ to derive $p(t) = \frac{e^t}{e - 1}$ and $c = \frac{e}{e - 1} \approx 1.581977$.
  - **(b)** In the discrete setting with integer $B \ge 2$, derive the exact discrete distribution $p_t = \left(\frac{B - 1}{B}\right)^{B - t} \frac{1}{B(1 - (1 - 1/B)^B)}$ for $t \in \{1, \dots, B\}$ and prove that its expected competitive ratio is strictly:
    $$c_B = \frac{1}{1 - \left(1 - \frac{1}{B}\right)^B} \le \frac{e}{e - 1}$$
  - **(c)** Use Yao's Minimax Principle with the continuous adversarial stopping-time distribution $q(T) = \frac{e^{-T}}{1}$ (or discrete geometric/uniform tail mixture) to prove that $\frac{e}{e - 1}$ is the optimal competitive ratio for any randomized online ski rental algorithm.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
In part (a), differentiating $\int_0^T (t+1)p(t)\,dt + T \int_T^1 p(t)\,dt = cT$ once via Leibniz's rule gives $(T+1)p(T) + \int_T^1 p(t)\,dt - T p(T) = p(T) + \int_T^1 p(t)\,dt = c$. Differentiating a second time gives $p'(T) - p(T) = 0$. Evaluated at $T = 1$, $p(1) + 0 = c \implies c = \frac{e}{e-1}$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Paging & Sleator-Tarjan Competitive Invariant
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that FIFO and LRU are exactly $k$-competitive for paging with cache size $k$.
- **Audit Criteria**: Potential function counting clean/stale pages under adversary moves verified.
- **Statement**:
  Let $k \ge 1$ be the cache capacity in the online paging problem. Sleator and Tarjan (1985) proved that every conservative/marking algorithm (including Least Recently Used (LRU) and First-In First-Out (FIFO)) is $k$-competitive, and no deterministic online paging algorithm can be better than $k$-competitive.
  - **(a)** Partition the request sequence $\sigma$ into *k-phases*: Phase $0$ is empty, and Phase $i \ge 1$ is the maximal subsequence following Phase $i - 1$ that contains requests to at most $k$ distinct pages. Prove that LRU and any marking algorithm incur at most $k$ page faults during any single phase, while the offline optimal algorithm $\text{OPT}$ (Belady's Farthest-in-Future) must incur at least $1$ page fault during each phase $i \ge 2$ (or amortized across adjacent phases), establishing $k$-competitiveness.
  - **(b)** Alternatively, formulate the Sleator–Tarjan potential function $\Phi_t$ for LRU: assign weights $w(p) \in \{1, 2, \dots, k\}$ to the $k$ pages in LRU's cache $C_{\text{LRU}}$ in increasing order of recency (so the least recently used page has weight $1$ and most recently used has weight $k$), and set:
    $$\Phi_t = \sum_{p \in C_{\text{LRU}} \setminus C_{\text{OPT}}} w(p)$$
    Prove that on every step $t$, $\Delta \text{cost}_{\text{LRU}} + \Delta \Phi_t \le k \cdot \Delta \text{cost}_{\text{OPT}}$.
  - **(c)** Construct an explicit adversarial request sequence over a universe of $k + 1$ pages $\{1, 2, \dots, k+1\}$ on which any deterministic online paging algorithm faults on every request while $\text{OPT}$ faults at most once every $k$ requests.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
In part (b), separate each step into an OPT action and an LRU action. If OPT faults and evicts a page $q \in C_{\text{LRU}}$, one page enters $C_{\text{LRU}} \setminus C_{\text{OPT}}$ with weight $\le k$, increasing $\Phi$ by at most $k$. When LRU faults and evicts its least recently used page $p_1$ (with $w(p_1) = 1$), either $p_1 \notin C_{\text{OPT}}$ and every remaining page in $C_{\text{LRU}} \setminus C_{\text{OPT}}$ has its weight decremented by $1$, reducing $\Phi$ by at least $1$ to pay for LRU's fault!
</details>

---

### Exercise 4: The k-Server Problem on the Real Line
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that the Double-Coverage algorithm is exactly $k$-competitive for $k$ servers on a line metric.
- **Audit Criteria**: Distance potential $\Phi = k \cdot M(S, O) + \sum_{i < j} d(s_i, s_j)$ analyzed.
- **Statement**:
  In the $k$-Server Problem on the real line $\mathbb{R}$ (Chrobak, Karloff, Payne, Vishwanathan 1991), $k$ online servers reside at sorted positions $s_1 \le s_2 \le \dots \le s_k \in \mathbb{R}$. Upon a request $r \in \mathbb{R}$:
  - If $r < s_1$ (or $r > s_k$), the **Double-Coverage (DC)** algorithm moves the single closest server $s_1$ (or $s_k$) to $r$.
  - If $s_i < r < s_{i+1}$, DC moves *both* adjacent servers $s_i$ and $s_{i+1}$ toward $r$ at equal speed until one of them reaches $r$.
  Define the Chrobak–Karloff–Payne–Vishwanathan potential function between the online configuration $S = (s_1 \le \dots \le s_k)$ and offline optimal configuration $O = (o_1 \le \dots \le o_k)$:
  $$\Phi(S, O) = k \cdot M(S, O) + \sum_{1 \le i < j \le k} (s_j - s_i)$$
  where $M(S, O) = \sum_{i=1}^k |s_i - o_i|$ is the minimum-cost bipartite matching distance between $S$ and $O$.
  - **(a)** Suppose the adversary moves one server from $o_m$ to $r$ by distance $d_{\text{OPT}} = |o_m - r|$. Prove that $\Delta M(S, O) \le d_{\text{OPT}}$ and $\Delta \sum_{i < j} (s_j - s_i) = 0$, so $\Delta \Phi \le k \cdot d_{\text{OPT}}$.
  - **(b)** Now suppose the online algorithm DC moves to serve $r$ (after OPT already has a server at $r$, say $o_m = r$). Analyze Case 1 ($r < s_1$ or $r > s_k$, where one extreme server moves distance $d$) and Case 2 ($s_i < r < s_{i+1}$, where both $s_i$ and $s_{i+1}$ move distance $d$ so total online movement cost is $\Delta \text{DC} = 2d$). Prove that in both cases, $\Delta \text{DC} + \Delta \Phi \le 0$.
  - **(c)** Combine parts (a) and (b) to conclude that Double-Coverage is $k$-competitive on $\mathbb{R}$ (and generalize to trees by moving all servers that have an unobstructed path toward $r$).

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
In part (b) Case 2 ($s_i < r < s_{i+1}$), when $s_i$ moves right by $d$ and $s_{i+1}$ moves left by $d$:
1. In the minimum-weight matching $M(S, O) = \sum_{j=1}^k |s_j - o_j|$, since $o_m = r \in (s_i, s_{i+1})$, at least one of $s_i$ or $s_{i+1}$ is matched to a point on the opposite side of (or at) $r$ and moves *closer* to its mate by $d$, while the other moves away by at most $d$. Thus $\Delta M(S, O) \le -d + d = 0$!
2. In $\sum_{a < b} (s_b - s_a)$, distances from $\{s_i, s_{i+1}\}$ to any third server $s_c$ ($c \notin \{i, i+1\}$) cancel out ($+d - d = 0$), while the pair $(s_i, s_{i+1})$ itself decreases by $2d$! Thus $\Delta \Phi \le k(0) - 2d = -2d = -\Delta \text{DC}$.
</details>

---

### Exercise 5: Online Bipartite Matching: The Karp-Vazirani-Vazirani RANKING Engine
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the $(1 - 1/e)$ competitive ratio of RANKING under random permutation of offline vertices.
- **Audit Criteria**: Dominance lemma and active/passive node probability integration verified.
- **Statement**:
  In the Online Bipartite Matching problem (Karp, Vazirani, Vazirani, *STOC* 1990), a bipartite graph $G = (L, R, E)$ has $|L| = |R| = n$. The offline vertices $L$ are known in advance, while the online vertices $R$ arrive one by one, revealing their incident edges. The **RANKING** algorithm picks a uniformly random permutation (ranking) $\pi: L \to [0, 1]$ at the start, and when $v \in R$ arrives, matches $v$ to the unmatched neighbor $u \in N(v)$ with minimum $\pi(u)$.
  We analyze RANKING via the randomized Primal-Dual method of Devanur, Jain, and Kleinberg (*SODA* 2013). Consider the dual LP $\min \sum_{u \in L} \alpha_u + \sum_{v \in R} \beta_v$ subject to $\alpha_u + \beta_v \ge 1$ for all $(u, v) \in E$. Define a monotonically increasing function $g: [0, 1] \to [0, 1]$. Whenever $v \in R$ is matched to $u \in L$ with rank $y_u = \pi(u) \in [0, 1]$, set $\alpha_u = g(y_u)$ and $\beta_v = 1 - g(y_u)$.
  - **(a)** **Dominance & Threshold Lemma**: Fix any edge $(u^*, v) \in E$ of the optimal matching. Let $y^c \in [0, 1]$ be the critical rank of $v$'s match when $u^*$ is removed from $G$ (or $y^c = 1$ if $v$ goes unmatched). Prove that for every realization of $y_{u^*} = \pi(u^*) \in [0, 1]$: either $u^*$ is already matched before $v$ arrives (so $\alpha_{u^*} = g(y_{u^*})$), or $y_{u^*} < y^c$ and $v$ is matched to someone of rank $\le y_{u^*}$, or $y_{u^*} \ge y^c$ and $\beta_v = 1 - g(y^c)$.
  - **(b)** Using part (a), take the expectation over $y_{u^*} \sim \text{Uniform}[0, 1]$ (holding $\pi_{-u^*}$ fixed) to show that for every edge $(u^*, v) \in E$:
    $$\mathbb{E}[\alpha_{u^*} + \beta_v] \ge \int_0^{y^c} g(y) \, dy + (1 - g(y^c))$$
  - **(c)** Solve the differential boundary inequality $\int_0^z g(y) \, dy + 1 - g(z) = c$ with $g(1) = 1$ to obtain $g(y) = e^{y - 1}$ and $c = 1 - \frac{1}{e} \approx 0.63212$, proving via weak LP duality that $\mathbb{E}[\text{RANKING}] \ge \left(1 - \frac{1}{e}\right) \text{OPT}$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Differentiating $\int_0^z g(y)\,dy + 1 - g(z) = c$ with respect to $z$ gives $g(z) - g'(z) = 0 \implies g(z) = A e^z$. Setting $g(1) = 1$ gives $A = e^{-1}$, so $g(y) = e^{y-1}$. Substituting back into the integral yields $\int_0^z e^{y-1}\,dy + 1 - e^{z-1} = (e^{z-1} - e^{-1}) + 1 - e^{z-1} = 1 - e^{-1}$ identically for all $z \in [0, 1]$!
</details>

---

### Exercise 6: Online Primal-Dual Framework (Buchbinder & Naor)
- **Difficulty**: `Level 2`
- **Problem Focus**: Solve online fractional set cover in $O(\log n)$ competitive ratio using primal-dual updates.
- **Audit Criteria**: Exponential primal cost and dual update derivative relations verified.
- **Statement**:
  In the Online Fractional Set Cover problem (Alon, Awerbuch, Azar, Buchbinder, Naor, *STOC* 2003), a family of $m$ sets $\mathcal{S} = \{S_1, \dots, S_m\}$ over universe $U$ ($|U| = n$) has costs $c_S > 0$, and elements $e \in U$ arrive online, revealing which sets $S \ni e$ contain them (at most $d$ sets per element). The fractional primal LP is $\min \sum_{S \in \mathcal{S}} c_S x_S$ s.t. $\sum_{S \ni e} x_S \ge 1$, and the dual LP is $\max \sum_{e \in U} y_e$ s.t. $\sum_{e \in S} y_e \le c_S$.
  When element $e$ arrives and $\sum_{S \ni e} x_S < 1$, the Buchbinder–Naor continuous primal-dual algorithm increases the dual variable $y_e$ continuously and updates each set $S \ni e$ according to:
  $$\frac{dx_S}{dy_e} = \frac{x_S + \frac{1}{d}}{c_S}$$
  until $\sum_{S \ni e} x_S = 1$.
  - **(a)** Integrate the differential equation $\frac{dx_S}{dy_e} = \frac{x_S + 1/d}{c_S}$ with initial condition $x_S(0) = 0$ to express $x_S$ explicitly as a function of the total dual load $Y_S = \sum_{e \in S} y_e$:
    $$x_S = \frac{1}{d}\left(\exp\left(\frac{Y_S}{c_S}\right) - 1\right)$$
  - **(b)** Prove that during every infinitesimal dual increase $dy_e$, the rate of increase of the primal objective $\sum_{S \ni e} c_S \frac{dx_S}{dy_e}$ is at most $2 \cdot \frac{dY_e}{dy_e} = 2$ (since $\sum_{S \ni e} x_S \le 1$ and $|\{S : S \ni e\}| \le d$).
  - **(c)** Since a variable $x_S$ never needs to exceed $1$, find the maximum possible value of $\frac{Y_S}{c_S}$ when $x_S \le 1$, prove that scaling the dual variables $y$ down by $\ln(d + 1)$ yields a feasible dual solution, and conclude that the algorithm is $2 \ln(d + 1) = O(\log d)$-competitive.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
For part (b), $\sum_{S \ni e} c_S \frac{dx_S}{dy_e} = \sum_{S \ni e} \left(x_S + \frac{1}{d}\right) = \left(\sum_{S \ni e} x_S\right) + \sum_{S \ni e} \frac{1}{d} \le 1 + d \cdot \frac{1}{d} = 2$. For part (c), $x_S \le 1 \implies \frac{1}{d}(e^{Y_S / c_S} - 1) \le 1 \implies Y_S \le c_S \ln(d + 1)$.
</details>

---

### Exercise 7: Learning-Augmented Ski Rental with Untrusted Predictors
- **Difficulty**: `Level 2`
- **Problem Focus**: Design a learning-augmented algorithm achieving consistency $\gamma$ and robustness $\mu$ under prediction error $\eta$.
- **Audit Criteria**: Interpolation between following prediction and break-even verified.
- **Statement**:
  In the Purohit, Svitkina, and Kumar (*NeurIPS* 2018) Learning-Augmented Ski Rental framework, buying costs $B$ and the algorithm receives an untrusted machine learning prediction $\hat{y} \ge 1$ of the true number of ski days $y \ge 1$, with prediction error $\eta = |\hat{y} - y|$. Given a trust hyperparameter $\lambda \in (0, 1]$:
  - If $\hat{y} \ge B$, the algorithm sets buying day $k = \lceil \lambda B \rceil$.
  - If $\hat{y} < B$, the algorithm sets buying day $k = \lfloor B / \lambda \rfloor$.
  - **(a)** Assuming continuous $B$ (so $\lambda B$ and $B/\lambda$ are exact), prove that when the prediction is perfect ($\eta = 0$, i.e., $\hat{y} = y$), the competitive ratio (consistency) is at most $1 + \lambda$.
  - **(b)** Prove that for *arbitrary* adversarial error $\eta \to \infty$, the competitive ratio (robustness) is at most $1 + \frac{1}{\lambda}$. Compute the exact buying day and robustness when $B = 100$ and a practitioner demands consistency $\gamma = 1 + \lambda = 1.25$.
  - **(c)** Prove the smooth error-degradation bound for all $\eta = |\hat{y} - y| \ge 0$:
    $$\text{ALG}(y, \hat{y}) \le (1 + \lambda) \text{OPT}(y) + \left(1 + \frac{1}{\lambda}\right) \eta$$
    and therefore $\frac{\text{ALG}}{\text{OPT}} \le \min\left\{1 + \frac{1}{\lambda}, (1 + \lambda) + \left(1 + \frac{1}{\lambda}\right)\frac{\eta}{\text{OPT}}\right\}$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
In part (c), analyze the two misprediction cases:
1. $\hat{y} \ge B$ but $y < \lambda B$: $\text{ALG} = y = \text{OPT}$. If $\lambda B \le y < B$, $\text{ALG} = \lambda B + B \le y + \lambda y + B - y \le (1+\lambda)y + (\hat{y} - y) = (1+\lambda)\text{OPT} + \eta$.
2. $\hat{y} < B$ but $y \ge B/\lambda$: $\text{ALG} = \frac{B}{\lambda} + B$, while $\eta = y - \hat{y} > \frac{B}{\lambda} - B = B\left(\frac{1}{\lambda} - 1\right) \implies B < \frac{\lambda}{1-\lambda}\eta$, which bounds the excess rent $\frac{B}{\lambda}$ in terms of $\eta$!
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: The Randomized k-Server Conjecture & Bansal et al. Polylog Bound
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace the Bansal-Buchbinder-Madry-Naor (FOCS 2011) $O(\log^2 k \log^3 n)$ competitive algorithm via metric embeddings.
- **Audit Criteria**: Continuous flow on 2-HST metric trees analyzed.
- **Statement**:
  The Randomized $k$-Server Conjecture posits that there exists an $O(\log k)$-competitive randomized online algorithm for the $k$-server problem on any metric space against an oblivious adversary. Bansal, Buchbinder, Mądry, and Naor (BBMN, *FOCS* 2011) and Bubeck, Cohen, Lee, Lee, and Mądry (*STOC* 2018) achieved polylogarithmic competitive ratios via Hierarchically Separated Trees (HSTs) and continuous mirror descent.
  - **(a)** **Reduction to HSTs via FRT**: Using the Fakcharoenphol–Rao–Talwar (FRT 2004) probabilistic tree embedding, any $n$-point metric space $(X, d)$ embeds into a distribution over $\sigma$-HSTs $T$ of depth $D = O(\log \Delta)$ with expected distortion $O(\log n)$. Prove that if a randomized online algorithm is $c(T)$-competitive on every HST $T$ in the support, then running the algorithm on a single tree $T$ sampled at time $0$ yields an $O(c(T) \log n)$-competitive randomized algorithm on $(X, d)$ against an oblivious adversary.
  - **(b)** **Fractional Allocation Polytope on HSTs**: Let $T$ be a rooted tree with leaf set $L = X$. Represent a fractional server configuration by variables $x_u \in [0, k]$ for each node $u \in V(T)$, denoting the expected number of servers in the subtree $T_u$, subject to root constraint $x_{\text{root}} = k$, conservation $x_u = \sum_{v \in \text{children}(u)} x_v$, and capacity $x_\ell \in [0, 1]$ at leaves $\ell \in L$. Express the earth-mover / tree-transportation cost between two fractional configurations $x$ and $x'$ as $\sum_{u \in V(T)} w_u |x_u - x'_u|$, where $w_u$ is the length of the edge above $u$.
  - **(c)** **Entropic Mirror Descent Potential (Bubeck et al. 2018)**: Define the multiscale weighted negative entropy potential $\Psi(x) = \sum_{u \in V(T)} w_u (x_u + \delta_u) \ln \left(\frac{x_u + \delta_u}{x_{\text{parent}(u)} + \delta_{\text{parent}(u)}}\right)$ (with shift $\delta_u = \Theta(k / 2^{\text{depth}(u)})$). Show how Bregman projection under request $x_\ell = 1$ yields competitive ratio $O(D^2) = O(\log^2 k)$ on any HST of depth $D$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
For part (a), use linearity of expectation and the fact that an oblivious adversary fixes the request sequence $\sigma = (r_1, \dots, r_m)$ and an offline trajectory $O_1, \dots, O_m$ in $(X, d)$ without knowing the random tree $T$: $\mathbb{E}_T[\text{ALG}_X] \le \mathbb{E}_T[\text{ALG}_T] \le c \cdot \mathbb{E}_T[\text{OPT}_T] \le c \cdot \sum_t \mathbb{E}_T[d_T(O_{t-1}, O_t)] \le c \cdot O(\log n) \cdot \text{OPT}_X$.
</details>

---

### Exercise 9: Adversary Models: Oblivious, Adaptive-Online, Adaptive-Offline
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that randomized online algorithms against an adaptive offline adversary have no advantage over deterministic.
- **Audit Criteria**: Ben-David et al. (1994) simulation theorem verified.
- **Statement**:
  Ben-David, Borodin, Karp, Tardos, and Wigderson (*Algorithmica* 1994) classified randomized online algorithms against three adversary models:
  1. **Oblivious ($\text{OBL}$)**: Generates the entire request sequence in advance based only on the algorithm's description; pays offline optimal cost $\text{OPT}(\sigma)$.
  2. **Adaptive-Online ($\text{ADON}$)**: Chooses request $r_t$ seeing the online algorithm's random moves up to step $t-1$, but must also serve $r_t$ online before seeing the algorithm's move at step $t$.
  3. **Adaptive-Offline ($\text{ADOFF}$)**: Chooses request $r_t$ seeing the online algorithm's moves up to step $t-1$, and pays the offline optimal cost $\text{OPT}(\sigma)$ chosen in hindsight at the end.
  - **(a)** Prove the hierarchy $\text{OBL} \le \text{ADON} \le \text{ADOFF}$: specifically, show why any $c$-competitive algorithm against $\text{ADOFF}$ is $c$-competitive against $\text{ADON}$, and any $c$-competitive algorithm against $\text{ADON}$ is $c$-competitive against $\text{OBL}$.
  - **(b)** **The Adaptive-Offline Derandomization Theorem (Ben-David et al. 1994)**: Prove that for any request-answer game (such as paging or $k$-server), if there exists a randomized algorithm that is $c$-competitive against $\text{ADOFF}$, then there exists a **deterministic** online algorithm that is $c$-competitive! (Hint: Express the game as a two-player zero-sum game tree with payoff $\sup_\sigma (\text{ALG}(\sigma) - c \cdot \text{OPT}(\sigma)) \le b$ and apply von Neumann/minimax induction).
  - **(c)** **The $\text{OBL} \times \text{ADON} \implies \text{DET}$ Composition Theorem**: Prove that if there is a $c$-competitive randomized algorithm $R$ against $\text{OBL}$ and a $d$-competitive randomized algorithm $A$ against $\text{ADON}$, then there exists a $(c \cdot d)$-competitive deterministic algorithm! Use this to explain why proving an $O(\log k)$ bound against $\text{ADON}$ for $k$-server would immediately prove an $O(\log^2 k)$ deterministic $k$-server bound.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
In part (b), at any online state, $\text{ADOFF}$ knows the exact state of the online algorithm. If a randomized move chooses next state $s'$ with probability $p(s')$ such that $\forall r$, $\mathbb{E}_{s'}[V(s', r)] \le V(s)$, then for a deterministic choice (or in finite state spaces like paging where the adversary can force a cycle), there must exist a single deterministic move or potential function $V(s)$ certifying $c$-competitiveness. In part (c), let $\text{ADOFF}$ play against $A$, while using $R$ to serve the sequence online as $A$'s reference adversary!
</details>

---

### Exercise 10: Online Convex Optimization & Follow-the-Regularized-Leader (FTRL)
- **Difficulty**: `Level 4`
- **Problem Focus**: Derive the $O(\sqrt{T})$ regret bound of FTRL with strongly convex regularizer $R(x)$.
- **Audit Criteria**: Bregman divergence and Fenchel conjugate duality analyzed.
- **Statement**:
  In Online Convex Optimization (Zinkevich 2003; Shalev-Shwartz 2012), at each round $t \in \{1, \dots, T\}$, the learner selects $x_t \in \mathcal{K}$ from a convex compact set $\mathcal{K} \subseteq \mathbb{R}^d$, nature reveals a convex loss function $f_t: \mathcal{K} \to \mathbb{R}$ with subgradient $g_t = \nabla f_t(x_t)$ ($\|g_t\|_* \le G$), and the learner aims to minimize regret $\text{Regret}_T(u) = \sum_{t=1}^T f_t(x_t) - \sum_{t=1}^T f_t(u)$ against any comparator $u \in \mathcal{K}$.
  The **Follow-the-Regularized-Leader (FTRL)** algorithm with learning rate $\eta > 0$ and 1-strongly convex regularizer $R: \mathcal{K} \to \mathbb{R}$ (with respect to norm $\|\cdot\|$, where $0 \le R(u) - R(x_1) \le D^2$) plays:
  $$x_t = \arg\min_{x \in \mathcal{K}} \left\{ \eta \sum_{s=1}^{t-1} \langle g_s, x \rangle + R(x) \right\}$$
  - **(a)** **Linearization Reduction**: Using the convexity of $f_t$ ($f_t(x_t) - f_t(u) \le \langle g_t, x_t - u \rangle$), prove that bounding regret for arbitrary convex functions reduces to bounding regret for the linear losses $\ell_t(x) = \langle g_t, x \rangle$.
  - **(b)** **The Be-The-Leader (BTL) Lemma & Stability Bound**: Prove by induction on $T$ that playing the lookahead leader $x_{t+1}$ incurs regret at most $\frac{R(u) - R(x_1)}{\eta}$:
    $$\sum_{t=1}^T \langle g_t, x_{t+1} - u \rangle \le \frac{R(u) - R(x_1)}{\eta}$$
    Then use the 1-strong convexity of $\Phi_t(x) = \eta \sum_{s=1}^{t-1} \langle g_s, x \rangle + R(x)$ and Hölder's inequality to prove the stability bound $\langle g_t, x_t - x_{t+1} \rangle \le \eta \|g_t\|_*^2 \le \eta G^2$.
  - **(c)** Combine parts (a) and (b) to obtain $\text{Regret}_T(u) \le \frac{D^2}{\eta} + \eta G^2 T$, and optimize $\eta$ to derive the minimax optimal regret $2 D G \sqrt{T} = O(DG\sqrt{T})$. Instantiate this for the probability simplex $\Delta_d$ with negative entropy $R(x) = \sum_{i=1}^d x_i \ln x_i$ ($\|\cdot\|_1$ / $\|\cdot\|_\infty$ duality, Multiplicative Weights / Hedge) to obtain $O(G\sqrt{T \ln d})$.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
For the stability bound in part (b): since $x_t$ minimizes $\Phi_t$ and $x_{t+1}$ minimizes $\Phi_{t+1} = \Phi_t + \eta \langle g_t, \cdot \rangle$, 1-strong convexity gives $\Phi_t(x_{t+1}) - \Phi_t(x_t) \ge \frac{1}{2}\|x_t - x_{t+1}\|^2$ and $\Phi_{t+1}(x_t) - \Phi_{t+1}(x_{t+1}) \ge \frac{1}{2}\|x_t - x_{t+1}\|^2$. Adding the two inequalities yields $\eta \langle g_t, x_t - x_{t+1} \rangle \ge \|x_t - x_{t+1}\|^2 \implies \|x_t - x_{t+1}\| \le \eta \|g_t\|_*$!
</details>

---

### Exercise 11: Learning-Augmented Paging: Blind Oracle vs. Frequency Hints
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the Lykouris-Vassilvitskii (2018) model achieving $O(1 + \min(\sqrt{\eta/\text{OPT}}, \log k))$ competitiveness.
- **Audit Criteria**: Marker algorithm adaptation with prediction tags verified.
- **Statement**:
  In the Lykouris and Vassilvitskii (*ICML* 2018 / *J. ACM* 2021) Learning-Augmented Paging framework, when a request $r_i$ arrives at step $i$, an ML oracle predicts the step $\hat{h}_i$ of its next arrival (where the true next arrival is $h_i > i$). The total $\ell_1$ prediction error is $\eta = \sum_i |h_i - \hat{h}_i|$.
  - **(a)** **Failure of Naive Blind Oracle (Robustness = $\infty$)**: Suppose the Naive Blind Oracle simply evicts the page in cache with the largest predicted next arrival $\hat{h}_i$. Construct an adversarial request sequence and predictions on a cache of size $k = 2$ where $\text{OPT}$ incurs $O(1)$ misses, $\eta$ is finite (or concentrates on a single bad prediction $\hat{h}_1 = \infty$), and Naive Blind Oracle incurs $\Omega(T)$ misses as $T \to \infty$ (unbounded competitive ratio).
  - **(b)** **Predictive Marker Algorithm**: Explain how Lykouris & Vassilvitskii modify Fiat et al.'s Marking algorithm: within each phase, when an unmarked page must be evicted, the algorithm either evicts the unmarked page with maximum predicted next arrival $\hat{h}$ (Predictive Eviction) or switches to random unmarked eviction once the eviction chain length exceeds a threshold, keeping every marked page in cache. Prove that Because Predictive Marker is a valid marking algorithm, its worst-case competitive ratio is unconditionally bounded by $O(\log k)$ (robustness) regardless of $\eta$!
  - **(c)** **Error-Dependent Bound via Eviction Chains**: In phase $s$, let $c_s$ be the number of clean (newly arriving) pages. Prove that if a page $p$ evicted by Predictive Marker at time $t$ is requested again inside the same phase at time $h_p \le \text{end}(s)$ while the page $q$ that evicted it had $\hat{h}_q \le \hat{h}_p$, then the prediction errors $|h_p - \hat{h}_p| + |h_q - \hat{h}_q|$ must account for the inversion $h_p < h_q$ vs. $\hat{h}_p \ge \hat{h}_q$, yielding competitive ratio $2 + O\left(\min\left(\sqrt{\frac{\eta}{\text{OPT}}}, \log k\right)\right)$ (later improved by Rohatgi 2020 to $O\left(1 + \min\left(\frac{\log(\eta/\text{OPT})}{\dots}, \log k\right)\right)$).

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
For part (a), let the cache size be $k = 2$ with initial pages $\{a, b\}$. Give page $a$ a corrupted prediction $\hat{h}_a = 10^9$ while its true next arrival is $h_a = 10^9$ (or let page $c$ have $\hat{h}_c = 1$), so Blind Oracle always evicts $a$ or keeps a dead page $d$ with $\hat{h}_d = 0$ permanently pinned in cache while alternating requests between $\{a, b\}$ on the remaining $1$ slot!
</details>

---

### Exercise 12: Metrical Task Systems & Borodin-Linial-Saks Lower Bound
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the $2n - 1$ deterministic competitive lower bound for MTS on $n$ states.
- **Audit Criteria**: Adversary chasing the most expensive state analyzed.
- **Statement**:
  In a Metrical Task System (MTS, Borodin, Linial, Saks, *J. ACM* 1992), a system has $N$ states $S = \{1, 2, \dots, N\}$ equipped with a metric $d$ (here the uniform metric $d(i, j) = 1$ for $i \ne j$). At each step $t$, a task vector $c^{(t)} = (c_1^{(t)}, \dots, c_N^{(t)}) \in \mathbb{R}_{\ge 0}^N$ arrives; if the algorithm transitions from state $i_{t-1}$ to $i_t$, it pays movement cost $d(i_{t-1}, i_t)$ plus service cost $c_{i_t}^{(t)}$.
  - **(a)** **Cruel Chasing Adversary**: Against any deterministic online algorithm $\text{ALG}$, at each step $t$, if $\text{ALG}$ currently resides in state $i_{t-1}$, the adversary issues the continuous/infinitesimal task where state $i_{t-1}$ has service cost $\delta > 0$ and all other states $j \ne i_{t-1}$ have service cost $0$ (repeating at $i_{t-1}$ until $\text{ALG}$ moves to some new state $i_t$). Prove that if we normalize so that $\text{ALG}$ only moves after accumulating cost, or if the adversary immediately sets $c_{i_{t-1}}^{(t)} = \infty$ (forcing $\text{ALG}$ to move to some $i_t$ at cost $1$ per step), then over $T$ steps $\text{ALG}$ pays $T$.
  - **(b)** Why does simply setting $c_{i_{t-1}}^{(t)} = \infty$ only give a lower bound of $N - 1$ (since $N-1$ other states have cost $0$), and how does Borodin–Linial–Saks use **gradual continuous cost increments** on the online algorithm's current state while tracking the offline work function $w_t(j)$ (minimum cost to end in state $j$ at time $t$) to boost the lower bound from $N - 1$ to $2N - 1$?
  - **(c)** Prove the exact potential invariant: let $w_t(j)$ be the offline work function at time $t$. When the adversary increases the cost at $\text{ALG}$'s current state $s$ at rate $dt$, prove that $\frac{d}{dt} \text{ALG} = 1$ while $\sum_{j=1}^N \frac{d}{dt} w_t(j) = 1$ unless $w_t(s) = \min_j w_t(j) + 1$ (at which point $w_t(s)$ stops growing because offline can transition from $\arg\min_j w_t(j)$ to $s$ at cost $1$!). Derive from this that $\text{ALG} \ge (2N - 1) \text{OPT} - O(N)$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
In part (c), keep the invariant that the $N$ work function values $\{w_t(1), \dots, w_t(N)\}$ consist of $N - 1$ states at ceiling level $L + 1$ and $1$ minimum state at floor level $L$ (so $\sum_j w_t(j) = N L + N - 1$). To raise the floor $L$ by $1$ (increasing $\sum_j w_t(j)$ by $N$), the adversary pushes each of the $N$ states from $L$ to $L + 1$: $\text{ALG}$ pays $1$ for each transition it makes plus the waiting cost while its state rises from $L$ to $L+1$, totaling $2N - 1$ online cost per $+N$ sum-of-work-functions (i.e. $+1$ average OPT cost)!
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The k-Server Conjecture (Deterministic k-Competitive Barrier)
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open conjecture: does there exist a deterministic $k$-competitive algorithm for $k$-server on ANY metric?
- **Audit Criteria**: Work function algorithm WFA current best bound $2k - 1$ analyzed.
- **Statement**:
  Manasse, McGeoch, and Sleator (*STOC* 1988) conjectured that for every metric space $(X, d)$ and every $k \ge 1$, there exists a deterministic online algorithm for the $k$-server problem with competitive ratio exactly $k$. Koutsoupias and Papadimitriou (*J. ACM* 1995) proved that the **Work Function Algorithm (WFA)** is $(2k - 1)$-competitive on all metric spaces.
  - **(a)** **Work Function Definition & Lipschitz / Quasi-Convexity Properties**: For a request sequence $\sigma_t = (r_1, \dots, r_t)$ and any $k$-point configuration $C \in \binom{X}{k}$, let $w_t(C)$ be the optimal offline cost to serve $\sigma_t$ and end in configuration $C$. At request $r_{t+1}$, WFA transitions from $C_t$ to $C_{t+1} = \arg\min_{C \ni r_{t+1}} \{w_{t+1}(C) + d(C_t, C)\}$. State the dynamic programming recurrence for $w_{t+1}(C)$, prove the 1-Lipschitz inequality $|w_t(A) - w_t(B)| \le d(A, B)$, and prove the Koutsoupias–Papadimitriou **Quasi-Convexity Lemma**: for any configurations $A, B$, there exists a bijection $\pi: A \to B$ such that for all $a \in A$, $w_t(A) + w_t(B) \ge w_t(A - a + \pi(a)) + w_t(B - \pi(a) + a)$.
  - **(b)** **Duality & Extended Cost Proof of $(2k - 1)$-Competitiveness**: Define the extended cost of an update $w_t \to w_{t+1}$ as $\text{ext}(w_t, w_{t+1}) = \max_{C} \{w_{t+1}(C) - w_t(C)\}$. Prove that $\text{ALG}(\sigma) + \text{OPT}(\sigma) \le \sum_t \text{ext}(w_t, w_{t+1}) + O(1)$, and show how constructing a potential function $\Phi(w_t)$ as a linear combination of $k+1$ minimizers bounds $\sum_t \text{ext}(w_t, w_{t+1}) \le 2k \cdot \text{OPT}(\sigma)$, yielding $(2k - 1)$-competitiveness.
  - **(c)** **Current Frontier & Structural Barriers**: Summarize the special cases where the $k$-Server Conjecture is proven ($k = 2$ on all metrics, trees for all $k$, metric spaces with $n = k + 1$ or $n = k + 2$ points) and explain why extending the Koutsoupias–Papadimitriou potential function to prove $k$-competitiveness for WFA fails on general metrics (while Coester & Koutsoupias 2021–2023 showed WFA is $k$-competitive on several restricted families, the general conjecture remains open).

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
In part (b), by definition of WFA moving from $C_t$ to $C_{t+1} \ni r_{t+1}$, we have $w_{t+1}(C_{t+1}) + d(C_t, C_{t+1}) = w_{t+1}(C_t)$ (since $r_{t+1} \in C_{t+1}$ means $w_{t+1}(C_{t+1}) = w_t(C_{t+1})$, so $C_t$'s work function value at time $t+1$ is realized by moving to $C_{t+1}$!). Rearranging gives $d(C_t, C_{t+1}) + w_{t+1}(C_{t+1}) - w_t(C_t) = w_{t+1}(C_t) - w_t(C_t) \le \max_C (w_{t+1}(C) - w_t(C)) = \text{ext}(w_t, w_{t+1})$.
</details>

---

### Exercise 14: Online Metric Matching on Bounded Metrics
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the deterministic $O(\log n)$ competitive bound for metric matching on lines and trees.
- **Audit Criteria**: Nayyar-Raghvendra continuous tree dynamic flow evaluated.
- **Statement**:
  In the **Online Metric Bipartite Matching** problem (Kalyanasundaram & Pruhs 1993; Khuller, Mitchell, Vazirani 1994), $n$ offline servers $S = \{s_1, \dots, s_n\}$ are fixed in a metric space $(X, d)$, and $n$ requests $R = \{r_1, \dots, r_n\}$ arrive online one by one. Each request $r_t$ must be irrevocably matched to an unmatched server $s_{\pi(t)} \in S$ at cost $d(r_t, s_{\pi(t)})$.
  - **(a)** **General Metric Deterministic Barrier ($(2n - 1)$-Competitiveness)**: Prove that on a star metric (or uniform metric), the greedy algorithm can be $\Omega(2^n)$-competitive on line metrics, whereas the **Permutation / Work-Function Matching Algorithm** of Kalyanasundaram & Pruhs (1993) and Khuller, Mitchell & Vazirani (1994) achieves an optimal deterministic competitive ratio of $2n - 1$ on arbitrary metrics. Construct the $(2n - 1)$ lower bound instance on a star metric with $n$ leaves.
  - **(b)** **Line & Tree Metric Barrier ($O(\log^2 n)$ and $O(\log n)$ Bounds)**: On the line metric $\mathbb{R}$, why does the irrevocable matching constraint prevent Double-Coverage from working, and how does Raghvendra's (*FOCS* 2016 / *SODA* 2018) $t$-net-cost primal-dual algorithm achieve $O(\log n)$ competitive ratio on the line (and $O(\log^2 n)$ on general metrics against random-order arrivals)?
  - **(c)** **Harmonic Randomized Algorithm on the Line (Gupta & Lewi 2012)**: On a line metric where servers and requests lie on $\mathbb{R}$, analyze the Harmonic algorithm (which chooses the left closest free server at distance $d_L$ with probability $\frac{d_R}{d_L + d_R}$ and the right closest free server at distance $d_R$ with probability $\frac{d_L}{d_L + d_R}$) and verify that the expected immediate step displacement is directional-unbiased.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
For part (a), on a star with $n$ leaves at distance $1$ from the center (so $d(u, v) = 2$ between distinct leaves, or on a path with powers of 2 for greedy): for Greedy on $\mathbb{R}$, place servers at $s_1 = 0, s_2 = 1, s_3 = 3, \dots, s_n = 2^{n-1} - 1$. Request $r_1 = 1 - \epsilon$ (Greedy matches $s_2=1$, cost $0$; OPT matches $s_1=0$, cost $1$), then $r_2 = 1$ (Greedy must match $s_1=0$ or $s_3=3$), cascading to cost $2^{n-1}$ while $\text{OPT} = 1$!
</details>

---

### Exercise 15: Multi-Agent Learning-Augmented Mechanism Design
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate strategic manipulation of machine learning advice in online auctions and price discrimination.
- **Audit Criteria**: Bayesian incentive compatibility with noisy advice analyzed.
- **Statement**:
  In **Learning-Augmented Mechanism Design** (Agrawal, Balkanski, Gkatzelis, Ou, Tan, *EC* 2022; Xu & Lu, *ITCS* 2022), a mechanism designer uses an untrusted prediction $\hat{v} = (\hat{v}_1, \dots, \hat{v}_n)$ of the private types/valuations $v = (v_1, \dots, v_n)$ of $n$ strategic agents while strictly preserving **Dominant-Strategy Incentive Compatibility (DSIC)** (truthfulness) for all predictions $\hat{v}$, achieving consistency $\gamma(\lambda)$ when $\hat{v} = v$ and robustness $\beta(\lambda)$ when $\hat{v}$ is arbitrarily corrupted.
  - **(a)** **Myerson's Lemma & Truthful Single-Item Auction with Reserve Advice**: Consider selling a single item to $n$ strategic bidders with private valuations $v_i \ge 0$, where the mechanism receives a predicted maximum valuation $\hat{v}_{\max}$ and aims to maximize revenue against the benchmark $\text{OPT}(v) = \max_i v_i$. Explain why setting a deterministic reserve price $r = \lambda \hat{v}_{\max}$ (for $\lambda \in (0, 1)$) combined with a Second-Price (Vickrey) Auction is unconditionally DSIC (assuming $\hat{v}_{\max}$ is independent of the bids $b_i$), and compute its consistency (when $\hat{v}_{\max} = \max_i v_i$) and worst-case robustness (when $\hat{v}_{\max} > \max_i v_i$).
  - **(b)** **Randomized / Convex Combination Mechanism for Revenue Consistency & Robustness**: Why does a single deterministic reserve $r = \lambda \hat{v}_{\max}$ have robustness $0$ (infinite competitive ratio) when $\hat{v}_{\max} > \frac{1}{\lambda} \max_i v_i$? Show how running a **Second-Price Auction with no reserve** with probability $p$ (which achieves at least the second-highest valuation $v_{(2)}$) or a randomized reserve distribution on $[\lambda^2 \hat{v}, \hat{v}]$ restores bounded robustness against the second-price benchmark while achieving $(1 - \epsilon)$-consistency toward $\max_i v_i$.
  - **(c)** **Facility Location with Strategic Agents & Predictions (Agrawal et al. EC 2022)**: On the line $\mathbb{R}$, $n$ agents report locations $x_1 \le \dots \le x_n$ and the mechanism chooses a facility location $f(x, \hat{y}) \in \mathbb{R}$ to minimize social cost $\sum_{i=1}^n |x_i - f|$ (where the unconstrained optimal location is the median $m(x)$). Prove that the **Phantom Median Mechanism**—which adds $k = \lfloor \lambda n \rfloor$ "phantom" votes at the predicted optimal location $\hat{y}$ and outputs the median of the $n + k$ points $(x_1, \dots, x_n, \hat{y}, \dots, \hat{y})$—is strictly DSIC (strategyproof) by Moulin's (1980) Generalized Median Voter Theorem, and derive its exact consistency $\frac{\text{ALG}(x, m(x))}{\text{OPT}(x)} = 1$ and robustness $\beta(\lambda) = \frac{1 + \lambda}{1 - \lambda}$!

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
In part (c), the median of $n$ real points and $k = \lambda n$ phantom copies of $\hat{y}$ equals the $(n+1)/2$-th order statistic if $\hat{y}$ lies at the true median (giving consistency $1$), and in the worst case (when $\hat{y} = +\infty$), it outputs the $\frac{n + k}{2}$-th real point $x^*$. For this $x^*$, at least $\frac{n - k}{2}$ agents lie to its right and $\frac{n + k}{2}$ lie to its left; using triangle inequality against the true median $m(x)$ proves $\sum_i |x_i - x^*| \le \frac{n + k}{n - k} \sum_i |x_i - m(x)| = \frac{1 + \lambda}{1 - \lambda} \text{OPT}$!
</details>

---
