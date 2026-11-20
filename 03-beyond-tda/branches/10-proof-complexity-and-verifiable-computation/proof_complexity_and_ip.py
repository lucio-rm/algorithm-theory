"""
Proof Complexity and Interactive Proofs Algorithmic Companion (Stage 03 — Branch 09)
====================================================================================

Pure Python 3 standard-library implementation of foundational algebraic and
combinatorial proof systems from Stage 03 Branch 09:

1. Lund-Fortnow-Karloff-Nisan (LFKN) / Shamir Sumcheck Protocol (`SumcheckProtocol`):
   - Exact algebraic arithmetization of Boolean 3-CNF #SAT and Matrix Permanent
     (via Ryser's hypercube inclusion-exclusion polynomial) over a prime field F_p.
   - Complete multi-round interactive proof between an algebraic Prover and a
     randomized polynomial-time Verifier.
   - Soundness bound verification: Pr[Verifier accepts false claim] <= (d * n) / p
     by the Schwartz-Zippel Lemma, plus cheated-prover detection experiments.

2. Propositional Resolution & Ben-Sasson-Wigderson Width-Size Analyzer (`ResolutionProver`):
   - Exact Resolution inference rule (C v x, D v ~x |- C v D) and DAG verifier.
   - Clause width w(pi), proof size S(pi), and Ben-Sasson-Wigderson (2001)
     width-size lower bound metric: (w(F |- bot) - w(F))^2 / n.
   - Explicit Resolution refutation generators and verifiers for the Pigeonhole
     Principle PHP_n^{n+1} (n = 1, 2, 3) and Tseitin odd-charge parity formulas
     on graphs.

3. Goldwasser-Micali-Rackoff Graph Non-Isomorphism Protocol (`GraphNonIsomorphismIP`):
   - Interactive proof system for G_0 !~ G_1 with completeness 1.0 and soundness
     error 2^{-k} over k rounds.
   - Honest-Verifier Zero-Knowledge (HVZK) polynomial-time transcript simulator
     and total variation distance (TVD) verification between real and simulated
     views.

Adheres strictly to AGENTS.md rules: pure Python 3 standard library only,
fully typed, deterministic mathematical verification, zero external dependencies.
"""

from dataclasses import dataclass
import itertools
import math
import random
from typing import Callable, Dict, FrozenSet, List, Optional, Sequence, Set, Tuple


# ============================================================================
# 1. LFKN / SHAMIR SUMCHECK PROTOCOL OVER FINITE PRIME FIELDS F_p
# ============================================================================

@dataclass(frozen=True)
class SumcheckRoundMessage:
    """Record of a single round i in the Sumcheck Protocol."""
    round_index: int
    univariate_coeffs: Tuple[int, ...]  # c_0 + c_1 X + ... + c_d X^d mod p
    eval_at_0: int
    eval_at_1: int
    verifier_challenge: int


@dataclass(frozen=True)
class SumcheckTranscript:
    """Complete interactive transcript and verification outcome."""
    claimed_sum: int
    prime_modulus: int
    num_vars: int
    max_individual_degree: int
    rounds: Tuple[SumcheckRoundMessage, ...]
    final_oracle_eval: int
    accepted: bool
    rejection_reason: Optional[str]
    soundness_error_bound: float


class SumcheckProtocol:
    """LFKN (1990) / Shamir (1992) Algebraic Sumcheck Interactive Protocol.

    Verifies claims of the form:
        H == sum_{x_1 in {0,1}} ... sum_{x_n in {0,1}} g(x_1, ..., x_n)  (mod p)
    where g: F_p^n -> F_p is an n-variate polynomial of maximum individual
    degree at most d in each variable.
    """

    def __init__(
        self,
        num_vars: int,
        max_degree: int,
        prime_modulus: int,
        poly_oracle: Callable[[Sequence[int]], int],
    ):
        if num_vars < 1:
            raise ValueError("Sumcheck protocol requires at least 1 variable.")
        if max_degree < 0:
            raise ValueError("Maximum degree must be non-negative.")
        if prime_modulus <= max_degree * num_vars:
            raise ValueError(
                f"Prime modulus p={prime_modulus} must exceed d*n={max_degree * num_vars} "
                "for non-trivial Schwartz-Zippel soundness."
            )
        self.n = num_vars
        self.d = max_degree
        self.p = prime_modulus
        self.poly_oracle = poly_oracle

    @staticmethod
    def eval_univariate(coeffs: Sequence[int], x: int, p: int) -> int:
        """Evaluate univariate polynomial sum_{k=0}^d coeffs[k] * x^k (mod p) via Horner's rule."""
        result = 0
        for c in reversed(coeffs):
            result = (result * x + c) % p
        return result

    @staticmethod
    def lagrange_interpolate_univariate(
        points: Sequence[Tuple[int, int]], p: int
    ) -> Tuple[int, ...]:
        """Interpolate unique univariate polynomial of degree < len(points) over F_p.

        Given distinct nodes (x_0, y_0), ..., (x_d, y_d) in F_p^2, returns the
        coefficient tuple (c_0, c_1, ..., c_d) such that P(x_i) = y_i (mod p).
        """
        m = len(points)
        coeffs = [0] * m
        for i in range(m):
            xi, yi = points[i]
            # Construct basis polynomial L_i(X) = prod_{j != i} (X - x_j) / (x_i - x_j)
            num_poly = [1]
            denom = 1
            for j in range(m):
                if i == j:
                    continue
                xj = points[j][0]
                # Multiply num_poly by (X - xj)
                next_poly = [0] * (len(num_poly) + 1)
                for deg, c in enumerate(num_poly):
                    next_poly[deg] = (next_poly[deg] - c * xj) % p
                    next_poly[deg + 1] = (next_poly[deg + 1] + c) % p
                num_poly = next_poly
                denom = (denom * (xi - xj)) % p
            inv_denom = pow(denom, p - 2, p)
            scale = (yi * inv_denom) % p
            for deg, c in enumerate(num_poly):
                coeffs[deg] = (coeffs[deg] + c * scale) % p
        return tuple(coeffs)

    def compute_exact_hypercube_sum(self) -> int:
        """Compute exact sum_{x in {0,1}^n} g(x) mod p by exhaustive enumeration."""
        total = 0
        for bits in itertools.product((0, 1), repeat=self.n):
            total = (total + self.poly_oracle(bits)) % self.p
        return total

    def honest_prover_univariate(
        self, fixed_prefix: Sequence[int]
    ) -> Tuple[int, ...]:
        """Compute honest prover's univariate polynomial g_k(X_k) over F_p.

        In round k = len(fixed_prefix) + 1, the honest prover evaluates
            g_k(t) = sum_{x_{k+1},...,x_n in {0,1}} g(r_1, ..., r_{k-1}, t, x_{k+1}, ..., x_n) mod p
        at t = 0, 1, ..., d and interpolates the unique degree <= d polynomial.
        """
        rem = self.n - len(fixed_prefix) - 1
        if rem < 0:
            raise ValueError("Prefix already fixes all variables.")
        eval_points: List[Tuple[int, int]] = []
        for t in range(self.d + 1):
            subtotal = 0
            for suffix in itertools.product((0, 1), repeat=rem):
                point = list(fixed_prefix) + [t] + list(suffix)
                subtotal = (subtotal + self.poly_oracle(point)) % self.p
            eval_points.append((t, subtotal))
        return self.lagrange_interpolate_univariate(eval_points, self.p)

    def run_interactive_protocol(
        self,
        claimed_sum: int,
        prover_fn: Optional[Callable[[Sequence[int], int], Tuple[int, ...]]] = None,
        rng: Optional[random.Random] = None,
    ) -> SumcheckTranscript:
        """Execute the full n-round LFKN Sumcheck Protocol between Prover and Verifier.

        Args:
            claimed_sum: The value H in F_p claimed to equal sum_{x in {0,1}^n} g(x).
            prover_fn: Optional custom (possibly cheating) prover taking
                (fixed_prefix, expected_sum_for_round) and returning univariate coeffs.
                Defaults to the honest prover.
            rng: Random number generator for Verifier's field challenges.
        """
        if rng is None:
            rng = random.Random(42)

        p = self.p
        expected_sum = claimed_sum % p
        fixed_prefix: List[int] = []
        rounds_log: List[SumcheckRoundMessage] = []
        soundness_bound = (self.d * self.n) / float(p)

        for k in range(1, self.n + 1):
            if prover_fn is None:
                coeffs = self.honest_prover_univariate(fixed_prefix)
            else:
                coeffs = prover_fn(fixed_prefix, expected_sum)

            # Verifier Check 1: Degree bound deg(g_k) <= d
            if len(coeffs) > self.d + 1:
                return SumcheckTranscript(
                    claimed_sum=claimed_sum % p,
                    prime_modulus=p,
                    num_vars=self.n,
                    max_individual_degree=self.d,
                    rounds=tuple(rounds_log),
                    final_oracle_eval=0,
                    accepted=False,
                    rejection_reason=f"Round {k}: polynomial degree {len(coeffs)-1} exceeds d={self.d}.",
                    soundness_error_bound=soundness_bound,
                )

            val0 = self.eval_univariate(coeffs, 0, p)
            val1 = self.eval_univariate(coeffs, 1, p)

            # Verifier Check 2: Consistency g_k(0) + g_k(1) == expected_sum (mod p)
            if (val0 + val1) % p != expected_sum:
                r_dummy = rng.randrange(p)
                rounds_log.append(
                    SumcheckRoundMessage(k, tuple(coeffs), val0, val1, r_dummy)
                )
                return SumcheckTranscript(
                    claimed_sum=claimed_sum % p,
                    prime_modulus=p,
                    num_vars=self.n,
                    max_individual_degree=self.d,
                    rounds=tuple(rounds_log),
                    final_oracle_eval=0,
                    accepted=False,
                    rejection_reason=(
                        f"Round {k}: g_{k}(0) + g_{k}(1) = {(val0 + val1) % p} != "
                        f"expected {expected_sum} (mod {p})."
                    ),
                    soundness_error_bound=soundness_bound,
                )

            # Verifier samples random challenge r_k in F_p
            r_k = rng.randrange(p)
            rounds_log.append(
                SumcheckRoundMessage(k, tuple(coeffs), val0, val1, r_k)
            )
            fixed_prefix.append(r_k)
            expected_sum = self.eval_univariate(coeffs, r_k, p)

        # Final Verifier Check: Oracle evaluation g(r_1, ..., r_n) == g_n(r_n) (mod p)
        oracle_val = self.poly_oracle(fixed_prefix) % p
        if oracle_val != expected_sum:
            return SumcheckTranscript(
                claimed_sum=claimed_sum % p,
                prime_modulus=p,
                num_vars=self.n,
                max_individual_degree=self.d,
                rounds=tuple(rounds_log),
                final_oracle_eval=oracle_val,
                accepted=False,
                rejection_reason=(
                    f"Final oracle check failed: g_n(r_n) = {expected_sum} != "
                    f"g(r_1,...,r_n) = {oracle_val} (mod {p})."
                ),
                soundness_error_bound=soundness_bound,
            )

        return SumcheckTranscript(
            claimed_sum=claimed_sum % p,
            prime_modulus=p,
            num_vars=self.n,
            max_individual_degree=self.d,
            rounds=tuple(rounds_log),
            final_oracle_eval=oracle_val,
            accepted=True,
            rejection_reason=None,
            soundness_error_bound=soundness_bound,
        )

    @classmethod
    def from_3cnf(
        cls,
        num_vars: int,
        clauses: Sequence[Sequence[int]],
        prime_modulus: int = 10007,
    ) -> "SumcheckProtocol":
        """Arithmetize a Boolean 3-CNF formula for #SAT over F_p.

        Each literal l in a clause is represented as a signed integer in
        {-num_vars, ..., -1, 1, ..., num_vars}.
        Arithmetization rule:
            pos literal +i -> X_i
            neg literal -i -> (1 - X_i)
            clause C = (l_1 v l_2 v l_3) -> 1 - prod_{j=1}^3 (1 - arith(l_j))
            formula Phi = wedge_{c=1}^m C_c -> prod_{c=1}^m arith(C_c) (mod p)
        Individual degree in any variable X_i is at most the number of clauses
        containing X_i (bounded by m).
        """
        var_deg = [0] * num_vars
        for clause in clauses:
            seen_in_clause = set()
            for lit in clause:
                v = abs(lit) - 1
                seen_in_clause.add(v)
            for v in seen_in_clause:
                var_deg[v] += 1
        max_deg = max(var_deg) if var_deg else 1

        def poly_oracle(x: Sequence[int]) -> int:
            prod_clauses = 1
            for clause in clauses:
                unsat_prod = 1
                for lit in clause:
                    idx = abs(lit) - 1
                    val = x[idx] if lit > 0 else (1 - x[idx])
                    unsat_prod = (unsat_prod * (1 - val)) % prime_modulus
                clause_val = (1 - unsat_prod) % prime_modulus
                prod_clauses = (prod_clauses * clause_val) % prime_modulus
            return prod_clauses

        return cls(
            num_vars=num_vars,
            max_degree=max_deg,
            prime_modulus=prime_modulus,
            poly_oracle=poly_oracle,
        )

    @classmethod
    def from_matrix_permanent_ryser(
        cls,
        matrix: Sequence[Sequence[int]],
        prime_modulus: int = 10007,
    ) -> "SumcheckProtocol":
        """Arithmetize Matrix Permanent perm(A) over F_p via Ryser's Inclusion-Exclusion.

        By Ryser's formula (1963):
            perm(A) = (-1)^n sum_{x in {0,1}^n} prod_{k=1}^n (1 - 2 x_k) prod_{i=1}^n (sum_{j=1}^n A_{i,j} x_j)
        Each variable x_j has degree 1 in (1 - 2 x_j) and degree at most 1 in each
        of the n row linear forms, so maximum individual degree is d = n + 1.
        """
        n = len(matrix)
        if n == 0 or any(len(row) != n for row in matrix):
            raise ValueError("Matrix must be non-empty and square.")

        sign_n = -1 if (n % 2 == 1) else 1

        def poly_oracle(x: Sequence[int]) -> int:
            parity_factor = sign_n
            for xk in x:
                parity_factor = (parity_factor * (1 - 2 * xk)) % prime_modulus
            row_prod = 1
            for i in range(n):
                row_sum = 0
                for j in range(n):
                    row_sum = (row_sum + matrix[i][j] * x[j]) % prime_modulus
                row_prod = (row_prod * row_sum) % prime_modulus
            return (parity_factor * row_prod) % prime_modulus

        return cls(
            num_vars=n,
            max_degree=n + 1,
            prime_modulus=prime_modulus,
            poly_oracle=poly_oracle,
        )


# ============================================================================
# 2. PROPOSITIONAL RESOLUTION & BEN-SASSON-WIGDERSON WIDTH-SIZE ANALYZER
# ============================================================================

Clause = FrozenSet[int]


@dataclass(frozen=True)
class ResolutionStep:
    """A single node in a Propositional Resolution refutation DAG."""
    step_id: int
    clause: Clause
    parent_left: Optional[int] = None
    parent_right: Optional[int] = None
    pivot_var: Optional[int] = None

    @property
    def is_axiom(self) -> bool:
        return self.parent_left is None and self.parent_right is None

    @property
    def width(self) -> int:
        return len(self.clause)


@dataclass(frozen=True)
class ResolutionAnalysis:
    """Quantitative metrics of a verified Resolution refutation DAG."""
    num_variables: int
    initial_formula_width: int
    refutation_width: int
    refutation_size: int
    bsw_width_excess: int
    bsw_exponent_bound: float
    is_valid_refutation: bool


class ResolutionProver:
    """Propositional Resolution Proof System and Width-Size Complexity Analyzer.

    Implements:
    - Exact sound resolution inference rule:
          C union {x},  D union {-x}  |-  C union D
      provided C union D is non-tautological (or tracked explicitly).
    - Verification of complete Resolution refutation DAGs deriving the empty
      clause bot = frozenset().
    - Ben-Sasson and Wigderson (JACM 2001) theorem analyzer:
          S_T(F |- bot) >= exp( (w(F |- bot) - w(F))^2 / (8 n) )
    - Explicit refutation builders for PHP_n^{n+1} and Tseitin parity formulas.
    """

    @staticmethod
    def resolve(c1: Clause, c2: Clause, pivot: int) -> Clause:
        """Apply the Resolution rule on variable `pivot` (> 0).

        Requires `pivot` in one clause and `-pivot` in the other.
        """
        v = abs(pivot)
        if v == 0:
            raise ValueError("Pivot variable must be a positive integer.")
        if v in c1 and -v in c2:
            return (c1 - {v}) | (c2 - {-v})
        if -v in c1 and v in c2:
            return (c1 - {-v}) | (c2 - {v})
        raise ValueError(
            f"Pivot {v} cannot resolve clauses {set(c1)} and {set(c2)}."
        )

    @classmethod
    def verify_refutation_dag(
        cls,
        axioms: Sequence[Clause],
        steps: Sequence[ResolutionStep],
        num_variables: int,
    ) -> ResolutionAnalysis:
        """Verify every inference step in a Resolution DAG and compute BSW metrics."""
        axiom_set = set(axioms)
        step_map: Dict[int, ResolutionStep] = {}
        valid = True

        for step in steps:
            if step.step_id in step_map:
                valid = False
                break
            if step.is_axiom:
                if step.clause not in axiom_set:
                    valid = False
                    break
            else:
                if (
                    step.parent_left is None
                    or step.parent_right is None
                    or step.pivot_var is None
                ):
                    valid = False
                    break
                if (
                    step.parent_left not in step_map
                    or step.parent_right not in step_map
                ):
                    valid = False
                    break
                c_left = step_map[step.parent_left].clause
                c_right = step_map[step.parent_right].clause
                try:
                    resolvent = cls.resolve(c_left, c_right, step.pivot_var)
                except ValueError:
                    valid = False
                    break
                if resolvent != step.clause:
                    valid = False
                    break
            step_map[step.step_id] = step

        # A valid refutation must be valid at every step and end with the empty clause
        if not steps or steps[-1].clause != frozenset():
            valid = False

        w_f = max((len(c) for c in axioms), default=0)
        w_pi = max((step.width for step in steps), default=0)
        size_pi = len(steps)
        excess = max(0, w_pi - w_f)
        bsw_exp = (excess * excess) / float(max(1, num_variables))

        return ResolutionAnalysis(
            num_variables=num_variables,
            initial_formula_width=w_f,
            refutation_width=w_pi,
            refutation_size=size_pi,
            bsw_width_excess=excess,
            bsw_exponent_bound=bsw_exp,
            is_valid_refutation=valid,
        )

    @staticmethod
    def php_var(i: int, j: int, n_holes: int) -> int:
        """1-indexed propositional variable P_{i,j} for pigeon i in [1..n+1], hole j in [1..n]."""
        return (i - 1) * n_holes + j

    @classmethod
    def generate_php_formula(cls, n_holes: int) -> Tuple[int, List[Clause]]:
        """Generate the CNF encoding of Pigeonhole Principle PHP_n^{n+1}.

        Variables: P_{i,j} for i in {1, ..., n+1}, j in {1, ..., n}.
        Total variables = (n+1) * n.
        Axioms:
        1. Pigeon axioms (n+1 clauses of width n):
           For each pigeon i: P_{i,1} v P_{i,2} v ... v P_{i,n}
        2. Hole exclusion axioms (n * C(n+1, 2) clauses of width 2):
           For each hole j and 1 <= i1 < i2 <= n+1: ~P_{i1,j} v ~P_{i2,j}
        """
        if n_holes < 1:
            raise ValueError("n_holes must be at least 1.")
        n_pigeons = n_holes + 1
        num_vars = n_pigeons * n_holes
        clauses: List[Clause] = []

        # Pigeon totality clauses
        for i in range(1, n_pigeons + 1):
            clauses.append(
                frozenset(cls.php_var(i, j, n_holes) for j in range(1, n_holes + 1))
            )

        # Hole injectivity clauses
        for j in range(1, n_holes + 1):
            for i1 in range(1, n_pigeons + 1):
                for i2 in range(i1 + 1, n_pigeons + 1):
                    clauses.append(
                        frozenset(
                            {-cls.php_var(i1, j, n_holes), -cls.php_var(i2, j, n_holes)}
                        )
                    )
        return num_vars, clauses

    @classmethod
    def build_php_refutation(
        cls, n_holes: int
    ) -> Tuple[List[Clause], List[ResolutionStep], ResolutionAnalysis]:
        """Construct an explicit, verified DAG Resolution refutation of PHP_n^{n+1}.

        Uses systematic variable elimination (Davis-Putnam / Haken reduction of
        PHP_n^{n+1} to PHP_{n-1}^n):
        To eliminate hole k (from k = n down to 1) for active pigeons 1..k+1:
        For each pigeon i in 1..k, resolve active clause for pigeon i (which contains
        P_{i,k}) with active clause for pigeon k+1 (which contains P_{k+1,k}) and
        hole-exclusion clauses (~P_{i,k} v ~P_{k+1,k}).
        In pure Resolution:
        Resolving C_i = (D_i v P_{i,k}) with (~P_{i,k} v ~P_{k+1,k}) on pivot P_{i,k}
        yields (D_i v ~P_{k+1,k}).
        Then resolving (D_i v ~P_{k+1,k}) with C_{k+1} = (D_{k+1} v P_{k+1,k}) on
        pivot P_{k+1,k} yields the reduced pigeon clause C'_i = (D_i v D_{k+1})
        over holes {1, ..., k-1}.
        The implementation uses level-saturated Davis-Putnam resolution with
        tautology pruning and subsumption to construct a minimal, exact
        Resolution refutation DAG for PHP_n^{n+1} (n = 1, 2, 3).
        """
        num_vars, axioms = cls.generate_php_formula(n_holes)
        steps, analysis = cls.construct_resolution_refutation(num_vars, axioms)
        return axioms, steps, analysis

    @classmethod
    def construct_resolution_refutation(
        cls, num_vars: int, axioms: Sequence[Clause]
    ) -> Tuple[List[ResolutionStep], ResolutionAnalysis]:
        """Construct an exact Resolution refutation DAG via directional Davis-Putnam
        resolution with subsumption pruning and parent-pointer DAG extraction.
        """
        steps: List[ResolutionStep] = []
        clause_to_step: Dict[Clause, int] = {}

        def add_step(
            c: Clause,
            p_left: Optional[int] = None,
            p_right: Optional[int] = None,
            pivot: Optional[int] = None,
        ) -> int:
            if c in clause_to_step:
                return clause_to_step[c]
            sid = len(steps)
            steps.append(ResolutionStep(sid, c, p_left, p_right, pivot))
            clause_to_step[c] = sid
            return sid

        active: Set[Clause] = set()
        for ax in axioms:
            add_step(ax)
            active.add(ax)

        if frozenset() in active:
            analysis = cls.verify_refutation_dag(axioms, steps, num_vars)
            return steps, analysis

        # Eliminate variables v = num_vars down to 1 (Davis-Putnam variable elimination)
        for v in range(num_vars, 0, -1):
            pos_clauses = [c for c in active if v in c]
            neg_clauses = [c for c in active if -v in c]
            other_clauses = [c for c in active if v not in c and -v not in c]

            new_resolvents: Set[Clause] = set()
            found_bot = False
            for cp in pos_clauses:
                for cn in neg_clauses:
                    res = cls.resolve(cp, cn, v)
                    # Skip tautological clauses (containing both u and -u)
                    if any(-lit in res for lit in res):
                        continue
                    add_step(res, clause_to_step[cp], clause_to_step[cn], v)
                    new_resolvents.add(res)
                    if len(res) == 0:
                        found_bot = True
                        break
                if found_bot:
                    break

            if found_bot:
                break

            # Combine other_clauses and new_resolvents with minimal subsumption filtering
            combined = list(other_clauses) + list(new_resolvents)
            combined.sort(key=len)
            filtered: List[Clause] = []
            for c in combined:
                if not any(sub.issubset(c) for sub in filtered):
                    filtered.append(c)
            active = set(filtered)

        # Extract the exact minimal causal DAG leading to the empty clause bot
        if frozenset() not in clause_to_step:
            raise RuntimeError("Formula is satisfiable; no Resolution refutation exists.")

        bot_id = clause_to_step[frozenset()]
        needed: Set[int] = set()
        stack = [bot_id]
        while stack:
            curr = stack.pop()
            if curr in needed:
                continue
            needed.add(curr)
            st = steps[curr]
            if st.parent_left is not None:
                stack.append(st.parent_left)
            if st.parent_right is not None:
                stack.append(st.parent_right)

        # Re-index steps in topological order
        old_to_new: Dict[int, int] = {}
        pruned_steps: List[ResolutionStep] = []
        for old_id in sorted(needed):
            st = steps[old_id]
            new_id = len(pruned_steps)
            old_to_new[old_id] = new_id
            pruned_steps.append(
                ResolutionStep(
                    step_id=new_id,
                    clause=st.clause,
                    parent_left=old_to_new[st.parent_left] if st.parent_left is not None else None,
                    parent_right=old_to_new[st.parent_right] if st.parent_right is not None else None,
                    pivot_var=st.pivot_var,
                )
            )

        analysis = cls.verify_refutation_dag(axioms, pruned_steps, num_vars)
        return pruned_steps, analysis

    @classmethod
    def generate_tseitin_formula(
        cls,
        num_vertices: int,
        edges: Sequence[Tuple[int, int]],
        charges: Sequence[int],
    ) -> Tuple[int, List[Clause]]:
        """Generate Tseitin parity formula on a graph G = (V, E) with vertex charges.

        For each vertex v in {0, ..., |V|-1}, let E(v) be the incident edges (1-indexed
        variables 1..|E|). The parity constraint
            bigoplus_{e in E(v)} x_e == charges[v] (mod 2)
        is expanded into 2^{deg(v)-1} clauses of width deg(v) forbidding assignments
        to E(v) whose XOR parity differs from charges[v].
        By handshaking lemma, sum_{v in V}bigoplus_{e in E(v)} x_e = 0 (mod 2), so
        the formula is unsatisfiable iff sum_{v in V} charges[v] == 1 (mod 2).
        """
        if len(charges) != num_vertices:
            raise ValueError("Charges length must match num_vertices.")
        inc: List[List[int]] = [[] for _ in range(num_vertices)]
        for e_idx, (u, v) in enumerate(edges, start=1):
            inc[u].append(e_idx)
            inc[v].append(e_idx)

        clauses: List[Clause] = []
        for v in range(num_vertices):
            inc_edges = inc[v]
            target_parity = charges[v] & 1
            deg = len(inc_edges)
            if deg == 0:
                if target_parity == 1:
                    clauses.append(frozenset())
                continue
            for bits in itertools.product((0, 1), repeat=deg):
                if (sum(bits) & 1) != target_parity:
                    # Forbid this assignment to inc_edges
                    lits = [
                        (-e_var if bit == 1 else e_var)
                        for e_var, bit in zip(inc_edges, bits)
                    ]
                    clauses.append(frozenset(lits))

        return len(edges), clauses


# ============================================================================
# 3. GOLDWASSER-MICALI-RACKOFF GRAPH NON-ISOMORPHISM ZERO-KNOWLEDGE PROTOCOL
# ============================================================================

AdjacencyMatrix = Tuple[Tuple[int, ...], ...]


@dataclass(frozen=True)
class GNIRoundView:
    """Verifier's view in one round of the GMR Graph Non-Isomorphism Protocol."""
    secret_bit: int
    permuted_graph: AdjacencyMatrix
    prover_response: int


class GraphNonIsomorphismIP:
    """Goldwasser-Micali-Rackoff (1985) Interactive Proof for Graph Non-Isomorphism.

    Given two graphs G_0, G_1 on n vertices:
    - Completeness: If G_0 !~ G_1, the honest all-powerful Prover always identifies
      b in {0, 1} from H = pi(G_b) with probability 1.0.
    - Soundness: If G_0 ~ G_1, H = pi(G_0) and H = pi(G_1) have identical uniform
      distributions over the isomorphism orbit of G_0, so any cheating Prover P*
      can guess b with probability at most 1/2 per round, or 2^{-k} across k rounds.
    - Honest-Verifier Zero-Knowledge (HVZK): A polynomial-time Simulator S(G_0, G_1)
      without access to the Prover generates transcripts (b*, pi*(G_{b*}), b*)
      whose distribution is identical to the real protocol interaction.
    """

    def __init__(self, g0: Sequence[Sequence[int]], g1: Sequence[Sequence[int]]):
        n = len(g0)
        if n == 0 or len(g1) != n:
            raise ValueError("Graphs G_0 and G_1 must have the same non-zero order.")
        self.n = n
        self.g0: AdjacencyMatrix = tuple(tuple(row) for row in g0)
        self.g1: AdjacencyMatrix = tuple(tuple(row) for row in g1)

    @staticmethod
    def apply_permutation(
        graph: AdjacencyMatrix, perm: Sequence[int]
    ) -> AdjacencyMatrix:
        """Return H = perm(G) where edge (i, j) in G maps to (perm[i], perm[j]) in H."""
        n = len(graph)
        inv = [0] * n
        for idx, p_idx in enumerate(perm):
            inv[p_idx] = idx
        return tuple(
            tuple(graph[inv[i]][inv[j]] for j in range(n))
            for i in range(n)
        )

    @classmethod
    def are_isomorphic(cls, g_a: AdjacencyMatrix, g_b: AdjacencyMatrix) -> bool:
        """Exact isomorphism check by degree sequence filtering and permutation search."""
        n = len(g_a)
        if len(g_b) != n:
            return False
        deg_a = sorted(sum(row) for row in g_a)
        deg_b = sorted(sum(row) for row in g_b)
        if deg_a != deg_b:
            return False
        for perm in itertools.permutations(range(n)):
            if cls.apply_permutation(g_a, perm) == g_b:
                return True
        return False

    def canonical_form(self, graph: AdjacencyMatrix) -> AdjacencyMatrix:
        """Compute canonical adjacency tuple over all n! vertex permutations."""
        return min(
            self.apply_permutation(graph, perm)
            for perm in itertools.permutations(range(self.n))
        )

    def honest_prover(self, challenged_graph: AdjacencyMatrix) -> int:
        """All-powerful honest Prover finding b' in {0, 1} such that H ~ G_{b'}."""
        iso0 = self.are_isomorphic(challenged_graph, self.g0)
        iso1 = self.are_isomorphic(challenged_graph, self.g1)
        if iso0 and not iso1:
            return 0
        if iso1 and not iso0:
            return 1
        # If G_0 ~ G_1 (cheating scenario), canonical prover defaults to 0
        return 0

    def run_protocol(
        self,
        num_rounds: int,
        prover_fn: Optional[Callable[[AdjacencyMatrix], int]] = None,
        rng: Optional[random.Random] = None,
    ) -> Tuple[bool, List[GNIRoundView]]:
        """Run k rounds of the GMR Graph Non-Isomorphism Interactive Proof."""
        if rng is None:
            rng = random.Random(42)
        if prover_fn is None:
            prover_fn = self.honest_prover

        transcript: List[GNIRoundView] = []
        accepted = True
        vertices = list(range(self.n))

        for _ in range(num_rounds):
            b = rng.randrange(2)
            perm = list(vertices)
            rng.shuffle(perm)
            base_graph = self.g0 if b == 0 else self.g1
            h_graph = self.apply_permutation(base_graph, perm)
            b_prime = prover_fn(h_graph)
            transcript.append(GNIRoundView(b, h_graph, b_prime))
            if b_prime != b:
                accepted = False

        return accepted, transcript

    def hvzk_simulator(
        self, num_rounds: int, rng: Optional[random.Random] = None
    ) -> List[GNIRoundView]:
        """Polynomial-time Honest-Verifier Zero-Knowledge (HVZK) Simulator.

        Without interacting with the Prover or solving Graph Isomorphism, the
        Simulator samples b* in {0,1} and perm* in S_n, sets H* = perm*(G_{b*}),
        and outputs the round view (b*, H*, b*).
        """
        if rng is None:
            rng = random.Random(99)
        simulated_views: List[GNIRoundView] = []
        vertices = list(range(self.n))
        for _ in range(num_rounds):
            b_star = rng.randrange(2)
            perm_star = list(vertices)
            rng.shuffle(perm_star)
            base_graph = self.g0 if b_star == 0 else self.g1
            h_star = self.apply_permutation(base_graph, perm_star)
            simulated_views.append(GNIRoundView(b_star, h_star, b_star))
        return simulated_views

    def verify_hvzk_exact_distribution(self) -> float:
        """Compute exact Total Variation Distance (TVD) between the single-round
        real transcript distribution (when G_0 !~ G_1) and the HVZK simulator
        distribution over all 2 * n! coin tosses (b, pi).
        """
        real_counts: Dict[GNIRoundView, int] = {}
        sim_counts: Dict[GNIRoundView, int] = {}
        total_outcomes = 0

        for b in (0, 1):
            base_graph = self.g0 if b == 0 else self.g1
            for perm in itertools.permutations(range(self.n)):
                total_outcomes += 1
                h_graph = self.apply_permutation(base_graph, perm)
                # Real protocol view
                b_prover = self.honest_prover(h_graph)
                real_view = GNIRoundView(b, h_graph, b_prover)
                real_counts[real_view] = real_counts.get(real_view, 0) + 1
                # Simulator view
                sim_view = GNIRoundView(b, h_graph, b)
                sim_counts[sim_view] = sim_counts.get(sim_view, 0) + 1

        all_keys = set(real_counts.keys()) | set(sim_counts.keys())
        tvd = 0.5 * sum(
            abs(real_counts.get(k, 0) - sim_counts.get(k, 0)) / float(total_outcomes)
            for k in all_keys
        )
        return tvd


if __name__ == "__main__":
    print("=== Self-Test: Proof Complexity and Interactive Proofs Companion ===")

    # -------------------------------------------------------------------------
    # Test 1: LFKN Sumcheck Protocol for 3-CNF #SAT and Matrix Permanent
    # -------------------------------------------------------------------------
    # 4-variable 3-CNF formula:
    # C1 = (x1 v x2 v x3), C2 = (~x1 v x2 v ~x4), C3 = (x2 v ~x3 v x4)
    clauses_3cnf = [
        (1, 2, 3),
        (-1, 2, -4),
        (2, -3, 4),
    ]
    sumcheck_sat = SumcheckProtocol.from_3cnf(
        num_vars=4, clauses=clauses_3cnf, prime_modulus=10007
    )
    true_sat_count = sumcheck_sat.compute_exact_hypercube_sum()
    # Brute-force boolean count check
    bf_count = 0
    for bits in itertools.product((0, 1), repeat=4):
        c1 = bits[0] or bits[1] or bits[2]
        c2 = (1 - bits[0]) or bits[1] or (1 - bits[3])
        c3 = bits[1] or (1 - bits[2]) or bits[3]
        if c1 and c2 and c3:
            bf_count += 1
    assert true_sat_count == bf_count, (
        f"Arithmetized #SAT count {true_sat_count} != brute-force {bf_count}"
    )

    transcript_sat = sumcheck_sat.run_interactive_protocol(
        claimed_sum=true_sat_count, rng=random.Random(2026)
    )
    assert transcript_sat.accepted, (
        f"Honest #SAT Sumcheck rejected: {transcript_sat.rejection_reason}"
    )

    # Cheating prover claiming wrong #SAT count H' = true_sat_count + 1
    # Even if the cheating prover constructs degree-bounded polynomials matching
    # the false expected sum at 0 and 1 in each round, Schwartz-Zippel catches it!
    def sophisticated_cheating_prover(
        prefix: Sequence[int], expected_round_sum: int
    ) -> Tuple[int, ...]:
        honest_coeffs = list(sumcheck_sat.honest_prover_univariate(prefix))
        p = sumcheck_sat.p
        val0 = SumcheckProtocol.eval_univariate(honest_coeffs, 0, p)
        val1 = SumcheckProtocol.eval_univariate(honest_coeffs, 1, p)
        diff = (expected_round_sum - (val0 + val1)) % p
        # Perturb constant term c_0 by diff * inv(2) so g_k(0) + g_k(1) == expected_round_sum
        inv2 = pow(2, p - 2, p)
        honest_coeffs[0] = (honest_coeffs[0] + diff * inv2) % p
        return tuple(honest_coeffs)

    cheat_transcript = sumcheck_sat.run_interactive_protocol(
        claimed_sum=true_sat_count + 1,
        prover_fn=sophisticated_cheating_prover,
        rng=random.Random(2026),
    )
    assert not cheat_transcript.accepted, (
        "Cheating Sumcheck prover claiming false #SAT count must be rejected!"
    )

    # Matrix Permanent via Ryser Sumcheck over F_p
    mat_a = [
        [2, 1, 3],
        [4, 0, 1],
        [1, 5, 2],
    ]
    # Exact permanent of 3x3 matrix: sum_{sigma in S_3} prod_{i=1}^3 A_{i, sigma(i)}
    exact_perm = sum(
        mat_a[0][p[0]] * mat_a[1][p[1]] * mat_a[2][p[2]]
        for p in itertools.permutations(range(3))
    )
    sumcheck_perm = SumcheckProtocol.from_matrix_permanent_ryser(
        mat_a, prime_modulus=10007
    )
    ryser_sum = sumcheck_perm.compute_exact_hypercube_sum()
    assert ryser_sum == exact_perm % 10007, (
        f"Ryser hypercube sum {ryser_sum} != exact permanent {exact_perm}"
    )
    perm_transcript = sumcheck_perm.run_interactive_protocol(
        claimed_sum=exact_perm, rng=random.Random(77)
    )
    assert perm_transcript.accepted, "Honest Permanent Sumcheck must be accepted."
    print(
        f"[PASS] LFKN Sumcheck verified: #SAT={true_sat_count}, "
        f"Perm(A)={exact_perm}, soundness bound={transcript_sat.soundness_error_bound:.6f}."
    )

    # -------------------------------------------------------------------------
    # Test 2: Propositional Resolution & PHP_n^{n+1} / Tseitin Refutations
    # -------------------------------------------------------------------------
    php_metrics: Dict[int, ResolutionAnalysis] = {}
    for n_h in (1, 2, 3):
        _, _, analysis_php = ResolutionProver.build_php_refutation(n_h)
        assert analysis_php.is_valid_refutation, (
            f"PHP_{n_h}^{n_h+1} Resolution refutation failed verification!"
        )
        php_metrics[n_h] = analysis_php

    assert (
        php_metrics[1].refutation_size
        < php_metrics[2].refutation_size
        < php_metrics[3].refutation_size
    ), "PHP refutation size must grow strictly with n."
    assert (
        php_metrics[1].refutation_width
        <= php_metrics[2].refutation_width
        <= php_metrics[3].refutation_width
    ), "PHP refutation width must grow monotonically with n."

    # Tseitin odd-charge formula on K_4 (4 vertices, 6 edges, sum of charges = 1 mod 2)
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k4_charges = [1, 0, 0, 0]  # Odd total charge -> unsatisfiable
    num_e_vars, tseitin_axioms = ResolutionProver.generate_tseitin_formula(
        num_vertices=4, edges=k4_edges, charges=k4_charges
    )
    tseitin_steps, tseitin_analysis = ResolutionProver.construct_resolution_refutation(
        num_e_vars, tseitin_axioms
    )
    assert tseitin_analysis.is_valid_refutation, (
        "Tseitin K_4 odd-charge Resolution refutation must be valid!"
    )
    print(
        f"[PASS] Resolution DAG Analyzer verified: "
        f"PHP_2^3 (size={php_metrics[2].refutation_size}, width={php_metrics[2].refutation_width}), "
        f"PHP_3^4 (size={php_metrics[3].refutation_size}, width={php_metrics[3].refutation_width}), "
        f"Tseitin-K4 (size={tseitin_analysis.refutation_size}, width={tseitin_analysis.refutation_width})."
    )

    # -------------------------------------------------------------------------
    # Test 3: Goldwasser-Micali-Rackoff Graph Non-Isomorphism Zero-Knowledge IP
    # -------------------------------------------------------------------------
    # Two 4-vertex graphs with identical edge count (4 edges) that are non-isomorphic:
    # G_0 = 4-cycle C_4 (2-regular)
    g0_c4 = [
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [0, 1, 0, 1],
        [1, 0, 1, 0],
    ]
    # G_1 = Triangle K_3 + pendant edge (degrees: 3, 2, 2, 1)
    g1_paw = [
        [0, 1, 1, 1],
        [1, 0, 1, 0],
        [1, 1, 0, 0],
        [1, 0, 0, 0],
    ]
    gni_protocol = GraphNonIsomorphismIP(g0_c4, g1_paw)
    assert not GraphNonIsomorphismIP.are_isomorphic(
        gni_protocol.g0, gni_protocol.g1
    ), "C_4 and Paw graph must be non-isomorphic."

    # Completeness test over 20 rounds
    acc_honest, _ = gni_protocol.run_protocol(num_rounds=20, rng=random.Random(101))
    assert acc_honest, "GMR Graph Non-Isomorphism completeness must be 1.0."

    # HVZK exact distribution verification (TVD == 0.0)
    tvd_hvzk = gni_protocol.verify_hvzk_exact_distribution()
    assert abs(tvd_hvzk) < 1e-12, f"HVZK Simulator TVD must be 0.0 (got {tvd_hvzk})."

    # Soundness test when G_0 ~ G_1 (two isomorphic copies of C_4)
    g0_iso = g0_c4
    g1_iso = GraphNonIsomorphismIP.apply_permutation(
        tuple(tuple(r) for r in g0_c4), (1, 2, 0, 3)
    )
    gni_iso = GraphNonIsomorphismIP(g0_iso, g1_iso)
    assert GraphNonIsomorphismIP.are_isomorphic(gni_iso.g0, gni_iso.g1)
    acc_cheat, _ = gni_iso.run_protocol(num_rounds=20, rng=random.Random(202))
    assert not acc_cheat, "Isomorphic graphs must be rejected with probability 1 - 2^{-20}."
    print(
        f"[PASS] GMR Graph Non-Isomorphism IP verified: Completeness=1.0, "
        f"Soundness rejection on isomorphic pair, HVZK TVD={tvd_hvzk:.1f}."
    )

    print("All Proof Complexity and Interactive Proofs self-tests PASSED successfully!")


@dataclass(frozen=True)
class PlonkishGate:
    """Row selector coefficients (qL, qR, qO, qM, qC) enforcing qL*a + qR*b + qO*c + qM*a*b + qC = 0."""

    q_l: int
    q_r: int
    q_o: int
    q_m: int
    q_c: int


class PlonkishCircuit:
    """
    PLONKish arithmetization (Gabizon-Williamson-Ciobotaru 2019) over prime field F_p
    with subgroup domain H = {omega^0, ..., omega^{n-1}} and permutation copy-constraint
    grand product Z(X).
    """

    def __init__(
        self,
        p: int,
        omega: int,
        gates: Sequence[PlonkishGate],
        copy_classes: Sequence[Sequence[Tuple[int, int]]],
        k1: int = 2,
        k2: int = 3,
    ) -> None:
        self.p = p
        self.n = len(gates)
        self.omega = omega
        self.gates = list(gates)
        self.k1 = k1
        self.k2 = k2
        assert pow(omega, self.n, p) == 1, "omega must have order dividing n"

        # Precompute subgroup elements H and coset tags for wire columns 0, 1, 2
        self.domain = [pow(omega, i, p) for i in range(self.n)]
        cosets = [1, k1, k2]
        self.tag_id: Dict[Tuple[int, int], int] = {
            (col, row): (cosets[col] * self.domain[row]) % p
            for col in range(3)
            for row in range(self.n)
        }
        # Build wiring permutation sigma from disjoint equivalence classes of (col, row)
        self.sigma: Dict[Tuple[int, int], Tuple[int, int]] = {
            (col, row): (col, row) for col in range(3) for row in range(self.n)
        }
        for eq_cls in copy_classes:
            if len(eq_cls) >= 2:
                for idx, pos in enumerate(eq_cls):
                    self.sigma[pos] = eq_cls[(idx + 1) % len(eq_cls)]

    def check_gates(self, a: Sequence[int], b: Sequence[int], c: Sequence[int]) -> bool:
        for i, g in enumerate(self.gates):
            lhs = (
                g.q_l * a[i]
                + g.q_r * b[i]
                + g.q_o * c[i]
                + g.q_m * a[i] * b[i]
                + g.q_c
            ) % self.p
            if lhs != 0:
                return False
        return True

    def verify_copy_constraints(
        self,
        a: Sequence[int],
        b: Sequence[int],
        c: Sequence[int],
        beta: int,
        gamma: int,
    ) -> Tuple[bool, List[int]]:
        """Computes permutation grand product Z[0..n]; returns (Z[n] == 1 mod p, Z)."""
        wires = [list(a), list(b), list(c)]
        z_acc = [1]
        for row in range(self.n):
            num = 1
            den = 1
            for col in range(3):
                val = wires[col][row]
                id_tag = self.tag_id[(col, row)]
                sig_tag = self.tag_id[self.sigma[(col, row)]]
                num = (num * (val + beta * id_tag + gamma)) % self.p
                den = (den * (val + beta * sig_tag + gamma)) % self.p
            if den == 0:
                raise ValueError("Challenge hit zero denominator; resample beta/gamma")
            step = (num * pow(den, self.p - 2, self.p)) % self.p
            z_acc.append((z_acc[-1] * step) % self.p)
        return z_acc[-1] == 1, z_acc


def _run_plonk_tests() -> None:
    # Prime p = 101, subgroup size n = 4, primitive 4th root omega = 10 (10^4 = 1 mod 101)
    # Prove y = x^3 + x + 5 for x = 3 (v1 = x*x = 9, v2 = v1*x = 27, s = v2 + x = 30, y = s + 5 = 35):
    # Row 0: a0*b0 = c0 -> 3 * 3 = 9        (mul gate: qM=1, qO=-1)
    # Row 1: a1*b1 = c1 -> 9 * 3 = 27       (mul gate: qM=1, qO=-1)
    # Row 2: a2+b2 = c2 -> 27 + 3 = 30      (add gate: qL=1, qR=1, qO=-1)
    # Row 3: a3+5  = c3 -> 30 + 5 = 35      (const-add gate: qL=1, qO=-1, qC=5)
    gates = [
        PlonkishGate(0, 0, -1, 1, 0),
        PlonkishGate(0, 0, -1, 1, 0),
        PlonkishGate(1, 1, -1, 0, 0),
        PlonkishGate(1, 0, -1, 0, 5),
    ]
    # Copy constraints:
    # - x shared across (0,0), (1,0), (1,1), (1,2)
    # - v1 shared across (2,0) and (0,1)
    # - v2 shared across (2,1) and (0,2)
    # - s  shared across (2,2) and (0,3)
    copies = [
        [(0, 0), (1, 0), (1, 1), (1, 2)],
        [(2, 0), (0, 1)],
        [(2, 1), (0, 2)],
        [(2, 2), (0, 3)],
    ]
    circ = PlonkishCircuit(p=101, omega=10, gates=gates, copy_classes=copies, k1=2, k2=3)
    a = [3, 9, 27, 30]
    b = [3, 3, 3, 0]
    c = [9, 27, 30, 35]
    assert circ.check_gates(a, b, c)
    ok_perm, z_acc = circ.verify_copy_constraints(a, b, c, beta=17, gamma=29)
    assert ok_perm and z_acc[0] == 1 and z_acc[-1] == 1

    # Cheating prover satisfies row 3 separately (changes a3=10, c3=15 -> 10+5=15) breaking wiring s!
    bad_a = [3, 9, 27, 10]
    bad_c = [9, 27, 30, 15]
    assert circ.check_gates(bad_a, b, bad_c)  # Local gates pass!
    bad_ok, _ = circ.verify_copy_constraints(bad_a, b, bad_c, beta=17, gamma=29)
    assert not bad_ok, "Broken wiring copy constraint must be caught by grand product!"
    print("[PASS] PLONKish custom gates & permutation grand-product wiring checks verified.")


if __name__ == "__main__":
    _run_plonk_tests()
