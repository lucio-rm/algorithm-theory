# Student Exercise Workspace: Biology & Evolutionary Metaheuristics

**Branch**: Multiverse Branch 02 (`BIO`)  
**Primary Monograph**: [`02-biology-and-evolutionary-metaheuristics.md`](../../../03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 02 (Greedy Algorithms & Matroids)  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below. For each problem, detail your mathematical proofs, drift bounds, continuous gradient derivations, and tile assembly designs. Complete reference solutions are available in Section 6 of [`02-biology-and-evolutionary-metaheuristics.md`](../../../03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md).

---

## Exercise 1 (Level 0 — Warmup: One-Max Drift Calculation)
*Topic: Additive Drift Analysis & Mutation Dynamics*

### Problem Statement
Consider the $(1+1)$-Evolutionary Algorithm maximizing the $\operatorname{OneMax}(x) = \sum_{i=1}^n x_i$ function on $\{0, 1\}^n$ with standard bit mutation rate $p = 1/n$.
Let $X_t$ denote the Hamming distance to the optimum $x^* = (1, \dots, 1)$, i.e., $X_t = n - \operatorname{OneMax}(x^{(t)})$.
1. Derive an explicit lower bound on the expected drift $\Delta(x) = \mathbb{E}[X_t - X_{t+1} \mid X_t = k]$ for any $k \in \{1, \dots, n\}$.
2. Apply the Additive Drift Theorem to establish an upper bound of $e \cdot n \ln(n) + O(n)$ on the expected runtime $T = \inf\{t : X_t = 0\}$.

### My Derivation & Proof Scratchpad
```markdown
[Write your drift calculation and additive drift bound here]
```

### Self-Check Rubric
- [ ] Probability of flipping exactly one 0-bit while flipping no other bits: $\binom{k}{1} \frac{1}{n} \left(1 - \frac{1}{n}\right)^{n-1} \ge \frac{k}{e n}$.
- [ ] Since any beneficial mutation reduces $X_t$ by at least 1, expected drift $\Delta(k) \ge \frac{k}{e n}$.
- [ ] Sum over drift inverses: $\mathbb{E}[T] \le \sum_{k=1}^n \frac{1}{\Delta(k)} \le e n \sum_{k=1}^n \frac{1}{k} \le e n (\ln n + 1)$.

---

## Exercise 2 (Level 1 — Foundational: Spectral Radius and Stability in Particle Swarms)
*Topic: Particle Swarm Optimization (PSO) Dynamical Systems*

### Problem Statement
The deterministic 1D update rule for a particle in PSO without stochastic coefficients is:
$$v_{t+1} = w v_t + c_1 (p_t - x_t) + c_2 (g_t - x_t), \quad x_{t+1} = x_t + v_{t+1}$$
Assume $p_t = g_t = 0$ without loss of generality, and let $\phi = c_1 + c_2$.
1. Express the recurrence as a matrix dynamical system:
$$\begin{pmatrix} x_{t+1} \\ v_{t+1} \end{pmatrix} = M \begin{pmatrix} x_t \\ v_t \end{pmatrix}$$
2. Compute the characteristic polynomial and eigenvalues of $M$.
3. Prove Clerc-Kennedy's stability criterion: the system is asymptotically stable ($\rho(M) < 1$) if and only if $w < 1$, $\phi > 0$, and $2(w+1) > \phi$.

### My Derivation & Proof Scratchpad
```markdown
[Construct matrix M, find eigenvalues, and derive the stability conditions]
```

### Self-Check Rubric
- [ ] Matrix $M = \begin{pmatrix} 1 - \phi & w \\ -\phi & w \end{pmatrix}$.
- [ ] Characteristic polynomial: $\lambda^2 - (1 - \phi + w)\lambda + w = 0$.
- [ ] Apply Jury stability criterion / complex conjugate modulus $|\lambda| = \sqrt{w} < 1$ for oscillatory regime.

---

## Exercise 3 (Level 2 — Application: Drift Analysis of $(1+1)$-EA on LeadingOnes)
*Topic: Variable Drift Analysis & Combinatorial Bottlenecks*

### Problem Statement
The $\operatorname{LeadingOnes}(x) = \sum_{i=1}^n \prod_{j=1}^i x_j$ function counts consecutive leading ones.
1. Show why the fitness only improves if the first 0-bit is mutated to 1 and all preceding $k$ 1-bits remain unchanged.
2. Calculate the exact probability $P_{\text{imp}}(k)$ of improvement when the current fitness is $k$.
3. Conclude that the expected runtime is $\Theta(n^2)$.

### My Derivation & Proof Scratchpad
```markdown
[Calculate P_imp(k) and integrate over 0 to n-1]
```

### Self-Check Rubric
- [ ] $P_{\text{imp}}(k) \ge \frac{1}{n} (1 - 1/n)^k \approx \frac{1}{n} e^{-k/n}$.
- [ ] Waiting time for state $k$ is $1/P_{\text{imp}}(k) \approx n e^{k/n}$.
- [ ] Total expected time: $\sum_{k=0}^{n-1} n e^{k/n} \approx n^2 \int_0^1 e^u du = (e-1) n^2 \approx 1.718 n^2$.

---

## Exercise 4 (Level 3 — Analysis: Derivation of the Natural Gradient in CMA-ES)
*Topic: Information-Geometric Optimization & Covariance Matrix Adaptation*

### Problem Statement
In CMA-ES, samples are generated from $\mathcal{N}(m, C)$. We optimize the expected fitness $J(\theta) = \mathbb{E}_{x \sim p_\theta}[f(x)]$.
1. Derive the vanilla policy gradient $\nabla_\theta J(\theta) = \mathbb{E}[f(x) \nabla_\theta \ln p(x; \theta)]$.
2. Formulate the Fisher Information Matrix (FIM) $F(\theta) = \mathbb{E}[\nabla_\theta \ln p(x; \theta) (\nabla_\theta \ln p(x; \theta))^T]$.
3. Show why the Natural Gradient update $\tilde{\nabla}_\theta J = F(\theta)^{-1} \nabla_\theta J(\theta)$ is invariant under affine coordinate transformations $x \mapsto A x + b$.

### My Derivation & Proof Scratchpad
```markdown
[Derive vanilla gradient, FIM, and prove affine coordinate invariance]
```

### Self-Check Rubric
- [ ] Use the log-derivative trick $\nabla p = p \nabla \ln p$.
- [ ] Invariance: prove that Riemannian metric on statistical manifold is coordinate-free.
- [ ] Relate this to rank-$k$ update of covariance matrix $C_{t+1}$.

---

## Exercise 5 (Level 4 — Synthesis: Construction of a Temperature $\tau = 2$ aTAM System for Sierpinski Carpet)
*Topic: Algorithmic Self-Assembly & Tile Automata*

### Problem Statement
Design an Abstract Tile Assembly Model (aTAM) tile system operating at temperature $\tau = 2$ that self-assembles the Sierpinski Carpet fractal.
1. Define the north, south, east, west glues and their binding strengths $\{1, 2\}$.
2. Prove that cooperative binding ($\text{strength}_S + \text{strength}_W = 1 + 1 = 2 \ge \tau$) simulates the XOR / mod-3 Sierpinski recurrence.
3. Verify that growth is terminal and strictly deterministic.

### My Derivation & Proof Scratchpad
```markdown
[Specify tile types, glues, and prove error-free cooperative assembly]
```

### Self-Check Rubric
- [ ] State glues encoding bits $\{0, 1\}$.
- [ ] Single-glue strength 1 cannot attach alone; requires two matching neighbors.
- [ ] Deterministic assembly follows DAG of local addition rules.

---

## Exercise 6 (Level 5 — Research Frontier: Lower Bound on Tile Complexity of $N \times N$ Squares)
*Topic: Rothemund-Winfree Kolmogorov Complexity Bound*

### Problem Statement
Prove the celebrated Rothemund-Winfree (2000) theorem: The minimum tile complexity (number of distinct tile types) required to assemble an $N \times N$ square at temperature $\tau = 2$ is $\Omega\left(\frac{\log N}{\log \log N}\right)$ for almost all $N$, and $O\left(\frac{\log N}{\log \log N}\right)$ is achievable.
1. Establish the connection between tile system descriptions and Kolmogorov complexity $K(N)$.
2. Explain how a self-assembling binary counter computes the length $N$ in $O(\log N / \log \log N)$ tiles by varying the counting radix.

### My Derivation & Proof Scratchpad
```markdown
[Apply Kolmogorov counting argument and radix-b counter construction]
```

### Self-Check Rubric
- [ ] A tile set of size $k$ can be encoded in $O(k \log k)$ bits.
- [ ] Any unique assembly of an $N \times N$ square gives an effective algorithm to output $N$, hence $K(N) \le O(k \log k)$.
- [ ] For incompressible $N$, $K(N) \ge \log_2 N - O(1)$, implying $k \log k \ge \Omega(\log N) \implies k = \Omega(\log N / \log \log N)$.
