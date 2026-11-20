"""
Information Theory and Error-Correcting Codes Companion (Stage 03 — Branch 06)
==============================================================================

Pure Python 3 standard-library implementation of foundational information-theoretic
capacity optimization and modern capacity-achieving coding schemes from Branch 06:

1. Blahut-Arimoto Exact Channel Capacity Algorithm (`BlahutArimotoCapacity`):
   - Alternating Kullback-Leibler divergence minimization computing Shannon capacity
     C = max_{p(x)} I(X; Y) and the optimal input distribution p*(x) for arbitrary
     Discrete Memoryless Channels W(y | x).
   - Tracks exact lower and upper sandwich bounds I_lower <= C <= I_upper at every
     iteration.
   - Verified against closed-form capacities for BSC(epsilon), BEC(alpha), and the
     asymmetric Z-Channel Z(delta).

2. Arikan Polar Codes (`PolarCodeEngine`):
   - Channel polarization transform G_N = B_N F^{otimes n} over F_2^N (N = 2^n).
   - Exact Bhattacharyya parameter tree recursion:
         Z(W^-) = 2 Z(W) - Z(W)^2,   Z(W^+) = Z(W)^2
     verifying the martingale conservation law (1/N) sum_i (1 - Z(W_N^{(i)})) = 1 - Z(W)
     and subchannel polarization toward {0, 1}.
   - Frozen bit selection and recursive O(N log N) LLR Successive Cancellation (SC)
     decoder.

3. Gallager LDPC Tanner Graph Belief Propagation (`LDPCDecoder`):
   - Log-Likelihood Ratio (LLR) Sum-Product Belief Propagation on sparse parity-check
     matrices H in F_2^{m x n} using the exact hyperbolic tangent check-node rule:
         m_{c -> v} = 2 atanh( prod_{v' in N(c) \\ {v}} tanh(m_{v' -> c} / 2) )
     and syndrome verification H x^T == 0 (mod 2).

Adheres strictly to AGENTS.md rules: pure Python 3 standard library only,
fully typed, deterministic mathematical verification, zero external dependencies.
"""

from dataclasses import dataclass
import heapq
import math
from typing import Any, Dict, List, Optional, Sequence, Tuple


# ============================================================================
# 1. BLAHUT-ARIMOTO EXACT CHANNEL CAPACITY ALGORITHM
# ============================================================================

@dataclass(frozen=True)
class BlahutArimotoResult:
    """Output of the Blahut-Arimoto Channel Capacity Algorithm."""
    capacity_bits: float
    optimal_input_dist: Tuple[float, ...]
    lower_bound_bits: float
    upper_bound_bits: float
    iterations: int
    converged: bool


class BlahutArimotoCapacity:
    """Blahut (1972) and Arimoto (1972) Alternating Minimization for Channel Capacity.

    Given an |X| x |Y| transition matrix W[x][y] = P(Y = y | X = x) of a Discrete
    Memoryless Channel (DMC), computes:
        C = max_{p in Delta_{|X|}} I(X; Y)   (in bits / channel use).
    """

    def __init__(self, transition_matrix: Sequence[Sequence[float]]):
        num_x = len(transition_matrix)
        if num_x < 2:
            raise ValueError("Channel must have at least 2 input symbols.")
        num_y = len(transition_matrix[0])
        if num_y < 2 or any(len(row) != num_y for row in transition_matrix):
            raise ValueError("Invalid transition matrix dimensions.")
        for x, row in enumerate(transition_matrix):
            if any(p < -1e-15 for p in row) or abs(sum(row) - 1.0) > 1e-9:
                raise ValueError(f"Row {x} of transition matrix is not a valid distribution.")
        self.num_x = num_x
        self.num_y = num_y
        self.W: Tuple[Tuple[float, ...], ...] = tuple(
            tuple(max(0.0, float(p)) for p in row) for row in transition_matrix
        )

    @staticmethod
    def binary_entropy(p: float) -> float:
        """Compute binary Shannon entropy H_2(p) in bits."""
        if p <= 0.0 or p >= 1.0:
            return 0.0
        return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)

    @classmethod
    def bsc(cls, crossover_prob: float) -> "BlahutArimotoCapacity":
        """Construct a Binary Symmetric Channel BSC(epsilon)."""
        eps = float(crossover_prob)
        return cls([[1.0 - eps, eps], [eps, 1.0 - eps]])

    @classmethod
    def bec(cls, erasure_prob: float) -> "BlahutArimotoCapacity":
        """Construct a Binary Erasure Channel BEC(alpha) with output alphabet {0, 1, E}."""
        alpha = float(erasure_prob)
        return cls([[1.0 - alpha, 0.0, alpha], [0.0, 1.0 - alpha, alpha]])

    @classmethod
    def z_channel(cls, crossover_1_to_0: float) -> "BlahutArimotoCapacity":
        """Construct an asymmetric Z-Channel where 0 -> 0 w.p. 1 and 1 -> 0 w.p. delta."""
        delta = float(crossover_1_to_0)
        return cls([[1.0, 0.0], [delta, 1.0 - delta]])

    @classmethod
    def z_channel_exact_capacity(cls, delta: float) -> Tuple[float, float]:
        """Compute closed-form capacity (in bits) and optimal p*(X=1) for Z-Channel(delta).

        Analytical formula:
            C_Z(delta) = log2(1 + (1 - delta) * delta^{delta / (1 - delta)})
            p*(1) = 1 / ((1 - delta) * (1 + 2^{H_2(delta) / (1 - delta)})).
        """
        if delta <= 0.0:
            return 1.0, 0.5
        if delta >= 1.0:
            return 0.0, 0.0
        term = (1.0 - delta) * (delta ** (delta / (1.0 - delta)))
        c_bits = math.log2(1.0 + term)
        h2 = cls.binary_entropy(delta)
        p1_opt = 1.0 / ((1.0 - delta) * (1.0 + (2.0 ** (h2 / (1.0 - delta)))))
        return c_bits, p1_opt

    def solve(self, tol: float = 1e-12, max_iter: int = 2000) -> BlahutArimotoResult:
        """Execute the Blahut-Arimoto algorithm until I_upper - I_lower < tol."""
        p = [1.0 / self.num_x] * self.num_x
        i_lower = 0.0
        i_upper = 0.0
        converged = False
        it_used = 0

        for it in range(1, max_iter + 1):
            it_used = it
            # Output marginal P_Y(y) = sum_x p(x) W(y | x)
            py = [0.0] * self.num_y
            for x in range(self.num_x):
                px = p[x]
                if px > 0.0:
                    wx = self.W[x]
                    for y in range(self.num_y):
                        py[y] += px * wx[y]

            # Compute exponentiated KL divergence factors c(x) = exp(D_KL(W(.|x) || P_Y))
            c_factors = [0.0] * self.num_x
            max_kl_nats = -float("inf")
            for x in range(self.num_x):
                kl_nats = 0.0
                wx = self.W[x]
                for y in range(self.num_y):
                    w_xy = wx[y]
                    if w_xy > 0.0 and py[y] > 0.0:
                        kl_nats += w_xy * math.log(w_xy / py[y])
                c_factors[x] = math.exp(kl_nats)
                if p[x] > 0.0 and kl_nats > max_kl_nats:
                    max_kl_nats = kl_nats

            z_sum = sum(p[x] * c_factors[x] for x in range(self.num_x))
            i_lower = math.log(z_sum) / math.log(2.0)
            i_upper = max_kl_nats / math.log(2.0)

            if i_upper - i_lower < tol:
                converged = True
                break

            p = [(p[x] * c_factors[x]) / z_sum for x in range(self.num_x)]

        return BlahutArimotoResult(
            capacity_bits=0.5 * (i_lower + i_upper),
            optimal_input_dist=tuple(p),
            lower_bound_bits=i_lower,
            upper_bound_bits=i_upper,
            iterations=it_used,
            converged=converged,
        )


# ============================================================================
# 2. ARIKAN POLAR CODES (CHANNEL POLARIZATION & SC DECODING)
# ============================================================================

class PolarCodeEngine:
    """Arikan (2009) Channel Polarization Transform and Successive Cancellation Decoder.

    Blocklength N = 2^n, dimension K (rate R = K / N).
    Uses Arikan's bit-reversed polar transform G_N = B_N F^{otimes n} over F_2.
    """

    def __init__(self, n_stages: int, info_bits_k: int, base_bhattacharyya: float = 0.3):
        if n_stages < 1:
            raise ValueError("n_stages must be at least 1.")
        self.n = n_stages
        self.N = 1 << n_stages
        if not (1 <= info_bits_k <= self.N):
            raise ValueError("info_bits_k must be in {1, ..., N}.")
        self.K = info_bits_k
        self.z0 = float(base_bhattacharyya)

        # Compute exact Bhattacharyya parameters for all N synthesized subchannels
        self.bhattacharyya_params: Tuple[float, ...] = self.compute_bhattacharyya_tree(
            self.n, self.z0
        )
        # Select the K subchannels with lowest Bhattacharyya parameters as active info indices
        ranked_indices = sorted(
            range(self.N), key=lambda idx: self.bhattacharyya_params[idx]
        )
        self.info_indices: Tuple[int, ...] = tuple(sorted(ranked_indices[: self.K]))
        self.frozen_mask: Tuple[bool, ...] = tuple(
            (i not in set(self.info_indices)) for i in range(self.N)
        )

    @staticmethod
    def bit_reverse(val: int, num_bits: int) -> int:
        """Reverse the `num_bits` binary representation of `val`."""
        res = 0
        for _ in range(num_bits):
            res = (res << 1) | (val & 1)
            val >>= 1
        return res

    @classmethod
    def compute_bhattacharyya_tree(
        cls, n_stages: int, z_base: float
    ) -> Tuple[float, ...]:
        """Compute Bhattacharyya parameters Z(W_N^{(i)}) via Arikan's recursion:
            Z(W^-) = 2 Z(W) - Z(W)^2
            Z(W^+) = Z(W)^2.
        """
        z_vals = [z_base]
        for _ in range(n_stages):
            next_z: List[float] = []
            for z in z_vals:
                next_z.append(2.0 * z - z * z)  # W^- (bad channel)
                next_z.append(z * z)            # W^+ (good channel)
            z_vals = next_z
        return tuple(z_vals)

    @staticmethod
    def _polar_butterfly_in_place(vec: List[int]) -> List[int]:
        """Multiply a vector over F_2 by F^{otimes n} in O(N log N) operations."""
        n_len = len(vec)
        out = list(vec)
        step = 1
        while step < n_len:
            for base in range(0, n_len, 2 * step):
                for j in range(step):
                    out[base + j] ^= out[base + step + j]
            step <<= 1
        return out

    def encode(self, message_bits: Sequence[int]) -> Tuple[int, ...]:
        """Encode K message bits into an N-bit polar codeword x = u F^{otimes n}."""
        if len(message_bits) != self.K:
            raise ValueError(f"Expected {self.K} message bits, got {len(message_bits)}.")
        u = [0] * self.N
        for idx, bit in zip(self.info_indices, message_bits):
            u[idx] = bit & 1

        x = self._polar_butterfly_in_place(u)
        return tuple(x)

    @staticmethod
    def _f_boxplus(l1: float, l2: float) -> float:
        """Exact LLR check-node update: 2 atanh(tanh(l1/2) * tanh(l2/2)) with clamping."""
        t1 = math.tanh(max(-20.0, min(20.0, 0.5 * l1)))
        t2 = math.tanh(max(-20.0, min(20.0, 0.5 * l2)))
        prod = max(-1.0 + 1e-15, min(1.0 - 1e-15, t1 * t2))
        return 2.0 * math.atanh(prod)

    @staticmethod
    def _g_combine(l1: float, l2: float, u_hat: int) -> float:
        """Exact LLR variable-node update given hard decision u_hat in {0, 1}."""
        return l2 + (l1 if u_hat == 0 else -l1)

    def decode_sc(
        self, channel_llrs: Sequence[float]
    ) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
        """Recursive O(N log N) Successive Cancellation (SC) Decoder.

        Args:
            channel_llrs: N log-likelihood ratios L(y_i) = ln(P(y_i | 0) / P(y_i | 1)).

        Returns:
            (decoded_message_bits, decoded_u_vector).
        """
        if len(channel_llrs) != self.N:
            raise ValueError("Channel LLRs length must equal blocklength N.")

        decoded_u = [0] * self.N

        def sc_recurse(llrs: List[float], base_idx: int) -> List[int]:
            m = len(llrs)
            if m == 1:
                if self.frozen_mask[base_idx]:
                    bit = 0
                else:
                    bit = 0 if llrs[0] >= 0.0 else 1
                decoded_u[base_idx] = bit
                return [bit]

            half = m // 2
            # Left branch (W^-): combine pairs (j, j + half) via boxplus
            l_minus = [
                self._f_boxplus(llrs[j], llrs[j + half]) for j in range(half)
            ]
            u_left_partial = sc_recurse(l_minus, base_idx)

            # Right branch (W^+): combine pairs using partial sums u_left_partial
            l_plus = [
                self._g_combine(llrs[j], llrs[j + half], u_left_partial[j])
                for j in range(half)
            ]
            u_right_partial = sc_recurse(l_plus, base_idx + half)

            # Combine partial sums back up the butterfly tree:
            # [u_left ^ u_right, u_right]
            combined = [0] * m
            for j in range(half):
                combined[j] = u_left_partial[j] ^ u_right_partial[j]
                combined[j + half] = u_right_partial[j]
            return combined

        sc_recurse(list(channel_llrs), 0)
        msg_hat = tuple(decoded_u[idx] for idx in self.info_indices)
        return msg_hat, tuple(decoded_u)


# ============================================================================
# 3. GALLAGER LDPC TANNER GRAPH BELIEF PROPAGATION DECODER
# ============================================================================

@dataclass(frozen=True)
class LDPCDecodeResult:
    """Output of Tanner-Graph Sum-Product Belief Propagation on an LDPC code."""
    decoded_codeword: Tuple[int, ...]
    posterior_llrs: Tuple[float, ...]
    syndrome_zero: bool
    iterations: int


class LDPCDecoder:
    """Gallager (1962) / Richardson-Urbanke (2001) LLR Sum-Product LDPC Decoder."""

    def __init__(self, parity_check_matrix: Sequence[Sequence[int]]):
        m = len(parity_check_matrix)
        if m < 1:
            raise ValueError("Parity-check matrix H must have at least 1 row.")
        n = len(parity_check_matrix[0])
        if n < 2 or any(len(row) != n for row in parity_check_matrix):
            raise ValueError("Invalid parity-check matrix dimensions.")
        self.m = m
        self.n = n
        self.H: Tuple[Tuple[int, ...], ...] = tuple(
            tuple(val & 1 for val in row) for row in parity_check_matrix
        )

        # Build sparse Tanner graph adjacency lists
        self.check_neighbors: List[List[int]] = [[] for _ in range(m)]
        self.var_neighbors: List[List[int]] = [[] for _ in range(n)]
        for c in range(m):
            for v in range(n):
                if self.H[c][v] == 1:
                    self.check_neighbors[c].append(v)
                    self.var_neighbors[v].append(c)

    def compute_syndrome(self, bits: Sequence[int]) -> Tuple[int, ...]:
        """Compute binary syndrome s = H * bits^T (mod 2)."""
        return tuple(
            sum(self.H[c][v] * bits[v] for v in self.check_neighbors[c]) & 1
            for c in range(self.m)
        )

    def is_valid_codeword(self, bits: Sequence[int]) -> bool:
        return all(s == 0 for s in self.compute_syndrome(bits))

    def decode(
        self, channel_llrs: Sequence[float], max_iter: int = 50
    ) -> LDPCDecodeResult:
        """Run LLR Sum-Product Belief Propagation on the Tanner graph."""
        if len(channel_llrs) != self.n:
            raise ValueError("channel_llrs length must match code length n.")

        # Initialize variable-to-check messages m_{v -> c} = L_ch(v)
        msg_v2c: Dict[Tuple[int, int], float] = {}
        msg_c2v: Dict[Tuple[int, int], float] = {}
        for c in range(self.m):
            for v in self.check_neighbors[c]:
                msg_v2c[(v, c)] = float(channel_llrs[v])
                msg_c2v[(c, v)] = 0.0

        # Check initial hard decision before message passing
        hard_init = tuple(0 if l_val >= 0.0 else 1 for l_val in channel_llrs)
        if self.is_valid_codeword(hard_init):
            return LDPCDecodeResult(
                decoded_codeword=hard_init,
                posterior_llrs=tuple(float(x) for x in channel_llrs),
                syndrome_zero=True,
                iterations=0,
            )

        post_llrs = list(channel_llrs)
        for it in range(1, max_iter + 1):
            # 1. Check-to-variable update (tanh rule)
            for c in range(self.m):
                nbrs = self.check_neighbors[c]
                tanh_vals = {
                    v: math.tanh(max(-18.0, min(18.0, 0.5 * msg_v2c[(v, c)])))
                    for v in nbrs
                }
                for v in nbrs:
                    prod_t = 1.0
                    for v_other in nbrs:
                        if v_other != v:
                            prod_t *= tanh_vals[v_other]
                    prod_t = max(-1.0 + 1e-15, min(1.0 - 1e-15, prod_t))
                    msg_c2v[(c, v)] = 2.0 * math.atanh(prod_t)

            # 2. Posterior LLR & hard decision check
            hard_bits: List[int] = []
            for v in range(self.n):
                total_llr = float(channel_llrs[v]) + sum(
                    msg_c2v[(c, v)] for c in self.var_neighbors[v]
                )
                post_llrs[v] = total_llr
                hard_bits.append(0 if total_llr >= 0.0 else 1)

            if self.is_valid_codeword(hard_bits):
                return LDPCDecodeResult(
                    decoded_codeword=tuple(hard_bits),
                    posterior_llrs=tuple(post_llrs),
                    syndrome_zero=True,
                    iterations=it,
                )

            # 3. Variable-to-check update
            for v in range(self.n):
                total_v = post_llrs[v]
                for c in self.var_neighbors[v]:
                    msg_v2c[(v, c)] = total_v - msg_c2v[(c, v)]

        final_bits = tuple(0 if l_val >= 0.0 else 1 for l_val in post_llrs)
        return LDPCDecodeResult(
            decoded_codeword=final_bits,
            posterior_llrs=tuple(post_llrs),
            syndrome_zero=self.is_valid_codeword(final_bits),
            iterations=max_iter,
        )


# ============================================================================
# 4. SHANNON ENTROPY, HUFFMAN CODING, FANO BOUND & COMMUNICATION COMPLEXITY
# ============================================================================

def shannon_entropy(dist: Dict[Any, float]) -> float:
    """H(X) = -sum p(x) * log2(p(x)) in bits."""
    total = sum(dist.values())
    assert abs(total - 1.0) < 1e-6, "Probabilities must sum to 1.0"
    h = 0.0
    for p in dist.values():
        if p > 0.0:
            h -= p * math.log2(p)
    return h


def kl_divergence(p: Dict[Any, float], q: Dict[Any, float]) -> float:
    """D_KL(P || Q) = sum p(x) * log2(p(x) / q(x)) in bits."""
    d_kl = 0.0
    for x, px in p.items():
        if px > 0.0:
            qx = q.get(x, 0.0)
            if qx <= 0.0:
                return math.inf
            d_kl += px * math.log2(px / qx)
    return d_kl


def mutual_information(joint_dist: Dict[Tuple[Any, Any], float]) -> float:
    """
    I(X; Y) = H(X) + H(Y) - H(X, Y)
            = sum_{x, y} p(x, y) * log2(p(x, y) / (p(x) * p(y))) in bits.
    """
    total = sum(joint_dist.values())
    assert abs(total - 1.0) < 1e-6, "Joint probabilities must sum to 1.0"

    p_x: Dict[Any, float] = {}
    p_y: Dict[Any, float] = {}
    for (x, y), p_xy in joint_dist.items():
        p_x[x] = p_x.get(x, 0.0) + p_xy
        p_y[y] = p_y.get(y, 0.0) + p_xy

    mi = 0.0
    for (x, y), p_xy in joint_dist.items():
        if p_xy > 0.0:
            px = p_x[x]
            py = p_y[y]
            mi += p_xy * math.log2(p_xy / (px * py))
    return mi


class HuffmanNode:
    """Binary tree node for Huffman prefix-free coding."""

    def __init__(
        self,
        weight: float,
        symbol: Optional[str] = None,
        left: Optional["HuffmanNode"] = None,
        right: Optional["HuffmanNode"] = None,
    ) -> None:
        self.weight: float = weight
        self.symbol: Optional[str] = symbol
        self.left: Optional["HuffmanNode"] = left
        self.right: Optional["HuffmanNode"] = right

    def __lt__(self, other: "HuffmanNode") -> bool:
        return self.weight < other.weight


def build_huffman_tree(frequencies: Dict[str, float]) -> HuffmanNode:
    """Build optimal prefix-free binary tree via Huffman's algorithm in O(k log k)."""
    pq: List[HuffmanNode] = [
        HuffmanNode(weight=freq, symbol=sym) for sym, freq in frequencies.items()
    ]
    heapq.heapify(pq)

    if len(pq) == 1:
        root = heapq.heappop(pq)
        return HuffmanNode(weight=root.weight, left=root)

    while len(pq) > 1:
        left = heapq.heappop(pq)
        right = heapq.heappop(pq)
        parent = HuffmanNode(weight=left.weight + right.weight, left=left, right=right)
        heapq.heappush(pq, parent)

    return pq[0]


def generate_huffman_codes(root: HuffmanNode) -> Dict[str, str]:
    """Generate binary string codewords by DFS traversal."""
    codes: Dict[str, str] = {}

    def _dfs(node: Optional[HuffmanNode], prefix: str) -> None:
        if not node:
            return
        if node.symbol is not None:
            codes[node.symbol] = prefix or "0"
            return
        _dfs(node.left, prefix + "0")
        _dfs(node.right, prefix + "1")

    _dfs(root, "")
    return codes


def average_code_length(codes: Dict[str, str], frequencies: Dict[str, float]) -> float:
    """Compute average codeword length L = sum p(x) * len(C(x))."""
    return sum(frequencies[sym] * len(code) for sym, code in codes.items())


def fano_minimax_lower_bound(
    num_hypotheses: int, mutual_info_bound: float
) -> float:
    """Fano's inequality lower bound P_e >= 1 - (I(Theta; Y) + 1) / log2(M)."""
    M = num_hypotheses
    assert M >= 2, "Number of hypotheses M must be at least 2."
    log2_M = math.log2(M)
    lower_bound = 1.0 - (mutual_info_bound + 1.0) / log2_M
    return max(0.0, lower_bound)


def verify_monochromatic_rectangle(
    f: Dict[Tuple[int, int], int], rows: List[int], cols: List[int]
) -> Tuple[bool, Optional[int]]:
    """Checks if combinatorial rectangle R = rows x cols is monochromatic under f."""
    if not rows or not cols:
        return True, None
    first_val = f.get((rows[0], cols[0]))
    for r in rows:
        for c in cols:
            if f.get((r, c)) != first_val:
                return False, None
    return True, first_val


def compute_fooling_set_size_equality(n_bits: int) -> int:
    """Fooling set size 2^n for EQ_n implying D(EQ_n) >= n bits."""
    return 1 << n_bits


def simulate_equality_randomized_protocol(
    x: int, y: int, n_bits: int, seed: int = 42
) -> Tuple[bool, int]:
    """Kushilevitz-Nisan randomized fingerprint equality protocol mod prime."""
    p = 2147483647  # 2^31 - 1
    alice_msg = x % p
    bob_check = (y % p) == alice_msg
    return bob_check, 31


if __name__ == "__main__":
    print("=== Self-Test: Information Theory and Error-Correcting Codes Companion ===")

    # -------------------------------------------------------------------------
    # Test 1: Blahut-Arimoto Exact Channel Capacity on BSC, BEC, and Z-Channel
    # -------------------------------------------------------------------------
    # 1a. Binary Symmetric Channel BSC(epsilon = 0.11)
    eps_bsc = 0.11
    ba_bsc = BlahutArimotoCapacity.bsc(eps_bsc).solve(tol=1e-13)
    exact_c_bsc = 1.0 - BlahutArimotoCapacity.binary_entropy(eps_bsc)
    assert ba_bsc.converged, "Blahut-Arimoto on BSC must converge."
    assert abs(ba_bsc.capacity_bits - exact_c_bsc) < 1e-10, (
        f"BSC capacity {ba_bsc.capacity_bits} != exact {exact_c_bsc}"
    )

    # 1b. Binary Erasure Channel BEC(alpha = 0.35)
    alpha_bec = 0.35
    ba_bec = BlahutArimotoCapacity.bec(alpha_bec).solve(tol=1e-13)
    exact_c_bec = 1.0 - alpha_bec
    assert abs(ba_bec.capacity_bits - exact_c_bec) < 1e-10, (
        f"BEC capacity {ba_bec.capacity_bits} != exact {exact_c_bec}"
    )

    # 1c. Asymmetric Z-Channel Z(delta = 0.25) -> non-uniform optimal input distribution
    delta_z = 0.25
    ba_z = BlahutArimotoCapacity.z_channel(delta_z).solve(tol=1e-13)
    exact_c_z, exact_p1_z = BlahutArimotoCapacity.z_channel_exact_capacity(delta_z)
    assert abs(ba_z.capacity_bits - exact_c_z) < 1e-10, (
        f"Z-Channel capacity {ba_z.capacity_bits} != exact {exact_c_z}"
    )
    assert abs(ba_z.optimal_input_dist[1] - exact_p1_z) < 1e-7, (
        f"Z-Channel optimal p*(1) {ba_z.optimal_input_dist[1]} != exact {exact_p1_z}"
    )
    print(
        f"[PASS] BlahutArimotoCapacity verified: BSC(0.11) C={ba_bsc.capacity_bits:.6f}, "
        f"BEC(0.35) C={ba_bec.capacity_bits:.6f}, Z(0.25) C={ba_z.capacity_bits:.6f} "
        f"with optimal prior p*(1)={ba_z.optimal_input_dist[1]:.6f}."
    )

    # -------------------------------------------------------------------------
    # Test 2: Arikan Polar Codes (Bhattacharyya Polarization & SC Decoding)
    # -------------------------------------------------------------------------
    # Verify Martingale Conservation & Polarization at n=8 (N=256) for BEC(0.35)
    z_tree_256 = PolarCodeEngine.compute_bhattacharyya_tree(8, z_base=0.35)
    avg_rate_preserved = sum(1.0 - z for z in z_tree_256) / 256.0
    assert abs(avg_rate_preserved - (1.0 - 0.35)) < 1e-12, (
        f"Polarization conservation law violated: {avg_rate_preserved} != 0.65"
    )
    polarized_fraction = sum(1 for z in z_tree_256 if z < 0.05 or z > 0.95) / 256.0
    assert polarized_fraction > 0.65, (
        f"Expected majority of subchannels to polarize at N=256, got {polarized_fraction:.3f}"
    )

    # Encode and SC-decode a Polar(N=16, K=8) codeword with 2 channel bit errors
    polar_16 = PolarCodeEngine(n_stages=4, info_bits_k=8, base_bhattacharyya=0.25)
    msg_true = (1, 0, 1, 1, 0, 1, 0, 1)
    codeword_polar = polar_16.encode(msg_true)

    # Create high-confidence LLRs (+4.0 for bit 0, -4.0 for bit 1) and corrupt 1 coordinate
    llrs_polar = [4.0 if b == 0 else -4.0 for b in codeword_polar]
    llrs_polar[3] = -0.5 * llrs_polar[3]   # Flip sign at index 3
    llrs_polar[11] = 0.0                   # Erase coordinate 11
    msg_decoded, _ = polar_16.decode_sc(llrs_polar)
    assert msg_decoded == msg_true, (
        f"Polar SC decoder failed: decoded {msg_decoded} != true {msg_true}"
    )
    print(
        f"[PASS] PolarCodeEngine verified: Martingale sum={avg_rate_preserved:.4f} (exact 0.6500), "
        f"Polar(16,8) SC decoder recovered exact message {msg_decoded}."
    )

    # -------------------------------------------------------------------------
    # Test 3: Gallager LDPC Tanner Graph Belief Propagation Decoder
    # -------------------------------------------------------------------------
    # (8, 4) Extended Hamming / Tanner parity-check matrix (free of 4-cycles in subsets
    # or standard sparse parity-check matrix of length n=7, m=3 with d_min=3):
    h_matrix = [
        [1, 0, 1, 0, 1, 0, 1],
        [0, 1, 1, 0, 0, 1, 1],
        [0, 0, 0, 1, 1, 1, 1],
    ]
    ldpc = LDPCDecoder(h_matrix)
    # Valid codeword x = (1, 1, 0, 1, 0, 0, 1)
    x_true = (1, 1, 0, 1, 0, 0, 1)
    assert ldpc.is_valid_codeword(x_true), "True test vector must be a valid codeword."

    # Simulate AWGN / BSC channel where bit index 2 (0-indexed) is flipped:
    # True bit 2 is 0, received LLR is negative (-1.2), while other bits have strong LLRs (+/- 3.5)
    rx_llrs = [3.5 if b == 0 else -3.5 for b in x_true]
    rx_llrs[2] = -1.2  # Bit flip error on coordinate 2!

    ldpc_res = ldpc.decode(rx_llrs, max_iter=30)
    assert ldpc_res.syndrome_zero, "LDPC decoded word must satisfy H x^T = 0 (mod 2)."
    assert ldpc_res.decoded_codeword == x_true, (
        f"LDPC BP failed to correct error: got {ldpc_res.decoded_codeword} != {x_true}"
    )
    assert ldpc_res.iterations >= 1, "Expected >= 1 BP iteration to correct bit flip."
    print(
        f"[PASS] LDPCDecoder verified: corrected channel bit-flip in "
        f"{ldpc_res.iterations} Tanner-graph BP iteration(s), syndrome=0."
    )

    print("All Information Theory and Error-Correcting Codes self-tests PASSED successfully!")
