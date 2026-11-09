# Hints: Statistical Physics and Random Structures (Stage 03 — Branch 11)

---

### Exercise 1: 1D Ising Model and the Absence of 1D Phase Transitions
- **Hint 1 (Structural Insight)**: The transfer matrix elements are $T_{\sigma, \sigma'} = \exp(\beta J \sigma \sigma')$. For spins in $\{-1, +1\}$, the diagonal entries are $e^{\beta J}$ and off-diagonal entries are $e^{-\beta J}$.
- **Hint 2 (Eigenvalue Calculation)**: The characteristic equation is $(\lambda - e^{\beta J})^2 - e^{-2\beta J} = 0$, giving eigenvalues $\lambda_1 = 2 \cosh(\beta J)$ and $\lambda_2 = 2 \sinh(\beta J)$.
- **Hint 3 (Thermodynamic Limit)**: As $n \to \infty$, $(\lambda_2 / \lambda_1)^n = (\tanh(\beta J))^n \to 0$ for any finite $\beta$. The free energy per spin is $f(\beta) = -\frac{1}{\beta} \ln(2 \cosh(\beta J))$, which has no singularities for $\beta \in [0, \infty)$.

---

### Exercise 2: Erdős-Rényi $G(n, p)$ Giant Component Phase Transition
- **Hint 1 (Structural Insight)**: In a Poisson branching process with mean $c$, the probability of ultimate extinction $u = 1 - S$ satisfies the probability generating function relation $u = G(u) = e^{-c(1 - u)}$.
- **Hint 2 (Fixed-Point Analysis)**: Let $g(S) = 1 - e^{-c S} - S$. The derivative at $S = 0$ is $g'(0) = c - 1$. If $c \le 1$, $g'(0) \le 0$ and $g''(S) = -c^2 e^{-cS} < 0$, so $S = 0$ is the only root. If $c > 1$, $g'(0) > 0$ and $g(1) = 1 - e^{-c} - 1 < 0$, ensuring a unique root $S \in (0, 1)$.
- **Hint 3 (Algorithmic Step)**: Solve $S = 1 - e^{-c S}$ using simple fixed-point iteration $S_{t+1} = 1 - e^{-c S_t}$ starting from $S_0 = 0.5$.

---

### Exercise 3: Glauber Dynamics and Detailed Balance
- **Hint 1 (Structural Insight)**: The ratio of stationary probabilities is $\pi(\sigma^{(i)}) / \pi(\sigma) = \exp(-\beta [H(\sigma^{(i)}) - H(\sigma)]) = \exp(-2 \beta \sigma_i h_i^{\mathrm{eff}}(\sigma))$.
- **Hint 2 (Transition Ratio)**: Under heat-bath dynamics, $P(\sigma \to \sigma^{(i)}) = \frac{e^{-\beta \sigma_i^{(i)} h_i^{\mathrm{eff}}}}{e^{\beta h_i^{\mathrm{eff}}} + e^{-\beta h_i^{\mathrm{eff}}}}$. The ratio $P(\sigma \to \sigma^{(i)}) / P(\sigma^{(i)} \to \sigma)$ simplifies to $e^{-\beta (\sigma_i^{(i)} - \sigma_i) h_i^{\mathrm{eff}}}$.
- **Hint 3 (Verification)**: Check that $\pi(\sigma) P(\sigma \to \sigma^{(i)}) - \pi(\sigma^{(i)}) P(\sigma^{(i)} \to \sigma) = 0$ to machine precision across all spin flips.

---

### Exercise 4: Belief Propagation and the Bethe Free Energy
- **Hint 1 (Structural Insight)**: On a tree, eliminating variables from the leaves inward computes exact marginals in a single pass of inward messages followed by a single pass of outward messages.
- **Hint 2 (Bethe Free Energy)**: The Bethe free energy formula is:
  $F_{\mathrm{Bethe}} = \sum_{a \in F} \sum_{x_a} b_a(x_a) \ln \frac{b_a(x_a)}{\psi_a(x_a)} - \sum_{i \in V} (d_i - 1) \sum_{x_i} b_i(x_i) \ln b_i(x_i)$.
- **Hint 3 (Tree Equivalence)**: On trees, the joint distribution factors as $P(x) = \prod_a b_a(x_a) \prod_i b_i(x_i)^{1 - d_i}$, which ensures $Z_{\mathrm{Bethe}} = Z_{\mathrm{exact}}$.

---

### Exercise 5: Constructive Lovász Local Lemma (Moser-Tardos)
- **Hint 1 (Structural Insight)**: A witness tree $T$ is an unordered tree labeled by clause indices where children of a node $u$ are clauses that share variables with $u$.
- **Hint 2 (Independent Resampling Invariant)**: At each level of the witness tree, clauses share no variables with each other (they form an independent set in the dependency graph).
- **Hint 3 (Convergence Guarantee)**: The number of distinct witness trees of size $s$ rooted at a given clause is bounded by $\binom{(d+1)s}{s} \frac{1}{d s + 1} \le (e(d+1))^s$. If $e p (d + 1) \le 1$, the sum of probabilities over all possible witness trees converges.

---

### Exercise 6: Survey Propagation and Cavity Method for Random $k$-SAT
- **Hint 1 (Structural Insight)**: When solutions cluster, standard Belief Propagation fails to converge because the Bethe free energy landscape develops exponentially many local minima.
- **Hint 2 (Cluster Surveys)**: Survey Propagation replaces single messages with probability distributions over warnings (the probability that variable $i$ is constrained to take value $+1, -1,$ or $0$ in a cluster).
- **Hint 3 (Decimation)**: Compute total bias $|W_i^+ - W_i^-|$ for each variable. Set the most biased variable to its preferred value, simplify the formula (unit propagation), and repeat until a cluster is reached.

---

### Exercise 7: The Parisi 1RSB Formula and the Random $k$-SAT Phase Diagram
- **Hint 1 (Structural Insight)**: In the 1RSB ansatz, the overlap matrix $Q_{ab} = \frac{1}{n} \sum_i \sigma_i^a \sigma_i^b$ between two configurations takes only two values: $q_0$ (between different clusters) and $q_1$ (within the same cluster).
- **Hint 2 (Ding-Sly-Sun Breakthrough)**: Ding, Sly, and Sun (2015) proved that for $k \ge k_0$, the second moment method succeeds when restricted to configurations whose pair overlaps match the 1RSB Parisi prediction.
- **Hint 3 (Small $k$ Difficulty)**: For small $k \in \{3, 4\}$, the replica symmetry breaking scheme is believed to be full RSB (infinite hierarchical levels of clustering) near the threshold, preventing clean second-moment concentration.
