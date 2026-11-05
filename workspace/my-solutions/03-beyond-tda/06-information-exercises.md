# Student Exercise Workspace: Information Theory & Data Compression

**Branch**: Multiverse Branch 06 (`INF`)  
**Primary Monograph**: [`06-information-theory-and-data-compression.md`](../../../03-beyond-tda/branches/06-information-theory-and-data-compression.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 02 (Greedy Algorithms & Matroids) & Huffman Coding  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below covering Shannon channel capacity, Arıkan polar code martingale conservation, Kolmogorov complexity incompressibility methods, density evolution in LDPC codes, Guruswami-Sudan algebraic list decoding, and Fano minimax lower bounds. Reference derivations are located in Section 6 of [`06-information-theory-and-data-compression.md`](../../../03-beyond-tda/branches/06-information-theory-and-data-compression.md).

---

## Exercise 1 (Level 0 — Warmup: Channel Capacity of Binary Erasure Channel)
*Topic: Shannon Mutual Information & Erasure Channel*

### Problem Statement
A Binary Erasure Channel $\operatorname{BEC}(p)$ has input alphabet $\mathcal{X} = \{0, 1\}$, output alphabet $\mathcal{Y} = \{0, 1, ?\}$, and transition probabilities $P(?|0) = P(?|1) = p$, $P(0|0) = P(1|1) = 1-p$.
1. Compute the mutual information $I(X; Y) = H(Y) - H(Y|X)$ as a function of the input prior $P(X = 1) = \alpha$.
2. Prove that the channel capacity $C = \max_{P_X} I(X; Y)$ equals $1 - p$ and is achieved at the uniform distribution $\alpha = 1/2$.

### My Derivation & Proof Scratchpad
```markdown
[Calculate H(Y), H(Y|X), and maximize I(X; Y)]
```

### Self-Check Rubric
- [ ] Conditional entropy: $H(Y|X = x) = - (1-p) \log_2(1-p) - p \log_2(p) = H_b(p)$ is independent of $x$.
- [ ] Marginal distribution: $P(Y = 0) = (1-\alpha)(1-p)$, $P(Y = 1) = \alpha(1-p)$, $P(Y = ?) = p$.
- [ ] $H(Y) = H_b(p) + (1-p) H_b(\alpha) \implies I(X; Y) = (1-p) H_b(\alpha)$.
- [ ] Maximize $H_b(\alpha) \le 1$ at $\alpha = 1/2$, yielding $C = 1 - p$.

---

## Exercise 2 (Level 1 — Foundational: Arıkan 2x2 Polarization Conservation)
*Topic: Polar Codes & Channel Polarization Martingale*

### Problem Statement
Consider Arıkan's basic $2 \times 2$ polarization kernel $G_2 = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ applied to two independent copies of a channel $W$.
The two synthesized channels are:
- $W^-(y_1, y_2 | u_1) = \frac{1}{2} \sum_{u_2} W(y_1 | u_1 \oplus u_2) W(y_2 | u_2)$
- $W^+(y_1, y_2, u_1 | u_2) = \frac{1}{2} W(y_1 | u_1 \oplus u_2) W(y_2 | u_2)$
1. For $W = \operatorname{BEC}(p)$, derive the exact erasure probabilities $p^-$ and $p^+$ of the synthetic channels.
2. Verify capacity conservation: $I(W^-) + I(W^+) = 2 I(W)$.
3. Show that polarization is strict: $I(W^-) < I(W) < I(W^+)$ whenever $0 < p < 1$.

### My Derivation & Proof Scratchpad
```markdown
[Calculate p^-, p^+, and verify sum invariance]
```

### Self-Check Rubric
- [ ] $u_1$ is erased if *either* transmission is erased: $p^- = 1 - (1-p)^2 = 2p - p^2$.
- [ ] $u_2$ is erased only if *both* transmissions are erased: $p^+ = p^2$.
- [ ] Capacities: $I(W^-) = 1 - (2p - p^2)$, $I(W^+) = 1 - p^2$.
- [ ] Sum: $I(W^-) + I(W^+) = 2 - 2p = 2(1-p) = 2 I(W)$. Strict conservation holds!

---

## Exercise 3 (Level 2 — Application: Incompressibility Proof of Tournament Hamiltonian Paths)
*Topic: Kolmogorov Complexity & The Incompressibility Method*

### Problem Statement
A tournament $T_n$ is a complete directed graph on $n$ vertices.
1. Formally define the Kolmogorov complexity of a tournament $K(T_n)$.
2. Show that there exists an incompressible tournament $T_n$ such that $K(T_n) \ge \binom{n}{2}$.
3. Using the incompressibility of $T_n$, prove that $T_n$ contains a directed Hamiltonian path, and provide an encoding argument establishing a lower bound on the number of Hamiltonian paths in dense tournaments.

### My Derivation & Proof Scratchpad
```markdown
[Apply pigeonhole counting on string descriptions and path encodings]
```

### Self-Check Rubric
- [ ] Number of tournaments on $n$ vertices is $2^{\binom{n}{2}}$.
- [ ] By counting argument, at least one tournament satisfies $K(T_n) \ge \binom{n}{2}$.
- [ ] If $T_n$ lacked a topological property or path structure, it could be compressed below $\binom{n}{2}$, contradicting incompressibility.

---

## Exercise 4 (Level 3 — Analysis: Density Evolution for LDPC Codes on the BEC)
*Topic: Message-Passing Decoders & Iterative Thresholds*

### Problem Statement
For a $(d_v, d_c)$-regular Low-Density Parity-Check (LDPC) code under peeling / message-passing decoding over $\operatorname{BEC}(p)$:
1. Let $x_\ell$ be the probability that a message from a variable node to a check node is an erasure at iteration $\ell$.
2. Derive the 1D recursive density evolution equation:
$$x_{\ell+1} = p \left(1 - (1 - x_\ell)^{d_c - 1}\right)^{d_v - 1}$$
3. For a $(3, 6)$-regular LDPC code, calculate the threshold $p^*$ below which $x_\ell \to 0$ as $\ell \to \infty$.

### My Derivation & Proof Scratchpad
```markdown
[Derive check node and variable node erasure update equations]
```

### Self-Check Rubric
- [ ] A check node sends an erasure unless all other $d_c - 1$ incoming edges are known: $1 - (1 - x)^{d_c - 1}$.
- [ ] A variable node sends an erasure if the channel observation is erased AND all other $d_v - 1$ check messages are erased.
- [ ] For $(3, 6)$, find tangent condition $x = p (1 - (1-x)^5)^2$ to evaluate $p^* \approx 0.4294$.

---

## Exercise 5 (Level 4 — Synthesis: Guruswami–Sudan Multiplicity Constraints)
*Topic: List Decoding of Reed-Solomon Codes Beyond the Half-Distance*

### Problem Statement
In the Guruswami-Sudan list decoding algorithm for Reed-Solomon codes $[n, k]_q$:
1. Define the interpolation step: find a non-zero bivariate polynomial $Q(X, Y)$ with $(1, k-1)$-weighted degree $< D$ having a zero of multiplicity $r$ at each received point $(x_i, y_i)$ for $i = 1, \dots, n$.
2. Formulate the linear system on the coefficients of $Q$ and calculate the number of linear constraints: $N_{\text{constraints}} = n \binom{r+1}{2}$.
3. Prove that setting $D = \lfloor \sqrt{r^2 n (k-1)} \rfloor + 1$ guarantees list decoding up to the Johnson radius $1 - \sqrt{R}$ where $R = k/n$.

### My Derivation & Proof Scratchpad
```markdown
[Calculate monomial dimension vs constraint count and root multiplicity factorization]
```

### Self-Check Rubric
- [ ] Multiplicity $r$ condition requires vanishing of all partial derivatives $\frac{\partial^{a+b} Q}{\partial x^a \partial y^b}$ for $a+b < r$, yielding $\binom{r+1}{2}$ conditions per point.
- [ ] Number of monomials with $(1, k-1)$-weighted degree $< D$ exceeds $n \binom{r+1}{2} \implies$ non-trivial polynomial exists.
- [ ] Any codeword agreeing on $\ge t > D/r$ points makes $Q(X, f(X))$ have $> D$ roots, forcing $Y - f(X)$ to divide $Q(X, Y)$.

---

## Exercise 6 (Level 5 — Research Frontier: Fano's Inequality Minimax Lower Bounds)
*Topic: Information-Theoretic Lower Bounds in Nonparametric Statistics*

### Problem Statement
Prove the generalized Fano method for statistical minimax lower bounds:
1. Let $\Theta$ be an index set with $|\Theta| = M \ge 3$, and let $\{P_\theta\}_{\theta \in \Theta}$ be a family of probability distributions on sample space $\mathcal{X}$.
2. State Fano's Inequality relating the probability of error in testing which $\theta$ generated data $X$ to the mutual information $I(\theta; X)$.
3. Use the Kullback-Leibler divergence bound $I(\theta; X) \le \frac{1}{\binom{M}{2}} \sum_{\theta \ne \theta'} \operatorname{KL}(P_\theta \| P_{\theta'})$ to deduce that if $\operatorname{KL}(P_\theta \| P_{\theta'}) \le \frac{\alpha \ln M}{n}$, the minimax error probability is lower bounded by $1 - \frac{\alpha \ln M + \ln 2}{\ln M}$.

### My Derivation & Proof Scratchpad
```markdown
[Detail the Fano inequality chain and KL divergence reduction]
```

### Self-Check Rubric
- [ ] $H(\theta | X) \le H_b(P_e) + P_e \log_2(M - 1)$.
- [ ] Rewrite as $P_e \ge 1 - \frac{I(\theta; X) + \ln 2}{\ln M}$.
- [ ] Connect this framework to lower bounds for high-dimensional sparse recovery and multi-armed bandit regrets.
