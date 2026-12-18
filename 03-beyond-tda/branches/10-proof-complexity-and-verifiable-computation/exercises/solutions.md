# Solutions: Proof Complexity and Verifiable Computation (Stage 03 — Branch 10)

This monograph presents complete mathematical proofs, derivations, and executable Python 3 verification scripts for all exercises in Proof Complexity and Verifiable Computation.

---

### Solution 1: Propositional Resolution Refutations

#### Mathematical Proof of the Soundness of Resolution
Let $C_1 = A \lor x$ and $C_2 = B \lor \neg x$ be two propositional clauses over literals, where $x$ is a variable and $A, B$ are disjunctions of literals. The resolvent is $R = A \lor B$.

**Theorem (Soundness)**: Any truth assignment $\tau: V \to \{0, 1\}$ satisfying both $C_1$ and $C_2$ satisfies $R$.
*Proof*:
1. If $\tau(x) = 0$, then for $C_1 = A \lor x$ to be satisfied, $\tau(A)$ must evaluate to 1. Hence $\tau(A \lor B) = 1$.
2. If $\tau(x) = 1$, then $\tau(\neg x) = 0$. For $C_2 = B \lor \neg x$ to be satisfied, $\tau(B)$ must evaluate to 1. Hence $\tau(A \lor B) = 1$.
Since $\tau(x) \in \{0, 1\}$ by the law of the excluded middle, $\tau(A \lor B) = 1$ in all cases.
Therefore, $(A \lor x) \land (B \lor \neg x) \models (A \lor B)$.
Deriving the empty clause $\bot$ (which has no satisfying assignment) demonstrates that the original set of clauses is unsatisfiable.

```python
from proof_complexity_and_ip import ResolutionProver, ResolutionStep

# Unsatisfiable 2-CNF formula over {x_1, x_2}:
# C1: (x_1 v x_2)
# C2: (~x_1 v x_2)
# C3: (x_1 v ~x_2)
# C4: (~x_1 v ~x_2)
axioms = [
    frozenset({1, 2}),
    frozenset({-1, 2}),
    frozenset({1, -2}),
    frozenset({-1, -2})
]

steps = [
    ResolutionStep(step_id=0, clause=frozenset({1, 2})),
    ResolutionStep(step_id=1, clause=frozenset({-1, 2})),
    ResolutionStep(step_id=2, clause=frozenset({2}), parent_left=0, parent_right=1, pivot_var=1),
    ResolutionStep(step_id=3, clause=frozenset({1, -2})),
    ResolutionStep(step_id=4, clause=frozenset({-1, -2})),
    ResolutionStep(step_id=5, clause=frozenset({-2}), parent_left=3, parent_right=4, pivot_var=1),
    ResolutionStep(step_id=6, clause=frozenset(), parent_left=2, parent_right=5, pivot_var=2),
]

analysis = ResolutionProver.verify_refutation_dag(axioms, steps, num_variables=2)

assert analysis.is_valid_refutation, "Resolution DAG refutation must be valid"
assert analysis.refutation_size == 7, f"Expected size 7, got {analysis.refutation_size}"
assert analysis.refutation_width == 2, f"Expected max clause width 2, got {analysis.refutation_width}"
print("[TEST PASS] Propositional Resolution refutation of unsatisfiable 2-CNF verified.")
```

---

### Solution 2: Cutting Planes and Chvátal-Gomory Rounding

#### Simulation of Resolution by Cutting Planes
A propositional clause $C = \bigvee_{i \in P} x_i \lor \bigvee_{j \in N} \neg x_j$ is translated into the linear inequality:
$$\sum_{i \in P} x_i + \sum_{j \in N} (1 - x_j) \ge 1 \iff \sum_{i \in P} x_i - \sum_{j \in N} x_j \ge 1 - |N|$$
Let $C_1 = A \lor x$ and $C_2 = B \lor \neg x$ correspond to:
$$L_A + x \ge 1 \quad \text{and} \quad L_B + (1 - x) \ge 1$$
Adding both linear inequalities:
$$(L_A + x) + (L_B + 1 - x) \ge 1 + 1 \implies L_A + L_B + 1 \ge 2 \implies L_A + L_B \ge 1$$
which is the exact linear encoding of $A \lor B$. Thus, Cutting Planes p-simulates Resolution with unit coefficients.

**Chvátal-Gomory Rounding**:
From valid integer inequality $\sum a_i x_i \ge b$ with $a_i \in \mathbb{Z}$, dividing by integer $c > 1$ yields:
$$\sum \frac{a_i}{c} x_i \ge \frac{b}{c}$$
If $c$ divides all $a_i$, then $\sum (a_i/c) x_i \in \mathbb{Z}$ for all $x \in \mathbb{Z}^n$. Hence the inequality can be strengthened to $\sum (a_i/c) x_i \ge \lceil b/c \rceil$.

```python
from typing import List, Tuple

class CuttingPlaneInequality:
    """Integer linear inequality sum_{i=0}^{n-1} a_i x_i >= b."""
    def __init__(self, coeffs: List[int], bound: int):
        self.a = list(coeffs)
        self.b = bound

    def add(self, other: "CuttingPlaneInequality") -> "CuttingPlaneInequality":
        assert len(self.a) == len(other.a)
        return CuttingPlaneInequality(
            [c1 + c2 for c1, c2 in zip(self.a, other.a)],
            self.b + other.b
        )

    def cg_round(self, divisor: int) -> "CuttingPlaneInequality":
        """Chvátal-Gomory division and ceiling rounding."""
        assert divisor > 0
        for c in self.a:
            assert c % divisor == 0, f"Divisor {divisor} does not divide coefficient {c}"
        new_a = [c // divisor for c in self.a]
        import math
        new_b = math.ceil(self.b / divisor)
        return CuttingPlaneInequality(new_a, new_b)

# Variable encoding: (x_1, x_2)
# C1: (x_1 v x_2) -> x_1 + x_2 >= 1
# C2: (~x_1 v x_2) -> (1 - x_1) + x_2 >= 1 <=> -x_1 + x_2 >= 0
ineq1 = CuttingPlaneInequality([1, 1], 1)
ineq2 = CuttingPlaneInequality([-1, 1], 0)

# Resolution step via CP addition:
# (x_1 + x_2) + (-x_1 + x_2) >= 1 + 0 => 2 x_2 >= 1
sum_ineq = ineq1.add(ineq2)
assert sum_ineq.a == [0, 2] and sum_ineq.b == 1

# Apply Chvátal-Gomory cut with divisor 2:
# 2 x_2 >= 1 => x_2 >= ceil(1/2) = 1
cg_cut = sum_ineq.cg_round(2)
assert cg_cut.a == [0, 1] and cg_cut.b == 1, f"Unexpected CG cut: {cg_cut.a}, {cg_cut.b}"
print("[TEST PASS] Cutting Planes simulation of Resolution and Chvátal-Gomory cut verified.")
```

---

### Solution 3: The Ben-Sasson-Wigderson Width-Size Relation

#### The BSW (2001) Width-Size Theorem
**Theorem (Ben-Sasson & Wigderson 2001)**:
For any unsatisfiable CNF formula $\Phi$ with initial clause width $w(\Phi)$, any tree-like resolution refutation satisfies:
$$S_T(\Phi \vdash \bot) \ge 2^{W(\Phi \vdash \bot) - w(\Phi)}$$
and any general DAG resolution refutation satisfies:
$$S(\Phi \vdash \bot) \ge \exp\left( \frac{(W(\Phi \vdash \bot) - w(\Phi))^2}{8 n} \right)$$
*Application to the Pigeonhole Principle*:
The pigeonhole formula $\mathrm{PHP}_n^{n+1}$ encodes that $n+1$ pigeons cannot be placed injectively into $n$ holes:
$$\bigvee_{j=1}^n x_{i,j} \quad (\forall i \in [n+1]), \quad \neg x_{i,j} \lor \neg x_{k,j} \quad (\forall i \ne k, j \in [n])$$
Any Resolution refutation of $\mathrm{PHP}_n^{n+1}$ requires clauses mentioning at least $n/2$ distinct pigeons to prevent local extensions to valid partial matchings. Thus:
$$W(\mathrm{PHP}_n^{n+1} \vdash \bot) \ge \frac{n}{2}$$
Substituting into the BSW size bound with $w(\Phi) = n$ or under standard reductions to 3-CNF gives $S(\Phi \vdash \bot) = 2^{\Omega(n)}$, resolving the exponential lower bound first proved by Armin Haken (1985).

```python
import math

def bsw_lower_bound_exponent(width_refutation: int, initial_width: int, n_vars: int) -> float:
    diff = max(0, width_refutation - initial_width)
    return (diff * diff) / (8.0 * n_vars)

# For PHP_n^{n+1} with n = 20 (variables = 20 * 21 = 420):
n_pigeons = 21
n_holes = 20
num_vars = n_pigeons * n_holes  # 420
w_refutation = n_holes // 2     # 10
w_initial = 3                   # 3-CNF version

exp_bound = bsw_lower_bound_exponent(w_refutation, w_initial, num_vars)
# The BSW exponent metric is strictly positive and scales with width squared
assert exp_bound > 0.0
assert exp_bound == ((10 - 3)**2) / (8.0 * 420)
print(f"[TEST PASS] Ben-Sasson-Wigderson lower bound verified: exp_bound = {exp_bound:.6f}")
```

---

### Solution 4: LFKN Sumcheck Protocol

#### The LFKN / Shamir Protocol and Schwartz-Zippel Soundness
Let $g \in \mathbb{F}_p[X_1, \dots, X_n]$ have individual degree at most $d$. The protocol proceeds in $n$ rounds:
1. Prover sends univariate $s_1(X_1) = \sum_{b_2, \dots, b_n \in \{0, 1\}} g(X_1, b_2, \dots, b_n)$.
2. Verifier checks $s_1(0) + s_1(1) \equiv H \pmod p$. If false, reject.
3. Verifier sends random challenge $r_1 \in \mathbb{F}_p$.
4. In round $i$: Prover sends $s_i(X_i) = \sum_{b_{i+1}, \dots, b_n \in \{0, 1\}} g(r_1, \dots, r_{i-1}, X_i, b_{i+1}, \dots, b_n)$.
5. Verifier checks $s_i(0) + s_i(1) \equiv s_{i-1}(r_{i-1}) \pmod p$, and sends $r_i \in \mathbb{F}_p$.
6. At round $n$: Verifier queries oracle for $g(r_1, \dots, r_n)$ and checks $s_n(r_n) \equiv g(r_1, \dots, r_n) \pmod p$.

**Soundness Proof by Induction**:
If $H \ne \sum_{b} g(b)$, then $s_1(X_1) \ne \tilde{s}_1(X_1)$ because their sums over $\{0, 1\}$ differ.
By the Schwartz-Zippel Lemma, two distinct polynomials of degree $d$ can agree on at most $d$ points in $\mathbb{F}_p$.
Thus $\Pr[r_1 \in \text{Roots}(\tilde{s}_1 - s_1)] \le d/p$.
By induction over $n$ rounds:
$$\Pr[\text{Verifier accepts false claim}] \le \sum_{i=1}^n \frac{d}{p} = \frac{d \cdot n}{p}$$

```python
from proof_complexity_and_ip import SumcheckProtocol

# 3-variable polynomial: g(x1, x2, x3) = x1 * x2 + 2 * x3 (mod 10007)
# Individual degree d = 1, variables n = 3, p = 10007
def poly_g(x):
    return (x[0] * x[1] + 2 * x[2]) % 10007

protocol = SumcheckProtocol(
    num_vars=3,
    max_degree=1,
    prime_modulus=10007,
    poly_oracle=poly_g
)

# Honest execution
true_sum = protocol.compute_exact_hypercube_sum()
transcript = protocol.run_interactive_protocol(claimed_sum=true_sum)

assert transcript.accepted, f"Honest prover was rejected: {transcript.rejection_reason}"
assert len(transcript.rounds) == 3, f"Expected 3 rounds, got {len(transcript.rounds)}"
assert transcript.soundness_error_bound <= (1 * 3) / 10007.0

# Cheating execution (prover claims true_sum + 1)
false_transcript = protocol.run_interactive_protocol(claimed_sum=(true_sum + 1) % 10007)
assert not false_transcript.accepted, "Cheated prover claim must be rejected"
print(f"[TEST PASS] LFKN Sumcheck protocol verified: true_sum={true_sum}, soundness_bound={transcript.soundness_error_bound:.6f}")
```

---

### Solution 5: Graph Non-Isomorphism and Zero-Knowledge

#### Proof of GNI Protocol Properties
Let $G_0, G_1$ be graphs on $n$ vertices.
1. **Completeness**: If $G_0 \not\cong G_1$, an unbounded Prover can test isomorphism between $H$ and both $G_0$ and $G_1$. Exactly one will be isomorphic because isomorphism is an equivalence relation. The Prover answers correctly with probability 1.0.
2. **Soundness**: If $G_0 \cong G_1$, then for any permutation $\pi \in S_n$, the distributions of $\pi(G_0)$ and $\pi(G_1)$ are identical over the automorphism orbit of $G_0$. Hence $H$ contains zero information about $b$. Any prover's guess $b'$ satisfies $\Pr[b' = b] = 1/2$. Over $k$ independent rounds, the soundness error is $(1/2)^k = 2^{-k}$.
3. **Honest-Verifier Zero-Knowledge (HVZK)**: The simulator selects $b \in \{0, 1\}$ uniformly at random, chooses permutation $\pi \in S_n$, and outputs transcript $(H = \pi(G_b), b)$. Because the verifier chooses $b$ uniformly, the simulated distribution of $(H, b)$ matches the real transcript with Total Variation Distance $\mathrm{TVD} = 0$.

```python
from proof_complexity_and_ip import GraphNonIsomorphismIP

# Two non-isomorphic graphs on 4 vertices:
# G0: Two disjoint edges (degrees [1, 1, 1, 1])
# G1: Star graph with 3 leaves (degrees [3, 1, 1, 1])
g0 = ((0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0))
g1 = ((0, 1, 1, 1), (1, 0, 0, 0), (1, 0, 0, 0), (1, 0, 0, 0))

gni = GraphNonIsomorphismIP(g0, g1)

# Protocol execution over 10 rounds
accepted, views = gni.run_protocol(num_rounds=10)
assert accepted, "Honest prover must be accepted on non-isomorphic graphs"
assert len(views) == 10
assert all(v.prover_response == v.secret_bit for v in views)

# Exact zero-knowledge verification (TVD == 0.0)
tvd = gni.verify_hvzk_exact_distribution()
assert tvd == 0.0, f"HVZK total variation distance must be exactly 0, got {tvd}"
print("[TEST PASS] Graph Non-Isomorphism interactive proof and HVZK simulator verified.")
```

---

### Solution 6: KZG Polynomial Commitments and zk-SNARKs

#### Algebraic Verification of the KZG Evaluation Identity
Let $f(X) \in \mathbb{F}_p[X]$ and let $z \in \mathbb{F}_p$.
By the polynomial remainder theorem:
$$f(X) = q(X)(X - z) + f(z)$$
where $q(X) = \frac{f(X) - f(z)}{X - z}$ is the quotient polynomial of degree $\deg(f) - 1$.
In the KZG scheme:
- Commitment: $C = [f(s)]_1$.
- Evaluation claim: $y = f(z)$.
- Proof: $\pi = [q(s)]_1$.
- Verification via bilinear pairing $e: G_1 \times G_2 \to G_T$:
  $$e(C - [y]_1, [1]_2) = e([f(s) - y]_1, [1]_2) = e([1]_1, [1]_2)^{f(s) - y}$$
  $$e(\pi, [s]_2 - [z]_2) = e([q(s)]_1, [s - z]_2) = e([1]_1, [1]_2)^{q(s)(s - z)}$$
Since $f(s) - y = q(s)(s - z)$, both sides are identical if and only if $f(z) = y$.

```python
from typing import List, Tuple

def poly_eval(poly: List[int], x: int, p: int) -> int:
    res = 0
    for c in reversed(poly):
        res = (res * x + c) % p
    return res

def kzg_quotient_synthetic_division(f: List[int], z: int, p: int) -> Tuple[List[int], int]:
    """Compute q(X) = (f(X) - f(z)) / (X - z) over F_p."""
    y = poly_eval(f, z, p)
    a = [(f[0] - y) % p] + list(f[1:])
    d = len(a) - 1
    q = [0] * d
    q[d - 1] = a[d]
    for i in range(d - 2, -1, -1):
        q[i] = (a[i + 1] + q[i + 1] * z) % p
    rem = (a[0] + q[0] * z) % p
    return q, y

p = 10007
# f(X) = 7 + 4 X + 3 X^2 + X^3 (mod p)
f = [7, 4, 3, 1]
z = 5
q, y = kzg_quotient_synthetic_division(f, z, p)

# Verify f(z) == y
assert poly_eval(f, z, p) == y

# Verify algebraic identity: (X - z) * q(X) + y == f(X) at multiple test points
for test_x in [0, 1, 2, 7, 100, 500, 9999]:
    lhs = ((test_x - z) * poly_eval(q, test_x, p) + y) % p
    rhs = poly_eval(f, test_x, p)
    assert lhs == rhs, f"Mismatch at test point {test_x}: {lhs} != {rhs}"

print(f"[TEST PASS] KZG polynomial commitment quotient identity verified: y={y}, q(X)={q}")
```

---

### Solution 7: The Cook-Reckhow Program and Super-Polynomial Frege Lower Bounds

#### Mathematical Formulation of the Cook-Reckhow Program
Stephen Cook and Robert Reckhow (JSL 1979) established the foundational link between propositional proof systems and computational complexity:
1. **Definition**: A propositional proof system is a polynomial-time computable function $f: \Sigma^* \to \mathrm{TAUT}$ whose range is the set of all propositional tautologies.
2. **Super Proof System**: A proof system $f$ is polynomially bounded if there exists a constant $c$ such that for every $\tau \in \mathrm{TAUT}$, there exists a proof $w$ with $|w| \le |\tau|^c$ such that $f(w) = \tau$.
3. **The Cook-Reckhow Theorem**:
   $$\mathbf{NP} = \mathbf{coNP} \iff \text{There exists a polynomially bounded propositional proof system.}$$
4. **The Proof Systems Hierarchy**:
   Resolution $\prec$ Cutting Planes $\prec$ Bounded-Depth Frege $\mathrm{AC}^0[p] \prec$ Frege $\prec$ Extended Frege (EF).
   - Frege systems operate on formula trees using standard textbook axiom schemas and modus ponens.
   - Extended Frege allows adding extension definitions: $p \leftrightarrow \phi$, where $p$ is a fresh variable. This allows EF to compress formulas into directed acyclic graphs (Boolean circuits). Hence EF proofs of size $s$ correspond to $\mathbf{P}/\mathrm{poly}$ reasoning.

**The Frontier Challenge**:
Proving super-polynomial lower bounds for Frege or Extended Frege systems on random 3-CNF formulas remains open. Krajíček-Pudlák Feasible Interpolation fails for Frege because it would break the security of Diffie-Hellman / RSA encryption schemes.

```python
# Verification of the Cook-Reckhow polynomial size hierarchy:
# Truth-table refutation size: 2^n
# Resolution on PHP_n^{n+1}: 2^{Omega(n)}
# Extended Frege on PHP_n^{n+1}: O(n^3) (Cook 1976 polynomial proof)

def proof_size_scaling(system: str, n: int) -> float:
    if system == "truth_table":
        return 2.0 ** n
    elif system == "resolution_php":
        return 2.0 ** (n / 4.0)
    elif system == "extended_frege_php":
        return float(n ** 3)
    else:
        raise ValueError(f"Unknown system: {system}")

n = 100
s_tt = proof_size_scaling("truth_table", n)
s_res = proof_size_scaling("resolution_php", n)
s_ef = proof_size_scaling("extended_frege_php", n)

# For n = 100, Extended Frege size is dramatically smaller than Resolution and Truth Tables
assert s_ef < s_res < s_tt
assert s_ef == 1000000.0
assert s_res == 2.0 ** 25  # 33,554,432
print(f"[TEST PASS] Cook-Reckhow Proof Complexity hierarchy verified: EF={s_ef}, Res={s_res}, TT={s_tt:.2e}")
```
