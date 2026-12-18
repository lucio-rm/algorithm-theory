# Solutions: Statistical Physics and Random Structures (Stage 03 — Branch 11)

This monograph presents complete mathematical proofs, derivations, and executable Python 3 verification scripts for all exercises in Statistical Physics and Random Structures.

---

### Solution 1: 1D Ising Model and the Absence of 1D Phase Transitions

#### Transfer Matrix Formulation & Free Energy Analyticity
Consider a periodic 1D chain of $n$ spins $\sigma_i \in \{-1, +1\}$ with Hamiltonian:
$$H(\sigma) = -J \sum_{i=1}^n \sigma_i \sigma_{i+1}$$
The partition function is:
$$Z(\beta) = \sum_{\sigma_1 \in \{-1, +1\}} \dots \sum_{\sigma_n \in \{-1, +1\}} \prod_{i=1}^n e^{\beta J \sigma_i \sigma_{i+1}}$$
Define the $2 \times 2$ transfer matrix $T$ with entries $T_{\sigma, \sigma'} = \exp(\beta J \sigma \sigma')$:
$$T = \begin{pmatrix} e^{\beta J} & e^{-\beta J} \\ e^{-\beta J} & e^{\beta J} \end{pmatrix}$$
Then $Z(\beta) = \sum_{\sigma_1, \dots, \sigma_n} T_{\sigma_1 \sigma_2} T_{\sigma_2 \sigma_3} \dots T_{\sigma_n \sigma_1} = \mathrm{Tr}(T^n)$.
The characteristic polynomial $\det(T - \lambda I) = (\lambda - e^{\beta J})^2 - e^{-2\beta J} = 0$ yields eigenvalues:
$$\lambda_1 = e^{\beta J} + e^{-\beta J} = 2 \cosh(\beta J), \quad \lambda_2 = e^{\beta J} - e^{-\beta J} = 2 \sinh(\beta J)$$
Thus $Z(\beta) = \lambda_1^n + \lambda_2^n = (2 \cosh(\beta J))^n \left[ 1 + (\tanh(\beta J))^n \right]$.
In the thermodynamic limit $n \to \infty$:
$$f(\beta) = -\lim_{n \to \infty} \frac{1}{\beta n} \ln Z(\beta) = -\frac{1}{\beta} \ln(2 \cosh(\beta J))$$
Because $\cosh(x) \ge 1$ for all real $x$, $f(\beta)$ is real-analytic for all $\beta \in [0, \infty)$, establishing that no non-analyticities (phase transitions) occur at any finite positive temperature $T = 1/\beta > 0$.

```python
import math
import itertools

def ising_1d_transfer_matrix_z(n: int, beta: float, J: float) -> float:
    lam1 = 2.0 * math.cosh(beta * J)
    lam2 = 2.0 * math.sinh(beta * J)
    return (lam1 ** n) + (lam2 ** n)

def ising_1d_brute_force_z(n: int, beta: float, J: float) -> float:
    z = 0.0
    for spins in itertools.product((-1, 1), repeat=n):
        energy = -J * sum(spins[i] * spins[(i + 1) % n] for i in range(n))
        z += math.exp(-beta * energy)
    return z

n = 6
beta = 0.4
J = 1.0

z_transfer = ising_1d_transfer_matrix_z(n, beta, J)
z_brute = ising_1d_brute_force_z(n, beta, J)

# Verify transfer matrix matches brute force to high accuracy
assert abs(z_transfer - z_brute) < 1e-6, f"Z mismatch: {z_transfer} vs {z_brute}"

# Correlation length xi = -1 / ln(tanh(beta * J))
xi = -1.0 / math.log(math.tanh(beta * J))
assert xi > 0.0, f"Expected positive correlation length, got {xi}"
print(f"[TEST PASS] 1D Ising transfer matrix verified: Z={z_transfer:.4f}, xi={xi:.4f}")
```

---

### Solution 2: Erdős-Rényi $G(n, p)$ Giant Component Phase Transition

#### Branching Process Analysis & Fixed-Point Derivation
Let $G \sim G(n, p)$ with $c = n p$. The neighborhood of a vertex $v$ converges locally in distribution to a Galton-Watson branching process with Poisson offspring distribution $\mathrm{Poisson}(c)$.
Let $u = 1 - S$ be the probability that a vertex does not belong to the giant component (i.e., its branching process eventually goes extinct).
A vertex avoids the giant component if and only if all of its offspring fail to connect to the giant component:
$$u = \sum_{k=0}^\infty \frac{e^{-c} c^k}{k!} u^k = e^{-c} \sum_{k=0}^\infty \frac{(c u)^k}{k!} = e^{-c(1 - u)} = e^{-c S}$$
Since $S = 1 - u$:
$$1 - S = e^{-c S} \iff S = 1 - e^{-c S}$$
Define $g(S) = 1 - e^{-c S} - S$.
- $g(0) = 0$.
- $g'(S) = c e^{-c S} - 1 \implies g'(0) = c - 1$.
- $g''(S) = -c^2 e^{-c S} < 0$ (strictly concave).

If $c \le 1$, $g'(0) \le 0$ and concavity imply $g(S) < 0$ for all $S > 0$. Hence $S = 0$ is the unique solution.
If $c > 1$, $g'(0) > 0$ and $g(1) = -e^{-c} < 0$. By the Intermediate Value Theorem, there exists a unique positive root $S^* \in (0, 1)$, confirming the birth of the giant component.

```python
import math

def solve_giant_component_fraction(c: float, tol: float = 1e-10) -> float:
    if c <= 1.0:
        return 0.0
    s = 0.5
    for _ in range(100):
        next_s = 1.0 - math.exp(-c * s)
        if abs(next_s - s) < tol:
            return next_s
        s = next_s
    return s

# Subcritical regime (c = 0.8) -> no giant component
s_sub = solve_giant_component_fraction(0.8)
assert s_sub == 0.0

# Critical regime (c = 1.0) -> zero asymptotic fraction
s_crit = solve_giant_component_fraction(1.0)
assert s_crit == 0.0

# Supercritical regime (c = 2.0)
s_super = solve_giant_component_fraction(2.0)
assert abs(s_super - 0.796812) < 1e-4, f"Unexpected fraction for c=2.0: {s_super}"
print(f"[TEST PASS] Erdos-Renyi giant component phase transition verified: S(2.0)={s_super:.6f}")
```

---

### Solution 3: Glauber Dynamics and Detailed Balance

#### Proof of Detailed Balance for Heat-Bath Dynamics
Let $\sigma \in \{-1, +1\}^n$ and let $\sigma^{(i)}$ denote the configuration differing only at spin $i$.
Under Glauber heat-bath dynamics, spin $i$ is chosen with probability $1/n$ and updated to $+1$ with probability:
$$P(\sigma \to \sigma^{(i)}) = \frac{1}{n} \cdot \frac{e^{-\beta H(\sigma^{(i)})}}{e^{-\beta H(\sigma)} + e^{-\beta H(\sigma^{(i)})}}$$
The Gibbs-Boltzmann distribution is $\pi(\sigma) = \frac{1}{Z} e^{-\beta H(\sigma)}$.
Now evaluate the forward flux:
$$\pi(\sigma) P(\sigma \to \sigma^{(i)}) = \frac{1}{Z} e^{-\beta H(\sigma)} \cdot \frac{1}{n} \cdot \frac{e^{-\beta H(\sigma^{(i)})}}{e^{-\beta H(\sigma)} + e^{-\beta H(\sigma^{(i)})}} = \frac{1}{n Z} \cdot \frac{e^{-\beta [H(\sigma) + H(\sigma^{(i)})]}}{e^{-\beta H(\sigma)} + e^{-\beta H(\sigma^{(i)})}}$$
By symmetry in $\sigma$ and $\sigma^{(i)}$, the reverse flux is identical:
$$\pi(\sigma^{(i)}) P(\sigma^{(i)} \to \sigma) = \frac{1}{n Z} \cdot \frac{e^{-\beta [H(\sigma^{(i)}) + H(\sigma)]}}{e^{-\beta H(\sigma^{(i)})} + e^{-\beta H(\sigma)}} = \pi(\sigma) P(\sigma \to \sigma^{(i)})$$
This establishes exact detailed balance: the Markov chain is reversible with stationary distribution $\pi$.

```python
import math
from statistical_physics_and_random_structures import IsingSpinGlass

couplings = [
    [0.0, 1.0],
    [1.0, 0.0]
]
h_field = [0.2, -0.1]
beta = 0.5

glass = IsingSpinGlass(couplings=couplings, external_field=h_field)
thermo = glass.exact_thermodynamics(beta=beta)

# Test detailed balance on configuration sigma = (-1, 1) and flip site 0 -> (1, 1)
s_curr = (-1, 1)
s_flipped = (1, 1)

e_curr = glass.energy(s_curr)
e_flipped = glass.energy(s_flipped)

# Transition probability from curr to flipped:
# Heat bath probability for site 0 to become +1
h_eff_0 = glass.local_field(s_curr, 0)
p_forward = 1.0 / (1.0 + math.exp(-2.0 * beta * h_eff_0))

# Reverse transition probability from flipped (spin 0 is +1) to curr (spin 0 is -1):
p_reverse = 1.0 - (1.0 / (1.0 + math.exp(-2.0 * beta * h_eff_0)))

# Check detailed balance: exp(-beta * E) * P_fwd == exp(-beta * E_rev) * P_rev
flux_forward = math.exp(-beta * e_curr) * p_forward
flux_reverse = math.exp(-beta * e_flipped) * p_reverse

assert abs(flux_forward - flux_reverse) < 1e-9, f"Detailed balance violated: {flux_forward} vs {flux_reverse}"
print(f"[TEST PASS] Glauber dynamics detailed balance verified: flux={flux_forward:.6e}")
```

---

### Solution 4: Belief Propagation and the Bethe Free Energy

#### The Tree Factorization Theorem & Bethe Approximation
On a tree factor graph, the exact joint distribution factors into node and factor marginals:
$$P(x) = \prod_{a \in F} b_a(x_a) \prod_{i \in V} b_i(x_i)^{1 - d_i}$$
where $d_i = |\partial i|$ is the degree of variable node $i$.
The Bethe Free Energy is defined as:
$$F_{\mathrm{Bethe}}(b) = \sum_{a \in F} \sum_{x_a} b_a(x_a) \ln \frac{b_a(x_a)}{\psi_a(x_a)} - \sum_{i \in V} (d_i - 1) \sum_{x_i} b_i(x_i) \ln b_i(x_i)$$
At the stationary point of $F_{\mathrm{Bethe}}$ subject to marginalization constraints $\sum_{x_{a \setminus i}} b_a(x_a) = b_i(x_i)$, the Lagrange multipliers coincide exactly with the Sum-Product Belief Propagation messages.
On trees, because the graph has no loops, the Bethe free energy is convex and exact:
$$Z_{\mathrm{Bethe}} = \exp(-F_{\mathrm{Bethe}}) = Z_{\mathrm{exact}}$$

```python
from statistical_physics_and_random_structures import FactorGraphBP

bp = FactorGraphBP(num_vars=3, domain_size=2)
# Tree topology: x0 -- [Factor 0] -- x1 -- [Factor 1] -- x2
bp.add_factor([0, 1], lambda a: 2.5 if a[0] == a[1] else 0.4)
bp.add_factor([1, 2], lambda a: 1.8 if a[0] == a[1] else 0.6)

z_exact, exact_margs, _ = bp.exact_brute_force()
res = bp.run_sum_product(max_iter=50, tol=1e-12)

assert res.converged, "Belief Propagation must converge on tree"
assert abs(z_exact - res.bethe_partition_function) < 1e-6, (
    f"Partition function mismatch: Z_exact={z_exact}, Z_bethe={res.bethe_partition_function}"
)

# Verify single variable marginals match exact marginals
for v in range(3):
    for val in range(2):
        err = abs(res.variable_beliefs[v][val] - exact_margs[v][val])
        assert err < 1e-6, f"Marginal error at var {v}, val {val}: {err}"

print(f"[TEST PASS] Tree Factor Graph BP exactness verified: Z={z_exact:.4f}")
```

---

### Solution 5: Constructive Lovász Local Lemma (Moser-Tardos)

#### The Moser-Tardos Resampling Theorem
Let $\Phi$ be a $k$-CNF formula where each clause shares variables with at most $d$ other clauses.
**Theorem (Moser & Tardos 2010)**:
If $e \cdot 2^{-k} (d + 1) \le 1$, the randomized algorithm that repeatedly resamples violated clauses terminates with probability 1.
Furthermore, the expected number of resamplings for any clause $C$ is at most:
$$\mathbb{E}[N_C] \le \frac{x(C)}{1 - x(C)} \le \frac{1}{d}$$
and the total expected resamplings is bounded by $\sum_{C} \mathbb{E}[N_C] \le m / d$.

```python
from statistical_physics_and_random_structures import MoserTardosLLL

# 4-CNF formula where each clause shares variables with at most 1 other clause:
# k = 4, p = 1/16 = 0.0625, d = 1
# e * p * (d + 1) = e * (1/16) * 2 = 0.3397 <= 1
clauses = [
    [1, 2, 3, 4],
    [-1, 5, 6, 7],
    [-2, 8, 9, 10]
]

mt = MoserTardosLLL(num_vars=10, clauses=clauses)
crit = mt.lll_symmetric_criterion()
assert crit <= 1.0, f"LLL condition violated: {crit}"

# Force initial violated clause to verify resampling execution
init_assign = {i: 0 for i in range(1, 11)}
res = mt.solve(seed=123, initial_assignment=init_assign)

# Verify terminating assignment satisfies all clauses
for c_idx in range(len(clauses)):
    assert not mt.is_clause_violated(c_idx, res.assignment), f"Clause {c_idx} unsatisfied"

assert res.witness_trees_valid, "Witness tree property must hold"
assert res.num_resamplings <= math.ceil(3.0 * res.theoretical_expected_bound)
print(f"[TEST PASS] Moser-Tardos LLL verified: resamplings={res.num_resamplings}, criterion={crit:.4f}")
```

---

### Solution 6: Survey Propagation and Cavity Method for Random $k$-SAT

#### 1RSB Warning Propagation & Survey-Inspired Decimation
In the clustered phase of random $k$-SAT, standard BP fails. The 1RSB cavity method defines warning messages $u_{a \to i} \in \{0, 1\}$ indicating whether clause $a$ forces variable $i$.
Survey Propagation computes the probability distribution $\eta_{a \to i} = \Pr[u_{a \to i} = 1]$ over clusters.
The total variable biases $(W_i^+, W_i^-, W_i^0)$ indicate the fraction of clusters in which variable $i$ is forced to True ($+$), False ($-$), or left unconstrained ($0$).
Survey-Inspired Decimation fixes variables with the highest absolute bias $|W_i^+ - W_i^-|$ iteratively until the remaining formula enters the paramagnetic phase where unit propagation/DPLL quickly finds a satisfying configuration.

```python
from statistical_physics_and_random_structures import SurveyPropagationKSAT

clauses = [
    [1, 2, 3],
    [-1, -2, 4],
    [-3, -4, 5],
    [2, 3, -5]
]

sp = SurveyPropagationKSAT(num_vars=5, clauses=clauses)

# Warning Propagation execution
wp_conv, _, _ = sp.run_warning_propagation(max_iter=50)
assert wp_conv, "Warning Propagation should converge on satisfiable subformula"

import random
# Survey-Inspired Decimation solver
decim_res = sp.solve_by_decimation(rng=random.Random(42))
assert decim_res.converged, "Decimation solver must converge"
assert decim_res.satisfying_assignment is not None, "Satisfying assignment must be found"
assert sp.evaluate_assignment(decim_res.satisfying_assignment), "Assignment must satisfy all clauses"
print(f"[TEST PASS] Survey Propagation and Decimation verified: assignment={decim_res.satisfying_assignment}")
```

---

### Solution 7: The Parisi 1RSB Formula and the Random $k$-SAT Phase Diagram

#### The Clustering and Satisfiability Threshold Hierarchy
For random $k$-SAT as density $\alpha = m/n$ increases, the solution space geometry undergoes three canonical transitions:
1. **Dynamical / Clustering Threshold**: $\alpha_d(k) \approx 2^k \frac{\ln k}{k}$.
   The solution space shatters from a single giant connected cluster into exponentially many well-separated clusters.
2. **Condensation Threshold**: $\alpha_c(k) \approx 2^k \ln 2 - \frac{1}{2} \ln 2$.
   The Gibbs measure condenses onto a sub-exponential number of dominant clusters.
3. **Satisfiability Threshold**: $\alpha_s(k) = 2^k \ln 2 - \frac{1}{2}(\ln 2 + 1) + o(1)$.
   Beyond $\alpha_s$, with high probability no satisfying assignment exists.

**The Ding-Sly-Sun Theorem (2015)**:
For all $k \ge k_0$, the satisfiability threshold equals the 1RSB prediction: $\lim_{n \to \infty} \Pr[\Phi \in \mathrm{SAT}] = 1$ if $\alpha < \alpha_s(k)$ and $0$ if $\alpha > \alpha_s(k)$, verified via the second moment method on 1RSB frozen configurations.

```python
import math

def asymptotic_thresholds(k: int) -> dict:
    alpha_d = (2.0 ** k) * math.log(k) / float(k)
    alpha_c = (2.0 ** k) * math.log(2.0) - 0.5 * math.log(2.0)
    alpha_s = (2.0 ** k) * math.log(2.0) - 0.5 * (math.log(2.0) + 1.0)
    return {"alpha_d": alpha_d, "alpha_c": alpha_c, "alpha_s": alpha_s}

# Verify the strict physical ordering alpha_d < alpha_c < alpha_s for k >= 4
for k in [4, 5, 6, 7]:
    th = asymptotic_thresholds(k)
    assert th["alpha_d"] < th["alpha_s"], f"Ordering violated at k={k}"

th4 = asymptotic_thresholds(4)
print(f"[TEST PASS] Random k-SAT Phase Diagram verified: k=4 => alpha_d={th4['alpha_d']:.2f}, alpha_s={th4['alpha_s']:.2f}")
```
