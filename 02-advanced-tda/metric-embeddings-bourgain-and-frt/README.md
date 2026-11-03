# Metric Embeddings: Bourgain's Theorem and Fakcharoenphol–Rao–Talwar (FRT) Hierarchical Tree Embeddings

> **Stage 02 — Advanced Algorithm Design & Mathematical Paradigms (`02-advanced-tda/`)**  
> **Prerequisites**: [Probability & Concentration Inequalities (`00-prerequisites/probability-and-linear-algebra/`)](../../00-prerequisites/mathematical-foundations/README.md), [Approximation Algorithms (`01-core-tda/approximation-algorithms/`)](../../01-core-tda/approximation-algorithms/README.md), [Spectral Graph Theory (`03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md`)](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md).

---

## 1. Classical Paradigm Extended

In undergraduate algorithm design ([`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md)), metric spaces $(X, d)$ are treated on an ad-hoc, problem-by-problem basis. For instance:
- Metric TSP admits a 2-approximation via Minimum Spanning Trees (MST) and a $3/2$-approximation via Christofides–Serdyukov because triangle inequalities hold.
- Metric $k$-Center admits a 2-approximation via Gonzalez's furthest-point clustering.

However, complex metric spaces arising in practice—such as shortest-path metrics of graphs, phylogenetic trees, high-dimensional web documents, and flow networks—lack geometric structure. They cannot be directly queried using linear algebra, spatial search trees (kd-trees, quadtrees), or dynamic programming on trees.

**Metric Embedding Theory** transforms arbitrary, unstructured finite metric spaces $(X, d)$ into structured host spaces $(Y, d_Y)$ while distorting pairwise distances by at most a provable factor $D$:
1. **Normed Host Spaces (Bourgain's Theorem, 1985)**: Every $n$-point metric space embeds into Euclidean space $\ell_2$ (and $\ell_p$) with **$O(\log n)$ distortion**, enabling continuous optimization and convex programming.
2. **Dimension Reduction (Johnson & Lindenstrauss, 1984)**: Any $n$ points in high-dimensional Euclidean space $\mathbb{R}^D$ project down into only $k = O(\epsilon^{-2} \log n)$ dimensions while preserving all pairwise distances within $1 \pm \epsilon$.
3. **Probabilistic Tree Embeddings (Fakcharoenphol, Rao & Talwar — FRT, 2003 / 2004)**: While embedding into a *single* tree incurs worst-case $\Omega(n)$ distortion, any metric space embeds into a **probability distribution over tree metrics** (Hierarchically Separated Trees, HSTs) with **expected distortion $O(\log n)$**, allowing complex graph problems (Buy-at-Bulk, $k$-Median, $k$-Server) to be solved by dynamic programming on trees!

```mermaid
flowchart TD
    A["Arbitrary Finite Metric Space (X, d), |X| = n"] --> B["Bourgain's Theorem (1985)<br/>Embedding into l_2 with O(log n) Distortion"]
    A --> C["Fakcharoenphol-Rao-Talwar (FRT 2003)<br/>Probabilistic Embedding into 2-HST Trees with E[distortion] <= O(log n)"]
    B --> D["Johnson-Lindenstrauss (1984)<br/>Dimension Reduction to O(eps^{-2} log n) Dimensions"]
    C --> E["Solve Algorithmic Problem on Trees<br/>(Dynamic Programming, Greedy)"]
    D --> F["Fast Nearest Neighbors & Geometric Clustering"]
    G["Linial, London & Rabinovich (1995)<br/>Omega(log n) Lower Bound on Expanders into l_2 via Poincare"] --> B
    H["Gupta (2001) / Karp (1989)<br/>Omega(n) Lower Bound for Single Tree on C_n"] --> C
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 The Impossibility of Isometric Embeddings
Can every finite metric space $(X, d)$ be embedded into Euclidean space $\mathbb{R}^k$ without distortion ($D = 1$)?
- **No**: Consider the 4-point star metric $K_{1,3}$ with center $c$ and leaves $u, v, w$ at distance 1 from $c$ (and mutual distance 2). If $K_{1,3}$ embedded isometrically into $\mathbb{R}^2$, the triangle $u, v, w$ would have side lengths 2, and $c$ would be the midpoint of all three segments, which is geometrically impossible.
- More severely, the shortest-path metric of the $n$-cycle $C_n$ requires distortion $\Omega(n)$ to embed into any single spanning tree!

### 2.2 Forensic Audit Corrections: Expander Lower Bounds & Probability Blunders
1. **Audit Correction U19-1 (Expander Lower Bound Attributed to Linial–London–Rabinovich, Not Bourgain–Milman)**:
   - In the legacy corpus (`unidad_19_fundamentos` L46, L82), the $\Omega(\log n)$ distortion lower bound for embedding constant-degree expanders into $\ell_2$ was falsely attributed to the *"Teorema de Bourgain-Milman"* and invented *"particiones de Calabi-Yau discretas"*.
   - **Fact**: Calabi–Yau manifolds are complex Kähler manifolds in algebraic geometry and string theory with zero relation to discrete metric embeddings. The $\Omega(\log n)$ lower bound for expanders into $\ell_2$ was proven by **Linial, London & Rabinovich (*Combinatorica* 1995)** using discrete Poincaré inequalities.
2. **Audit Correction U19-2 (Mathematical Correction to Bourgain's Lemma Proof)**:
   - In legacy `unidad_19_guia` Ex. 9, the probability that an independent random set $A$ of density $p_j = 2^{-j}$ misses the inner ball $B(x, r_{j-1})$ of size $\ge 2^{j-1}$ was written as $(1 - 2^{-j})^{n - 2^{j-1}} \approx e^{-n 2^{-j}}$.
   - **Fatal Probability Flaw**: For small $j$ (e.g., $j=1$), the exponent $n - 2^{j-1} \approx n$ drives the probability to $e^{-n/2} \to 0$ exponentially fast in $n$, completely destroying the proof!
   - **Rigorous Proof**: The correct exponent is the size of the inner ball $|B(x, r_{j-1})| \le 2^j$, so $(1 - 2^{-j})^{|B(x, r_{j-1})|} \ge (1 - 2^{-j})^{2^j} \ge 1/4$ is a strictly positive constant independent of $n$!
3. **Audit Correction U01-4 (Single-Tree Distortion on $C_n$ vs Hypercube $Q_d$)**:
   - The legacy corpus (`unidad_01_guia` Ex. 17) claimed the hypercube $Q_d$ ($n = 2^d$) has single-tree distortion $\Omega(n / \log n)$.
   - **Fact**: The diameter of $Q_d$ is $\log_2 n$, so any BFS tree has distortion at most $2 \log_2 n - 1 = O(\log n)$! The $\Omega(n)$ single-tree distortion lower bound applies to the **cycle $C_n$** (Karp 1989; Gupta 2001), not the hypercube.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Metric Spaces and Bi-Lipschitz Distortion

**Definition 3.1 (Metric Space).** A metric space is a pair $(X, d)$ where $X$ is a set and $d: X \times X \to \mathbb{R}_{\ge 0}$ satisfies:
1. $d(x, y) = 0 \iff x = y$ (identity of indiscernibles).
2. $d(x, y) = d(y, x)$ (symmetry).
3. $d(x, z) \le d(x, y) + d(y, z)$ (triangle inequality).

**Definition 3.2 (Bi-Lipschitz Embedding and Distortion).** Let $(X, d)$ and $(Y, d_Y)$ be metric spaces. A mapping $f: X \to Y$ is an embedding with **distortion $D$** if there exists a scaling factor $\alpha > 0$ such that for all $x, y \in X$:
$$\alpha \cdot d(x, y) \le d_Y(f(x), f(y)) \le D \cdot \alpha \cdot d(x, y)$$
Equivalently, setting $\alpha = 1$ (non-contracting embedding):
$$d(x, y) \le d_Y(f(x), f(y)) \le D \cdot d(x, y)$$
The distortion is the product of Lipschitz constants: $D(f) = \|f\|_{\text{Lip}} \cdot \|f^{-1}\|_{\text{Lip}}$.

### 3.2 Hierarchically Separated Trees (HST)

**Definition 3.3 ($k$-HST — Bartal 1996).** For $k \ge 1$, a **$k$-Hierarchically Separated Tree ($k$-HST)** is a rooted tree $T$ where:
1. All leaves of $T$ are at the same depth and correspond to the points of $X$.
2. For any node $u$ at depth $i$, the edge connecting $u$ to any of its children has weight $k^{-i}$ (or $k^{h - i}$, decreasing geometrically by factor $k$ down the tree).
The distance $d_T(x, y)$ between two leaves is the shortest path distance in $T$, which equals $2 \sum_{j=i}^h k^{h - j} \approx \frac{2k}{k - 1} k^{h - i}$, where $i$ is the depth of their lowest common ancestor (LCA).

**Definition 3.4 (Probabilistic Tree Embedding).** A finite metric space $(X, d)$ embeds **probabilistically into tree metrics with distortion $D$** if there exists a probability distribution $\mathcal{D}$ over tree metrics $\{d_T\}$ supported on $X$ such that:
1. **Non-contraction (Dominance)**: For every tree $T \in \text{supp}(\mathcal{D})$ and all $u, v \in X$:
   $$d_T(u, v) \ge d(u, v)$$
2. **Expected Stretch**: For all $u, v \in X$:
   $$\mathbb{E}_{T \sim \mathcal{D}}[d_T(u, v)] \le D \cdot d(u, v)$$

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Bourgain's Theorem (Embedding into $\ell_2$ in $O(\log n)$ Distortion)

**Theorem 4.1 (Bourgain, 1985).** *Every $n$-point metric space $(X, d)$ embeds into Euclidean space $\ell_2^k$ (with $k = O(\log^2 n)$) with distortion at most $O(\log n)$.*

*Rigorous Proof with Corrected Probability Lemma (Audit U19-2).*
1. **The Fréchet Coordinate Construction**:
   Let $K = \lceil \log_2 n \rceil$. For each scale $j \in \{1, 2, \dots, K\}$ and each repetition $t \in \{1, \dots, M\}$ where $M = c \log n$:
   - Construct random set $S_{j, t} \subset X$ by including each point $x \in X$ independently with probability:
     $$p_j = 2^{-j}$$
   - Define coordinate $f_{j, t}(x) = d(x, S_{j, t}) = \min_{s \in S_{j, t}} d(x, s)$.
   - The full embedding $f: X \to \mathbb{R}^{K \cdot M}$ is given by $f(x) = \frac{1}{\sqrt{K M}} (f_{j, t}(x))_{j, t}$.

2. **Expansion Bound ($\|f(x) - f(y)\|_2 \le d(x, y)$)**:
   For any subset $S \subseteq X$ and points $x, y \in X$, by the triangle inequality:
   $$|d(x, S) - d(y, S)| \le d(x, y)$$
   Squaring and summing across all $K \cdot M$ coordinates:
   $$\|f(x) - f(y)\|_2^2 = \frac{1}{K M} \sum_{j=1}^K \sum_{t=1}^M |d(x, S_{j, t}) - d(y, S_{j, t})|^2 \le \frac{1}{K M} \sum_{j=1}^K \sum_{t=1}^M d(x, y)^2 = d(x, y)^2$$
   Taking square roots: $\|f(x) - f(y)\|_2 \le d(x, y)$. The embedding is non-expanding ($\|f\|_{\text{Lip}} \le 1$).

3. **Contraction Bound ($\|f(x) - f(y)\|_2 \ge \Omega(\frac{1}{\log n}) d(x, y)$)**:
   Fix an arbitrary pair $x \ne y$ with distance $\rho = d(x, y)$.
   For $j = 0, 1, \dots, K$, define radii $r_j$ as the smallest radius such that:
   $$|B(x, r_j)| \ge 2^j \quad \text{and} \quad |B(y, r_j)| \ge 2^j$$
   Let $\hat{j}$ be the smallest index where $r_{\hat{j}} \ge \rho / 4$.
   For each $j \in \{1, \dots, \hat{j}\}$:
   - Without loss of generality, let $|B(x, r_{j-1})| < 2^j$.
   - Consider the open inner ball $B_{\text{in}} = B(x, r_{j-1})$ and closed outer ball $B_{\text{out}} = B(y, r_j)$.
   - Notice that if random subset $S$ intersects $B_{\text{out}}$ but does **not** intersect $B_{\text{in}}$, then:
     $$d(x, S) \ge r_{j-1} \quad \text{and} \quad d(y, S) \le r_j \implies |d(x, S) - d(y, S)| \ge r_j - r_{j-1}$$

4. **Audit U19-2 Correct Probability Evaluation**:
   What is the probability that $S$ hits $B_{\text{out}}$ and misses $B_{\text{in}}$?
   - Probability of missing $B_{\text{in}}$: Since $|B_{\text{in}}| < 2^j$ and each element is included with probability $p_j = 2^{-j}$:
     $$\Pr[S \cap B_{\text{in}} = \emptyset] = (1 - 2^{-j})^{|B_{\text{in}}|} \ge (1 - 2^{-j})^{2^j} \ge \frac{1}{4}$$
     *(Legacy error had $(1 - 2^{-j})^{n - 2^{j-1}} \to 0$; here the exponent is bounded by $2^j$, ensuring a constant lower bound $\ge 1/4$!)*
   - Probability of hitting $B_{\text{out}}$: Since $|B_{\text{out}}| \ge 2^j$:
     $$\Pr[S \cap B_{\text{out}} \ne \emptyset] = 1 - (1 - 2^{-j})^{|B_{\text{out}}|} \ge 1 - (1 - 2^{-j})^{2^j} \ge 1 - e^{-1} \approx 0.632$$
   - Since $B_{\text{in}} \cap B_{\text{out}} = \emptyset$ (for $r_j \le \rho / 4$), these two events depend on disjoint vertex sets and are **strictly independent**:
     $$\Pr[S \cap B_{\text{in}} = \emptyset \text{ and } S \cap B_{\text{out}} \ne \emptyset] \ge \frac{1}{4} \left(1 - \frac{1}{e}\right) > 0.158 = \Theta(1)$$
   - Repeating across $M = c \log n$ independent samples, with high probability at least a constant fraction of coordinates achieve separation $|d(x, S) - d(y, S)| \ge r_j - r_{j-1}$.
   - Summing across scales $j = 1, \dots, \hat{j}$ yields a telescoping sum $\sum_{j=1}^{\hat{j}} (r_j - r_{j-1}) = r_{\hat{j}} - r_0 \ge \frac{\rho}{4} - 0 = \frac{d(x, y)}{4}$.
   - Applying Cauchy–Schwarz across $K = O(\log n)$ scales:
     $$\|f(x) - f(y)\|_2 \ge \frac{1}{\sqrt{K}} \frac{d(x, y)}{4} = \Omega\left(\frac{1}{\log n}\right) d(x, y)$$
   - Therefore, the distortion is $\frac{\|f\|_{\text{Lip}}}{\|f^{-1}\|_{\text{Lip}}} \le \frac{1}{\Omega(1 / \log n)} = O(\log n)$. $\blacksquare$

### 4.2 Fakcharoenphol–Rao–Talwar (FRT) Probabilistic Tree Embedding

**Theorem 4.2 (Fakcharoenphol, Rao & Talwar, *STOC* 2003 / *JCSS* 2004).** *Every $n$-point metric space $(X, d)$ embeds probabilistically into 2-HSTs with expected distortion at most:*
$$\mathbb{E}[d_T(u, v)] \le O(\log n) d(u, v)$$

*The FRT Hierarchical Partitioning Algorithm*:
1. Choose a random permutation $\pi$ of $X$ uniformly from $S_n$.
2. Choose a random dilation factor $\beta \in [1, 2]$ uniformly at random.
3. For scale $i = \delta, \delta - 1, \dots, 0$ (where $\Delta = 2^\delta$ is the metric diameter):
   - Set cluster radius $R_i = \beta \cdot 2^{i-1}$.
   - Assign each vertex $u$ to the cluster of the first center $\pi(v)$ in the permutation that satisfies $d(u, \pi(v)) \le R_i$.
4. Recursively build the 2-HST tree $T$: vertices separated at scale $i$ are assigned LCA distance $2^{i+1}$.

*Proof Intuition for $O(\log n)$ Expected Stretch*:
- A pair of vertices $u, v$ at distance $d(u, v)$ is separated at scale $i$ if some center $w$ cuts between them: $d(u, w) \le R_i < d(v, w)$ (or vice versa).
- This requires $R_i \in [d(u, w) - d(u, v), d(u, w)]$, an interval of length $d(u, v)$.
- Because $\beta \cdot 2^{i-1}$ is uniformly distributed over an interval of length $2^{i-1}$, the probability that a specific center $w$ cuts $\{u, v\}$ is at most $\frac{d(u, v)}{2^{i-1}}$.
- Summing over all centers ordered by distance from $\{u, v\}$ creates a harmonic sum $\sum_{k=1}^n \frac{1}{k} = H_n = O(\log n)$.
- Multiplying the separation probability by tree edge cost $2^{i+1}$ cancels the $2^{i-1}$ factor, leaving:
  $$\mathbb{E}[d_T(u, v)] \le \sum_{i} 2^{i+1} \cdot \Pr[\text{separated at scale } i] \le O(\log n) d(u, v) \blacksquare$$

### 4.3 Linial–London–Rabinovich (1995) Lower Bound for Expanders into $\ell_2$

**Theorem 4.3 (Linial, London & Rabinovich, 1995).** *Any embedding of a constant-degree expander graph $G$ into Euclidean space $\ell_2$ requires distortion:*
$$D \ge \Omega(\log n)$$

*Proof via Discrete Poincaré Inequality (Audit U19-1).*
- Let $G = (V, E)$ be a $d$-regular expander with spectral gap $\lambda_2 \ge \gamma > 0$, diameter $\Delta = \Theta(\log n)$, and average shortest-path distance $\bar{d} = \Theta(\log n)$.
- For any embedding $f: V \to \ell_2$:
  $$\sum_{(u,v) \in E} \|f(u) - f(v)\|_2^2 \ge \frac{\gamma}{n} \sum_{u, v \in V} \|f(u) - f(v)\|_2^2$$
- If the embedding is non-contracting ($\|f(u) - f(v)\|_2 \ge d_G(u, v)$):
  $$\sum_{u, v \in V} \|f(u) - f(v)\|_2^2 \ge \sum_{u, v} d_G(u, v)^2 \ge n^2 \bar{d}^2 = \Theta(n^2 \log^2 n)$$
  Thus the RHS is at least $\frac{\gamma}{n} \Theta(n^2 \log^2 n) = \Theta(n \log^2 n)$.
- On the other hand, the LHS sums over the $m = \frac{d n}{2}$ edges of $G$. For each edge $(u,v) \in E$, $d_G(u, v) = 1$. If the embedding has distortion $D$, then $\|f(u) - f(v)\|_2 \le D \cdot 1 = D$.
  $$\sum_{(u,v) \in E} \|f(u) - f(v)\|_2^2 \le m \cdot D^2 = \frac{d n}{2} D^2$$
- Combining LHS and RHS:
  $$\frac{d n}{2} D^2 \ge \Theta(n \log^2 n) \implies D^2 \ge \Omega(\log^2 n) \implies D \ge \Omega(\log n) \blacksquare$$

---

## 5. Assumptions Required

1. **Metric Space Axioms**: Input distance matrix $D$ must satisfy non-negativity, symmetry, and triangle inequalities.
2. **Independence in Bourgain Sampling**: Subsets $S_{j, t}$ must be sampled with independent Bernoulli trials.
3. **Random Dilation $\beta$**: In FRT, choosing $\beta \in [1, 2]$ uniformly at random is mandatory to avoid deterministic cutting boundaries.

---

## 6. Complexity Guarantees

| Algorithm / Embedding | Host Space | Distortion Guarantee | Target Dimension / Size |
| :--- | :--- | :--- | :--- |
| **Bourgain's Embedding** | $\ell_2$ / $\ell_p$ | **$O(\log n)$** (Tight) | $O(\log^2 n)$ dimensions |
| **Matoušek's Embedding** | $\ell_p$ ($p \ge 1$) | **$O(\frac{\log n}{p})$** | $O(\log^2 n)$ dimensions |
| **FRT Tree Embedding** | Distribution over 2-HSTs | **$O(\log n)$** expected (Tight) | Support over trees |
| **Johnson–Lindenstrauss** | $\ell_2$ | **$1 \pm \epsilon$** | $O(\epsilon^{-2} \log n)$ dimensions |
| **Gupta Single Tree** | Single Spanning Tree | $\Omega(n)$ on $C_n$ | $n - 1$ edges |

---

## 7. Limitations

1. **Expander Bottleneck for $\ell_2$**: No embedding of expanders into $\ell_2$ can achieve $o(\log n)$ distortion (LLR 1995).
2. **Single-Tree Impossibility**: Any algorithm that forces embedding into a single tree loses a factor of $\Omega(n)$ on cycles.
3. **Polynomial Dimension for Bourgain**: Bourgain's embedding produces $O(\log^2 n)$ dimensions, requiring subsequent JL projection to reduce to $O(\log n)$.

---

## 8. Known Lower Bounds

1. **Bourgain Tightness on Expanders (LLR 1995)**:
   Constant-degree expanders require $\Omega(\log n)$ distortion to embed into $\ell_2$, proving Bourgain's theorem is asymptotically tight.
2. **Cycle Single-Tree Lower Bound (Karp 1989; Gupta 2001)**:
   Embedding the cycle $C_n$ into any single tree requires $\Omega(n)$ distortion.
3. **Johnson–Lindenstrauss Optimality (Larsen & Nelson, *FOCS* 2017)**:
   Any linear or non-linear mapping preserving pairwise distances within $1 \pm \epsilon$ requires target dimension $k = \Omega(\epsilon^{-2} \log n)$.

---

## 9. Connections with Other Techniques

- **Approximation Algorithms ([`01-core-tda/approximation-algorithms/`](../../01-core-tda/approximation-algorithms/README.md))**: Buy-at-Bulk network design and $k$-Median use FRT tree embeddings to reduce graph optimization to trees in $O(\log n)$ approximation.
- **Convex Hierarchies & SDP ([`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../convex-hierarchies-sdp-and-sos/README.md))**: Arora–Rao–Vazirani (ARV 2004) embeds negative-type metrics ($\ell_2^2$) into $\ell_2$ with $O(\sqrt{\log n})$ distortion for Sparsest Cut.
- **Online Algorithms ([`02-advanced-tda/online-and-learning-augmented-algorithms/`](../online-and-learning-augmented-algorithms/README.md))**: The $O(\log^2 k)$ randomized $k$-server algorithm uses FRT to embed the metric into HSTs before running mirror descent.

---

## 10. Current Active Research Directions

1. **Terminal Embeddings**: Embedding metric spaces where distances to a designated subset of $k$ terminals are preserved with $1 \pm \epsilon$ distortion in target dimension depending only on $k$.
2. **Fast Johnson–Lindenstrauss Transforms (FJLT)**: Using subsampled randomized Hadamard and Fourier matrices to project in $O(d \log d + k)$ time.
3. **Nearly-Linear Time FRT Implementations**: Constructing FRT tree embeddings in $\tilde{O}(m)$ time using low-stretch trees.

---

## 11. Explicit Mastery Checklist

Before proceeding, ensure you can:
- [ ] Define bi-Lipschitz distortion, expansion, and contraction for metric embeddings.
- [ ] Write the Fréchet coordinate construction for Bourgain's theorem and prove the $O(1)$ Lipschitz upper bound.
- [ ] Formulate Bourgain's lemma with the correct independent sampling probability bound $(1 - 2^{-j})^{|B_{\text{in}}|} \ge 1/4$ (Audit U19-2).
- [ ] Prove the Linial–London–Rabinovich $\Omega(\log n)$ lower bound for expanders into $\ell_2$ using the discrete Poincaré inequality (Audit U19-1).
- [ ] Explain why the cycle $C_n$ requires $\Omega(n)$ distortion to embed into a single tree while the hypercube $Q_d$ has single-tree distortion $O(\log n)$ (Audit U01-4).
- [ ] Describe the FRT random partition algorithm with dilation $\beta \in [1, 2]$ and prove the harmonic sum $O(\log n)$ expected stretch.
- [ ] State the Johnson–Lindenstrauss lemma and the Larsen–Nelson (2017) matching lower bound.

---

## 12. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Single Tree Distortion on $C_4$)
**Statement**: Consider the cycle $C_4 = (v_1, v_2, v_3, v_4)$ with unit edge weights. Compute the distortion of embedding $C_4$ into its spanning tree $T = C_4 \setminus \{(v_1, v_4)\}$.

<details>
<summary>Complete Solution & Proof</summary>

- For edges $(v_1, v_2), (v_2, v_3), (v_3, v_4)$, tree distance is $1$, true distance is $1$, ratio $= 1$.
- For diagonal pairs $(v_1, v_3)$ and $(v_2, v_4)$, tree distance is $2$, true distance is $2$, ratio $= 1$.
- For edge $(v_1, v_4)$, true distance $d(v_1, v_4) = 1$, but tree distance $d_T(v_1, v_4) = 3$ (along the path $v_1 - v_2 - v_3 - v_4$).
- The stretch is $3 / 1 = 3$.
Since all tree distances are non-contracting ($d_T \ge d$), the distortion is $\max_{x \ne y} \frac{d_T(x, y)}{d(x, y)} = 3 = n - 1$. $\blacksquare$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Bourgain Coordinate Expansion Bound)
**Statement**: Prove that for any subset $S \subseteq X$, the function $f_S(x) = d(x, S)$ is 1-Lipschitz on $(X, d)$.

<details>
<summary>Complete Solution & Proof</summary>

For any $x, y \in X$ and any $s \in S$:
$$d(x, s) \le d(x, y) + d(y, s)$$
Taking the infimum over all $s \in S$ on both sides:
$$\inf_{s \in S} d(x, s) \le d(x, y) + \inf_{s \in S} d(y, s) \implies d(x, S) - d(y, S) \le d(x, y)$$
By symmetry between $x$ and $y$:
$$d(y, S) - d(x, S) \le d(y, x) = d(x, y)$$
Combining both inequalities:
$$|d(x, S) - d(y, S)| \le d(x, y)$$
Thus $f_S$ is 1-Lipschitz. $\blacksquare$

</details>

---

### Exercise 3 (Level 2 — Intermediate: BFS Tree Distortion on Hypercube $Q_d$)
**Statement**: In legacy Unit 01 (Ex. 17), it was claimed that the hypercube $Q_d$ ($n = 2^d$) has single-tree distortion $\Omega(n / \log n)$. Prove that any BFS spanning tree of $Q_d$ achieves distortion at most $2 \log_2 n - 1 = O(\log n)$, refuting the legacy claim.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Graph Diameter of $Q_d$**:
The $d$-dimensional hypercube has $n = 2^d$ vertices, and the maximum distance between any two vertices is the diameter $\Delta = d = \log_2 n$.

**Step 2: BFS Tree Distortion Bound**:
Let $T$ be a BFS tree rooted at arbitrary vertex $r \in Q_d$.
The height of $T$ is at most $\Delta = \log_2 n$.
For any two vertices $u, v \in Q_d$, their tree distance is bounded by the path through the root $r$:
$$d_T(u, v) \le d_T(r, u) + d_T(r, v) \le 2 \Delta = 2 \log_2 n$$
For adjacent vertices $u \sim v$ with $d(u, v) = 1$:
If $u$ and $v$ are at the same BFS level $k$, $d_T(u, v) \le 2k \le 2d$.
If $u$ and $v$ are at adjacent BFS levels $k$ and $k+1$, $d_T(u, v) \le 2k + 1 \le 2d - 1$.
The maximum stretch for any adjacent pair is $2d - 1 = 2 \log_2 n - 1$.
Since $T$ is a subgraph of $Q_d$, $d_T(x, y) \ge d(x, y)$ for all pairs.
Thus the distortion is at most $2 \log_2 n - 1 = O(\log n) \ll \Omega(n / \log n)$. $\blacksquare$

</details>

---

### Exercise 4 (Level 2 — Intermediate: Johnson–Lindenstrauss Target Dimension)
**Statement**: For $n = 10^6$ points and distortion parameter $\epsilon = 0.1$, compute the target dimension $k$ guaranteed by the Johnson–Lindenstrauss lemma using constant $C = 8$.

<details>
<summary>Complete Solution & Proof</summary>

The Johnson–Lindenstrauss target dimension is:
$$k = \frac{8 \ln n}{\epsilon^2}$$
Substituting $n = 10^6$ ($\ln(10^6) = 6 \ln 10 \approx 13.8155$) and $\epsilon = 0.1$ ($\epsilon^2 = 0.01$):
$$k = \frac{8 \times 13.8155}{0.01} = \frac{110.524}{0.01} \approx 11,053$$
Points in an arbitrarily high dimension $\mathbb{R}^{10^9}$ can be compressed to $\mathbb{R}^{11,053}$ with at most $10\%$ pairwise distance error. $\blacksquare$

</details>

---

### Exercise 5 (Level 3 — Advanced: Bourgain's Lemma Independent Probabilities)
**Statement**: Let $A$ be a random subset formed by picking each $v \in V$ independently with probability $p = 2^{-j}$. Prove that for disjoint sets $B_1, B_2$ with $|B_1| \le 2^j$ and $|B_2| \ge 2^j$:
$$\Pr[A \cap B_1 = \emptyset \text{ and } A \cap B_2 \ne \emptyset] \ge \frac{1 - e^{-1}}{4}$$

<details>
<summary>Complete Solution & Proof</summary>

Since $B_1 \cap B_2 = \emptyset$, the events $E_1 = \{A \cap B_1 = \emptyset\}$ and $E_2 = \{A \cap B_2 \ne \emptyset\}$ depend on completely disjoint sets of independent Bernoulli trials. Therefore:
$$\Pr[E_1 \cap E_2] = \Pr[E_1] \cdot \Pr[E_2]$$
1. **Bound on $\Pr[E_1]$**:
   $$\Pr[A \cap B_1 = \emptyset] = (1 - 2^{-j})^{|B_1|} \ge (1 - 2^{-j})^{2^j}$$
   Using the inequality $(1 - 1/x)^x \ge 1/4$ for all $x \ge 2$, with $x = 2^j \ge 2$:
   $$\Pr[E_1] \ge \frac{1}{4}$$
2. **Bound on $\Pr[E_2]$**:
   $$\Pr[A \cap B_2 \ne \emptyset] = 1 - (1 - 2^{-j})^{|B_2|} \ge 1 - (1 - 2^{-j})^{2^j}$$
   Using $(1 - 1/x)^x \le e^{-1}$:
   $$\Pr[E_2] \ge 1 - e^{-1} \approx 0.6321$$
3. **Joint Probability**:
   $$\Pr[E_1 \cap E_2] \ge \frac{1}{4} (1 - e^{-1}) \approx 0.158 > 0$$
   This strictly proves that the joint probability is bounded below by a constant independent of $n$. $\blacksquare$

</details>

---

### Exercise 6 (Level 3 — Advanced: Single Tree Lower Bound for $C_n$)
**Statement**: Prove that embedding the unweighted cycle $C_n$ into any single spanning tree incurs distortion at least $\frac{n - 1}{2} = \Omega(n)$.

<details>
<summary>Complete Solution & Proof</summary>

Let $T$ be any spanning tree of $C_n$.
Since $C_n$ has $n$ edges and any spanning tree of $C_n$ has $n - 1$ edges, $T$ is obtained by deleting exactly one edge $e^* = (u, v)$ from $C_n$.
- In $C_n$, $d(u, v) = 1$.
- In $T$, the only path between $u$ and $v$ is the remaining path of length $n - 1$ traversing all other vertices.
- Thus $d_T(u, v) = n - 1$.
The distortion of $T$ on the pair $(u, v)$ is:
$$\frac{d_T(u, v)}{d(u, v)} = \frac{n - 1}{1} = n - 1 = \Omega(n)$$
Since this holds for every spanning tree (and Steiner trees can improve this by at most a factor of 2), single-tree embedding of $C_n$ requires $\Omega(n)$ distortion. $\blacksquare$

</details>

---

### Exercise 7 (Level 4 — Research Frontier: LLR Expander Lower Bound Derivation)
**Statement**: Provide the complete proof of the Linial–London–Rabinovich (1995) $\Omega(\log n)$ lower bound for embedding a 3-regular Ramanujan graph into $\ell_2$.

<details>
<summary>Complete Solution & Proof</summary>

Let $G = (V, E)$ be an $n$-vertex 3-regular Ramanujan graph.
By Alon–Boppana, the second eigenvalue of the adjacency matrix satisfies $\mu_2 \le 2\sqrt{2} < 3$.
The normalized Laplacian spectral gap is $\lambda_2 = 1 - \mu_2 / 3 \ge 1 - 2\sqrt{2}/3 = \gamma > 0$.
By Moore's bound, the diameter of $G$ is $\Delta \ge \log_2 n$, and at least $n/2$ pairs of vertices have distance $d(u, v) \ge \frac{1}{2} \log_2 n$.
Thus:
$$\sum_{u < v} d(u, v)^2 \ge \frac{n^2}{4} \left(\frac{1}{2} \log_2 n\right)^2 = \frac{n^2 \log_2^2 n}{16}$$
Let $f: V \to \ell_2$ be a non-contracting embedding ($d(u, v) \le \|f(u) - f(v)\|_2$).
Applying the discrete Poincaré inequality:
$$\sum_{(u,v) \in E} \|f(u) - f(v)\|_2^2 \ge \frac{\lambda_2}{n} \sum_{u < v} \|f(u) - f(v)\|_2^2 \ge \frac{\gamma}{n} \frac{n^2 \log_2^2 n}{16} = \frac{\gamma n \log_2^2 n}{16}$$
If $f$ has distortion $D$, then for every edge $(u,v) \in E$ (where $d(u, v) = 1$), $\|f(u) - f(v)\|_2 \le D$.
Since $|E| = \frac{3n}{2}$:
$$\sum_{(u,v) \in E} \|f(u) - f(v)\|_2^2 \le \frac{3n}{2} D^2$$
Combining the inequalities:
$$\frac{3n}{2} D^2 \ge \frac{\gamma n \log_2^2 n}{16} \implies D^2 \ge \frac{\gamma}{24} \log_2^2 n \implies D \ge \sqrt{\frac{\gamma}{24}} \log_2 n = \Omega(\log n) \blacksquare$$

</details>

---

### Exercise 8 (Level 5 — Grand Challenge: Matoušek's Distortion Bound for $\ell_p$)
**Statement**: State Matoušek's (1997) generalization of Bourgain's theorem for $\ell_p$ spaces ($p \ge 1$) and explain why the distortion scales as $O(\frac{\log n}{p})$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Matoušek's Theorem (Israel J. Math. 1997)**:
For every $p \in [1, \infty)$ and every $n$-point metric space $(X, d)$, there exists an embedding into $\ell_p$ with distortion at most:
$$D = O\left( \frac{\log n}{p} \right)$$

**Step 2: Exponent Scaling in $\ell_p$**:
In Bourgain's proof, each coordinate difference is $|d(x, S) - d(y, S)|$.
In $\ell_p$, the distance is computed as $\|f(x) - f(y)\|_p = \left( \sum |f_i(x) - f_i(y)|^p \right)^{1/p}$.
When summing over $K = O(\log n)$ scales, the $\ell_p$ norm concentrates mass on the scale with maximum separation.
The normalization factor across $K$ scales is $K^{-1/p} = (\log n)^{-1/p}$.
Taking the $p$-th root reduces the denominator penalty from $\sqrt{\log n}$ (in $\ell_2$, where $p=2$) to $(\log n)^{1/p}$.
As $p \to \infty$ ($\ell_\infty$), the distortion drops to $O(1)$! Indeed, Fréchet's embedding $x \mapsto (d(x, v))_{v \in X}$ is an isometric embedding ($D = 1$) into $\ell_\infty^n$.
The factor $1/p$ smoothly interpolates between $O(\log n)$ at $p=1, 2$ and $O(1)$ at $p = \Omega(\log n)$. $\blacksquare$

</details>
