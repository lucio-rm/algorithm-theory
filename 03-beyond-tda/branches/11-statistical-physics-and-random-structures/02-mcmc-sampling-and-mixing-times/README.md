# Sub-Branch 11.2: MCMC Sampling and Mixing Times

**Parent Branch**: [`../`](../README.md) (Statistical Physics and Random Structures)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Markov Chain Monte Carlo (MCMC) generates random samples from complex high-dimensional distributions $\pi$ where direct enumeration is impossible (e.g. counting graph colorings, independent sets, or estimating partition functions). The central theoretical challenge is bounding the **mixing time** $t_{\text{mix}}(\varepsilon)$: the number of steps required for the chain distribution $P^t(x, \cdot)$ to be within $\varepsilon$ total variation distance of the stationary distribution $\pi$.

---

## 2. Mathematical Formalization

### 2.1 Coupling and Path Coupling (Bubley-Dyer 1997)
A **coupling** of a Markov chain on state space $\Omega$ is a joint Markov chain $(X_t, Y_t)$ such that marginally $X_t$ and $Y_t$ evolve according to the original chain transitions, and if $X_t = Y_t$ then $X_{t+1} = Y_{t+1}$.
- By the Coupling Lemma: $\|P^t(x, \cdot) - \pi\|_{\text{TV}} \le \Pr[X_t \ne Y_t]$.
- **Path Coupling**: It suffices to define the coupling only for adjacent pairs of states in a metric graph on $\Omega$. If $\mathbb{E}[d(X_{t+1}, Y_{t+1}) \mid X_t, Y_t] \le (1 - \kappa) d(X_t, Y_t)$ for $\kappa > 0$, then:
  $$t_{\text{mix}}(\varepsilon) \le \frac{\ln(\text{diam}(\Omega) / \varepsilon)}{\kappa}$$
This proves polynomial mixing times for Glauber dynamics on $q$-colorings when $q > 2\Delta$ and independent sets when $\Delta \le 4$.

### 2.2 Spectral Independence on High-Dimensional Expanders (Anari et al. 2020)
A distribution $\mu$ on subsets of size $k$ is **spectrally independent** if for all conditionings, the pairwise influence matrix has maximum eigenvalue bounded by a constant.
- Recent breakthrough: Proved that Glauber dynamics mixes in $O(n \log n)$ time for the random cluster model and independent sets on graphs up to the tree uniqueness threshold.

---

## 3. Enterprise Applications

- **Bayesian Machine Learning (Stan / PyMC)**: Hamiltonian Monte Carlo (HMC) sampling posterior parameter distributions for clinical trial analysis.
- **Statistical Physics Simulation (LAMMPS)**: Simulating molecular dynamics phase equilibria and protein folding pathways.
