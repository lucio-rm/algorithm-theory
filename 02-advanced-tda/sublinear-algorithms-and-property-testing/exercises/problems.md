# Sublinear Algorithms & Property Testing — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/sublinear-algorithms-and-property-testing`](../README.md)  
**Companion Implementation**: [`algorithm.py`](../algorithm.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Property Testing Definition & Epsilon-Far Distance
- **Difficulty**: `Level 0`
- **Problem Focus**: Verify Hamming distance $d_H(f, g)$ and $\epsilon$-distance to monotonicity on a boolean sequence of length 8.
- **Audit Criteria**: Identify violation pairs and compute minimum flips to satisfy property.
- **Statement**:
  Let $\mathcal{P}_{\text{mono}}$ denote the property of being monotonically non-decreasing ($g(1) \le g(2) \le \dots \le g(n)$) for functions $g: [n] \to \{0, 1\}$. For $n = 8$, consider the boolean sequence $f = (0, 1, 1, 0, 1, 0, 0, 1)$. The relative Hamming distance between $f$ and $g$ is $\text{dist}(f, g) = \frac{1}{n} |\{i \in [n] : f(i) \ne g(i)\}|$, and the distance to monotonicity is $\epsilon_{\text{mono}}(f) = \min_{g \in \mathcal{P}_{\text{mono}}} \text{dist}(f, g)$.
  - **(a)** Enumerate all9 monotonically non-decreasing boolean sequences $g_k \in \{0, 1\}^8$ (where $g_k$ consists of $k$ zeros followed by $8 - k$ ones for $k \in \{0, 1, \dots, 8\}$) and compute the exact Hamming distance $d_H(f, g_k)$ for each $k$.
  - **(b)** Determine the exact relative distance $\epsilon_{\text{mono}}(f)$ and identify all closest monotone functions $g^* \in \mathcal{P}_{\text{mono}}$.
  - **(c)** Construct the violation graph $G_{\text{viol}}(f) = ([8], E_{\text{viol}})$ where $(i, j) \in E_{\text{viol}}$ iff $i < j$ and $f(i) > f(j)$. Find a maximum matching $M$ in $G_{\text{viol}}(f)$ and verify the Dodis–Goldreich–Lehman–Raskhodnikova–Ron–Samorodnitsky theorem that the minimum vertex cover of $G_{\text{viol}}(f)$ equals $n \cdot \epsilon_{\text{mono}}(f)$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
For part (a), note that every monotone boolean function on $[8]$ has a threshold index $k \in \{0, \dots, 8\}$ where it transitions from $0$ to $1$. Count mismatches in prefix $[1..k]$ (ones in $f$) plus mismatches in suffix $[k+1..8]$ (zeros in $f$). For part (c), by König's theorem on the bipartite violation graph (partitioned into indices where $f(i)=1$ and indices where $f(j)=0$), the minimum vertex cover size equals the maximum matching size $|M|$.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Sublinear Monotonicity Tester on Arrays
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the randomized $O(\epsilon^{-1} \log n)$ query monotonicity tester for sorted arrays.
- **Audit Criteria**: Binary search consistency checks and error probability $\le 1/3$ verified.
- **Statement**:
  Let $A[0 \dots n-1]$ be an array of $n$comparable elements. The Ergün–Kannan–Kumar–Rubinfeld–Viswanathan (EKKRV 2000) binary-search monotonicity tester samples an index $i \in \{0, \dots, n-1\}$ uniformly at random, reads $x = A[i]$, and performs a standard binary search for $x$ in $A$, rejecting immediately if any comparison along the search path violates sorted order or if the search fails to terminate at index $i$ (assuming distinct elements).
  - **(a)** Define an index $i$ as *searchable* if binary search for $A[i]$ successfully reaches index $i$ without encountering any ordering violation ($A[i] < A[\text{mid}]$ when $i > \text{mid}$, or $A[i] > A[\text{mid}]$ when $i < \text{mid}$). Prove that for any two searchable indices $i < j$, we must have $A[i] < A[j]$.
  - **(b)** Using part (a), prove that if $A$ is $\epsilon$-far from sorted (i.e., the longest increasing subsequence has length $< (1 - \epsilon)n$), then at least $\epsilon n$ indices are non-searchable.
  - **(c)** Derive the minimum number of independent uniform index samples $s$ required to reject an $\epsilon$-far array with probability at least $2/3$, and state the resulting total query complexity as a function of $n$ and $\epsilon$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
For part (a), consider the lowest common ancestor (first divergence midpoint $m$ with $i \le m \le j$) of the binary search paths for $A[i]$ and $A[j]$. Since $i$ goes left (or stops at $m$) and $j$ goes right (or stops at $m$), compare $A[i]$ and $A[j]$ against $A[m]$. For part (b), observe that the set of all searchable indices forms a strictly increasing subsequence of $A$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Testing Bipartiteness in Dense Graphs (Goldreich-Goldwasser-Ron)
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that sampling $O(\epsilon^{-2} \log(1/\delta))$ vertices tests bipartiteness in dense adjacency matrix model.
- **Audit Criteria**: Witness odd cycle detection in sample induced subgraph analyzed.
- **Statement**:
  In the dense graph model, an $n$-vertex graph $G = (V, E)$ is represented by its adjacency matrix $M_G \in \{0, 1\}^{n \times n}$, and $G$ is $\epsilon$-far from bipartite if every cut $(V_1, V_2)$ leaves at least $\epsilon n^2$ monochromatic edges. Consider the Goldreich–Goldwasser–Ron (GGR 1998) algorithm that samples a subset $S \subseteq V$ of size $s$ uniformly at random and accepts iff the induced subgraph $G[S]$ is bipartite.
  - **(a)** Suppose we partition $S = U \cup W$ where $|U| = t = \Theta(\epsilon^{-1} \log(1/\epsilon))$ and $|W| = m = \Theta(\epsilon^{-2} \log(1/\delta))$. For any fixed partition $P = (U_1, U_2)$ of $U$, define the induced partition $(V_1^P, V_2^P)$ of $V$ by placing each $v \in V$ with a majority of its $U$-neighbors in $U_2$ into $V_1^P$, and into $V_2^P$ otherwise. Call a vertex $v \in V$ *heavy* if $\deg_G(v) \ge \frac{\epsilon}{2} n$. Prove using Chernoff bounds that with high probability over the choice of $U$, every heavy vertex $v$ has at least one neighbor in $U$.
  - **(b)** Given that $G$ is $\epsilon$-far from bipartite, every partition $(V_1^P, V_2^P)$ induced by a 2-coloring $P$ of $U$ contains at least $\frac{\epsilon}{2} n^2$ violating edges among heavy vertices (after accounting for at most $\frac{\epsilon}{2}n^2$ edges incident to light vertices or poorly-sampled heavy vertices). Bound the probability that a random pair of vertices in $W$ misses all violating edges for a fixed $P$.
  - **(c)** Apply the union bound over all $2^t$ possible 2-colorings $P$ of $U$ to determine the sample size $|S| = t + m$ and total adjacency matrix queries $|S|^2$ sufficient to reject $G$ with probability $1 - \delta$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
A vertex in $W$ witnesses the non-bipartiteness of $P = (U_1, U_2)$ if an edge $(w_1, w_2) \in E(W)$ connects two vertices placed on the same side of $(V_1^P, V_2^P)$. Group $W$ into $m/2$ independent pairs; each pair hits a violating edge of $P$ with probability at least $\epsilon/2$. Then bound $2^t (1 - \epsilon/2)^{m/2} \le \delta/2$.
</details>

---

### Exercise 4: Testing Connectedness in Bounded-Degree Graphs
- **Difficulty**: `Level 2`
- **Problem Focus**: Design an $O(\epsilon^{-1} d)$ query algorithm testing whether a graph with maximum degree $d$ is connected.
- **Audit Criteria**: BFS exploration up to radius $2/(\epsilon d)$ detecting small components verified.
- **Statement**:
  In the bounded-degree incidence-list model (Goldreich & Ron 2002), a graph $G = (V, E)$ has maximum degree $d$, and each query $(v, i) \in V \times [d]$ returns the $i$-th neighbor of $v$ (or $\perp$). A graph $G$ is $\epsilon$-far from connected if at least $\epsilon d n$ edge additions are required to make $G$ connected.
  - **(a)** Prove that if $G$ is $\epsilon$-far from connected, then $G$ must have strictly more than $\epsilon d n$ connected components, and consequently at least $\frac{1}{2} \epsilon d n$ connected components of size at most $B = \frac{2}{\epsilon d}$.
  - **(b)** Design a one-sided error tester that samples $s$ start vertices uniformly at random and performs a truncated Breadth-First Search (BFS) from each sampled vertex until either the component is fully exhausted (confirming it has size $\le B$ and is disconnected from the rest of $G$) or $B + 1$ vertices have been visited.
  - **(c)** Derive the exact number of samples $s$ and the worst-case query complexity $Q(\epsilon, d)$ required to detect a small disconnected component with probability at least $2/3$ whenever $G$ is $\epsilon$-far from connected.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Connecting $c$ connected components into a single connected graph requires adding exactly $c - 1$ edges (provided $n$ is large enough that degree constraints $d \ge 2$ can be respected, or up to a constant factor). Use Markov's inequality on component sizes: if there are $c \ge \epsilon d n$ components whose sizes sum to $n$, at most $c/2$ components can have size $> 2n/c \le \frac{2}{\epsilon d}$.
</details>

---

### Exercise 5: Sublinear Time Approximation for Minimum Spanning Tree Weight
- **Difficulty**: `Level 2`
- **Problem Focus**: Trace the Chazelle-Rubinfeld-Trevisan (2005) $O(d \epsilon^{-2} \log(W/\epsilon))$ MST weight estimator.
- **Audit Criteria**: Decomposition into connected components of threshold subgraphs $G_w$ verified.
- **Statement**:
  Let $G = (V, E, w)$ be a connected graph with $n$ vertices, maximum degree $d$, and integer edge weights $w(e) \in \{1, 2, \dots, W\}$. For each threshold $\ell \in \{1, \dots, W-1\}$, define the subgraph $G^{(\ell)} = (V, E^{(\ell)})$ where $E^{(\ell)} = \{e \in E : w(e) \le \ell\}$, and let $c^{(\ell)}$ be the number of connected components of $G^{(\ell)}$.
  - **(a)** Prove the Chazelle–Rubinfeld–Trevisan (CRT 2005) exact identity relating the Minimum Spanning Tree weight $M(G)$ to the component counts $c^{(\ell)}$:
    $$M(G) = n - W + \sum_{\ell=1}^{W-1} c^{(\ell)}$$
  - **(b)** For any graph $H = (V, E_H)$ and vertex $u \in V$, let $|C_u|$ be the number of vertices in the connected component of $u$. Prove that $c(H) = \sum_{u \in V} \frac{1}{|C_u|}$, and show that truncating the component size at $B = \lceil 2W / \epsilon \rceil$ via $\beta_B(u) = \frac{1}{\min(|C_u|, B)}$ satisfies $0 \le c(H) - \sum_{u \in V} \beta_B(u) \le \frac{\epsilon n}{2W}$.
  - **(c)** Combine parts (a) and (b) with Chebyshev/Hoeffding concentration of empirical averages over $s = \Theta(W^2 / \epsilon^2)$ sampled vertices (or $\Theta(\epsilon^{-2} \log W)$ geometric weight levels) to derive the total query complexity for estimating $M(G)$ within additive error $\pm \epsilon n$.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
For part (a), let the MST edges have weights $w_1 \le w_2 \le \dots \le w_{n-1}$. Observe that an edge of weight $w_i$ contributes $1$ to the sum $1 + \sum_{\ell=1}^{W-1} \mathbf{1}[w_i > \ell]$, and adding all edges of weight $\le \ell$ reduces the number of components from $n$ to $c^{(\ell)}$.
</details>

---

### Exercise 6: Testing Uniformity of Discrete Distributions (Paninski 2008)
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that testing whether distribution $P$ on $[n]$ is uniform requires $\Theta(\sqrt{n} / \epsilon^2)$ samples.
- **Audit Criteria**: Collision counting statistic and Poissonization trick verified.
- **Statement**:
  Let $P = (p_1, \dots, p_n)$ be an unknown discrete probability distribution over $[n]$, and let $U_n = (1/n, \dots, 1/n)$ be the uniform distribution. We draw $m$ independent samples $X_1, \dots, X_m \sim P$ and wish to test $P = U_n$ versus $\|P - U_n\|_1 \ge \epsilon$. Define the pairwise collision statistic $C = \sum_{1 \le i < j \le m} \mathbf{1}[X_i = X_j]$.
  - **(a)** Compute the exact expectation $\mathbb{E}_P[C]$ in terms of $m$ and the $\ell_2^2$ norm $\|P\|_2^2 = \sum_{x=1}^n p_x^2$. Using Cauchy–Schwarz on $P - U_n$, prove that if $\|P - U_n\|_1 \ge \epsilon$, then $\|P\|_2^2 \ge \frac{1 + \epsilon^2}{n}$ and hence $\mathbb{E}_P[C] - \mathbb{E}_{U_n}[C] \ge \binom{m}{2} \frac{\epsilon^2}{n}$.
  - **(b)** Compute the variance $\text{Var}_P(C)$ under the uniform distribution $P = U_n$ and show that $\text{Var}_{U_n}(C) = \binom{m}{2} \frac{1}{n} \left(1 - \frac{1}{n}\right)$. Use Chebyshev's inequality to prove that $m = O(\sqrt{n} / \epsilon^2)$ samples suffice when $P = U_n$ (and via Diakonikolas–Gouleakis–Peebles–Price 2016 degree-2 $\chi^2$ estimator under Poissonization $M \sim \text{Poisson}(m)$ for general $P$).
  - **(c)** Construct Paninski's (2008) adversarial prior over distributions $P_z$ with $p_{2i-1} = \frac{1 + z_i \epsilon}{n}, p_{2i} = \frac{1 - z_i \epsilon}{n}$ for uniform $z \in \{-1, +1\}^{n/2}$, and prove via Ingster's $\chi^2$-divergence method that $m = \Omega(\sqrt{n} / \epsilon^2)$ samples are necessary.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
For part (a), write $\|P\|_2^2 - \frac{1}{n} = \sum_{x=1}^n (p_x - 1/n)^2 = \|P - U_n\|_2^2 \ge \frac{1}{n} \|P - U_n\|_1^2 \ge \frac{\epsilon^2}{n}$. For part (b), note that under $U_n$, distinct indicator variables $\mathbf{1}[X_i = X_j]$ and $\mathbf{1}[X_i = X_k]$ ($j \ne k$) are uncorrelated because $\Pr[X_i = X_j = X_k] = 1/n^2 = \Pr[X_i = X_j]\Pr[X_i = X_k]$!
</details>

---

### Exercise 7: Testing Identity Between Two Unknown Distributions (Valiant 2011)
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the two-sample tester testing $P = Q$ vs $\|P - Q\|_1 \ge \epsilon$ using $\Theta(n^{2/3} / \epsilon^{4/3})$ samples.
- **Audit Criteria**: Heavy-light element separation and sublinear sample complexity analyzed.
- **Statement**:
  In the two-sample closeness testing problem (Batu–Fortnow–Rubinfeld–Smith–White 2000; Chan–Diakonikolas–Valiant–Valiant 2014), we are given sample access to two unknown distributions $P, Q$ over $[n]$ and must distinguish $P = Q$ from $\|P - Q\|_1 \ge \epsilon$.
  - **(a)** Suppose we draw $M_P, M_Q \sim \text{Poisson}(m)$ samples from $P$ and $Q$, yielding empirical counts $X_i \sim \text{Poisson}(m p_i)$ and $Y_i \sim \text{Poisson}(m q_i)$ for each $i \in [n]$. Consider the Chan–Diakonikolas–Valiant–Valiant (CDVV 2014) statistic:
    $$Z = \sum_{i=1}^n \frac{(X_i - Y_i)^2 - X_i - Y_i}{X_i + Y_i}$$
    (with $0/0 \triangleq 0$). Compute the conditional expectation $\mathbb{E}[(X_i - Y_i)^2 - X_i - Y_i \mid X_i + Y_i = k]$ given $X_i + Y_i = k \ge 1$, and use it to find $\mathbb{E}[Z]$ in terms of $m, p_i, q_i$.
  - **(b)** Explain why heavy domain elements (where $p_i = q_i = \Omega(1)$) inflate the variance of raw $\ell_2^2$ collision statistics $\sum_i ((X_i - Y_i)^2 - X_i - Y_i)$, and show how normalizing by $X_i + Y_i$ (or splitting into heavy elements with $p_i + q_i \ge \tau$ tested via $\ell_1$ empirical distance and light elements tested via $\ell_2^2$ collisions) controls the variance.
  - **(c)** Balance the heavy-element threshold $\tau = \Theta(n^{-2/3} \epsilon^{4/3})$ between the $\ell_1$ empirical sample bound $O(1 / (\tau \epsilon^2))$ and the light-element collision bound $O(\sqrt{b_{\max}} / \epsilon^2)$ with $b_{\max} = \tau$ to derive the tight sample complexity $m = \Theta\left(\frac{n^{2/3}}{\epsilon^{4/3}} + \frac{\sqrt{n}}{\epsilon^2}\right)$.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
Given $X_i + Y_i = k$, the random variable $X_i$ follows $\text{Binomial}\left(k, \frac{p_i}{p_i + q_i}\right)$. Expand $(X_i - Y_i)^2 - (X_i + Y_i) = (2X_i - k)^2 - k = 4X_i(X_i - 1) - 4k X_i + k(k-1)$ and use the factorial moment $\mathbb{E}[X_i(X_i - 1) \mid k] = k(k-1) \left(\frac{p_i}{p_i + q_i}\right)^2$.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Szemeredi Regularity Lemma & Graph Property Testing
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that every first-order hereditary graph property is testable with query complexity depending only on $\epsilon$.
- **Audit Criteria**: Regularity partitions, triangle removal lemma, and tower-type bounds analyzed.
- **Statement**:
  Let $G = (V, E)$ be an $n$-vertex graph. For disjoint subsets $A, B \subseteq V$, the edge density is $d(A, B) = \frac{e(A, B)}{|A||B|}$. A pair $(A, B)$ is $\gamma$-regular if for all $A' \subseteq A, B' \subseteq B$ with $|A'| \ge \gamma |A|$ and $|B'| \ge \gamma |B|$, we have $|d(A', B') - d(A, B)| \le \gamma$.
  - **(a)** **Counting Lemma**: Let $V_1, V_2, V_3 \subseteq V$ be disjoint vertex sets of size $m$ such that $(V_1, V_2), (V_2, V_3), (V_3, V_1)$ are pairwise $\gamma$-regular with densities $d_{12}, d_{23}, d_{31} \ge 2\gamma$. Prove that if $\gamma \le \frac{1}{4} \min(d_{12}, d_{23}, d_{31})$, the number of triangles in $V_1 \times V_2 \times V_3$ is at least $(1 - 2\gamma)(d_{12} - \gamma)(d_{23} - \gamma) m^3 \ge \frac{1}{8} d_{12} d_{23} d_{31} m^3$.
  - **(b)** **Triangle Removal Lemma**: Use Szemerédi's Regularity Lemma and part (a) to prove that if $G$ is $\epsilon$-far from triangle-free (requiring $> \epsilon n^2$ edge deletions to destroy all triangles), then $G$ contains at least $\delta(\epsilon) n^3$ triangles, where $1/\delta(\epsilon)$ is a tower of twos of height $\text{poly}(1/\epsilon)$.
  - **(c)** Generalize this result (Alon–Fischer–Krivelevich–Szegedy 2000) to explain why every hereditary graph property $\mathcal{P}$ (closed under induced subgraphs) is testable in the dense model with query complexity $Q(\epsilon)$ independent of $n$.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
In part (a), by $\gamma$-regularity of $(V_1, V_2)$ and $(V_1, V_3)$, at least $(1 - 2\gamma)m$ vertices $u \in V_1$ have neighborhoods $N_{V_2}(u) \subseteq V_2$ of size $\ge (d_{12} - \gamma)m$ and $N_{V_3}(u) \subseteq V_3$ of size $\ge (d_{13} - \gamma)m$. Apply $\gamma$-regularity of $(V_2, V_3)$ to the pair $(N_{V_2}(u), N_{V_3}(u))$!
</details>

---

### Exercise 9: Tolerant Property Testing & Distance Approximation
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that distinguishing $d(G, \mathcal{P}) \le \epsilon_1$ from $d(G, \mathcal{P}) \ge \epsilon_2$ requires more queries than standard testing.
- **Audit Criteria**: Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed.
- **Statement**:
  Parnas, Ron, and Rubinfeld (PRR 2006) defined an $(\epsilon_1, \epsilon_2)$-tolerant tester ($0 \le \epsilon_1 < \epsilon_2 \le 1$) for property $\mathcal{P}$ as an algorithm that accepts with probability $\ge 2/3$ if $\text{dist}(x, \mathcal{P}) \le \epsilon_1$ and rejects with probability $\ge 2/3$ if $\text{dist}(x, \mathcal{P}) \ge \epsilon_2$.
  - **(a)** **Tolerant Linearity Testing via BLR**: For a boolean function $f: \{0, 1\}^n \to \{-1, +1\}$, the Blum–Luby–Rubinfeld (BLR) rejection probability is $r(f) = \Pr_{x,y}[f(x)f(y) \ne f(x \oplus y)] = \frac{1}{2} - \frac{1}{2} \sum_{S \subseteq [n]} \hat{f}(S)^3$. Prove that for any $\delta = \text{dist}(f, \mathcal{L})$ (distance to the closest linear character), we have:
    $$2\delta(1 - \delta) \le \text{Var}(\text{ or } r(f))\text{: specifically, } (1 - 2\delta)\hat{f}_{\max} \le \sum_S \hat{f}(S)^3 \le \hat{f}_{\max} = 1 - 2\delta$$
    Show how estimating $r(f)$ to additive accuracy allows $(\epsilon_1, \epsilon_2)$-tolerant linearity testing for $\epsilon_2 > 2\epsilon_1$ in $O((\epsilon_2 - 2\epsilon_1)^{-2})$ queries.
  - **(b)** **Tolerant Uniformity Testing Barrier**: Whereas standard uniformity testing ($\epsilon_1 = 0$) requires $\Theta(\sqrt{n}/\epsilon_2^2)$ samples, Valiant & Valiant (2011) proved that tolerant uniformity testing for constant $0 < \epsilon_1 < \epsilon_2$ requires $\Theta\left(\frac{n}{\log n}\right)$ samples. Explain why degree-2 collision polynomials fail to distinguish two distributions that have identical $\ell_2^2$ norms $\|P\|_2^2 = \|Q\|_2^2$ but vastly different $\ell_1$ distances to $U_n$.
  - **(c)** **Communication Complexity Reduction**: Formulate a reduction from the $n$-bit Gap-Hamming-Distance (GHD) two-party communication problem to $(\epsilon_1, \epsilon_2)$-tolerant testing of a code $\mathcal{C}$ to demonstrate how communication lower bounds translate into query lower bounds for tolerant testers.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
For part (a), let $\hat{f}_{\max} = \max_S \hat{f}(S) = 1 - 2\delta$. Upper bound $\sum_S \hat{f}(S)^3 \le \hat{f}_{\max} \sum_S \hat{f}(S)^2 = 1 - 2\delta$. For the lower bound, note that $r(f) \le 3\delta$ by the union bound over $x, y, x\oplus y$ hitting the $\delta$-corrupted fraction of inputs! Thus $\delta \le r(f) \le 3\delta$ whenever $\delta < 1/6$.
</details>

---

### Exercise 10: Batu et al. Monotonicity Lower Bound via Communication
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the $\Omega(\log n)$ query lower bound for array monotonicity testing using Yao's minimax principle.
- **Audit Criteria**: Distribution on alternating sequences and adversary query strategy analyzed.
- **Statement**:
  Fischer (2004) and Ergün et al. (2000) proved that testing whether an array $A[0 \dots n-1]$ is monotonically non-decreasing (with $\epsilon = 1/4$ and $n = 2^k$) requires $\Omega(\log n)$ queries, even for two-sided error adaptive testers. We prove the $\Omega(\log n)$ lower bound for non-adaptive / one-sided testers using Yao's Minimax Principle.
  - **(a)** For $n = 2^k$, construct a family of $k$ hard "No" distributions $\mathcal{D}_1, \dots, \mathcal{D}_k$ corresponding to binary tree levels $\ell \in \{1, \dots, k\}$: divide $[0 \dots n-1]$ into $2^{\ell-1}$ blocks of size $2^{k-\ell+1}$, select a random subset of half the blocks, and within each selected block swap the values of its left half (size $2^{k-\ell}$) and right half (size $2^{k-\ell}$) so that every selected block is $1/2$-far from monotone. Prove that every array drawn from $\mathcal{D}_{\text{No}} = \frac{1}{k} \sum_{\ell=1}^k \mathcal{D}_\ell$ is at least $1/4$-far from monotone.
  - **(b)** For any query pair $(i, j)$ with $i < j$, let $\ell(i, j) \in \{1, \dots, k\}$ be the unique dyadic scale (lowest common ancestor level in the binary tree over $[0 \dots n-1]$) at which $i$ and $j$ are separated into a left half and right half of the same block of size $2^{k-\ell+1}$. Prove that $(i, j)$ can witness an inversion $A[i] > A[j]$ in $A \sim \mathcal{D}_{\ell'}$ **if and only if** $\ell' = \ell(i, j)$.
  - **(c)** Prove that a set $Q$ of $q$ queried indices spans at most $q - 1$ distinct LCA levels $\ell(i, j)$ among all $\binom{q}{2}$ pairs $i, j \in Q$. Conclude by Yao's Minimax Principle that any one-sided tester rejecting $\mathcal{D}_{\text{No}}$ with probability $\ge 2/3$ must make $q \ge \frac{2}{3} k + 1 = \Omega(\log n)$ queries.

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
For part (c), view the $q$ queried indices as leaves of the complete binary tree of depth $k$. In the induced Steiner tree over $q$ leaves, there are at most $q - 1$ internal branching nodes (LCAs).Every pair $(i, j) \in \binom{Q}{2}$ has its LCA at one of these $\le q - 1$ branching nodes, so at most $q - 1$ scales $\ell \in \{1, \dots, k\}$ can ever be tested by $Q$!
</details>

---

### Exercise 11: Local Computation Algorithms (LCA) for Maximal Independent Set
- **Difficulty**: `Level 4`
- **Problem Focus**: Trace the Rubinfeld et al. (2011) LCA computing whether $v \in \text{MIS}$ using local queries of depth $O(\log n)$.
- **Audit Criteria**: Parallel PRAM simulation and local query tree bounds verified.
- **Statement**:
  A Local Computation Algorithm (LCA, Rubinfeld–Tamir–Vardi–Xie 2011) for Maximal Independent Set (MIS) on a graph $G = (V, E)$ with maximum degree $d$ answers queries $\text{InMIS}(v) \in \{\text{True}, \text{False}\}$ consistently with a single global MIS $I \subseteq V$ using sublinear time and probes per query. Consider Parnas–Ron's local simulation of the greedy sequential MIS under a random vertex ranking $\pi: V \to [0, 1]$ (where $v \in I \iff \forall u \in N(v)$ with $\pi(u) < \pi(v)$, $u \notin I$).
  - **(a)** Define the dependency directed acyclic graph $D_\pi = (V, A_\pi)$ where $(u, v) \in A_\pi$ iff $\{u, v\} \in E$ and $\pi(u) < \pi(v)$. Write the exact recursive boolean circuit determining $\text{InMIS}_\pi(v)$ from $\{\text{InMIS}_\pi(u) : (u, v) \in A_\pi\}$, and explain why naive recursive evaluation without pruning only explores paths in $G$ along which $\pi$ is strictly decreasing.
  - **(b)** Prove that for any path $P = (v_0, v_1, \dots, v_L)$ of length $L$ in $G$, the probability over random $\pi: V \to [0, 1]$ that $\pi(v_0) > \pi(v_1) > \dots > \pi(v_L)$ is exactly $\frac{1}{(L+1)!}$. Use the union bound over all $\le d^L$ simple paths of length $L$ starting at $v_0$ to compute the expected total number of vertices queried by the naive recursive exploration from $v_0$.
  - **(c)** Show that by combining $O(d \log d)$ rounds of Luby's parallel MIS algorithm with a local greedy phase on the surviving shattered components (Alon–Babai–Itai 1986; Rubinfeld et al. 2011; Ghaffari 2016), the worst-case query complexity per vertex is reduced to $d^{O(d \log d)} \log n$ (and $\text{poly}(d) \log n$ via Ghaffari's local shattering).

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
In part (b), sum the expected number of monotone decreasing paths of length $L$ starting at $v_0$: $\sum_{L=0}^{\infty} \frac{d^L}{(L+1)!} = \frac{1}{d} \sum_{L=0}^{\infty} \frac{d^{L+1}}{(L+1)!} = \frac{e^d - 1}{d} = O(e^d / d)$, which is completely independent of $n$!
</details>

---

### Exercise 12: Linearity Testing: The Blum-Luby-Rubinfeld (BLR) Theorem
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that BLR test accepts $f: \{0, 1\}^n \to \{0, 1\}$ with probability $1 - \delta$ implies $f$ is $(1 - \delta)$-close to a character.
- **Audit Criteria**: Fourier analysis on the boolean hypercube $\hat{f}(S)$ and Parseval's identity analyzed.
- **Statement**:
  Using the multiplicative representation $f: \{0, 1\}^n \to \{-1, +1\}$ (where $+1$ represents bit $0$ and $-1$ represents bit $1$), a function is linear iff $f(x)f(y) = f(x \oplus y)$ for all $x, y \in \{0, 1\}^n$. For each $S \subseteq [n]$, define the Walsh–Fourier character $\chi_S(x) = (-1)^{\sum_{i \in S} x_i}$ and Fourier coefficient $\hat{f}(S) = \mathbb{E}_{x \sim \{0,1\}^n}[f(x)\chi_S(x)]$.
  - **(a)** Prove that the characters $\{\chi_S\}_{S \subseteq [n]}$ form an orthonormal basis for $\mathbb{R}^{\{0,1\}^n}$ under the inner product $\langle g, h \rangle = \mathbb{E}_x[g(x)h(x)]$, establish Parseval's identity $\sum_{S \subseteq [n]} \hat{f}(S)^2 = 1$ for boolean $f: \{0,1\}^n \to \{-1, +1\}$, and prove the exact distance formula $\text{dist}(f, \chi_S) = \frac{1 - \hat{f}(S)}{2}$.
  - **(b)** Express the acceptance probability of a single BLR query triple $(x, y, x \oplus y)$ as $\Pr_{x,y}[f(x)f(y) = f(x \oplus y)] = \frac{1}{2} + \frac{1}{2} \mathbb{E}_{x,y}[f(x)f(y)f(x \oplus y)]$, and expand $f$ in the Fourier basis to prove the exact identity:
    $$\mathbb{E}_{x,y}[f(x)f(y)f(x \oplus y)] = \sum_{S \subseteq [n]} \hat{f}(S)^3$$
  - **(c)** Deduce that if the BLR test accepts with probability $1 - \epsilon$, then $\max_{S \subseteq [n]} \hat{f}(S) \ge 1 - 2\epsilon$, and therefore $\min_{S \subseteq [n]} \text{dist}(f, \chi_S) \le \epsilon$. Furthermore, prove that when $\epsilon < 1/4$, the closest character $\chi_{S^*}$ is unique and the self-correction oracle $g(x) = \text{Maj}_{y \in \{0,1\}^n}(f(y)f(x \oplus y))$ computes $\chi_{S^*}(x)$ correctly on every $x \in \{0,1\}^n$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
In part (b), use $\chi_S(x \oplus y) = \chi_S(x)\chi_S(y)$ and the orthogonality $\mathbb{E}_x[\chi_S(x)\chi_T(x)] = \mathbf{1}[S = T]$ to collapse the triple sum $\sum_{S, T, U} \hat{f}(S)\hat{f}(T)\hat{f}(U) \mathbb{E}_x[\chi_S(x)\chi_U(x)] \mathbb{E}_y[\chi_T(y)\chi_U(y)]$ to $\sum_U \hat{f}(U)^3$. In part (c), bound $\sum_S \hat{f}(S)^3 \le (\max_S \hat{f}(S)) \sum_S \hat{f}(S)^2 = \max_S \hat{f}(S)$.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: The Testability Hierarchy & Characterization of Graph Properties
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit Alon et al. (FOCS 2006) full characterization: which graph properties are testable in constant time?
- **Audit Criteria**: Semi-regularity lemmas and model-theoretic limits analyzed.
- **Statement**:
  Alon, Fischer, Newman, and Shapira (AFNS, *FOCS* 2006 / *Combinatorica* 2009) resolved a foundational open problem of Goldreich, Goldwasser, and Ron (1998) by giving an exact combinatorial characterization of all graph properties testable in constant time (i.e., $Q(\epsilon)$ queries independent of $n$) in the dense graph model.
  - **(a)** Define the *regularity instance* $R(G, \mathcal{P}_k)$ of a graph $G$ with respect to an equipartition $\mathcal{P}_k = (V_1, \dots, V_k)$ as the $k \times k$ symmetric density matrix $D = (d(V_i, V_j))_{1 \le i,j \le k}$. Formulate the AFNS Theorem: prove why a graph property $\mathcal{P}$ is testable in $O_\epsilon(1)$ queries if and only if testing $\mathcal{P}$ reduces to approximating the Szemerédi regularity instance $R(G, \mathcal{P}_k)$ within $\ell_1$ tolerance.
  - **(b)** Connect the AFNS characterization to Lovász and Szegedy's (*J. Combin. Theory Ser. B* 2006) theory of **graphons** (measurable symmetric functions $W: [0, 1]^2 \to [0, 1]$ equipped with the cut norm $\|W\|_{\square} = \sup_{S, T \subseteq [0,1]} |\int_{S \times T} W(x, y) \, dx \, dy|$). State the compactness of the graphon space $(\mathcal{W}_0, \delta_{\square})$ and explain why a property is testable in $O_\epsilon(1)$ queries iff its closure in $(\mathcal{W}_0, \delta_{\square})$ is open/testable in the cut metric.
  - **(c)** Contrast two concrete properties: **Triangle-Freeness** (hereditary, testable with one-sided error in $\text{Tower}(\text{poly}(1/\epsilon))$ queries, and known by Fox 2011 to require super-polynomial queries because $\delta(\epsilon)^{-1}$ is super-polynomial by Behrend's construction) versus **Graph Isomorphism to a fixed template / Exact Regularity** ($d(v) = n/2$ for all $v$), explaining why exact degree regularity is NOT testable in $O_\epsilon(1)$ one-sided queries unless relaxed to two-sided cut-norm proximity.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
By Frieze–Kannan Weak Regularity, approximating a graph in cut norm $\|G - W\|_{\square} \le \epsilon$ requires a partition of size $k = 2^{O(1/\epsilon^2)}$, whereas Szemerédi's strong regularity requires a tower of twos. Compare one-sided testability (characterizable via induced subgraph removal, Alon–Shapira 2008) with two-sided testability (characterizable via regularity-instance proximity, AFNS 2006).
</details>

---

### Exercise 14: Sublinear-Time Graph Algorithms in Sparse High-Diameter Regimes
- **Difficulty**: `Level 5`
- **Problem Focus**: Examine sublinear MST and matching estimation when maximum degree is unbounded.
- **Audit Criteria**: Random walk and pagerank query models evaluated.
- **Statement**:
  When a sparse graph $G = (V, E)$ has average degree $\bar{d} = \frac{2m}{n} = O(1)$ but unbounded maximum degree $d_{\max} = \Theta(n)$ (e.g., star graphs or power-law networks), the Chazelle–Rubinfeld–Trevisan BFS exploration up to $B = 2W/\epsilon$ vertices can require $\Omega(B \cdot d_{\max}) = \Omega(n)$ neighbor queries.
  - **(a)** Show how replacing raw BFS vertex-count truncation with **degree-bounded edge-exploration truncation** (stopping a local search from $u$ as soon as the sum of degrees $\sum_{v \in S} \deg(v)$ or number of explored edges reaches $B_{\text{edges}} = \Theta(\bar{d} W / \epsilon)$) restores sublinear query complexity $O(\bar{d} W^2 \epsilon^{-2} \log(\bar{d}W/\epsilon))$ when vertex degrees can be queried in $O(1)$ time (Onak–Ron–Rosen–Rubinfeld 2012; Levi–Ron–Rubinfeld 2014).
  - **(b)** For the **Maximum Matching Size** $M^*(G)$ in bounded-degree graphs, Nguyen and Onak (*FOCS* 2008) and Yoshida, Yamamoto, and Ito (*STOC* 2009) achieved $(1-\epsilon)$ or additive $\epsilon n$ approximations via a local oracle for augmenting paths of length at most $k = O(1/\epsilon)$. Formulate the Yoshida–Yamamoto–Ito recursive augmenting-path oracle and derive why its average query complexity over all $e \in E$ is $d^{O(1/\epsilon)}$ (later improved to $d^{O(1/\epsilon^2)}$ and $\text{poly}(d/\epsilon)$).
  - **(c)** Analyze the fundamental barrier in **high-diameter sparse graphs** (such as a cycle $C_n$ vs. two disjoint cycles $C_{n/2} \cup C_{n/2}$): prove that distinguishing whether an unweighted 2-regular graph is connected ($M(G) = n-1$) versus having $\epsilon n$ components requires $\Omega(1/\epsilon)$ radius exploration, and prove that distinguishing $1$ component from $2$ components of size $n/2$ requires $\Omega(n)$ queries.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
In part (a), by Markov's inequality, since $\sum_{v \in V} \deg(v) = \bar{d} n$, at most $\frac{\epsilon n}{2W}$ connected components can have total degree sum $\sum_{v \in C} \deg(v) > \frac{2 \bar{d} W}{\epsilon}$. Any component with total degree sum $\le B_{\text{edges}}$ can be completely explored using at most $B_{\text{edges}}$ incidence queries!
</details>

---

### Exercise 15: Quantum Property Testing Speedups (Buhrman et al.)
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate quantum property testing: can quantum queries test bipartiteness or cycle-freeness faster?
- **Audit Criteria**: Quantum walk search on Johnson graphs and collision bounds analyzed.
- **Statement**:
  In the quantum query model (Buhrman–Fortnow–Newman–Röhrig 2008; Ambainis–Childs–unbounded/bounded degree quantum testers), the algorithm accesses the input oracle via a unitary transformation $O_x: |i, b\rangle \mapsto |i, b \oplus x_i\rangle$.
  - **(a)** **Quantum Uniformity & Closeness Testing**: Bravyi, Harrow, and Hassidim (*IEEE Trans. Inf. Theory* 2011) and Chakraborty et al. (*ITCS* 2010) studied quantum distribution testing given a unitary state-preparation oracle $U_P |0\rangle = \sum_{i=1}^n \sqrt{p_i} |i\rangle |\psi_i\rangle$ (or sample-index oracle). Using Brassard–Høyer–Mosca–Tapp quantum amplitude amplification and Ambainis's $O(n^{1/3})$ element distinctness / collision algorithm, derive why quantum uniformity testing requires only $\tilde{\Theta}(n^{1/3} / \epsilon^{4/3})$ (or $O(n^{1/4} / \epsilon^2)$ with purified state access) queries, beating the classical $\Omega(\sqrt{n}/\epsilon^2)$ lower bound.
  - **(b)** **Quantum Bipartiteness Testing in Bounded-Degree Graphs**: Classically, testing bipartiteness in the bounded-degree model requires $\Theta(\sqrt{n})$ queries (Goldreich & Ron 2002) due to the Birthday Paradox on random walks of length $\text{poly}(\log n / \epsilon)$. Show how applying Ambainis's quantum walk search on the Johnson graph $J(n, r)$ to detect collisions between random walks of length $L = \text{poly}(\log n / \epsilon)$ reduces the query complexity from $\tilde{O}(n^{1/2})$ to $\tilde{O}(n^{1/3})$ (Ambainis, Childs, Reichardt, Špalek, Zhang 2011).
  - **(c)** **Exponential Quantum Speedup for Periodicity & Simon's Property**: Contrast the polynomial quantum speedups in (a)–(b) with an exponential quantum property testing separation: let $\mathcal{P}_{\text{Simon}}$ be the property of functions $f: \{0, 1\}^n \to \{0, 1\}^n$ that are 2-to-1 with a hidden XOR period $s \in \{0, 1\}^n \setminus \{0^n\}$ ($f(x) = f(x \oplus s)$). Prove that testing $\mathcal{P}_{\text{Simon}}$ requires $\Omega(2^{n/2})$ classical queries by Birthday Paradox, whereas a modified Simon's quantum algorithm tests $\mathcal{P}_{\text{Simon}}$ in $O(n + 1/\epsilon)$ quantum queries.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
In part (b), checking whether two starting vertices $u, v \in V$ have colliding random walks of length $L$ with parity mismatch (indicating an odd cycle of length $\le 2L$) is an Element Distinctness / Collision problem over $V$ where each vertex evaluation costs $O(L)$ queries. Ambainis's quantum walk on $J(n, r)$ solves collision detection on a 2-to-1 or dense-collision relation in $O(n^{1/3})$ evaluations!
</details>

---
