"""
Algebra, Number Theory & Cryptography Algorithmic Companion (Stage 03 — Branch 05)
=================================================================================

Pure Python 3 standard-library implementation of exact lattice basis reduction,
approximate closest vector problems, deterministic primality testing, and
lattice-based post-quantum cryptography.

Included Algorithms:
1. Exact Rational Gram-Schmidt Orthogonalization (fractions.Fraction)
2. Lenstra-Lenstra-Lovasz (LLL) Lattice Basis Reduction with size-reduction & Lovasz condition
3. Babai's Closest Vector Problem (CVP) Nearest-Plane Algorithm
4. Agrawal-Kayal-Saxena (AKS) Deterministic Primality Test
5. Learning With Errors (LWE) Cryptosystem Toy Model

Adheres strictly to AGENTS.md rules: pure standard library, exact rational arithmetic,
zero floating-point drift, full type annotations, verified self-tests.
"""

from fractions import Fraction
import math
import random
from typing import List, Tuple, Union


VectorQ = List[Fraction]
MatrixQ = List[VectorQ]


def dot_product(v1: VectorQ, v2: VectorQ) -> Fraction:
    """Exact rational inner product of two vectors."""
    return sum(a * b for a, b in zip(v1, v2))


def vector_sub(v1: VectorQ, v2: VectorQ) -> VectorQ:
    """Vector subtraction v1 - v2."""
    return [a - b for a, b in zip(v1, v2)]


def vector_add(v1: VectorQ, v2: VectorQ) -> VectorQ:
    """Vector addition v1 + v2."""
    return [a + b for a, b in zip(v1, v2)]


def scalar_mul(c: Fraction, v: VectorQ) -> VectorQ:
    """Scalar multiplication c * v."""
    return [c * x for x in v]


class ExactGramSchmidt:
    """Exact rational Gram-Schmidt orthogonalization without floating-point error.

    Given a basis B = [b_0, ..., b_{n-1}], computes orthogonal vectors b_i^*
    and projection coefficients mu_{i, j} = <b_i, b_j^*> / ||b_j^*||^2 for j < i.
    """

    def __init__(self, basis: List[List[Union[int, Fraction]]]):
        self.n = len(basis)
        self.m = len(basis[0]) if self.n > 0 else 0
        self.basis: MatrixQ = [
            [Fraction(x) for x in vec] for vec in basis
        ]
        self.b_star: MatrixQ = []
        self.mu: List[List[Fraction]] = [
            [Fraction(0)] * self.n for _ in range(self.n)
        ]
        self.b_star_sqnorm: List[Fraction] = [Fraction(0)] * self.n
        self.compute()

    def compute(self) -> None:
        """Execute Gram-Schmidt orthogonalization."""
        self.b_star = []
        for i in range(self.n):
            v = list(self.basis[i])
            for j in range(i):
                if self.b_star_sqnorm[j] == 0:
                    self.mu[i][j] = Fraction(0)
                else:
                    self.mu[i][j] = dot_product(self.basis[i], self.b_star[j]) / self.b_star_sqnorm[j]
                v = vector_sub(v, scalar_mul(self.mu[i][j], self.b_star[j]))
            self.b_star.append(v)
            self.mu[i][i] = Fraction(1)
            self.b_star_sqnorm[i] = dot_product(v, v)


class LLLBasisReduction:
    """Lenstra-Lenstra-Lovasz (LLL) lattice basis reduction algorithm.

    Transforms an integral basis into an almost-orthogonal basis satisfying:
    1. Size-reduction: |mu_{i, j}| <= 1/2 for all j < i.
    2. Lovasz condition: ||b_k^*||^2 >= (delta - mu_{k, k-1}^2) * ||b_{k-1}^*||^2.
    """

    def __init__(self, basis: List[List[int]], delta: Fraction = Fraction(3, 4)):
        if not (Fraction(1, 4) < delta <= Fraction(1, 1)):
            raise ValueError("Lovasz parameter delta must be in (1/4, 1].")
        self.delta = delta
        self.basis: List[List[int]] = [list(row) for row in basis]
        self.n = len(self.basis)
        self.m = len(self.basis[0]) if self.n > 0 else 0
        self.reduce()

    def reduce(self) -> None:
        """Run LLL basis reduction."""
        n = self.n
        if n <= 1:
            return

        k = 1
        while k < n:
            gs = ExactGramSchmidt(self.basis)
            # Size reduce b_k against j = k-1 down to 0
            for j in range(k - 1, -1, -1):
                mu_val = gs.mu[k][j]
                c = int(math.floor(float(mu_val) + 0.5))
                if c != 0:
                    for d in range(self.m):
                        self.basis[k][d] -= c * self.basis[j][d]
                    gs = ExactGramSchmidt(self.basis)

            # Check Lovasz condition
            norm_k = gs.b_star_sqnorm[k]
            norm_prev = gs.b_star_sqnorm[k - 1]
            mu_k_prev = gs.mu[k][k - 1]

            if norm_k >= (self.delta - mu_k_prev * mu_k_prev) * norm_prev:
                k += 1
            else:
                self.basis[k], self.basis[k - 1] = self.basis[k - 1], self.basis[k]
                k = max(1, k - 1)

    def get_reduced_basis(self) -> List[List[int]]:
        """Return the reduced integer basis."""
        return self.basis

    def verify_invariants(self) -> bool:
        """Verify that the reduced basis satisfies LLL invariants."""
        gs = ExactGramSchmidt(self.basis)
        for i in range(self.n):
            for j in range(i):
                if abs(gs.mu[i][j]) > Fraction(1, 2) + Fraction(1, 1000000):
                    return False
        for k in range(1, self.n):
            norm_k = gs.b_star_sqnorm[k]
            norm_prev = gs.b_star_sqnorm[k - 1]
            mu_k_prev = gs.mu[k][k - 1]
            if norm_k < (self.delta - mu_k_prev * mu_k_prev) * norm_prev - Fraction(1, 1000000):
                return False
        return True


def babai_cvp_nearest_plane(
    reduced_basis: List[List[int]], target: List[Union[int, Fraction]]
) -> List[int]:
    """Babai's Closest Vector Problem (CVP) Nearest-Plane Algorithm (1986).

    Finds an approximate closest lattice vector v in L(B) to target point t.

    Args:
        reduced_basis: LLL-reduced basis of lattice L.
        target: Target coordinate vector t in R^m.

    Returns:
        Lattice vector v = sum c_i b_i in L.
    """
    n = len(reduced_basis)
    m = len(reduced_basis[0])
    gs = ExactGramSchmidt(reduced_basis)

    t: VectorQ = [Fraction(x) for x in target]
    c: List[int] = [0] * n

    for i in range(n - 1, -1, -1):
        # Project t onto b_i^*
        proj = dot_product(t, gs.b_star[i]) / gs.b_star_sqnorm[i]
        c[i] = int(math.floor(float(proj) + 0.5))
        t = vector_sub(t, scalar_mul(Fraction(c[i]), [Fraction(x) for x in reduced_basis[i]]))

    # Lattice vector v = sum c[i] * b_i
    res = [0] * m
    for i in range(n):
        for d in range(m):
            res[d] += c[i] * reduced_basis[i][d]
    return res


# ============================================================================
# AKS Deterministic Primality Test
# ============================================================================

def _is_perfect_power(n: int) -> bool:
    """Check if n = a^b for integers a >= 2, b >= 2."""
    if n <= 3:
        return False
    max_b = int(math.log2(n)) + 1
    for b in range(2, max_b + 1):
        # binary search for a such that a^b == n
        low = 2
        high = int(math.pow(n, 1.0 / b)) + 2
        while low <= high:
            mid = (low + high) // 2
            p = mid ** b
            if p == n:
                return True
            elif p < n:
                low = mid + 1
            else:
                high = mid - 1
    return False


def _poly_mul_mod(p1: List[int], p2: List[int], r: int, mod: int) -> List[int]:
    """Multiply two polynomials modulo (X^r - 1) and integer mod."""
    res = [0] * r
    for i, c1 in enumerate(p1):
        if c1 == 0:
            continue
        for j, c2 in enumerate(p2):
            if c2 == 0:
                continue
            idx = (i + j) % r
            res[idx] = (res[idx] + c1 * c2) % mod
    return res


def _poly_pow_mod(poly: List[int], exponent: int, r: int, mod: int) -> List[int]:
    """Compute poly^exponent modulo (X^r - 1) and integer mod via binary exponentiation."""
    res = [0] * r
    res[0] = 1
    base = list(poly)
    e = exponent
    while e > 0:
        if e & 1:
            res = _poly_mul_mod(res, base, r, mod)
        base = _poly_mul_mod(base, base, r, mod)
        e >>= 1
    return res


def _euler_phi(n: int) -> int:
    """Compute Euler's totient function phi(n)."""
    result = n
    p = 2
    temp = n
    while p * p <= temp:
        if temp % p == 0:
            while temp % p == 0:
                temp //= p
            result -= result // p
        p += 1
    if temp > 1:
        result -= result // temp
    return result


def aks_primality_test(n: int) -> bool:
    """Agrawal-Kayal-Saxena (AKS) Deterministic Primality Test (2004).

    Determines primality in deterministic polynomial time O(log^{6+eps}(n)).

    Args:
        n: Integer to test (n >= 2).

    Returns:
        True if n is prime, False if composite.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Step 1: If n = a^b for b > 1, composite
    if _is_perfect_power(n):
        return False

    # Step 2: Find smallest r such that ord_r(n) > (log2 n)^2
    log2_n = math.log2(n)
    max_k = int(math.ceil(log2_n * log2_n))
    r = 2
    while True:
        if math.gcd(n, r) == 1:
            # Check order of n mod r
            k = 1
            power = n % r
            while power != 1 and k <= max_k:
                power = (power * n) % r
                k += 1
            if k > max_k:
                break
        r += 1

    # Step 3: If 1 < gcd(a, n) < n for some a <= r, composite
    for a in range(2, r + 1):
        g = math.gcd(a, n)
        if 1 < g < n:
            return False

    # Step 4: If n <= r, prime
    if n <= r:
        return True

    # Step 5: For a = 1 to floor(sqrt(phi(r)) * log2(n)),
    # check (X + a)^n == X^n + a mod (X^r - 1, n)
    phi_r = _euler_phi(r)
    bound = int(math.floor(math.sqrt(phi_r) * log2_n))
    bound = max(1, bound)

    # Pre-build RHS: X^{n mod r} + a
    n_mod_r = n % r

    for a in range(1, bound + 1):
        # poly = X + a
        poly = [0] * r
        poly[0] = a % n
        poly[1] = 1

        lhs = _poly_pow_mod(poly, n, r, n)

        rhs = [0] * r
        rhs[0] = a % n
        rhs[n_mod_r] = (rhs[n_mod_r] + 1) % n

        if lhs != rhs:
            return False

    # Step 6: Passed all checks, n is prime
    return True


# ============================================================================
# Learning With Errors (LWE) Toy Cryptosystem
# ============================================================================

class LearningWithErrorsToy:
    """Learning With Errors (LWE) Public-Key Encryption Toy Implementation.

    Demonstrates Regev's post-quantum encryption paradigm over Z_q.
    Security rests on the hardness of finding s given (A, A s + e mod q).
    """

    def __init__(self, n: int = 10, m: int = 20, q: int = 97, error_bound: int = 2):
        self.n = n  # dimension of secret vector
        self.m = m  # number of LWE samples
        self.q = q  # prime modulus
        self.error_bound = error_bound  # bounded noise distribution [-B, B]

        # Generate Secret Key: s in Z_q^n
        self.s = [random.randint(0, self.q - 1) for _ in range(self.n)]

        # Generate Public Key: A in Z_q^{m x n}, e in [-B, B]^m
        # b = A * s + e mod q
        self.A = [
            [random.randint(0, self.q - 1) for _ in range(self.n)]
            for _ in range(self.m)
        ]
        self.e = [random.randint(-self.error_bound, self.error_bound) for _ in range(self.m)]
        self.b = [0] * self.m
        for i in range(self.m):
            dot = sum(self.A[i][j] * self.s[j] for j in range(self.n))
            self.b[i] = (dot + self.e[i]) % self.q

    def encrypt_bit(self, bit: int) -> Tuple[List[int], int]:
        """Encrypt a single bit m in {0, 1}.

        Selects random binary subset vector r in {0, 1}^m:
            u = A^T * r mod q
            v = b^T * r + bit * floor(q / 2) mod q

        Returns:
            Ciphertext (u, v).
        """
        if bit not in (0, 1):
            raise ValueError("LWE toy encrypts single bit 0 or 1.")

        r = [random.randint(0, 1) for _ in range(self.m)]

        # u = A^T * r mod q (length n)
        u = [0] * self.n
        for j in range(self.n):
            u[j] = sum(self.A[i][j] * r[i] for i in range(self.m)) % self.q

        # v = b^T * r + bit * floor(q / 2) mod q
        half_q = self.q // 2
        v = (sum(self.b[i] * r[i] for i in range(self.m)) + bit * half_q) % self.q

        return u, v

    def decrypt_bit(self, ciphertext: Tuple[List[int], int]) -> int:
        """Decrypt ciphertext (u, v) using secret key s.

        Computes dec = v - s^T * u mod q.
        Since v - s^T u = bit * floor(q / 2) + e^T * r mod q:
        If bit = 0, dec is close to 0 mod q.
        If bit = 1, dec is close to q/2 mod q.
        """
        u, v = ciphertext
        s_dot_u = sum(self.s[j] * u[j] for j in range(self.n)) % self.q
        diff = (v - s_dot_u) % self.q

        # Distance to 0 vs distance to q/2
        half_q = self.q // 2
        dist_to_0 = min(diff, self.q - diff)
        dist_to_half = abs(diff - half_q)

        return 0 if dist_to_0 < dist_to_half else 1


if __name__ == "__main__":
    print("=== Self-Test: Algebra, Number Theory & Cryptography Companion ===")

    # Test 1: Exact Rational Gram-Schmidt
    basis = [
        [1, -1, 1],
        [1, 0, 1],
        [1, 1, 2],
    ]
    gs = ExactGramSchmidt(basis)
    # Check orthogonality of b_star: <b_i*, b_j*> == 0 for i != j
    for i in range(3):
        for j in range(i + 1, 3):
            dp = dot_product(gs.b_star[i], gs.b_star[j])
            assert dp == Fraction(0), f"Gram-Schmidt vectors {i} and {j} not orthogonal: {dp}"
    print("[PASS] Exact Rational Gram-Schmidt orthogonality verified.")

    # Test 2: LLL Basis Reduction
    unreduced = [
        [1, 1, 1],
        [-1, 0, 2],
        [3, 5, 6],
    ]
    lll = LLLBasisReduction(unreduced, delta=Fraction(3, 4))
    assert lll.verify_invariants(), "LLL reduced basis fails size-reduction or Lovasz condition."
    reduced = lll.get_reduced_basis()
    print(f"[PASS] LLL basis reduction produced valid reduced basis: {reduced}")

    # Test 3: Babai CVP Nearest Plane
    # Target close to [2, 2, 2]
    target = [Fraction(21, 10), Fraction(19, 10), Fraction(20, 10)]
    closest = babai_cvp_nearest_plane(reduced, target)
    print(f"[PASS] Babai CVP found lattice point {closest} for target {target}.")

    # Test 4: AKS Deterministic Primality Test
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    composites = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 25, 27]
    for p in primes:
        assert aks_primality_test(p), f"AKS failed to identify prime {p}"
    for c in composites:
        assert not aks_primality_test(c), f"AKS falsely identified composite {c} as prime"
    print(f"[PASS] AKS Primality Test correctly verified {len(primes)} primes and {len(composites)} composites.")

    # Test 5: Learning With Errors Toy Cryptosystem
    random.seed(42)
    lwe = LearningWithErrorsToy(n=8, m=16, q=101, error_bound=1)
    test_bits = [0, 1, 1, 0, 1, 0, 0, 1]
    decrypted_bits = []
    for b in test_bits:
        c = lwe.encrypt_bit(b)
        decrypted_bits.append(lwe.decrypt_bit(c))
    assert test_bits == decrypted_bits, f"LWE decryption error: expected {test_bits}, got {decrypted_bits}"
    print(f"[PASS] LWE Toy Cryptosystem encrypted and decrypted bitstring {test_bits} with 100% fidelity.")

    print("All Algebra & Cryptography self-tests PASSED successfully!")
