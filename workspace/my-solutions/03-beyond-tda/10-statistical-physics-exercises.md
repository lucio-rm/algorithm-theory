# Student Exercise Workspace: Statistical Physics & Random Structures

**Branch**: Multiverse Branch 10 (`PHYS`)  
**Primary Monograph**: [`10-statistical-physics-and-random-structures.md`](../../../03-beyond-tda/branches/10-statistical-physics-and-random-structures.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 09 (Randomized Algorithms & Tail Bounds)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your partition functions, transfer matrix derivations, coupling arguments, and spectral gap calculations. Once completed, compare your solutions against Section 7 of [`10-statistical-physics-and-random-structures.md`](../../../03-beyond-tda/branches/10-statistical-physics-and-random-structures.md).

---

## Exercise 1 (Level 0 — Warmup: Gibbs Measure & Partition Function of the 1D Ising Chain)
*Topic: Transfer Matrix Method & Free Energy*

### Problem Statement
Consider a 1D periodic Ising chain $\sigma \in \{-1, +1\}^n$ with Hamiltonian $\mathcal{H}(\sigma) = -J \sum_{i=1}^n \sigma_i \sigma_{i+1} - h \sum_{i=1}^n \sigma_i$.
1. Construct the $2 \times 2$ transfer matrix $T$ such that $Z_n = \operatorname{Tr}(T^n)$.
2. Compute the eigenvalues $\lambda_+, \lambda_-$ and find the free energy density $f(\beta) = -\lim_{n \to \infty} \frac{1}{\beta n} \ln Z_n$.

### My Derivation & Proof Scratchpad
```markdown
[Write your transfer matrix formulation and eigenvalue derivations here]
```

---

## Exercise 2 (Level 1 — Foundational: Symmetric Lovász Local Lemma on $k$-SAT)
*Topic: The Probabilistic Method & Dependency Graphs*

### Problem Statement
Let $\Phi$ be a $k$-CNF formula where each variable appears in at most $L$ clauses.
1. Determine the maximum degree $d$ of the dependency graph $G_\Phi$.
2. Apply the Symmetric Lovász Local Lemma ($e \cdot p \cdot (d + 1) \le 1$) to prove that if $L \le \frac{2^k}{e \cdot k} - 1$, then $\Phi$ is satisfiable.

### My Derivation & Proof Scratchpad
```markdown
[Write your dependency bound and LLL calculation here]
```

---

## Exercise 3 (Level 2 — Application: Path Coupling on the Hard-Core Model)
*Topic: Markov Chain Monte Carlo & Bubley-Dyer Path Coupling*

### Problem Statement
Consider the hard-core lattice gas on graph $G$ with max degree $\Delta$ and fugacity $\lambda > 0$.
1. Set up the Bubley-Dyer path coupling for single-site Glauber dynamics.
2. Prove that if $\lambda < \frac{1}{\Delta - 1}$, the mixing time satisfies $t_{\text{mix}}(\epsilon) = O(n \ln(n/\epsilon))$.

### My Derivation & Proof Scratchpad
```markdown
[Write your metric coupling and contraction factor proof here]
```

---

## Exercise 4 (Level 3 — Analysis: Conductance and Spectral Gap of the Hypercube Random Walk)
*Topic: Cheeger's Inequality & Canonical Paths*

### Problem Statement
Consider the lazy random walk on the $n$-dimensional hypercube $\{0, 1\}^n$.
1. Prove by canonical path routing that the conductance satisfies $\Phi_* = \frac{1}{n}$.
2. Apply Cheeger's inequality $\frac{\Phi_*^2}{2} \le \gamma \le 2\Phi_*$ to bound the spectral gap.

### My Derivation & Proof Scratchpad
```markdown
[Write your canonical path congestion bound here]
```

---

## Exercise 5 (Level 4 — Synthesis: Moser-Tardos Witness Tree Analysis via Entropy Compression)
*Topic: Algorithmic LLL & Galton-Watson Branching Processes*

### Problem Statement
In the Moser-Tardos Resample algorithm:
1. Define a witness tree $\tau$ for an execution log.
2. Prove that the probability that a fixed witness tree appears in the log is at most $\prod_{v \in V(\tau)} p(A_v)$.
3. Use Galton-Watson branching bounds to prove expected termination in $O(m)$ steps.

### My Derivation & Proof Scratchpad
```markdown
[Write your witness tree lemma and branching process bound here]
```

---

## Exercise 6 (Level 5 — Research Frontier: Overlap Gap Property in Random Independent Sets)
*Topic: Replica Symmetry Breaking & Algorithmic Phase Transitions*

### Problem Statement
In random graphs $G(n, d/n)$, consider independent sets of size $k = \alpha n$.
1. Compute the second moment of the number of pairs of independent sets with overlap intersection $r = |I_1 \cap I_2| / n$.
2. Prove that the overlap distribution exhibits a forbidden gap $(r_1, r_2)$, and explain why this rules out all local stable search algorithms.

### My Derivation & Proof Scratchpad
```markdown
[Write your second moment overlap derivation and OGP obstruction proof here]
```
