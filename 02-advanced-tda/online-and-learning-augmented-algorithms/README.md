# Online Algorithms, Competitive Analysis, and Learning-Augmented Algorithms (Algorithms with Predictions)

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Probability & Random Variables (`00-prerequisites/probability-and-linear-algebra/`)](../../00-prerequisites/mathematical-foundations/README.md), [Greedy Algorithms (`01-core-tda/greedy/`)](../../01-core-tda/greedy/README.md), [Randomized Algorithms (`01-core-tda/randomized-algorithms/`)](../../01-core-tda/randomized-algorithms/README.md).

---

## 1. Classical Paradigm Extended

In undergraduate algorithm design, algorithms operate under the **offline full-information paradigm**: the complete input (such as an array, graph, or sequence of requests $\sigma = \langle r_1, r_2, \dots, r_m \rangle$) is known *a priori* before any algorithmic decision is executed.

**Online Algorithms** extend algorithm design to environments of **radical uncertainty**:
1. Input requests $r_t$ arrive sequentially one by one over time $t = 1, 2, \dots, m$.
2. Upon receiving request $r_t$, the algorithm must commit to an irrevocable decision (e.g., evicting a cache line, purchasing ski equipment, moving a server) *before* observing future requests $r_{t+1}, \dots, r_m$.
3. Performance is evaluated via **Competitive Analysis** (Sleator & Tarjan, 1985), comparing the online cost against the optimal offline cost $\text{OPT}(\sigma)$ computed with perfect foresight.

**Learning-Augmented Algorithms (Algorithms with Predictions)** (Mitzenmacher & Vassilevska Williams 2020; Lykouris & Vassilevska Williams 2018; Purohit, Svitkina & Kumar, NeurIPS 2018) modernize competitive analysis to resolve its principal historical criticism: **excessive worst-case pessimism**.
In practice, machine learning models (neural networks, time-series predictors) provide predictions $\hat{y}$ or predicted arrival times about the future. However, ML predictions carry no formal guarantees: they can be highly accurate on average yet catastrophically wrong under distributional drift or adversarial poisoning.
Learning-augmented algorithms combine machine learning heuristics with online algorithm design, delivering a **Pareto Frontier**:
- **Consistency**: If the predictor is perfect (error $\eta = 0$), the algorithm matches or approaches $\text{OPT}$ (ratio $1 + \epsilon$).
- **Robustness**: Even if the predictor is adversarial ($\eta \to \infty$), the algorithm retains worst-case safety, never degrading beyond a bounded competitive ratio $O(c_{\text{worst}})$.
- **Smooth Error Degradation**: The competitive ratio degrades gracefully as a function of the prediction error $\eta$.

```mermaid
flowchart TD
    A["Online Problem sigma = <r_1, ..., r_m>"] --> B["Classical Competitive Analysis (Sleator-Tarjan 1985)<br/>Worst-case ratio: ALG(sigma) <= c * OPT(sigma) + b"]
    B --> C["Deterministic Ski Rental (2-competitive)<br/>Randomized Karlin et al. (e/(e-1) ~ 1.58)"]
    B --> D["Online Paging: LRU/FIFO (k-competitive)<br/>Randomized Marker (2 H_k ~ 2 ln k competitive)"]
    B --> E["k-Server Problem: WFA (2k - 1 competitive)<br/>Randomized HST Embeddings O(log^2 k)"]
    B --> F["Learning-Augmented Paradigm (2018-Present)<br/>Unverified ML Prediction y_hat with Error eta"]
    F --> G["Purohit-Svitkina-Kumar (NeurIPS 2018)<br/>Ski Rental: Consistency 1+lambda, Robustness 1+1/lambda"]
    F --> H["Lykouris-Vassilevska Williams (2018)<br/>Paging with Blind Oracle Predictions"]
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 Pervasive Pessimism of Classical Competitive Analysis
In **Online Paging**, a cache of capacity $k$ serves a sequence of page requests.
- **Sleator & Tarjan (1985)** proved that *every* deterministic online paging algorithm (including LRU and FIFO) is at best **$k$-competitive**. For an adversary constructing requests over $k+1$ pages, LRU can be forced to fault on *every single request* ($\text{ALG} = m$), while offline optimal Belady faults only once every $k$ steps ($\text{OPT} = m/k$).
- In modern computing systems where $k = 10^5$ (CPU L3 cache or database buffer pool), a theoretical guarantee of $c = 100,000$ provides zero actionable guidance for system designers.
- In reality, request sequences exhibit temporal locality and predictable cyclic loops that learned models easily capture. Classical competitive analysis cannot reward an algorithm for exploiting these predictions.

### 2.2 Forensic Audit Corrections: Consistency-Robustness & PDE Claims
1. **Audit Correction U06-1 (Deduplication & Exact Pareto Bound)**:
   - In legacy `unidad_06_guia`, Exercises 11 and 16 were duplicates proving the same Pareto trade-off.
   - The exact trade-off of **Purohit, Svitkina & Kumar (*NeurIPS* 2018)** parameterizes the purchase threshold by $\lambda \in (0, 1)$: buying on day $\lceil \lambda B \rceil$ if $\hat{y} \ge B$ and day $\lceil B / \lambda \rceil$ if $\hat{y} < B$, yielding consistency $1 + \lambda$ and robustness $1 + \frac{1}{\lambda}$.
2. **Audit Correction U06-2 (Rejection of Fabricated PDE Handwave for $k$-Server)**:
   - In legacy `unidad_06_guia` Ex. 17, a continuous Hamilton–Jacobi–Bellman (HJB) partial differential equation $\frac{\partial \Phi}{\partial t} + \sup_u \dots = 0$ was formulated without boundary conditions, metric spaces, or definitions, claiming to prove an unconditional lower bound.
   - **Rigorous Mathematics**: Randomized $k$-server lower and upper bounds are governed by **Hierarchically Separated Trees (HSTs)**: the celebrated randomized $O(\log^2 k)$ competitive algorithm of **Bansal, Buchbinder, Mądry & Naor (*FOCS* 2011)** and **Bubeck, Cohen, Lee, Lee & Mądry (*STOC* 2018)** on general metric spaces via multiscale mirror descent, alongside the unconditional $\Omega(\log k)$ randomized lower bound.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Competitive Analysis and Adversary Models

Let $\mathcal{A}$ be an online algorithm, $\sigma$ a request sequence, and $\mathcal{A}(\sigma)$ its cost.

**Definition 3.1 (Competitive Ratio).**
- A deterministic algorithm $\mathcal{A}$ is **$c$-competitive** if there exists a constant $b$ such that for all request sequences $\sigma$:
  $$\mathcal{A}(\sigma) \le c \cdot \text{OPT}(\sigma) + b$$
- A randomized algorithm $\mathcal{A}$ is **$c$-competitive** if $\mathbb{E}[\mathcal{A}(\sigma)] \le c \cdot \text{OPT}(\sigma) + b$.

**Adversary Models for Randomized Online Algorithms**:
1. **Oblivious Adversary**: Must construct the entire request sequence $\sigma$ in advance, knowing the algorithm's code but not the realization of its random coin tosses.
2. **Adaptive Online Adversary**: Observes the algorithm's randomized choices at steps $1, \dots, t-1$ and generates $r_t$ adaptively, but must serve its own requests online.
3. **Adaptive Offline Adversary**: Generates requests adaptively based on the algorithm's random choices and serves them with full offline hindsight (equivalent to deterministic worst-case).

### 3.2 Consistency and Robustness in Learning-Augmented Algorithms

Let $\hat{y}$ denote the unverified prediction provided to the algorithm, and let $\eta = \mathcal{D}(y, \hat{y}) \ge 0$ be the prediction error under an appropriate metric (e.g., $\ell_1$ distance).

**Definition 3.2 (Consistency and Robustness).** An online algorithm with predictions is:
1. **$\gamma$-Consistent**: If the prediction is perfectly accurate ($\eta = 0$), its competitive ratio is at most $\gamma$:
   $$\text{ALG}(\sigma, \hat{y}) \le \gamma \cdot \text{OPT}(\sigma)$$
2. **$\beta$-Robust**: Regardless of the prediction error $\eta \to \infty$, its competitive ratio is at most $\beta$:
   $$\text{ALG}(\sigma, \hat{y}) \le \beta \cdot \text{OPT}(\sigma)$$
3. **Smoothly Degrading**: The competitive ratio satisfies $c(\eta) \le \min\big(\beta, \; \gamma + f(\eta / \text{OPT})\big)$ for a monotonically increasing function $f$.

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Learning-Augmented Ski Rental (Purohit, Svitkina & Kumar, 2018)

In the classical Ski Rental problem, renting costs $\$1/\text{day}$ and buying costs $\$B$. The total number of ski days $y \in \mathbb{Z}^+$ is unknown. The optimal offline cost is $\text{OPT}(y) = \min(y, B)$.
- The deterministic break-even algorithm rents for $B - 1$ days and buys on day $B$, achieving competitive ratio $\frac{2B - 1}{B} = 2 - 1/B < 2$.
- Suppose an ML predictor outputs an estimate $\hat{y} \in \mathbb{Z}^+$ with unknown error $\eta = |y - \hat{y}|$.

**Algorithm (Purohit, Svitkina & Kumar, NeurIPS 2018)**:
Fix confidence hyperparameter $\lambda \in (0, 1]$.
- **Case 1: Optimistic Predictor ($\hat{y} \ge B$)**: The model predicts that purchasing is optimal. Set threshold $k = \lceil \lambda B \rceil$. Rent for $k - 1$ days and buy on day $k$.
- **Case 2: Pessimistic Predictor ($\hat{y} < B$)**: The model predicts that renting is optimal. Set threshold $k = \lceil B / \lambda \rceil$. Rent for $k - 1$ days and buy on day $k$.

**Theorem 4.1.** *The learning-augmented ski rental algorithm achieves:*
1. **Consistency**: When $\eta = 0$, the competitive ratio is at most $1 + \lambda$.
2. **Robustness**: For arbitrary $\eta \ge 0$, the competitive ratio is at most $1 + \frac{1}{\lambda}$.
3. **Error Bound**: The cost satisfies $\text{ALG}(y, \hat{y}) \le \left(1 + \lambda + \frac{1}{\lambda} \frac{\eta}{\text{OPT}}\right) \text{OPT}$.

*Proof.*
- **Case 1: $\hat{y} \ge B$ (Buying threshold $k = \lceil \lambda B \rceil \le B$)**:
  - If $y < k$: The skier rents for $y$ days. $\text{ALG} = y = \text{OPT}$, ratio $= 1$.
  - If $y \ge k$: The skier rents for $k - 1$ days and buys on day $k$. Total cost is $(k - 1) + B \le \lambda B + B = (1 + \lambda) B$.
    - If $y \ge B$: $\text{OPT} = B$, so $\text{ALG} / \text{OPT} \le \frac{(1 + \lambda) B}{B} = 1 + \lambda$.
    - If $\eta = 0$, then $y = \hat{y} \ge B$, so this subcase holds and consistency is $1 + \lambda$.
    - If $k \le y < B$: $\text{OPT} = y$. The prediction error is $\eta = |\hat{y} - y| = \hat{y} - y \ge B - y$.
      Then $\text{ALG} \le (1 + \lambda) B = (1 + \lambda) y + (1 + \lambda)(B - y) \le (1 + \lambda) \text{OPT} + (1 + \lambda) \eta$.
      The worst-case ratio occurs when $y = k = \lceil \lambda B \rceil$:
      $$\frac{\text{ALG}}{\text{OPT}} \le \frac{(1 + \lambda) B}{\lambda B} = 1 + \frac{1}{\lambda}$$

- **Case 2: $\hat{y} < B$ (Buying threshold $k = \lceil B / \lambda \rceil \ge B$)**:
  - If $y < B$: The skier rents for $y$ days. $\text{ALG} = y = \text{OPT}$, ratio $= 1$.
    - If $\eta = 0$, then $y = \hat{y} < B$, so the ratio is $1 \le 1 + \lambda$.
  - If $y \ge B$: $\text{OPT} = B$.
    - If $y \ge k$: Skier buys on day $k$, paying $(k - 1) + B \le B/\lambda + B = (1 + 1/\lambda) B$. Ratio $\le 1 + 1/\lambda$.
    - If $B \le y < k$: Skier rents for all $y$ days, paying $\text{ALG} = y < k \le B/\lambda + 1$. Ratio $\le \frac{B/\lambda}{B} = 1/\lambda \le 1 + 1/\lambda$.
    - Since $\hat{y} < B$ and $y \ge B$, the prediction error is $\eta = y - \hat{y} > y - B$.
      The cost is $\text{ALG} = \min(y, k + B - 1) \le B + (y - B) \le \text{OPT} + \eta$.

- Taking the maximum across all branches:
  - Consistency ($\eta = 0$): $\max(1, 1 + \lambda) = 1 + \lambda$.
  - Robustness ($\forall \eta$): $\max(1 + \lambda, 1 + 1/\lambda) = 1 + 1/\lambda$. $\blacksquare$

### 4.2 The Work Function Algorithm for the $k$-Server Problem

In the **$k$-Server Problem**, $k$ servers reside on a metric space $(M, d)$. Requests $r_1, r_2, \dots, r_m \in M$ arrive online. To serve $r_t$, at least one server must be moved to $r_t$.

**Definition 4.2 (Work Function).** For configuration $X \in \binom{M}{k}$ after request sequence $\sigma_t = \langle r_1, \dots, r_t \rangle$, the **work function** $w_t(X)$ is the minimum cost to serve $\sigma_t$ and end in server configuration $X$:
$$w_t(X) = \min_{Y : r_t \in Y} \big( w_{t-1}(Y) + d(Y, X) \big)$$

**The Work Function Algorithm (WFA — Chrobak & Larmore, 1991)**:
Upon arrival of $r_t$, move current configuration $X_{t-1}$ to:
$$X_t = \arg\min_{X : r_t \in X} \big( w_t(X) + d(X_{t-1}, X) \big)$$

**Theorem 4.3 (Koutsoupias & Papadimitriou, *J. ACM* 1995).** *For every metric space $M$ and every $k \ge 1$, the Work Function Algorithm is $(2k - 1)$-competitive against any adaptive offline adversary.*

---

## 5. Assumptions Required

1. **Prediction Error Metric**: Error $\eta$ must be measurable and align with the problem's objective (e.g., $\ell_1$ day error for ski rental, $\ell_1$ arrival-time deviation for caching).
2. **Metric Space Axioms**: For $k$-server, distances must satisfy symmetry $d(x,y) = d(y,x) \ge 0$ and the triangle inequality $d(x,z) \le d(x,y) + d(y,z)$.
3. **Oblivious vs Adaptive Separation**: Randomized competitive guarantees ($2 H_k$ for paging, $O(\log^2 k)$ for $k$-server) hold against **oblivious adversaries**; against adaptive offline adversaries, randomized algorithms can be forced to deterministic lower bounds.

---

## 6. Complexity Guarantees

| Problem | Algorithm | Competitive Ratio | Learning-Augmented Bound |
| :--- | :--- | :--- | :--- |
| **Ski Rental** | Deterministic Classical | $2 - 1/B$ | — |
| **Ski Rental** | Randomized (Karlin et al.) | $\frac{e}{e-1} \approx 1.582$ | — |
| **Ski Rental** | Purohit et al. (2018) | — | Consistency: $1 + \lambda$, Robustness: $1 + 1/\lambda$ |
| **Online Paging** | LRU / FIFO (Deterministic) | $k$ (Tight) | — |
| **Online Paging** | Randomized Marker (Fiat et al.) | $2 H_k \approx 2 \ln k$ | — |
| **Online Paging** | Blind Oracle (Lykouris et al.) | — | $1 + O(\min(\sqrt{\eta / \text{OPT}}, k))$ |
| **$k$-Server** | Work Function Algorithm | $2k - 1$ (Tight) | — |
| **$k$-Server** | Randomized HST Mirror Descent | $O(\log^2 k)$ | — |

---

## 7. Limitations

1. **The Consistency-Robustness Pareto Barrier**: It is impossible to achieve simultaneously $\gamma = 1$ consistency and $\beta = 1$ robustness. For ski rental, any algorithm with consistency $\gamma < \frac{e}{e-1}$ must have robustness $\beta \to \infty$ as $\gamma \to 1$.
2. **State Space Explosion in WFA**: Evaluating the work function $w_t(X)$ requires maintaining values over all $\binom{n}{k}$ server configurations, making exact WFA exponential in $k$ unless metric spaces have tree structure.
3. **Prediction Spoofing and Adversarial Drift**: If an adversary knows the algorithm's confidence parameter $\lambda$, they can inject subtle errors $\eta \approx B$ that trigger worst-case transitions while appearing benign.

---

## 8. Known Lower Bounds

1. **Deterministic Paging Lower Bound (Sleator & Tarjan, *CACM* 1985)**:
   Any deterministic online paging algorithm has competitive ratio at least $k$ on a cache of size $k$.
2. **Randomized Paging Lower Bound (Fiat et al., *FOCS* 1991)**:
   Any randomized online paging algorithm against an oblivious adversary has competitive ratio at least $H_k = \sum_{i=1}^k 1/i = \ln k + \Theta(1)$.
3. **$k$-Server Deterministic Lower Bound (Manasse, McGeoch & Sleator, *STOC* 1988)**:
   Any deterministic online algorithm for the $k$-server problem on a metric space with at least $k+1$ points has competitive ratio at least $k$. The $k$-Server Conjecture posits that $k$-competitive deterministic algorithms exist.
4. **Learning-Augmented Pareto Lower Bound for Ski Rental**:
   Any deterministic learning-augmented algorithm with consistency $\gamma$ must have robustness $\beta \ge \frac{\gamma}{\gamma - 1}$. Setting $\gamma = 1 + \lambda$ yields $\beta \ge 1 + 1/\lambda$.

---

## 9. Connections with Other Techniques

- **Online Convex Optimization ([`03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md`](../../03-beyond-tda/other-fields/online-convex-optimization-and-mirror-descent.md))**: The continuous analogue of competitive analysis is regret minimization; Follow-the-Perturbed-Leader and Mirror Descent bridge online algorithms with no-regret learning.
- **Metric Embeddings ([`02-advanced-tda/metric-embeddings-bourgain-and-frt/`](../metric-embeddings-bourgain-and-frt/README.md))**: Fakcharoenphol–Rao–Talwar (FRT) tree embeddings reduce $k$-server on arbitrary metrics to hierarchically separated trees (HSTs).
- **Algorithmic Game Theory ([`03-beyond-tda/algorithmic-game-theory/`](../../03-beyond-tda/algorithmic-game-theory/README.md))**: Multiplicative Weights online updates converge to Coarse Correlated Equilibria in repeated games.

---

## 10. Current Active Research Directions

1. **Learning-Augmented Dynamic Data Structures**: Designing search trees, count-min sketches, and graph connectivity structures with learned query index predictors.
2. **Robust Multi-Prediction Algorithms**: Managing multiple competing ML models (e.g., neural network vs. historical average) and dynamically hedging between them.
3. **Resolution of the $k$-Server Conjecture**: Determining whether $k$-competitive deterministic algorithms exist for general metric spaces (matching the $k$ lower bound).

---

## 11. Explicit Mastery Checklist

Before moving forward, verify you can:
- [ ] Define the competitive ratio against oblivious, adaptive online, and adaptive offline adversaries.
- [ ] Derive the classical deterministic (2-competitive) and randomized ($e/(e-1)$-competitive) ski rental thresholds.
- [ ] Prove the $(1 + \lambda, 1 + 1/\lambda)$ consistency-robustness Pareto trade-off for learning-augmented ski rental (Purohit et al. 2018).
- [ ] State and prove the Sleator–Tarjan $k$ lower bound for deterministic paging.
- [ ] Explain Belady's MIN algorithm, LRU, and the Randomized Marker algorithm ($2 H_k$).
- [ ] Formulate the Work Function Algorithm (WFA) for $k$-server and explain why it is $(2k - 1)$-competitive.
- [ ] Clarify the mathematical distinction between Bansal et al.'s $O(\log^2 k)$ HST mirror descent and the legacy corpus's invalid PDE handwave.

---

## 12. Graded Exercises (Levels 0–5)

The complete pedagogical suite of **15 standardized exercises** with detailed mathematical proofs, progressive `<details>` hints, and pure Python verification tests is organized in dedicated files:

- 📄 **Problem Set**: [`exercises/problems.md`](exercises/problems.md) — 15 exercises spanning Levels 0 through 5 (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).
- 📄 **Complete Solutions**: [`exercises/solutions.md`](exercises/solutions.md) — Full step-by-step proofs, induction derivations, and executable verification harnesses.
- 💻 **Student Workspace**: [`workspace/my-solutions/02-advanced-tda/`](../../workspace/my-solutions/02-advanced-tda/) — Active worksheets for independent problem solving.
