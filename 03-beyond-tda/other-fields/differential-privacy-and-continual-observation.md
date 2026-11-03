# Differential Privacy, Continual Observation, and Robust Statistical Mechanisms

## 1. Foundational Overview & Connection to Theory of Algorithms

Classical computer science assumes that input datasets $D \in \mathcal{X}^n$ are either public or completely sealed within trusted enclaves. However, when algorithms operate on sensitive personal records—such as medical databases, census registries, or personal location trajectories—the output of an algorithm (even seemingly aggregate statistics like means or machine learning models) can be inverted by adversaries wielding auxiliary information to reconstruct individual records.

**Differential Privacy (DP)** (Dwork, McSherry, Nissim & Smith, 2006) provides a mathematically rigorous, information-theoretic foundation for private computation. Rather than relying on syntactic anonymization (such as $k$-anonymity, which is easily defeated by linkage attacks), differential privacy bounds the maximum information leakage induced by any single individual's presence or absence in the dataset.

Within the Theory of Algorithms, differential privacy is intimately connected to:
1. **Algorithmic Stability & Generalization**: A differentially private algorithm cannot overfit to any individual training point, automatically guaranteeing statistical generalization and preventing false discovery in adaptive data analysis (Dwork et al., *Science* 2015).
2. **Sublinear Streaming & Continual Observation**: Answering a continuous stream of $T$ queries without privacy degradation requires tree-based dyadic aggregation (Dwork, Naor, Pitassi & Rothblum, *FOCS* 2010; Chan, Shi & Song, *SODA* 2010) to bypass naive $O(T)$ composition penalties.
3. **Smooth Sensitivity & Convex Relaxations**: For functions with wildly varying local sensitivities (such as graph triangle counting or covariance estimation), private mechanisms deploy convex projections and smooth sensitivity (Nissim, Raskhodnikova & Smith, *STOC* 2007; Kasiviswanathan et al., *TCC* 2013).

```mermaid
flowchart TD
    A["Sensitive Dataset D in X^n"] --> B["Global Sensitivity Delta_p f = max_{D ~ D'} ||f(D) - f(D')||_p"]
    B --> C["Laplace Mechanism<br/>M(D) = f(D) + Lap(Delta_1 / eps)<br/>Pure eps-DP"]
    B --> D["Gaussian Mechanism<br/>M(D) = f(D) + N(0, sigma^2 I)<br/>Approximate (eps, delta)-DP"]
    C --> E["Basic & Advanced Composition<br/>Dwork, Rothblum & Vadhan (2010)"]
    D --> F["Continual Observation Binary Tree<br/>O(log^{1.5} T) Cumulative Noise vs O(T)"]
    G["High-Sensitivity Functions (Graphs, Covariance)"] --> H["Smooth Sensitivity & Lipschitz Projections<br/>Nissim et al. (2007), Kasiviswanathan et al. (2013)"]
    G --> I["Analyze Gauss Covariance Mechanism<br/>Dwork et al. (STOC 2014)"]
```

---

## 2. Mathematical Foundations & Formal Definitions

### 2.1 Pure and Approximate Differential Privacy

Let $\mathcal{X}$ denote the universe of individual data records. A dataset is an element $D \in \mathcal{X}^n$ (or a histogram in $\mathbb{N}^{|\mathcal{X}|}$).
Two datasets $D, D'$ are **neighboring** (denoted $D \sim D'$) if they differ in at most one individual's record: $|D \triangle D'| = 1$ (unbounded DP) or $D'$ is obtained by replacing one element of $D$ (bounded DP).

**Definition 2.1 (Pure $\epsilon$-Differential Privacy — Dwork et al., 2006).** A randomized algorithm $\mathcal{M}: \mathcal{X}^* \to \mathcal{Y}$ is **$\epsilon$-differentially private** ($\epsilon$-DP) if for all neighboring datasets $D \sim D'$ and all measurable subsets of outcomes $S \subseteq \mathcal{Y}$:
$$\Pr[\mathcal{M}(D) \in S] \le e^\epsilon \Pr[\mathcal{M}(D') \in S]$$

**Definition 2.2 (Approximate $(\epsilon, \delta)$-Differential Privacy).** A randomized algorithm $\mathcal{M}$ is **$(\epsilon, \delta)$-differentially private** if for all $D \sim D'$ and all $S \subseteq \mathcal{Y}$:
$$\Pr[\mathcal{M}(D) \in S] \le e^\epsilon \Pr[\mathcal{M}(D') \in S] + \delta$$
Here $\epsilon$ governs the multiplicative privacy loss, while $\delta$ represents a failure probability (typically $\delta \ll 1/n$).

### 2.2 Global Sensitivity and Fundamental Mechanisms

**Definition 2.3 (Global Sensitivity).** For a deterministic query function $f: \mathcal{X}^* \to \mathbb{R}^d$, its **global $\ell_p$-sensitivity** is:
$$\Delta_p f = \max_{D \sim D'} \|f(D) - f(D')\|_p$$

**Theorem 2.4 (The Laplace Mechanism — Pure $\epsilon$-DP).** *For any query $f: \mathcal{X}^* \to \mathbb{R}^d$, adding independent noise drawn from the zero-mean Laplace distribution with scale $b = \Delta_1 f / \epsilon$:*
$$\mathcal{M}(D) = f(D) + (Y_1, \dots, Y_d), \qquad Y_i \sim \text{Lap}\left( \frac{\Delta_1 f}{\epsilon} \right)$$
*satisfies pure $\epsilon$-differential privacy.*

*Proof.* The probability density function of $Y \sim \text{Lap}(b)$ is $p(y) = \frac{1}{2b} e^{-|y|/b}$. For any outcome $z \in \mathbb{R}^d$ and neighboring $D \sim D'$:
$$\frac{p_{\mathcal{M}(D)}(z)}{p_{\mathcal{M}(D')}(z)} = \prod_{i=1}^d \frac{\exp\left( -\frac{|z_i - f(D)_i|}{b} \right)}{\exp\left( -\frac{|z_i - f(D')_i|}{b} \right)} = \exp\left( \frac{1}{b} \sum_{i=1}^d \big( |z_i - f(D')_i| - |z_i - f(D)_i| \big) \right)$$
By the reverse triangle inequality, $|z_i - f(D')_i| - |z_i - f(D)_i| \le |f(D)_i - f(D')_i|$. Therefore:
$$\sum_{i=1}^d \big( |z_i - f(D')_i| - |z_i - f(D)_i| \big) \le \|f(D) - f(D')\|_1 \le \Delta_1 f$$
Substituting $b = \Delta_1 f / \epsilon$:
$$\frac{p_{\mathcal{M}(D)}(z)}{p_{\mathcal{M}(D')}(z)} \le \exp\left( \frac{\Delta_1 f}{\Delta_1 f / \epsilon} \right) = e^\epsilon \blacksquare$$

**Theorem 2.5 (The Gaussian Mechanism — $(\epsilon, \delta)$-DP).** *For any query $f: \mathcal{X}^* \to \mathbb{R}^d$ and $\epsilon \in (0, 1), \delta > 0$, adding Gaussian noise:*
$$\mathcal{M}(D) = f(D) + \mathcal{N}(0, \sigma^2 I_d), \qquad \sigma = \frac{\Delta_2 f}{\epsilon} \sqrt{2 \ln(1.25 / \delta)}$$
*satisfies $(\epsilon, \delta)$-differential privacy.*

### 2.3 Composition Theorems

1. **Basic Composition**: If $\mathcal{M}_1, \dots, \mathcal{M}_k$ satisfy $(\epsilon, \delta)$-DP, their adaptive sequential composition satisfies $(k\epsilon, k\delta)$-DP.
2. **Advanced Composition (Dwork, Rothblum & Vadhan, *FOCS* 2010)**: For any $\delta' > 0$, the $k$-fold adaptive composition of $(\epsilon, \delta)$-DP mechanisms satisfies $(\epsilon', k\delta + \delta')$-DP with:
   $$\epsilon' = \sqrt{2k \ln(1/\delta')} \cdot \epsilon + k \epsilon (e^\epsilon - 1) = O(\epsilon \sqrt{k \log(1/\delta')})$$
   bypassing the linear degradation of basic composition.

---

## 3. Continual Observation and the Binary Tree Counter

Suppose a binary bit stream $\sigma = (\sigma_1, \sigma_2, \dots, \sigma_T) \in \{0, 1\}^T$ arrives online. At each step $t \in \{1, \dots, T\}$, the mechanism must release the current running prefix sum:
$$s_t = \sum_{i=1}^t \sigma_i$$
- Changing a single event $\sigma_i$ changes all prefix sums $s_t$ for $t \ge i$. The vector query $f(\sigma) = (s_1, \dots, s_T)$ has global $\ell_1$-sensitivity $\Delta_1 f = T$. Adding Laplace noise directly would require noise $\Theta(T / \epsilon)$, completely overwhelming the signal!
- Using basic independent noise at each step adds independent noise $Y_i \sim \text{Lap}(1/\epsilon)$, resulting in cumulative error $\sqrt{t} / \epsilon$, which grows as $\Theta(\sqrt{T})$.

**The Binary Tree Mechanism (Dwork et al. 2010; Chan, Shi & Song 2010)**:
1. Construct a complete binary tree of height $H = \lceil \log_2 T \rceil$ over time steps $1, \dots, T$.
2. Each internal node $v$ represents a dyadic interval $[a, b] \subseteq [1, T]$ and stores the partial sum $\sum_{i=a}^b \sigma_i$.
3. Any single time step $i \in [1, T]$ belongs to exactly one node at each level of the tree, so it appears in at most $H = \lceil \log_2 T \rceil$ node sums.
   Thus, the vector of all $2T - 1$ dyadic interval sums has global $\ell_1$-sensitivity:
   $$\Delta_1 = \lceil \log_2 T \rceil$$
4. Add independent noise $\text{Lap}(H / \epsilon)$ to each of the $2T - 1$ dyadic nodes.
5. At any time $t$, the prefix $[1, t]$ uniquely decomposes into at most $H = \lceil \log_2 T \rceil$ canonical dyadic intervals (its binary representation!).
6. The released sum is the sum of these at most $H$ noisy node values.
   - The total variance is at most $H \cdot 2 \left( \frac{H}{\epsilon} \right)^2 = O\left( \frac{\log^3 T}{\epsilon^2} \right)$.
   - The expected maximum error across all $T$ time steps is at most:
     $$\text{Error}_{\max} = O\left( \frac{\log^{1.5} T}{\epsilon} \right)$$
   This reduces cumulative noise from polynomial $\Theta(\sqrt{T})$ to polylogarithmic $O(\log^{1.5} T)$!

---

## 4. Forensic Mathematical Audits: Graph DP & Covariance Noise

### 4.1 Audit Correction U22-1: Failure of Greedy Graph Truncation
In the legacy corpus (`unidad_22_guia` Ex. 14), it was claimed that naive greedy degree truncation of a graph $G$ to maximum degree $D$ has global edge-DP sensitivity $\Delta_1 = 2D$ for triangle counting.
- **The Non-Lipschitz Fallacy**: Greedy truncation is **not Lipschitz continuous**!
  - Suppose a vertex $u$ has degree $D$. Adding a new edge $(u, v)$ pushes its degree to $D + 1$.
  - A greedy rule must drop some other edge $(u, w)$ to enforce maximum degree $D$.
  - Dropping $(u, w)$ destroys up to $D$ triangles involving $w$, and if truncation propagates or re-indexes neighbor lists, it can trigger a cascading change affecting $\Omega(n)$ edges and $\Omega(n^2)$ triangles across the graph!
- **Rigorous Mathematics**: Private graph statistics require **Smooth Sensitivity** (Nissim, Raskhodnikova & Smith, *STOC* 2007) or **Lipschitz Projections via Linear Programming** (**Kasiviswanathan, Nissim, Raskhodnikova & Smith, *TCC* 2013**; **Blocki, Blum, Datta & Sheffet, *ITCS* 2013**), which project the graph onto the polytope of bounded-degree graphs via minimum metric distortion.

### 4.2 Audit Correction U22-2: Refutation of Pure $\epsilon$-DP Wishart Mechanism
In legacy `unidad_22_guia` Ex. 15, it was claimed that adding a Wishart matrix $W \sim \mathcal{W}_d(d+1, V)$ to a sample covariance matrix achieves pure $\epsilon$-differential privacy.
- **Retracted Literature Fallacy**: The claim that Wishart noise achieves pure $\epsilon$-DP was **proven false** by **Sealfon & Ullman (2019)** and **Sheffet (*FOCS* 2017 / 2019)**.
  - Because the Wishart density $p(W) \propto (\det W)^{(d+1)/2} \exp(-\frac{1}{2}\text{Tr}(V^{-1} W))$ has a singularity as $\det(W) \to 0$ near the boundary of the positive semidefinite cone, the ratio of densities $\frac{p(M - X^T X)}{p(M - Y^T Y)}$ diverges to $\infty$ along directions where the sample covariance changes the rank or boundary geometry of the matrix!
- **Rigorous Mathematics**: Differentially private covariance estimation requires the **Analyze Gauss Mechanism** (**Dwork, Talwar, Thakurta & Zhang, *STOC* 2014**), which vectorizes the upper triangular matrix and adds Gaussian noise to achieve $(\epsilon, \delta)$-DP under bounded sample norms $\|x_i\|_2 \le 1$.

---

## 5. Graded Exercises (Levels 0–5) with Hidden Solutions

### Exercise 1 (Level 0 — Warmup: Counting Queries Under Laplace Noise)
**Statement**: A database contains $n$ boolean records $x_i \in \{0, 1\}$. We wish to release the sum $f(D) = \sum_{i=1}^n x_i$ under $\epsilon = 0.5$ pure differential privacy. Compute the global $\ell_1$-sensitivity and determine the distribution of added noise.

<details>
<summary>Complete Solution & Proof</summary>

Two neighboring databases $D \sim D'$ differ in one individual's value ($0 \to 1$ or $1 \to 0$).
The maximum possible change in the sum is:
$$\Delta_1 f = \max_{D \sim D'} |f(D) - f(D')| = 1$$
For $\epsilon = 0.5$, the Laplace scale parameter is:
$$b = \frac{\Delta_1 f}{\epsilon} = \frac{1}{0.5} = 2.0$$
The mechanism releases $\mathcal{M}(D) = f(D) + Y$, where $Y \sim \text{Lap}(2.0)$.
The variance of the added noise is $\text{Var}(Y) = 2 b^2 = 2 \times 4 = 8$. $\blacksquare$

</details>

---

### Exercise 2 (Level 1 — Basic Application: Post-Processing Invariance)
**Statement**: Prove that differential privacy is immune to post-processing: if $\mathcal{M}: \mathcal{X}^* \to \mathcal{Y}$ is $(\epsilon, \delta)$-DP, and $g: \mathcal{Y} \to \mathcal{Z}$ is any arbitrary deterministic or randomized mapping, then $g \circ \mathcal{M}$ is also $(\epsilon, \delta)$-DP.

<details>
<summary>Complete Solution & Proof</summary>

Let $D \sim D'$ be neighboring datasets, and let $T \subseteq \mathcal{Z}$ be an arbitrary measurable event.
Define $S = g^{-1}(T) = \{y \in \mathcal{Y} : g(y) \in T\}$.
By definition of the composition:
$$\Pr[g(\mathcal{M}(D)) \in T] = \Pr[\mathcal{M}(D) \in S]$$
Because $\mathcal{M}$ is $(\epsilon, \delta)$-DP and $S$ is a measurable subset of $\mathcal{Y}$:
$$\Pr[\mathcal{M}(D) \in S] \le e^\epsilon \Pr[\mathcal{M}(D') \in S] + \delta$$
Substituting back:
$$\Pr[g(\mathcal{M}(D)) \in T] \le e^\epsilon \Pr[g(\mathcal{M}(D')) \in T] + \delta$$
If $g$ is randomized, conditioning on the internal randomness of $g$ and integrating preserves the inequality.
Thus post-processing cannot diminish differential privacy. $\blacksquare$

</details>

---

### Exercise 3 (Level 2 — Intermediate: Binary Tree Counter Cumulative Error)
**Statement**: For a stream of length $T = 16$ and privacy parameter $\epsilon = 1.0$, compute the height of the dyadic tree $H$, the noise scale added to each node, and the maximum number of noisy nodes summed to answer any prefix query $s_t$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Tree Height and Sensitivity**:
For $T = 16$, the height of the complete binary tree is $H = \lceil \log_2(16) \rceil = 4$.
Any single event $\sigma_i$ contributes to exactly 1 node at each of the 4 levels (the leaf up to the root).
Thus, the vector of all $2T - 1 = 31$ node sums has global sensitivity:
$$\Delta_1 = H = 4$$

**Step 2: Noise per Node**:
Each tree node is perturbed by independent noise:
$$Y_v \sim \text{Lap}\left( \frac{\Delta_1}{\epsilon} \right) = \text{Lap}(4.0)$$

**Step 3: Prefix Representation**:
Any integer $t \in [1, 16]$ can be written as the sum of powers of 2.
For example, $t = 11 = 8 + 2 + 1$ requires exactly 3 canonical dyadic nodes: $[1, 8]$, $[9, 10]$, and $[11, 11]$.
The maximum number of non-zero bits in the binary expansion of any $t \le 16$ is $H = 4$.
Thus, any prefix sum is answered by summing at most $H = 4$ independent noisy nodes. $\blacksquare$

</details>

---

### Exercise 4 (Level 3 — Advanced: Advanced Composition Theorem Derivation)
**Statement**: Use the privacy loss random variable and Azuma–Hoeffding's inequality to explain why $k$-fold composition yields $\epsilon' = O(\epsilon \sqrt{k \log(1/\delta')})$ rather than $k \epsilon$.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Privacy Loss Random Variable**:
For outcome $Y = (Y_1, \dots, Y_k) \sim \mathcal{M}(D)$, the privacy loss is:
$$L(Y) = \sum_{i=1}^k \ln \frac{\Pr[\mathcal{M}_i(D) = Y_i \mid Y_{<i}]}{\Pr[\mathcal{M}_i(D') = Y_i \mid Y_{<i}]} = \sum_{i=1}^k L_i(Y_i)$$
Under $\epsilon$-DP, each step has $|L_i| \le \epsilon$, and its conditional expectation satisfies:
$$\mathbb{E}[L_i \mid Y_{<i}] \approx \frac{1}{2} \epsilon^2$$

**Step 2: Concentration of Sum of Independent Losses**:
The sum $L(Y)$ is a sum of bounded, sub-Gaussian increments.
By the Azuma–Hoeffding inequality:
$$\Pr\left[ \sum_{i=1}^k L_i \ge k \epsilon^2 + \lambda \right] \le \exp\left( -\frac{\lambda^2}{2 k \epsilon^2} \right)$$
Setting the failure probability to $\delta'$ requires $\lambda = \epsilon \sqrt{2 k \ln(1/\delta')}$.
Thus with probability $1 - \delta'$, the total privacy loss is bounded by:
$$\epsilon' = \epsilon \sqrt{2 k \ln(1/\delta')} + k \epsilon^2$$
This proves that privacy loss grows as $\sqrt{k}$ (random walk behavior) rather than $k$ (worst-case alignment). $\blacksquare$

</details>

---

### Exercise 5 (Level 5 — Grand Challenge: Analyze Gauss Covariance Mechanism)
**Statement**: Formulate the Analyze Gauss mechanism (Dwork et al. STOC 2014) for releasing the sample covariance matrix $\Sigma = \frac{1}{n} X^T X$ of $n$ records with $\|x_i\|_2 \le 1$, compute its $\ell_2$ sensitivity, and prove why it satisfies $(\epsilon, \delta)$-DP.

<details>
<summary>Complete Solution & Proof</summary>

**Step 1: Matrix Vectorization and Sensitivity**:
Let $D = \{x_1, \dots, x_n\} \subset \mathbb{R}^d$ with $\|x_i\|_2 \le 1$.
The unnormalized covariance matrix is $A(D) = \sum_{i=1}^n x_i x_i^T \in \mathbb{S}^d$.
For neighboring datasets $D \sim D'$ differing in replacing $x_n$ with $x_n'$:
$$A(D) - A(D') = x_n x_n^T - x_n' (x_n')^T$$
The Frobenius norm of this rank-2 difference is:
$$\|A(D) - A(D')\|_F \le \|x_n x_n^T\|_F + \|x_n' (x_n')^T\|_F = \|x_n\|_2^2 + \|x_n'\|_2^2 \le 1 + 1 = 2$$
Thus the global $\ell_2$-sensitivity of the upper triangular entries is $\Delta_2 A \le 2$.

**Step 2: Gaussian Perturbation**:
The Analyze Gauss mechanism samples a symmetric Gaussian matrix $E \in \mathbb{S}^d$ where off-diagonals $E_{ij} \sim \mathcal{N}(0, \sigma^2)$ and diagonals $E_{ii} \sim \mathcal{N}(0, 2\sigma^2)$, with:
$$\sigma = \frac{2}{\epsilon} \sqrt{2 \ln(1.25 / \delta)}$$
It releases $\mathcal{M}(D) = A(D) + E$.
By the vector Gaussian mechanism theorem, because $\|A(D) - A(D')\|_F \le 2$, this preserves $(\epsilon, \delta)$-differential privacy unconditionally across all matrices, avoiding the singular density blowup of Wishart distributions. $\blacksquare$

</details>
