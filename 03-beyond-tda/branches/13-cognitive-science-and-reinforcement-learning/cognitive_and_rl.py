"""
Cognitive Science & Reinforcement Learning Algorithmic Companion (Stage 03 — Branch 04)
========================================================================================

Pure Python 3 standard-library implementation of associative cognitive memory,
dense attention dynamics, adversarial multi-armed bandits, and contraction mappings:
1. Classical Hopfield Network: Hebbian learning, asynchronous update, and Lyapunov energy descent
2. Continuous Modern Hopfield Network: Dense associative memory & transformer self-attention correspondence
3. EXP3 Adversarial Bandit: Importance-weighted unbiased estimators and sublinear regret bounds
4. Bellman Contraction Solver: Value Iteration with empirical Banach fixed-point contraction verification

Adheres strictly to AGENTS.md rules: pure standard library, zero external dependencies,
exact mathematical invariants, standalone self-tests.
"""

import math
import random
from typing import Dict, List, Optional, Tuple


# ============================================================================
# 1. Classical Discrete Hopfield Network
# ============================================================================

class HopfieldNetwork:
    """Discrete Hopfield Network with bipolar states s in {-1, +1}^N.

    Implements Hebbian storage and proves monotonic descent of Lyapunov energy:
        E(s) = - (1/2) * s^T W s = - (1/2) * sum_{i, j} W_{ij} s_i s_j
    """

    def __init__(self, num_neurons: int):
        self.N = num_neurons
        # Weight matrix N x N, initialized to zero
        self.W: List[List[float]] = [[0.0] * self.N for _ in range(self.N)]
        self.num_memories: int = 0

    def store_patterns(self, patterns: List[List[int]]) -> None:
        """Store bipolar memory patterns using Hebbian learning rule."""
        p = len(patterns)
        if p == 0:
            return
        self.num_memories = p
        # W_{ij} = (1/N) * sum_{mu=1}^p xi_i^mu * xi_j^mu for i != j
        for i in range(self.N):
            for j in range(self.N):
                if i == j:
                    self.W[i][j] = 0.0
                else:
                    hebb_sum = sum(pat[i] * pat[j] for pat in patterns)
                    self.W[i][j] = float(hebb_sum) / float(self.N)

    def energy(self, state: List[int]) -> float:
        """Compute the Lyapunov energy E(s) = -0.5 * sum_{i, j} W_{ij} s_i s_j."""
        total = 0.0
        for i in range(self.N):
            s_i = state[i]
            for j in range(self.N):
                total += self.W[i][j] * s_i * state[j]
        return -0.5 * total

    def update_neuron(self, state: List[int], idx: int) -> Tuple[int, float]:
        """Asynchronously update neuron idx according to local field h_i = sum_j W_{ij} s_j.

        Returns:
            Tuple (new_state_val, delta_energy).
        """
        h_i = sum(self.W[idx][j] * state[j] for j in range(self.N))
        old_val = state[idx]
        new_val = 1 if h_i >= 0.0 else -1
        delta_s = new_val - old_val

        # Delta E = - Delta s_i * h_i <= 0
        delta_energy = -delta_s * h_i
        state[idx] = new_val
        return new_val, delta_energy

    def retrieve(self, initial_state: List[int], max_epochs: int = 20) -> Tuple[List[int], bool]:
        """Retrieve stored attractor from noisy initial state via asynchronous updates.

        Returns:
            Tuple (converged_state, is_stable).
        """
        curr = list(initial_state)
        for _ in range(max_epochs):
            changed = False
            for i in range(self.N):
                old_val = curr[i]
                new_val, delta_e = self.update_neuron(curr, i)
                assert delta_e <= 1e-9, f"Lyapunov energy increased! Delta E = {delta_e}"
                if new_val != old_val:
                    changed = True
            if not changed:
                return curr, True
        return curr, False


# ============================================================================
# 2. Continuous Modern Hopfield Network (Dense Associative Memory)
# ============================================================================

def _softmax(logits: List[float]) -> List[float]:
    """Numerically stable softmax."""
    max_l = max(logits)
    exp_l = [math.exp(x - max_l) for x in logits]
    sum_exp = sum(exp_l)
    return [x / sum_exp for x in exp_l]


class ContinuousModernHopfield:
    """Continuous Modern Hopfield Network (Ramsauer et al. 2020 / Krotov & Hopfield 2016).

    Demonstrates dense associative memory where state update is mathematically
    isomorphic to transformer scaled dot-product self-attention:
        s^{(t+1)} = X * softmax(beta * X^T * s^{(t)})
    """

    def __init__(self, dim: int, beta: float = 1.0):
        self.dim = dim
        self.beta = beta
        # Stored patterns matrix X of shape (dim, M)
        self.patterns: List[List[float]] = []

    def store_patterns(self, pattern_matrix: List[List[float]]) -> None:
        """Store continuous pattern column vectors."""
        self.patterns = [list(col) for col in pattern_matrix]

    def energy(self, state: List[float]) -> float:
        """Lyapunov energy function: E(s) = -(1/beta) * lse(beta * X^T s) + 0.5 * ||s||^2."""
        M = len(self.patterns)
        # Compute dot products X^T s
        dots = [sum(self.patterns[m][d] * state[d] for d in range(self.dim)) for m in range(M)]
        # log-sum-exp
        scaled = [self.beta * d for d in dots]
        max_s = max(scaled)
        lse = max_s + math.log(sum(math.exp(x - max_s) for x in scaled))
        norm_sq = sum(x * x for x in state)
        return -(1.0 / self.beta) * lse + 0.5 * norm_sq

    def update_step(self, state: List[float]) -> Tuple[List[float], List[float]]:
        """Perform one synchronous dense attention update.

        Returns:
            Tuple (next_state, attention_weights).
        """
        M = len(self.patterns)
        # Raw attention scores: beta * X^T s
        scores = [
            self.beta * sum(self.patterns[m][d] * state[d] for d in range(self.dim))
            for m in range(M)
        ]
        attn = _softmax(scores)

        # Weighted combination of pattern vectors: next_s = X * attn
        next_s = [0.0] * self.dim
        for d in range(self.dim):
            next_s[d] = sum(self.patterns[m][d] * attn[m] for m in range(M))

        return next_s, attn


# ============================================================================
# 3. EXP3 Adversarial Multi-Armed Bandit
# ============================================================================

class EXP3AdversarialBandit:
    """Exponential-weight algorithm for Exploration and Exploitation (Auer et al. 2002).

    Guarantees sublinear regret O(sqrt(T * K * ln(K))) against an arbitrary or adversarial payoff stream.
    """

    def __init__(self, num_arms: int, gamma: float = 0.1):
        if not (0.0 < gamma <= 1.0):
            raise ValueError("Exploration parameter gamma must be in (0, 1].")
        self.K = num_arms
        self.gamma = gamma
        self.weights: List[float] = [1.0] * self.K
        self.probabilities: List[float] = [1.0 / float(self.K)] * self.K

    def _update_distribution(self) -> None:
        """Compute action selection distribution p_i = (1 - gamma) * (w_i / sum w) + gamma / K."""
        total_w = sum(self.weights)
        inv_total = 1.0 / total_w
        for i in range(self.K):
            self.probabilities[i] = (1.0 - self.gamma) * (self.weights[i] * inv_total) + (self.gamma / float(self.K))

    def select_arm(self) -> int:
        """Sample an arm according to probability distribution."""
        self._update_distribution()
        r = random.random()
        cumulative = 0.0
        for i, p in enumerate(self.probabilities):
            cumulative += p
            if r <= cumulative:
                return i
        return self.K - 1

    def update(self, arm_selected: int, payoff: float) -> None:
        """Update weights based on observed payoff using importance-weighted estimator."""
        p_chosen = self.probabilities[arm_selected]
        # Unbiased importance-weighted payoff estimator: r_hat = payoff / p_chosen
        estimated_payoff = payoff / p_chosen

        # Multiplicative weight update: w_i := w_i * exp(gamma * r_hat_i / K)
        growth = math.exp((self.gamma * estimated_payoff) / float(self.K))
        self.weights[arm_selected] *= growth


# ============================================================================
# 4. Bellman Contraction Mapping Solver
# ============================================================================

class BellmanContractionSolver:
    """Value Iteration demonstrating empirical Banach fixed-point contraction.

    The Bellman optimality operator T is a gamma-contraction in the infinity norm:
        ||T V1 - T V2||_inf <= gamma * ||V1 - V2||_inf
    """

    def __init__(
        self,
        states: List[int],
        actions: List[int],
        transitions: Dict[Tuple[int, int], List[Tuple[float, int]]],  # (s, a) -> [(prob, next_s)]
        rewards: Dict[Tuple[int, int], float],  # (s, a) -> reward
        discount: float = 0.9,
    ):
        if not (0.0 <= discount < 1.0):
            raise ValueError("Discount factor gamma must be in [0, 1).")
        self.states = list(states)
        self.actions = list(actions)
        self.transitions = transitions
        self.rewards = rewards
        self.gamma = discount

    def bellman_operator(self, V: Dict[int, float]) -> Dict[int, float]:
        """Apply Bellman optimality operator (T V)(s) = max_a [ R(s, a) + gamma * sum P(s'|s,a) V(s') ]."""
        next_V: Dict[int, float] = {}
        for s in self.states:
            action_values = []
            for a in self.actions:
                r = self.rewards.get((s, a), 0.0)
                expected_future = sum(
                    prob * V.get(s_next, 0.0)
                    for prob, s_next in self.transitions.get((s, a), [])
                )
                action_values.append(r + self.gamma * expected_future)
            next_V[s] = max(action_values) if action_values else 0.0
        return next_V

    def verify_contraction(self, V1: Dict[int, float], V2: Dict[int, float]) -> Tuple[bool, float, float]:
        """Verify the Banach contraction condition: ||T V1 - T V2||_inf <= gamma * ||V1 - V2||_inf."""
        dist_before = max(abs(V1[s] - V2[s]) for s in self.states)
        TV1 = self.bellman_operator(V1)
        TV2 = self.bellman_operator(V2)
        dist_after = max(abs(TV1[s] - TV2[s]) for s in self.states)

        is_contracting = dist_after <= self.gamma * dist_before + 1e-9
        return is_contracting, dist_before, dist_after

    def solve(self, tol: float = 1e-6, max_iter: int = 100) -> Tuple[Dict[int, float], int]:
        """Run Value Iteration until convergence to unique fixed point V*."""
        V = {s: 0.0 for s in self.states}
        for it in range(max_iter):
            next_V = self.bellman_operator(V)
            diff = max(abs(next_V[s] - V[s]) for s in self.states)
            V = next_V
            if diff < tol:
                return V, it + 1
        return V, max_iter


if __name__ == "__main__":
    print("=== Self-Test: Cognitive Science & Reinforcement Learning Companion ===")

    # Test 1: Discrete Hopfield Network with 2 Orthogonal Patterns (N=8)
    # Pattern 1: [ 1,  1,  1,  1, -1, -1, -1, -1]
    # Pattern 2: [ 1, -1,  1, -1,  1, -1,  1, -1]
    pat1 = [1, 1, 1, 1, -1, -1, -1, -1]
    pat2 = [1, -1, 1, -1, 1, -1, 1, -1]
    hopfield = HopfieldNetwork(num_neurons=8)
    hopfield.store_patterns([pat1, pat2])

    # Corrupt pat1 by flipping 2 bits
    noisy = list(pat1)
    noisy[0] = -noisy[0]
    noisy[1] = -noisy[1]
    retrieved, stable = hopfield.retrieve(noisy)
    assert retrieved == pat1, f"Hopfield failed to retrieve pattern 1 from noisy input: {retrieved}"
    print(f"[PASS] Hopfield Network retrieved stored attractor {retrieved} with energy descent.")

    # Test 2: Continuous Modern Hopfield Network (Dense Attention)
    cmh = ContinuousModernHopfield(dim=4, beta=2.0)
    # 3 continuous pattern vectors
    pats = [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 1.0],
    ]
    cmh.store_patterns(pats)
    query_state = [0.9, 0.1, 0.0, 0.0]  # Close to pattern 0
    next_s, attn = cmh.update_step(query_state)
    assert attn[0] > 0.7, f"Attention should heavily concentrate on pattern 0, got {attn}"
    print(f"[PASS] Continuous Modern Hopfield attention weights {attn} match transformer dynamics.")

    # Test 3: EXP3 Multi-Armed Bandit
    bandit = EXP3AdversarialBandit(num_arms=3, gamma=0.1)
    # Simulate 50 rounds where arm 1 has higher payoff
    random.seed(42)
    arm_counts = [0, 0, 0]
    for _ in range(200):
        arm = bandit.select_arm()
        arm_counts[arm] += 1
        payoff = 1.0 if arm == 1 else 0.1
        bandit.update(arm, payoff)
    assert arm_counts[1] > arm_counts[0] and arm_counts[1] > arm_counts[2], "EXP3 should favor arm 1."
    print(f"[PASS] EXP3 bandit learned best arm distribution: selections={arm_counts}.")

    # Test 4: Bellman Contraction Mapping & Fixed Point
    # 2-state MDP
    states = [0, 1]
    actions = [0, 1]
    transitions = {
        (0, 0): [(1.0, 0)],
        (0, 1): [(0.8, 1), (0.2, 0)],
        (1, 0): [(1.0, 0)],
        (1, 1): [(1.0, 1)],
    }
    rewards = {
        (0, 0): 0.0,
        (0, 1): 1.0,
        (1, 0): 0.0,
        (1, 1): 2.0,
    }
    solver = BellmanContractionSolver(states, actions, transitions, rewards, discount=0.8)

    # Contraction check on arbitrary V1 and V2
    V1 = {0: 5.0, 1: 10.0}
    V2 = {0: 1.0, 1: 3.0}
    is_contract, d_before, d_after = solver.verify_contraction(V1, V2)
    assert is_contract, "Banach contraction violated!"
    assert d_after <= 0.8 * d_before, f"Contraction factor failed: before={d_before}, after={d_after}"

    V_opt, iters = solver.solve()
    print(f"[PASS] Bellman Operator verified gamma-contraction ({d_after:.3f} <= 0.8 * {d_before:.3f}) and solved V*={V_opt} in {iters} iters.")

    print("All Cognitive Science & RL self-tests PASSED successfully!")
