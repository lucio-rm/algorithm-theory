# Online & Learning-Augmented Algorithms — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/online-and-learning-augmented-algorithms`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Ski Rental Problem Manual Break-Even Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace the deterministic break-even strategy (rent until cost equals buy price B) on sequence of ski days.
- **Audit Criteria**: Prove strictly 2 - 1/B competitive ratio.
- **Statement**:
  In ski rental with rent cost $\$1/\text{day}$ and purchase cost $B = \$10$, compute the competitive ratio of the break-even algorithm (buying on day 10) for actual ski days $y = 5$, $y = 10$, and $y = 20$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
Focus on the required invariant: Prove strictly 2 - 1/B competitive ratio.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Randomized Ski Rental Algorithm (Karlin et al.)
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized ski rental threshold distribution and prove e/(e-1) approx 1.58 competitive ratio.
- **Audit Criteria**: Integration of probability density p(t) = (e-1)^{-1} (1 - 1/B)^{B-t} verified.
- **Statement**:
  For a cache of size $k = 3$ managed by LRU, construct an explicit request sequence over universe $\{1, 2, 3, 4\}$ that forces LRU to fault on every step, and compute the competitive ratio against Belady OPT.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Focus on the required invariant: Integration of probability density p(t) = (e-1)^{-1} (1 - 1/B)^{B-t} verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Paging & Sleator-Tarjan Competitive Invariant
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that FIFO and LRU are exactly k-competitive for paging with cache size k.
- **Audit Criteria**: Potential function counting clean/stale pages under adversary moves verified.
- **Statement**:
  Let $B = 100$. Suppose a practitioner demands a consistency guarantee of $\gamma = 1.25$ under perfect ML predictions. Compute the parameter $\lambda$, the corresponding buying day if $\hat{y} \ge 100$, and the worst-case robustness $\beta$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
Focus on the required invariant: Potential function counting clean/stale pages under adversary moves verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 4: The k-Server Problem on the Real Line
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that the Double-Coverage algorithm is exactly k-competitive for k servers on a line metric.
- **Audit Criteria**: Distance potential Phi = k * d(s_i, s_{i+1}) + sum d(s_i, r) analyzed.
- **Statement**:
  Explain the phase decomposition in the Randomized Marker algorithm (Fiat et al. 1991) and prove why every page requested in phase $i$ is present in the cache at the end of phase $i$.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Focus on the required invariant: Distance potential Phi = k * d(s_i, s_{i+1}) + sum d(s_i, r) analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 5: Online Bipartite Matching: The Karp-Vazirani-Vazirani RANKING Engine
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the (1 - 1/e) competitive ratio of RANKING under random permutation of offline vertices.
- **Audit Criteria**: Dominance lemma and active/passive node probability integration verified.
- **Statement**:
  Prove that no deterministic online algorithm for the $k$-server problem can have a competitive ratio strictly less than $k$ on a metric space with $k+1$ points.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
Focus on the required invariant: Dominance lemma and active/passive node probability integration verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 6: Online Primal-Dual Framework (Buchbinder & Naor)
- **Difficulty**: `Level 2`
- **Problem Focus**: Solve online fractional set cover in O(log n) competitive ratio using primal-dual updates.
- **Audit Criteria**: Exponential primal cost and dual update derivative relations verified.
- **Statement**:
  In the Lykouris & Vassilevska Williams (2018) Blind Oracle model, let each request $r_i$ have predicted next arrival time $\hat{h}_i$, with error $\eta_i = |h_i - \hat{h}_i|$. Prove that if $\eta = \sum \eta_i = 0$, the algorithm incurs exactly the same number of misses as Belady OPT.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
Focus on the required invariant: Exponential primal cost and dual update derivative relations verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 7: Learning-Augmented Ski Rental with Untrusted Predictors
- **Difficulty**: `Level 2`
- **Problem Focus**: Design a learning-augmented algorithm achieving consistency gamma and robustness mu under prediction error eta.
- **Audit Criteria**: Interpolation between following prediction and break-even verified.
- **Statement**:
  Outline the Bansal–Buchbinder–Mądry–Naor (2011) / Bubeck et al. (2018) framework for randomized $k$-server: how FRT metric embedding reduces the problem to trees, and how continuous mirror descent on the probability simplex yields an $O(\log^2 k)$ competitive ratio.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Focus on the required invariant: Interpolation between following prediction and break-even verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: The Randomized k-Server Conjecture & Bansal et al. Polylog Bound
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace the Bansal-Buchbinder-Madry-Naor (FOCS 2011) O(log^2 k log^3 n) competitive algorithm via metric embeddings.
- **Audit Criteria**: Continuous flow on 2-HST metric trees analyzed.
- **Statement**:
  Prove that for any deterministic learning-augmented ski rental algorithm, if the consistency is $\gamma \in [1, 2)$, then its robustness $\beta$ must satisfy $\beta \ge \frac{\gamma}{\gamma - 1}$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Focus on the required invariant: Continuous flow on 2-HST metric trees analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 9: Adversary Models: Oblivious, Adaptive-Online, Adaptive-Offline
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that randomized online algorithms against an adaptive offline adversary have no advantage over deterministic.
- **Audit Criteria**: Ben-David et al. (1994) simulation theorem verified.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Prove that randomized online algorithms against an adaptive offline adversary have no advantage over deterministic.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Ben-David et al. (1994) simulation theorem verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
Focus on the required invariant: Ben-David et al. (1994) simulation theorem verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 10: Online Convex Optimization & Follow-the-Regularized-Leader (FTRL)
- **Difficulty**: `Level 4`
- **Problem Focus**: Derive the O(sqrt{T}) regret bound of FTRL with strongly convex regularizer R(x).
- **Audit Criteria**: Bregman divergence and Fenchel conjugate duality analyzed.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Derive the O(sqrt{T}) regret bound of FTRL with strongly convex regularizer R(x).
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Bregman divergence and Fenchel conjugate duality analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
Focus on the required invariant: Bregman divergence and Fenchel conjugate duality analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 11: Learning-Augmented Paging: Blind Oracle vs. Frequency Hints
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the Lykouris-Vassilvitskii (2018) model achieving O(1 + min(sqrt{eta/OPT}, log k)) competitiveness.
- **Audit Criteria**: Marker algorithm adaptation with prediction tags verified.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Analyze the Lykouris-Vassilvitskii (2018) model achieving O(1 + min(sqrt{eta/OPT}, log k)) competitiveness.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Marker algorithm adaptation with prediction tags verified.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
Focus on the required invariant: Marker algorithm adaptation with prediction tags verified.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 12: Metrical Task Systems & Borodin-Linial-Saks Lower Bound
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the 2k - 1 deterministic competitive lower bound for MTS on k states.
- **Audit Criteria**: Adversary chasing the most expensive state analyzed.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Prove the 2k - 1 deterministic competitive lower bound for MTS on k states.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Adversary chasing the most expensive state analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
Focus on the required invariant: Adversary chasing the most expensive state analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The k-Server Conjecture (Deterministic k-Competitive Barrier)
- **Difficulty**: `Level 5`
- **Problem Focus**: Evaluate the open conjecture: does there exist a deterministic k-competitive algorithm for k-server on ANY metric?
- **Audit Criteria**: Work function algorithm WFA current best bound 2k - 1 analyzed.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Evaluate the open conjecture: does there exist a deterministic k-competitive algorithm for k-server on ANY metric?
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Work function algorithm WFA current best bound 2k - 1 analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
Focus on the required invariant: Work function algorithm WFA current best bound 2k - 1 analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 14: Online Metric Matching on Bounded Metrics
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze the deterministic O(log n) competitive bound for metric matching on lines and trees.
- **Audit Criteria**: Nayyar-Raghvendra continuous tree dynamic flow evaluated.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Analyze the deterministic O(log n) competitive bound for metric matching on lines and trees.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Nayyar-Raghvendra continuous tree dynamic flow evaluated.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
Focus on the required invariant: Nayyar-Raghvendra continuous tree dynamic flow evaluated.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---

### Exercise 15: Multi-Agent Learning-Augmented Mechanism Design
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate strategic manipulation of machine learning advice in online auctions and price discrimination.
- **Audit Criteria**: Bayesian incentive compatibility with noisy advice analyzed.
- **Statement**:
  Consider the formal framework of Online & Learning-Augmented Algorithms.
  1. Formulate the rigorous mathematical statement addressing: Investigate strategic manipulation of machine learning advice in online auctions and price discrimination.
  2. Provide a step-by-step algorithmic procedure, recurrence, or reduction satisfying: Bayesian incentive compatibility with noisy advice analyzed.
  3. Derive the exact asymptotic time and space complexity, identifying necessary mathematical invariants and tightness conditions.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
Focus on the required invariant: Bayesian incentive compatibility with noisy advice analyzed.. Relate the problem structure to the foundational theorems established in the primary module monograph.
</details>

---
