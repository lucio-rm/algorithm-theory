# Exercises: Statistical Physics and Random Structures (Stage 03 — Branch 11)

Welcome to the exercise suite for **Statistical Physics and Random Structures**. This curriculum explores Gibbs-Boltzmann measures, phase transitions in random graphs, Glauber MCMC mixing, Belief Propagation on factor graphs, Moser-Tardos constructive local lemma, Survey Propagation for random constraint satisfaction, and the Parisi replica symmetry breaking frontier.

---

### Exercise 1 (Level 0 - Intuitive Introduction): 1D Ising Model and the Absence of 1D Phase Transitions
Consider a 1D chain of $n$ spins $\sigma_i \in \{-1, +1\}$ with periodic boundary conditions ($\sigma_{n+1} \equiv \sigma_1$) and ferromagnetic coupling $J > 0$ under Hamiltonian:
$$H(\sigma) = -J \sum_{i=1}^n \sigma_i \sigma_{i+1}$$
1. Formulate the transfer matrix $T = \begin{pmatrix} e^{\beta J} & e^{-\beta J} \\ e^{-\beta J} & e^{\beta J} \end{pmatrix}$ and show that the partition function satisfies $Z(\beta) = \mathrm{Tr}(T^n)$.
2. Calculate the eigenvalues $\lambda_1, \lambda_2$ of $T$ and derive $Z(\beta) = \lambda_1^n + \lambda_2^n$.
3. Compute the free energy per spin $f(\beta) = -\lim_{n \to \infty} \frac{1}{\beta n} \ln Z(\beta)$ and prove that $f(\beta)$ is analytic for all real $\beta \ge 0$, establishing that no phase transition occurs at any finite temperature $T = 1/\beta > 0$.
4. Calculate the spin-spin correlation function $\langle \sigma_i \sigma_{i+r} \rangle = (\tanh(\beta J))^r$ and deduce the correlation length $\xi(\beta) = -1/\ln(\tanh(\beta J))$.

---

### Exercise 2 (Level 1 - Formal Foundations): Erdős-Rényi $G(n, p)$ Giant Component Phase Transition
Let $G \sim G(n, p)$ be an Erdős-Rényi random graph with average degree $c = n p$.
1. Model the exploration of a connected component as a Poisson branching process with parameter $\lambda = c$.
2. State the survival probability condition for the branching process: prove that the asymptotic fraction $S \in [0, 1]$ of vertices in the giant component satisfies the transcendental fixed-point equation:
   $$1 - S = e^{-c S}$$
3. Prove that $S = 0$ is the unique solution for $c \le 1$, whereas a unique strictly positive solution $S > 0$ exists for $c > 1$.
4. Implement numerical root-finding for $S(c)$ and simulate $G(n, p)$ component sizes across the subcritical ($c=0.8$), critical ($c=1.0$), and supercritical ($c=2.5$) regimes.

---

### Exercise 3 (Level 2 - Theoretical Analysis): Glauber Dynamics and Detailed Balance
Let $H(\sigma) = -\sum_{i < j} J_{ij} \sigma_i \sigma_j - \sum_i h_i \sigma_i$ be the Ising Hamiltonian on a graph. The heat-bath Glauber dynamics updates a single randomly selected spin $\sigma_i$ at temperature $\beta$ with transition probability:
$$P(\sigma_i \to +1) = \frac{1}{1 + e^{-2 \beta h_i^{\mathrm{eff}}(\sigma)}}, \quad h_i^{\mathrm{eff}}(\sigma) = h_i + \sum_{j \ne i} J_{ij} \sigma_j$$
1. Prove that the heat-bath update satisfies the detailed balance condition:
   $$\pi(\sigma) P(\sigma \to \sigma^{(i)}) = \pi(\sigma^{(i)}) P(\sigma^{(i)} \to \sigma)$$
   where $\sigma^{(i)}$ denotes $\sigma$ with spin $i$ flipped, and $\pi(\sigma) = \frac{1}{Z} e^{-\beta H(\sigma)}$ is the Gibbs-Boltzmann distribution.
2. Verify that detailed balance implies that $\pi$ is the unique stationary distribution of the Markov chain.
3. Compute the energy difference $\Delta H = H(\sigma^{(i)}) - H(\sigma) = 2 \sigma_i h_i^{\mathrm{eff}}(\sigma)$ and verify detailed balance numerically.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): Belief Propagation and the Bethe Free Energy
Let $G = (V, F, E)$ be a bipartite factor graph with variable nodes $V$ and factor nodes $F$, encoding joint probability:
$$P(x) = \frac{1}{Z} \prod_{a \in F} \psi_a(x_{\partial a})$$
1. Formulate the Sum-Product Belief Propagation message passing updates:
   $$\mu_{i \to a}(x_i) \propto \prod_{b \in \partial i \setminus \{a\}} \mu_{b \to i}(x_i), \quad \mu_{a \to i}(x_i) \propto \sum_{x_{\partial a \setminus \{i\}}} \psi_a(x_{\partial a}) \prod_{j \in \partial a \setminus \{i\}} \mu_{j \to a}(x_j)$$
2. Define the Bethe Free Energy functional $F_{\mathrm{Bethe}}(\{b_i\}, \{b_a\})$.
3. Prove that when the factor graph is a tree (cycle-free), Belief Propagation converges in at most $\mathrm{diameter}(G)$ iterations to the exact single-variable marginals, and $Z_{\mathrm{Bethe}} = \exp(-F_{\mathrm{Bethe}})$ equals the exact partition function $Z$.
4. Implement and verify exact tree agreement between Belief Propagation and exhaustive brute-force summation.

---

### Exercise 5 (Level 4 - Practical / Applied): Constructive Lovász Local Lemma (Moser-Tardos)
Let $\Phi$ be a $k$-CNF formula with $m$ clauses where each clause shares variables with at most $d$ other clauses.
1. State the symmetric Lovász Local Lemma (LLL): if $e \cdot 2^{-k}(d + 1) \le 1$, then $\Pr[\Phi \text{ is satisfied}] > 0$.
2. Formulate the Moser-Tardos (2010) randomized resampling algorithm: initialize variables uniformly at random in $\{0, 1\}^n$; while there exists an unsatisfied clause $C$, pick any unsatisfied clause and resample its variables independently.
3. Define the Witness Tree $T$ associated with the execution trace and prove that any fixed witness tree occurs with probability at most $2^{-k |T|}$.
4. Implement the Moser-Tardos solver and verify that the number of resamplings is bounded by the theoretical expectation $m / d$.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): Survey Propagation and Cavity Method for Random $k$-SAT
In random $k$-SAT at clause density $\alpha = m/n$ near the satisfiability threshold $\alpha_s \approx 4.267$, the solution space fractures into exponentially many disconnected clusters (shattering phase).
1. Formulate the 1RSB cavity method: each variable-to-clause message is a warning survey $\eta_{a \to i} \in [0, 1]$, representing the probability that clause $a$ sends a warning to variable $i$ over the cluster ensemble.
2. State the Mézard-Parisi-Zecchina (2002) Survey Propagation (SP) update equation:
   $$\eta_{a \to i} = \prod_{j \in \partial a \setminus \{i\}} \left[ \frac{\prod_{b \in V_j^-(a)} (1 - \eta_{b \to j}) - \prod_{b \in V_j(a)} (1 - \eta_{b \to j})}{\prod_{b \in V_j^+(a)} (1 - \eta_{b \to j}) + \prod_{b \in V_j^-(a)} (1 - \eta_{b \to j}) - \prod_{b \in V_j(a)} (1 - \eta_{b \to j})} \right]$$
3. Formulate the variable marginal biases $(W_i^+, W_i^-, W_i^0)$ and the Survey-Inspired Decimation (SID) heuristic.
4. Execute Survey Propagation on random 3-SAT instances and verify convergence and variable polarization.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): The Parisi 1RSB Formula and the Random $k$-SAT Phase Diagram
The geometry of solutions in random $k$-SAT undergoes a sequence of phase transitions as density $\alpha$ grows:
1. $\alpha_d \approx 3.86$: Dynamical clustering / Shattering transition (ergodicity breaking).
2. $\alpha_c \approx 3.99$: Condensation transition (entropy dominated by sub-exponential clusters).
3. $\alpha_s \approx 4.267$: Satisfiability threshold (solutions vanish).
Review the landmark Ding-Sly-Sun (2015) proof of the satisfiability conjecture for large $k$ using the second moment method on 1RSB frozen configurations, and examine why establishing the exact threshold for small $k$ ($k=3, 4$) without non-rigorous replica calculations remains one of the premier open problems in mathematical physics.
