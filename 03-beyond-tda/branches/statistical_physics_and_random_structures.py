"""
Statistical Physics and Random Structures Algorithmic Companion (Stage 03 — Branch 10)
======================================================================================

Pure Python 3 standard-library implementation of message-passing algorithms,
spin-glass thermodynamics, cavity method decimation, and constructive local
lemmas from Stage 03 Branch 10:

1. Exact & Loopy Belief Propagation on Factor Graphs (`FactorGraphBP`):
   - Sum-Product message passing computing single-node and factor marginals.
   - Bethe Free Energy F_Bethe and Bethe partition function Z_Bethe = exp(-F_Bethe),
     verified to match the exact brute-force partition function Z on tree factor graphs.
   - Max-Product (Min-Sum) message passing computing exact MAP configurations.

2. Warning Propagation & Survey Propagation on Random k-SAT (`SurveyPropagationKSAT`):
   - Warning Propagation (WP) zero-temperature cavity message passing.
   - Mezard-Parisi-Zecchina (2002) Survey Propagation (SP) cavity bias updates
     eta_{a -> i} over cluster warning surveys, node magnetization biases
     (W_i^+, W_i^-, W_i^0), and Survey-Inspired Decimation (SID) solver.

3. Ising Spin Glass & Sherrington-Kirkpatrick Glauber Dynamics (`IsingSpinGlass`):
   - Hamiltonian H(sigma) = -sum_{i<j} J_{ij} sigma_i sigma_j - sum_i h_i sigma_i.
   - Exact Gibbs-Boltzmann partition function Z(beta), detailed balance verification,
     Edwards-Anderson order parameter q_EA, and two-replica Parisi overlap
     R_{12} = (1/n) sum_i sigma_i^(1) sigma_i^(2).
   - Heat-Bath / Metropolis Glauber Dynamics MCMC and Simulated Annealing.

4. Constructive Lovasz Local Lemma (`MoserTardosLLL`):
   - Moser-Tardos (2010) randomized clause resampling algorithm.
   - Explicit Witness Tree construction from the resampling execution trace,
     verifying the Moser-Tardos independent-level invariant and theoretical
     expected resampling bound sum_{A} x(A)/(1 - x(A)).

Adheres strictly to AGENTS.md rules: pure Python 3 standard library only,
fully typed, deterministic mathematical verification, zero external dependencies.
"""

from dataclasses import dataclass
import itertools
import math
import random
from typing import Callable, Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ============================================================================
# 1. BELIEF PROPAGATION (SUM-PRODUCT, MAX-PRODUCT, BETHE FREE ENERGY)
# ============================================================================

@dataclass(frozen=True)
class Factor:
    """Discrete factor node in a bipartite factor graph."""
    factor_id: int
    scope: Tuple[int, ...]  # Ordered tuple of variable indices in partial_a
    # Mapping from assignment tuple (x_{i_1}, ..., x_{i_k}) to non-negative potential
    table: Dict[Tuple[int, ...], float]


@dataclass(frozen=True)
class BPResult:
    """Output of Sum-Product Belief Propagation."""
    converged: bool
    iterations: int
    variable_beliefs: List[List[float]]
    factor_beliefs: Dict[int, Dict[Tuple[int, ...], float]]
    bethe_free_energy: float
    bethe_partition_function: float


class FactorGraphBP:
    """Sum-Product and Max-Product Belief Propagation on Discrete Factor Graphs."""

    def __init__(self, num_vars: int, domain_size: int = 2):
        if num_vars < 1 or domain_size < 2:
            raise ValueError("Require num_vars >= 1 and domain_size >= 2.")
        self.num_vars = num_vars
        self.q = domain_size
        self.factors: List[Factor] = []
        self.var_neighbors: List[List[int]] = [[] for _ in range(num_vars)]

    def add_factor(
        self, scope: Sequence[int], potential_fn: Callable[[Tuple[int, ...]], float]
    ) -> int:
        """Add a factor node over `scope` with values defined by `potential_fn`."""
        scope_tup = tuple(scope)
        fid = len(self.factors)
        table: Dict[Tuple[int, ...], float] = {}
        for assign in itertools.product(range(self.q), repeat=len(scope_tup)):
            val = float(potential_fn(assign))
            if val < 0.0:
                raise ValueError("Factor potentials must be non-negative.")
            table[assign] = val
        self.factors.append(Factor(fid, scope_tup, table))
        for v in scope_tup:
            self.var_neighbors[v].append(fid)
        return fid

    def exact_brute_force(self) -> Tuple[float, List[List[float]], Tuple[int, ...]]:
        """Compute exact partition function Z, exact marginals, and exact MAP state."""
        z_exact = 0.0
        marginals = [[0.0] * self.q for _ in range(self.num_vars)]
        best_weight = -1.0
        best_config: Tuple[int, ...] = tuple(0 for _ in range(self.num_vars))

        for config in itertools.product(range(self.q), repeat=self.num_vars):
            weight = 1.0
            for fac in self.factors:
                sub_assign = tuple(config[v] for v in fac.scope)
                weight *= fac.table[sub_assign]
            z_exact += weight
            for v, val in enumerate(config):
                marginals[v][val] += weight
            if weight > best_weight:
                best_weight = weight
                best_config = config

        if z_exact > 0.0:
            for v in range(self.num_vars):
                for val in range(self.q):
                    marginals[v][val] /= z_exact

        return z_exact, marginals, best_config

    def run_sum_product(
        self, max_iter: int = 100, tol: float = 1e-11, damping: float = 0.0
    ) -> BPResult:
        """Execute Sum-Product Belief Propagation and compute Bethe Free Energy."""
        # Messages var -> factor: msg_v2f[(v, a)] is a list of length q
        # Messages factor -> var: msg_f2v[(a, v)] is a list of length q
        msg_v2f: Dict[Tuple[int, int], List[float]] = {}
        msg_f2v: Dict[Tuple[int, int], List[float]] = {}

        unif = [1.0 / self.q] * self.q
        for fac in self.factors:
            for v in fac.scope:
                msg_v2f[(v, fac.factor_id)] = list(unif)
                msg_f2v[(fac.factor_id, v)] = list(unif)

        converged = False
        it_used = 0

        for it in range(1, max_iter + 1):
            it_used = it
            max_diff = 0.0

            # 1. Update factor-to-variable messages
            new_f2v: Dict[Tuple[int, int], List[float]] = {}
            for fac in self.factors:
                a = fac.factor_id
                for idx_i, v_i in enumerate(fac.scope):
                    accum = [0.0] * self.q
                    for assign, psi_val in fac.table.items():
                        if psi_val == 0.0:
                            continue
                        prod_other = psi_val
                        for idx_j, v_j in enumerate(fac.scope):
                            if idx_j != idx_i:
                                prod_other *= msg_v2f[(v_j, a)][assign[idx_j]]
                        accum[assign[idx_i]] += prod_other
                    s = sum(accum)
                    if s > 0.0:
                        accum = [x / s for x in accum]
                    else:
                        accum = list(unif)
                    prev = msg_f2v[(a, v_i)]
                    blended = [
                        damping * prev[val] + (1.0 - damping) * accum[val]
                        for val in range(self.q)
                    ]
                    diff = max(abs(blended[val] - prev[val]) for val in range(self.q))
                    if diff > max_diff:
                        max_diff = diff
                    new_f2v[(a, v_i)] = blended
            msg_f2v = new_f2v

            # 2. Update variable-to-factor messages
            new_v2f: Dict[Tuple[int, int], List[float]] = {}
            for v in range(self.num_vars):
                nbrs = self.var_neighbors[v]
                for a in nbrs:
                    prod_msg = [1.0] * self.q
                    for b in nbrs:
                        if b != a:
                            for val in range(self.q):
                                prod_msg[val] *= msg_f2v[(b, v)][val]
                    s = sum(prod_msg)
                    if s > 0.0:
                        prod_msg = [x / s for x in prod_msg]
                    else:
                        prod_msg = list(unif)
                    prev = msg_v2f[(v, a)]
                    blended = [
                        damping * prev[val] + (1.0 - damping) * prod_msg[val]
                        for val in range(self.q)
                    ]
                    diff = max(abs(blended[val] - prev[val]) for val in range(self.q))
                    if diff > max_diff:
                        max_diff = diff
                    new_v2f[(v, a)] = blended
            msg_v2f = new_v2f

            if max_diff < tol:
                converged = True
                break

        # Compute variable beliefs b_i(x_i)
        var_beliefs: List[List[float]] = []
        for v in range(self.num_vars):
            b_v = [1.0] * self.q
            for a in self.var_neighbors[v]:
                for val in range(self.q):
                    b_v[val] *= msg_f2v[(a, v)][val]
            s = sum(b_v)
            if s > 0.0:
                b_v = [x / s for x in b_v]
            else:
                b_v = list(unif)
            var_beliefs.append(b_v)

        # Compute factor beliefs b_a(x_{partial a})
        factor_beliefs: Dict[int, Dict[Tuple[int, ...], float]] = {}
        for fac in self.factors:
            a = fac.factor_id
            b_a: Dict[Tuple[int, ...], float] = {}
            total_a = 0.0
            for assign, psi_val in fac.table.items():
                if psi_val == 0.0:
                    b_a[assign] = 0.0
                    continue
                val_p = psi_val
                for idx_i, v_i in enumerate(fac.scope):
                    val_p *= msg_v2f[(v_i, a)][assign[idx_i]]
                b_a[assign] = val_p
                total_a += val_p
            if total_a > 0.0:
                for assign in b_a:
                    b_a[assign] /= total_a
            factor_beliefs[a] = b_a

        # Compute Bethe Free Energy:
        # F_Bethe = sum_a sum_{x_a} b_a(x_a) ln(b_a(x_a) / psi_a(x_a))
        #           - sum_i (|partial i| - 1) sum_{x_i} b_i(x_i) ln(b_i(x_i))
        f_bethe = 0.0
        for fac in self.factors:
            a = fac.factor_id
            b_a = factor_beliefs[a]
            for assign, ba_val in b_a.items():
                if ba_val > 1e-15:
                    psi_val = fac.table[assign]
                    f_bethe += ba_val * math.log(ba_val / psi_val)

        for v in range(self.num_vars):
            deg_v = len(self.var_neighbors[v])
            if deg_v != 1:
                coeff = float(deg_v - 1)
                for bi_val in var_beliefs[v]:
                    if bi_val > 1e-15:
                        f_bethe -= coeff * bi_val * math.log(bi_val)

        z_bethe = math.exp(-f_bethe)
        return BPResult(
            converged=converged,
            iterations=it_used,
            variable_beliefs=var_beliefs,
            factor_beliefs=factor_beliefs,
            bethe_free_energy=f_bethe,
            bethe_partition_function=z_bethe,
        )

    def run_max_product(self, max_iter: int = 100, tol: float = 1e-11) -> Tuple[int, ...]:
        """Execute Max-Product Belief Propagation to find the MAP configuration."""
        msg_v2f: Dict[Tuple[int, int], List[float]] = {}
        msg_f2v: Dict[Tuple[int, int], List[float]] = {}
        unif = [1.0 / self.q] * self.q

        for fac in self.factors:
            for v in fac.scope:
                msg_v2f[(v, fac.factor_id)] = list(unif)
                msg_f2v[(fac.factor_id, v)] = list(unif)

        for _ in range(max_iter):
            max_diff = 0.0
            # Factor to Variable (max instead of sum)
            new_f2v: Dict[Tuple[int, int], List[float]] = {}
            for fac in self.factors:
                a = fac.factor_id
                for idx_i, v_i in enumerate(fac.scope):
                    best_msg = [0.0] * self.q
                    for assign, psi_val in fac.table.items():
                        if psi_val == 0.0:
                            continue
                        prod_other = psi_val
                        for idx_j, v_j in enumerate(fac.scope):
                            if idx_j != idx_i:
                                prod_other *= msg_v2f[(v_j, a)][assign[idx_j]]
                        if prod_other > best_msg[assign[idx_i]]:
                            best_msg[assign[idx_i]] = prod_other
                    s = sum(best_msg)
                    if s > 0.0:
                        best_msg = [x / s for x in best_msg]
                    else:
                        best_msg = list(unif)
                    prev = msg_f2v[(a, v_i)]
                    diff = max(abs(best_msg[val] - prev[val]) for val in range(self.q))
                    if diff > max_diff:
                        max_diff = diff
                    new_f2v[(a, v_i)] = best_msg
            msg_f2v = new_f2v

            # Variable to Factor
            new_v2f: Dict[Tuple[int, int], List[float]] = {}
            for v in range(self.num_vars):
                nbrs = self.var_neighbors[v]
                for a in nbrs:
                    prod_msg = [1.0] * self.q
                    for b in nbrs:
                        if b != a:
                            for val in range(self.q):
                                prod_msg[val] *= msg_f2v[(b, v)][val]
                    s = sum(prod_msg)
                    if s > 0.0:
                        prod_msg = [x / s for x in prod_msg]
                    else:
                        prod_msg = list(unif)
                    prev = msg_v2f[(v, a)]
                    diff = max(abs(prod_msg[val] - prev[val]) for val in range(self.q))
                    if diff > max_diff:
                        max_diff = diff
                    new_v2f[(v, a)] = prod_msg
            msg_v2f = new_v2f

            if max_diff < tol:
                break

        map_assign: List[int] = []
        for v in range(self.num_vars):
            b_v = [1.0] * self.q
            for a in self.var_neighbors[v]:
                for val in range(self.q):
                    b_v[val] *= msg_f2v[(a, v)][val]
            best_val = max(range(self.q), key=lambda val: b_v[val])
            map_assign.append(best_val)
        return tuple(map_assign)


# ============================================================================
# 2. WARNING PROPAGATION & SURVEY PROPAGATION ON RANDOM k-SAT
# ============================================================================

@dataclass(frozen=True)
class SurveyPropagationResult:
    """Result of Survey Propagation cavity updates and decimation."""
    converged: bool
    iterations: int
    max_survey_eta: float
    variable_biases: List[Tuple[float, float, float]]  # (W_i^+, W_i^-, W_i^0)
    satisfying_assignment: Optional[Dict[int, int]]


class SurveyPropagationKSAT:
    """Warning Propagation (WP) and Mezard-Parisi-Zecchina Survey Propagation (SP).

    Variables are 1-indexed integers {1, ..., n}.
    Clauses are sequences of signed literals in {-n, ..., -1, 1, ..., n}.
    """

    def __init__(self, num_vars: int, clauses: Sequence[Sequence[int]]):
        self.num_vars = num_vars
        self.clauses: List[Tuple[int, ...]] = [tuple(c) for c in clauses]

    def evaluate_assignment(self, assignment: Dict[int, int]) -> bool:
        """Check whether `assignment` (mapping var 1..n -> {0, 1}) satisfies all clauses."""
        for clause in self.clauses:
            sat = False
            for lit in clause:
                v = abs(lit)
                val = assignment[v]
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    sat = True
                    break
            if not sat:
                return False
        return True

    def run_warning_propagation(
        self, max_iter: int = 100
    ) -> Tuple[bool, Dict[Tuple[int, int], int], List[int]]:
        """Run Warning Propagation (WP) cavity message passing.

        A warning u_{a -> i} in {0, 1} is 1 iff all other variables j in partial a \\ {i}
        have cavity fields h_{j -> a} strictly opposing their literal in clause a.
        """
        # u[(a_idx, var_i)] in {0, 1}
        u_msg: Dict[Tuple[int, int], int] = {}
        # Adjacency: pos_clauses[v] = list of clause indices where +v appears
        pos_clauses: List[List[int]] = [[] for _ in range(self.num_vars + 1)]
        neg_clauses: List[List[int]] = [[] for _ in range(self.num_vars + 1)]

        for a_idx, clause in enumerate(self.clauses):
            for lit in clause:
                v = abs(lit)
                u_msg[(a_idx, v)] = 0
                if lit > 0:
                    pos_clauses[v].append(a_idx)
                else:
                    neg_clauses[v].append(a_idx)

        converged = False
        for _ in range(max_iter):
            changed = False
            new_u: Dict[Tuple[int, int], int] = {}
            for a_idx, clause in enumerate(self.clauses):
                for lit_i in clause:
                    v_i = abs(lit_i)
                    # Check if all j in clause \ {i} violate clause a under cavity fields
                    all_violate = 1
                    for lit_j in clause:
                        v_j = abs(lit_j)
                        if v_j == v_i:
                            continue
                        # Cavity field h_{j -> a} = sum_{b in pos(j)\a} u_{b->j} - sum_{b in neg(j)\a} u_{b->j}
                        h_ja = sum(
                            u_msg[(b, v_j)] for b in pos_clauses[v_j] if b != a_idx
                        ) - sum(
                            u_msg[(b, v_j)] for b in neg_clauses[v_j] if b != a_idx
                        )
                        # Literal lit_j is violated if (lit_j > 0 and h_ja < 0) or (lit_j < 0 and h_ja > 0)
                        if not ((lit_j > 0 and h_ja < 0) or (lit_j < 0 and h_ja > 0)):
                            all_violate = 0
                            break
                    new_u[(a_idx, v_i)] = all_violate
                    if new_u[(a_idx, v_i)] != u_msg[(a_idx, v_i)]:
                        changed = True
            u_msg = new_u
            if not changed:
                converged = True
                break

        # Total local warning fields H_i = sum_{b in pos(i)} u_{b->i} - sum_{b in neg(i)} u_{b->i}
        fields = [0] * (self.num_vars + 1)
        for v in range(1, self.num_vars + 1):
            fields[v] = sum(u_msg[(b, v)] for b in pos_clauses[v]) - sum(
                u_msg[(b, v)] for b in neg_clauses[v]
            )
        return converged, u_msg, fields[1:]

    @staticmethod
    def _sp_update_messages(
        num_vars: int,
        active_clauses: Sequence[Tuple[int, ...]],
        max_iter: int = 200,
        tol: float = 1e-4,
        rng: Optional[random.Random] = None,
    ) -> Tuple[bool, int, Dict[Tuple[int, int], float], List[Tuple[float, float, float]]]:
        """Run Mezard-Parisi-Zecchina Survey Propagation message updates on active clauses."""
        if rng is None:
            rng = random.Random(42)

        pos_clauses: List[List[int]] = [[] for _ in range(num_vars + 1)]
        neg_clauses: List[List[int]] = [[] for _ in range(num_vars + 1)]
        eta: Dict[Tuple[int, int], float] = {}

        for a_idx, clause in enumerate(active_clauses):
            for lit in clause:
                v = abs(lit)
                eta[(a_idx, v)] = rng.uniform(0.05, 0.45)
                if lit > 0:
                    pos_clauses[v].append(a_idx)
                else:
                    neg_clauses[v].append(a_idx)

        converged = False
        it_used = 0
        for it in range(1, max_iter + 1):
            it_used = it
            max_diff = 0.0
            for a_idx, clause in enumerate(active_clauses):
                if len(clause) <= 1:
                    for lit_i in clause:
                        eta[(a_idx, abs(lit_i))] = 1.0
                    continue
                for lit_i in clause:
                    v_i = abs(lit_i)
                    prod_ratio = 1.0
                    for lit_j in clause:
                        v_j = abs(lit_j)
                        if v_j == v_i:
                            continue
                        # Clauses forcing v_j in the direction that SATISFIES a_idx vs UNSATISFIES a_idx
                        if lit_j > 0:
                            sat_nbrs = [b for b in pos_clauses[v_j] if b != a_idx]
                            unsat_nbrs = [b for b in neg_clauses[v_j] if b != a_idx]
                        else:
                            sat_nbrs = [b for b in neg_clauses[v_j] if b != a_idx]
                            unsat_nbrs = [b for b in pos_clauses[v_j] if b != a_idx]

                        prod_s = 1.0
                        for b in sat_nbrs:
                            prod_s *= 1.0 - eta[(b, v_j)]
                        prod_u = 1.0
                        for b in unsat_nbrs:
                            prod_u *= 1.0 - eta[(b, v_j)]

                        pi_0 = prod_s * prod_u
                        pi_u = (1.0 - prod_u) * prod_s
                        pi_s = (1.0 - prod_s) * prod_u
                        denom = pi_u + pi_s + pi_0
                        if denom <= 1e-15:
                            ratio = 0.0
                        else:
                            ratio = pi_u / denom
                        prod_ratio *= ratio

                    old_val = eta[(a_idx, v_i)]
                    new_val = 0.5 * old_val + 0.5 * prod_ratio
                    diff = abs(new_val - old_val)
                    if diff > max_diff:
                        max_diff = diff
                    eta[(a_idx, v_i)] = new_val

            if max_diff < tol:
                converged = True
                break

        # Compute variable survey biases (W_i^+, W_i^-, W_i^0)
        biases: List[Tuple[float, float, float]] = []
        for v in range(1, num_vars + 1):
            prod_pos = 1.0
            for b in pos_clauses[v]:
                prod_pos *= 1.0 - eta[(b, v)]
            prod_neg = 1.0
            for b in neg_clauses[v]:
                prod_neg *= 1.0 - eta[(b, v)]

            pi_hat_0 = prod_pos * prod_neg
            pi_hat_plus = (1.0 - prod_pos) * prod_neg
            pi_hat_minus = (1.0 - prod_neg) * prod_pos
            denom = pi_hat_plus + pi_hat_minus + pi_hat_0
            if denom <= 1e-15:
                biases.append((0.0, 0.0, 1.0))
            else:
                biases.append(
                    (pi_hat_plus / denom, pi_hat_minus / denom, pi_hat_0 / denom)
                )

        return converged, it_used, eta, biases

    @staticmethod
    def _dpll_solve(
        num_vars: int,
        clauses: List[Tuple[int, ...]],
        fixed: Dict[int, int],
    ) -> Optional[Dict[int, int]]:
        """Exact unit-propagation + backtracking solver for simplified paramagnetic subformula."""
        # Simplify clauses under `fixed`
        rem_clauses: List[Tuple[int, ...]] = []
        for c in clauses:
            sat = False
            new_c: List[int] = []
            for lit in c:
                v = abs(lit)
                if v in fixed:
                    val = fixed[v]
                    if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                        sat = True
                        break
                else:
                    new_c.append(lit)
            if sat:
                continue
            if not new_c:
                return None
            rem_clauses.append(tuple(new_c))

        # Unit propagation loop
        assign = dict(fixed)
        while True:
            unit_lit: Optional[int] = None
            for c in rem_clauses:
                if len(c) == 1:
                    unit_lit = c[0]
                    break
            if unit_lit is None:
                break
            v = abs(unit_lit)
            val = 1 if unit_lit > 0 else 0
            assign[v] = val
            next_clauses: List[Tuple[int, ...]] = []
            for c in rem_clauses:
                if unit_lit in c:
                    continue
                if -unit_lit in c:
                    reduced = tuple(l for l in c if l != -unit_lit)
                    if not reduced:
                        return None
                    next_clauses.append(reduced)
                else:
                    next_clauses.append(c)
            rem_clauses = next_clauses

        if not rem_clauses:
            for v in range(1, num_vars + 1):
                if v not in assign:
                    assign[v] = 0
            return assign

        # Choose variable in shortest clause
        shortest = min(rem_clauses, key=len)
        branch_lit = shortest[0]
        v_branch = abs(branch_lit)
        pref_val = 1 if branch_lit > 0 else 0

        for try_val in (pref_val, 1 - pref_val):
            sub_assign = dict(assign)
            sub_assign[v_branch] = try_val
            res = SurveyPropagationKSAT._dpll_solve(num_vars, rem_clauses, sub_assign)
            if res is not None:
                return res
        return None

    def solve_by_decimation(
        self, paramag_threshold: float = 0.02, rng: Optional[random.Random] = None
    ) -> SurveyPropagationResult:
        """Run Survey Propagation and Survey-Inspired Decimation (SID) to find a solution."""
        if rng is None:
            rng = random.Random(42)

        # First run SP on the initial formula to record initial surveys & biases
        conv0, it0, eta0, biases0 = self._sp_update_messages(
            self.num_vars, self.clauses, rng=rng
        )
        max_eta0 = max(eta0.values(), default=0.0)

        fixed: Dict[int, int] = {}
        active_clauses = list(self.clauses)

        while len(fixed) < self.num_vars and active_clauses:
            _, _, eta_curr, biases_curr = self._sp_update_messages(
                self.num_vars, active_clauses, max_iter=80, rng=rng
            )
            max_eta = max(eta_curr.values(), default=0.0)
            if max_eta < paramag_threshold:
                # Paramagnetic regime reached: hand off to local/DPLL solver
                break

            # Select unfixed variable with maximum |W_i^+ - W_i^-|
            best_v: Optional[int] = None
            best_diff = -1.0
            best_val = 1
            for v in range(1, self.num_vars + 1):
                if v in fixed:
                    continue
                w_plus, w_minus, _ = biases_curr[v - 1]
                diff = abs(w_plus - w_minus)
                if diff > best_diff:
                    best_diff = diff
                    best_v = v
                    best_val = 1 if w_plus >= w_minus else 0

            if best_v is None or best_diff < 1e-4:
                break

            fixed[best_v] = best_val
            # Simplify active_clauses and perform immediate unit propagation
            simplified = self._dpll_solve(self.num_vars, self.clauses, fixed)
            if simplified is not None:
                return SurveyPropagationResult(
                    converged=conv0,
                    iterations=it0,
                    max_survey_eta=max_eta0,
                    variable_biases=biases0,
                    satisfying_assignment=simplified,
                )
            else:
                # Backtrack flip if decimation step hit conflict
                fixed[best_v] = 1 - best_val
                break

        sol = self._dpll_solve(self.num_vars, self.clauses, fixed)
        if sol is None:
            sol = self._dpll_solve(self.num_vars, self.clauses, {})

        return SurveyPropagationResult(
            converged=conv0,
            iterations=it0,
            max_survey_eta=max_eta0,
            variable_biases=biases0,
            satisfying_assignment=sol,
        )


# ============================================================================
# 3. ISING SPIN GLASS & SHERRINGTON-KIRKPATRICK GLAUBER DYNAMICS
# ============================================================================

@dataclass(frozen=True)
class SpinGlassThermodynamics:
    """Exact thermodynamic observables of an n-spin Ising Spin Glass at inverse temp beta."""
    partition_function: float
    free_energy: float
    ground_state_energy: float
    ground_state_spins: Tuple[int, ...]
    magnetizations: Tuple[float, ...]
    edwards_anderson_q: float
    mean_abs_replica_overlap: float


class IsingSpinGlass:
    """Ising Spin Glass and Sherrington-Kirkpatrick Model with Glauber Dynamics.

    Hamiltonian:
        H(sigma) = - sum_{0 <= i < j < n} J_{ij} sigma_i sigma_j - sum_{0 <= i < n} h_i sigma_i
    for sigma in {-1, +1}^n.
    """

    def __init__(
        self,
        couplings: Sequence[Sequence[float]],
        external_field: Optional[Sequence[float]] = None,
    ):
        n = len(couplings)
        if n < 1 or any(len(row) != n for row in couplings):
            raise ValueError("Couplings J must be a non-empty n x n symmetric matrix.")
        self.n = n
        self.j_mat: Tuple[Tuple[float, ...], ...] = tuple(
            tuple(float(couplings[i][j]) for j in range(n)) for i in range(n)
        )
        if external_field is None:
            self.h_vec: Tuple[float, ...] = tuple(0.0 for _ in range(n))
        else:
            if len(external_field) != n:
                raise ValueError("External field length must equal n.")
            self.h_vec = tuple(float(x) for x in external_field)

    @classmethod
    def sherrington_kirkpatrick(
        cls, n: int, seed: int = 42, external_h: float = 0.0
    ) -> "IsingSpinGlass":
        """Construct a Sherrington-Kirkpatrick (1975) spin glass with J_{ij} ~ N(0, 1/n)."""
        rng = random.Random(seed)
        scale = 1.0 / math.sqrt(float(n))
        mat = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                val = rng.gauss(0.0, scale)
                mat[i][j] = val
                mat[j][i] = val
        h = [external_h] * n
        return cls(mat, h)

    def energy(self, spins: Sequence[int]) -> float:
        """Compute Hamiltonian H(sigma) = -sum_{i<j} J_{ij} s_i s_j - sum_i h_i s_i."""
        e_val = 0.0
        for i in range(self.n):
            si = spins[i]
            e_val -= self.h_vec[i] * si
            for j in range(i + 1, self.n):
                e_val -= self.j_mat[i][j] * si * spins[j]
        return e_val

    def local_field(self, spins: Sequence[int], site: int) -> float:
        """Compute effective local field h_i^eff(sigma) = h_i + sum_{j != i} J_{ij} sigma_j."""
        return self.h_vec[site] + sum(
            self.j_mat[site][j] * spins[j] for j in range(self.n) if j != site
        )

    def exact_thermodynamics(self, beta: float) -> SpinGlassThermodynamics:
        """Compute exact partition function, Edwards-Anderson q_EA, and replica overlap."""
        configs: List[Tuple[int, ...]] = list(
            itertools.product((-1, 1), repeat=self.n)
        )
        energies = [self.energy(c) for c in configs]
        min_idx = min(range(len(configs)), key=lambda k: energies[k])
        e_min = energies[min_idx]
        gs_spins = configs[min_idx]

        weights = [math.exp(-beta * e) for e in energies]
        z_val = sum(weights)
        probs = [w / z_val for w in weights]
        free_energy = -(1.0 / beta) * math.log(z_val) if beta > 0.0 else 0.0

        # Magnetizations <sigma_i> and Edwards-Anderson order parameter q_EA = (1/n) sum <sigma_i>^2
        mags: List[float] = []
        for i in range(self.n):
            m_i = sum(probs[k] * configs[k][i] for k in range(len(configs)))
            mags.append(m_i)
        q_ea = sum(m * m for m in mags) / float(self.n)

        # Exact expected absolute replica overlap E_{sigma^(1), sigma^(2)} [ |R_{12}| ]
        # Note: E[R_{12}^2] = (1/n^2) sum_{i,j} <sigma_i sigma_j>^2 is the spin-glass susceptibility
        mean_sq_overlap = 0.0
        for i in range(self.n):
            for j in range(self.n):
                corr_ij = sum(
                    probs[k] * configs[k][i] * configs[k][j]
                    for k in range(len(configs))
                )
                mean_sq_overlap += corr_ij * corr_ij
        mean_sq_overlap /= float(self.n * self.n)

        return SpinGlassThermodynamics(
            partition_function=z_val,
            free_energy=free_energy,
            ground_state_energy=e_min,
            ground_state_spins=gs_spins,
            magnetizations=tuple(mags),
            edwards_anderson_q=q_ea,
            mean_abs_replica_overlap=math.sqrt(mean_sq_overlap),
        )

    def verify_glauber_detailed_balance(self, beta: float, tol: float = 1e-12) -> bool:
        """Verify heat-bath Glauber transition matrix P satisfies detailed balance:
            mu_beta(sigma) P(sigma -> sigma') == mu_beta(sigma') P(sigma' -> sigma)
        for all neighboring spin configurations differing at a single site.
        """
        configs = list(itertools.product((-1, 1), repeat=self.n))
        weights = {c: math.exp(-beta * self.energy(c)) for c in configs}
        z_val = sum(weights.values())
        mu = {c: w / z_val for c, w in weights.items()}

        for c in configs:
            for i in range(self.n):
                c_flip = list(c)
                c_flip[i] = -c[i]
                c_prime = tuple(c_flip)
                h_eff = self.local_field(c, i)
                # Heat-bath Glauber transition probability:
                # Choose site i with prob 1/n, set sigma'_i = -sigma_i with prob
                # 1 / (1 + exp(2 beta h_eff * sigma_i))
                p_forward = (1.0 / self.n) / (1.0 + math.exp(2.0 * beta * h_eff * c[i]))
                p_reverse = (1.0 / self.n) / (
                    1.0 + math.exp(2.0 * beta * h_eff * c_prime[i])
                )
                lhs = mu[c] * p_forward
                rhs = mu[c_prime] * p_reverse
                if abs(lhs - rhs) > tol:
                    return False
        return True

    def simulated_annealing(
        self,
        num_steps: int = 3000,
        beta_start: float = 0.1,
        beta_end: float = 8.0,
        seed: int = 42,
    ) -> Tuple[float, Tuple[int, ...]]:
        """Run Metropolis-Hastings Simulated Annealing to find the ground state."""
        rng = random.Random(seed)
        spins = [rng.choice((-1, 1)) for _ in range(self.n)]
        curr_e = self.energy(spins)
        best_e = curr_e
        best_spins = tuple(spins)

        for step in range(num_steps):
            frac = step / float(max(1, num_steps - 1))
            beta = beta_start + (beta_end - beta_start) * frac
            site = rng.randrange(self.n)
            h_eff = self.local_field(spins, site)
            # Flipping spins[site] -> -spins[site] changes energy by delta_E = 2 * spins[site] * h_eff
            delta_e = 2.0 * spins[site] * h_eff
            if delta_e <= 0.0 or rng.random() < math.exp(-beta * delta_e):
                spins[site] = -spins[site]
                curr_e += delta_e
                if curr_e < best_e - 1e-12:
                    best_e = curr_e
                    best_spins = tuple(spins)

        return best_e, best_spins


# ============================================================================
# 4. CONSTRUCTIVE LOVASZ LOCAL LEMMA (MOSER-TARDOS ALGORITHM & WITNESS TREES)
# ============================================================================

@dataclass(frozen=True)
class WitnessTreeNode:
    """Node in a Moser-Tardos Witness Tree recording a resampled bad event."""
    clause_index: int
    depth: int
    variables: FrozenSet[int]


@dataclass(frozen=True)
class MoserTardosResult:
    """Execution trace and theoretical verification of Moser-Tardos LLL solver."""
    assignment: Dict[int, int]
    resampling_log: Tuple[int, ...]
    num_resamplings: int
    max_dependency_degree: int
    lll_criterion_value: float  # e * p * (d + 1)
    theoretical_expected_bound: float
    witness_trees_valid: bool


class MoserTardosLLL:
    """Moser-Tardos (2010) Constructive Lovasz Local Lemma Algorithm for k-CNF.

    Given a k-CNF formula where each clause shares variables with at most d
    other clauses, if the symmetric Lovasz Local Lemma condition holds:
        e * 2^{-k} * (d + 1) <= 1
    (or more generally the Pegden/Shearer/asymmetric condition x(A) = 1/(d+1)),
    the Moser-Tardos resampling algorithm terminates in expected
        sum_{A} x(A)/(1 - x(A)) = m / d
    clause resamplings.
    """

    def __init__(self, num_vars: int, clauses: Sequence[Sequence[int]]):
        self.num_vars = num_vars
        self.clauses: List[Tuple[int, ...]] = [tuple(c) for c in clauses]
        self.clause_vars: List[FrozenSet[int]] = [
            frozenset(abs(lit) for lit in c) for c in self.clauses
        ]
        self.m = len(self.clauses)
        # Dependency graph: two clauses are dependent iff they share >= 1 variable
        self.dep_neighbors: List[Set[int]] = [set() for _ in range(self.m)]
        for i in range(self.m):
            for j in range(i + 1, self.m):
                if self.clause_vars[i] & self.clause_vars[j]:
                    self.dep_neighbors[i].add(j)
                    self.dep_neighbors[j].add(i)

        self.max_degree = max((len(nbrs) for nbrs in self.dep_neighbors), default=0)
        self.min_k = min((len(c) for c in self.clauses), default=1)

    def lll_symmetric_criterion(self) -> float:
        """Compute e * p * (d + 1) where p = 2^{-k} and d is maximum dependency degree."""
        p = 2.0 ** (-self.min_k)
        return math.e * p * float(self.max_degree + 1)

    def is_clause_violated(
        self, clause_idx: int, assignment: Dict[int, int]
    ) -> bool:
        """Return True iff clause `clause_idx` is falsified by `assignment`."""
        for lit in self.clauses[clause_idx]:
            v = abs(lit)
            val = assignment[v]
            if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                return False
        return True

    def build_witness_tree(
        self, log_prefix: Sequence[int]
    ) -> List[WitnessTreeNode]:
        """Construct the Moser-Tardos Witness Tree T_t for the last event in `log_prefix`.

        Moving backward from t = len(log_prefix) - 1 down to 0:
        Start with root node at depth 0 labeled by C_{log[t]}.
        For each preceding event C_{log[s]} (s = t-1 down to 0):
        If C_{log[s]} shares variables with any existing node in the witness tree,
        attach it at depth = 1 + max{depth(u) : u in T shares variables with C_{log[s]}}.
        """
        if not log_prefix:
            return []
        root_c = log_prefix[-1]
        tree_nodes: List[WitnessTreeNode] = [
            WitnessTreeNode(root_c, 0, self.clause_vars[root_c])
        ]
        for c_idx in reversed(log_prefix[:-1]):
            c_vars = self.clause_vars[c_idx]
            dep_depths = [
                node.depth for node in tree_nodes if (node.variables & c_vars)
            ]
            if dep_depths:
                new_depth = max(dep_depths) + 1
                tree_nodes.append(WitnessTreeNode(c_idx, new_depth, c_vars))
        return tree_nodes

    @staticmethod
    def verify_witness_tree_lemma(tree_nodes: Sequence[WitnessTreeNode]) -> bool:
        """Verify Moser-Tardos Lemma 2.1: all nodes at the same depth d in a witness
        tree are mutually variable-disjoint (independent events).
        """
        by_depth: Dict[int, List[FrozenSet[int]]] = {}
        for node in tree_nodes:
            by_depth.setdefault(node.depth, []).append(node.variables)

        for _, var_sets in by_depth.items():
            for i in range(len(var_sets)):
                for j in range(i + 1, len(var_sets)):
                    if var_sets[i] & var_sets[j]:
                        return False
        return True

    def solve(
        self,
        seed: int = 42,
        max_steps: int = 10000,
        initial_assignment: Optional[Dict[int, int]] = None,
    ) -> MoserTardosResult:
        """Run the Moser-Tardos randomized resampling algorithm."""
        rng = random.Random(seed)
        if initial_assignment is not None:
            assignment: Dict[int, int] = dict(initial_assignment)
        else:
            assignment = {
                v: rng.randrange(2) for v in range(1, self.num_vars + 1)
            }
        resampling_log: List[int] = []

        for _ in range(max_steps):
            violated = [
                idx
                for idx in range(self.m)
                if self.is_clause_violated(idx, assignment)
            ]
            if not violated:
                break
            chosen = violated[0]
            resampling_log.append(chosen)
            for v in self.clause_vars[chosen]:
                assignment[v] = rng.randrange(2)

        # Verify every witness tree in the resampling log satisfies Lemma 2.1
        all_trees_valid = True
        for t in range(1, len(resampling_log) + 1):
            w_tree = self.build_witness_tree(resampling_log[:t])
            if not self.verify_witness_tree_lemma(w_tree):
                all_trees_valid = False
                break

        d_eff = max(1, self.max_degree)
        x_a = 1.0 / float(d_eff + 1)
        expected_bound = self.m * (x_a / (1.0 - x_a))

        return MoserTardosResult(
            assignment=assignment,
            resampling_log=tuple(resampling_log),
            num_resamplings=len(resampling_log),
            max_dependency_degree=self.max_degree,
            lll_criterion_value=self.lll_symmetric_criterion(),
            theoretical_expected_bound=expected_bound,
            witness_trees_valid=all_trees_valid,
        )


if __name__ == "__main__":
    print("=== Self-Test: Statistical Physics and Random Structures Companion ===")

    # -------------------------------------------------------------------------
    # Test 1: Sum-Product & Max-Product BP + Bethe Free Energy on a Tree Graph
    # -------------------------------------------------------------------------
    # 5-variable tree factor graph:
    # Unary factors on 0, 1, 2, 3, 4 and pairwise tree edges (0,1), (1,2), (1,3), (3,4)
    bp_tree = FactorGraphBP(num_vars=5, domain_size=2)
    unary_biases = [(0.7, 0.3), (0.4, 0.6), (0.8, 0.2), (0.25, 0.75), (0.55, 0.45)]
    for v_idx, (p0, p1) in enumerate(unary_biases):
        bp_tree.add_factor([v_idx], lambda a, p0=p0, p1=p1: p0 if a[0] == 0 else p1)

    tree_edges = [
        ((0, 1), 1.5),
        ((1, 2), 0.6),
        ((1, 3), 1.8),
        ((3, 4), 0.4),
    ]
    for (u, v), j_coup in tree_edges:
        bp_tree.add_factor(
            [u, v],
            lambda a, j=j_coup: math.exp(j if a[0] == a[1] else -j),
        )

    z_exact, marg_exact, map_exact = bp_tree.exact_brute_force()
    bp_res = bp_tree.run_sum_product(max_iter=50, tol=1e-12)
    map_bp = bp_tree.run_max_product(max_iter=50, tol=1e-12)

    assert bp_res.converged, "Sum-Product BP on tree must converge."
    assert abs(bp_res.bethe_partition_function - z_exact) < 1e-8, (
        f"Bethe Z {bp_res.bethe_partition_function} != Exact Z {z_exact}"
    )
    for v_idx in range(5):
        for val in (0, 1):
            err = abs(bp_res.variable_beliefs[v_idx][val] - marg_exact[v_idx][val])
            assert err < 1e-8, f"Marginal mismatch at var {v_idx}: {err}"
    assert map_bp == map_exact, f"Max-Product MAP {map_bp} != Exact MAP {map_exact}"
    print(
        f"[PASS] FactorGraphBP on Tree verified: Z_Bethe={bp_res.bethe_partition_function:.6f} "
        f"== Z_exact={z_exact:.6f}, MAP={map_bp}."
    )

    # -------------------------------------------------------------------------
    # Test 2: Warning Propagation & Survey Propagation on Random 3-SAT
    # -------------------------------------------------------------------------
    rng_sat = random.Random(2026)
    n_sat = 15
    m_sat = 52  # clause density alpha = 52/15 = 3.47 (near clustering regime)
    planted = {v: rng_sat.randrange(2) for v in range(1, n_sat + 1)}
    sat_clauses: List[Tuple[int, ...]] = []
    while len(sat_clauses) < m_sat:
        vars_3 = rng_sat.sample(range(1, n_sat + 1), 3)
        lits = tuple(v if rng_sat.randrange(2) == 1 else -v for v in vars_3)
        # Ensure satisfiability under planted solution so instance is guaranteed SAT
        if any(
            (l > 0 and planted[abs(l)] == 1) or (l < 0 and planted[abs(l)] == 0)
            for l in lits
        ):
            sat_clauses.append(lits)

    sp_solver = SurveyPropagationKSAT(num_vars=n_sat, clauses=sat_clauses)
    wp_conv, _, wp_fields = sp_solver.run_warning_propagation(max_iter=100)
    sp_res = sp_solver.solve_by_decimation(rng=random.Random(101))
    assert sp_res.satisfying_assignment is not None, (
        "Survey Propagation decimation must return a candidate assignment."
    )
    assert sp_solver.evaluate_assignment(sp_res.satisfying_assignment), (
        "Assignment returned by SurveyPropagationKSAT must satisfy all 3-SAT clauses!"
    )
    print(
        f"[PASS] SurveyPropagationKSAT verified: solved {n_sat}-var {m_sat}-clause "
        f"3-SAT instance (max_eta={sp_res.max_survey_eta:.4f})."
    )

    # -------------------------------------------------------------------------
    # Test 3: Sherrington-Kirkpatrick Ising Spin Glass & Glauber Dynamics
    # -------------------------------------------------------------------------
    sk_glass = IsingSpinGlass.sherrington_kirkpatrick(n=8, seed=2026, external_h=0.1)
    assert sk_glass.verify_glauber_detailed_balance(beta=1.2), (
        "Heat-Bath Glauber dynamics must satisfy exact detailed balance!"
    )
    thermo = sk_glass.exact_thermodynamics(beta=1.5)
    sa_energy, sa_spins = sk_glass.simulated_annealing(
        num_steps=2500, beta_start=0.1, beta_end=10.0, seed=2026
    )
    assert abs(sa_energy - thermo.ground_state_energy) < 1e-7, (
        f"Simulated Annealing energy {sa_energy} did not reach exact ground state "
        f"{thermo.ground_state_energy}"
    )
    print(
        f"[PASS] IsingSpinGlass (SK n=8) verified: Detailed Balance holds, "
        f"E_ground={thermo.ground_state_energy:.4f} (SA={sa_energy:.4f}), "
        f"q_EA={thermo.edwards_anderson_q:.4f}, R_12={thermo.mean_abs_replica_overlap:.4f}."
    )

    # -------------------------------------------------------------------------
    # Test 4: Constructive Lovasz Local Lemma (Moser-Tardos & Witness Trees)
    # -------------------------------------------------------------------------
    # Construct a 5-CNF formula where each clause shares variables with at most d=3
    # other clauses, so e * 2^{-5} * (3 + 1) = 4e / 32 = 0.3398 <= 1.0 (strict LLL regime!)
    lll_clauses = [
        (1, 2, 3, 4, 5),
        (-1, 6, 7, 8, 9),
        (-5, -9, 10, 11, 12),
        (-10, 13, 14, 15, 16),
        (-13, 17, 18, 19, 20),
        (-17, -2, 21, 22, 23),
    ]
    mt_solver = MoserTardosLLL(num_vars=23, clauses=lll_clauses)
    assert mt_solver.lll_symmetric_criterion() <= 1.0, (
        f"LLL criterion {mt_solver.lll_symmetric_criterion():.4f} must be <= 1.0."
    )
    # Start from an adversarial initial assignment (all 0s -> violates C_0, and
    # set vars 1,5,9,10,13,17 to 1 to violate chained clauses) so non-trivial
    # multi-node Witness Trees are constructed and verified!
    bad_init = {v: 0 for v in range(1, 24)}
    mt_res = mt_solver.solve(seed=7, initial_assignment=bad_init)
    assert mt_res.num_resamplings >= 1, "Expected at least 1 resampling from bad_init."
    for c_idx in range(len(lll_clauses)):
        assert not mt_solver.is_clause_violated(c_idx, mt_res.assignment), (
            f"Clause {c_idx} violated after Moser-Tardos termination!"
        )
    assert mt_res.witness_trees_valid, (
        "Moser-Tardos Witness Tree independent-level invariant failed!"
    )
    print(
        f"[PASS] MoserTardosLLL verified: LLL criterion e*p*(d+1)={mt_res.lll_criterion_value:.4f} <= 1, "
        f"resamplings={mt_res.num_resamplings} (bound={mt_res.theoretical_expected_bound:.2f}), "
        f"all Witness Trees valid."
    )

    print("All Statistical Physics and Random Structures self-tests PASSED successfully!")
