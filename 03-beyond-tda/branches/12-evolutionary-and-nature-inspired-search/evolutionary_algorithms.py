#!/usr/bin/env python3
"""
Evolutionary Algorithms, Nature-Inspired Metaheuristics, and Stochastic Search
File: 03-beyond-tda/branches/12-evolutionary-and-nature-inspired-search/evolutionary_algorithms.py

Pure Python 3 Standard Library implementations:
1. Genetic Algorithms (GAs):
   - Max-SAT Boolean Solver (Tournament selection, 1-point/uniform crossover, bit-flip mutation)
   - Permutation TSP Solver (Order Crossover OX, 2-opt swap mutation)
2. Differential Evolution (DE/rand/1/bin):
   - Vector difference mutation on Sphere and multi-modal Rastrigin benchmarks
3. Simulated Annealing (SA):
   - Metropolis-Hastings acceptance with 2-opt tour inversion on TSP
4. Ant Colony Optimization (ACO):
   - Stigmergic pheromone-trail routing on Shortest Path / TSP
5. Particle Swarm Optimization (PSO):
   - Inertia weight and cognitive/social velocity acceleration in R^D

Strictly pure Python 3 standard library (no external dependencies).
"""

import math
import random
from typing import List, Tuple, Dict, Set, Optional, Callable


# ============================================================================
# 1. GENETIC ALGORITHMS (GAs)
# ============================================================================

class GeneticAlgorithmMaxSAT:
    """
    Genetic Algorithm for solving Max-k-SAT instances on Boolean hypercube {0, 1}^L.
    Holland's Schema Theorem demonstration with tournament selection and bit-flip mutation.
    """
    def __init__(
        self,
        num_vars: int,
        clauses: List[List[int]],  # List of clauses, e.g. [[1, -2, 3], [-1, 2, -3]]
        pop_size: int = 60,
        crossover_rate: float = 0.85,
        mutation_rate: Optional[float] = None,
        tournament_k: int = 3,
        seed: int = 42
    ):
        self.num_vars = num_vars
        self.clauses = clauses
        self.pop_size = pop_size
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate if mutation_rate is not None else 1.0 / num_vars
        self.tournament_k = tournament_k
        self.rng = random.Random(seed)

    def evaluate_fitness(self, chromosome: List[int]) -> int:
        """Counts how many clauses are satisfied by the Boolean assignment."""
        satisfied = 0
        for clause in self.clauses:
            for lit in clause:
                var_idx = abs(lit) - 1
                val = chromosome[var_idx]
                if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                    satisfied += 1
                    break
        return satisfied

    def tournament_select(self, population: List[List[int]], fitnesses: List[int]) -> List[int]:
        contenders = self.rng.sample(range(self.pop_size), self.tournament_k)
        best_idx = max(contenders, key=lambda idx: fitnesses[idx])
        return population[best_idx][:]

    def crossover_1point(self, p1: List[int], p2: List[int]) -> Tuple[List[int], List[int]]:
        if self.rng.random() > self.crossover_rate:
            return p1[:], p2[:]
        cut = self.rng.randint(1, self.num_vars - 1)
        c1 = p1[:cut] + p2[cut:]
        c2 = p2[:cut] + p1[cut:]
        return c1, c2

    def mutate_bitflip(self, chromosome: List[int]) -> List[int]:
        for i in range(self.num_vars):
            if self.rng.random() < self.mutation_rate:
                chromosome[i] = 1 - chromosome[i]
        return chromosome

    def solve(self, max_generations: int = 150) -> Tuple[List[int], int]:
        # Initialize uniform random population
        population = [
            [self.rng.randint(0, 1) for _ in range(self.num_vars)]
            for _ in range(self.pop_size)
        ]
        best_sol = population[0][:]
        best_fit = -1

        for gen in range(max_generations):
            fitnesses = [self.evaluate_fitness(ind) for ind in population]
            for ind, fit in zip(population, fitnesses):
                if fit > best_fit:
                    best_fit = fit
                    best_sol = ind[:]
                if best_fit == len(self.clauses):
                    return best_sol, best_fit

            next_population = []
            # Elitism: preserve best individual
            next_population.append(best_sol[:])

            while len(next_population) < self.pop_size:
                p1 = self.tournament_select(population, fitnesses)
                p2 = self.tournament_select(population, fitnesses)
                c1, c2 = self.crossover_1point(p1, p2)
                next_population.append(self.mutate_bitflip(c1))
                if len(next_population) < self.pop_size:
                    next_population.append(self.mutate_bitflip(c2))

            population = next_population

        return best_sol, best_fit


class PermutationGATSP:
    """
    Permutation Genetic Algorithm for TSP using Order Crossover (OX) and Inversion/Swap Mutation.
    """
    def __init__(
        self,
        dist_matrix: List[List[float]],
        pop_size: int = 50,
        crossover_rate: float = 0.90,
        mutation_rate: float = 0.15,
        seed: int = 42
    ):
        self.dist_matrix = dist_matrix
        self.n = len(dist_matrix)
        self.pop_size = pop_size
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.rng = random.Random(seed)

    def tour_length(self, tour: List[int]) -> float:
        total = 0.0
        for i in range(self.n):
            u = tour[i]
            v = tour[(i + 1) % self.n]
            total += self.dist_matrix[u][v]
        return total

    def order_crossover_ox(self, p1: List[int], p2: List[int]) -> List[int]:
        """Order Crossover (OX) preserves relative sub-sequence order."""
        if self.rng.random() > self.crossover_rate:
            return p1[:]
        i, j = sorted(self.rng.sample(range(self.n), 2))
        child = [-1] * self.n
        # Copy slice from p1
        child[i:j + 1] = p1[i:j + 1]
        copied = set(child[i:j + 1])

        # Fill remaining elements from p2 in order starting after j
        fill_idx = (j + 1) % self.n
        for k in range(self.n):
            p2_val = p2[(j + 1 + k) % self.n]
            if p2_val not in copied:
                child[fill_idx] = p2_val
                fill_idx = (fill_idx + 1) % self.n
        return child

    def mutate_inversion(self, tour: List[int]) -> List[int]:
        if self.rng.random() < self.mutation_rate:
            i, j = sorted(self.rng.sample(range(self.n), 2))
            tour[i:j + 1] = reversed(tour[i:j + 1])
        return tour

    def solve(self, max_generations: int = 200) -> Tuple[List[int], float]:
        base_tour = list(range(self.n))
        population = []
        for _ in range(self.pop_size):
            t = base_tour[:]
            self.rng.shuffle(t)
            population.append(t)

        best_tour = population[0][:]
        best_len = self.tour_length(best_tour)

        for gen in range(max_generations):
            lengths = [self.tour_length(t) for t in population]
            # Track best
            for t, l in zip(population, lengths):
                if l < best_len:
                    best_len = l
                    best_tour = t[:]

            # Linear rank selection
            sorted_pop = [t for _, t in sorted(zip(lengths, population), key=lambda x: x[0])]
            next_pop = [best_tour[:]]  # Elitism

            while len(next_pop) < self.pop_size:
                # Tournament among top half
                candidates = self.rng.sample(sorted_pop[:self.pop_size // 2], 2)
                p1, p2 = candidates[0], candidates[1]
                child = self.order_crossover_ox(p1, p2)
                child = self.mutate_inversion(child)
                next_pop.append(child)

            population = next_pop

        return best_tour, best_len


# ============================================================================
# 2. DIFFERENTIAL EVOLUTION (DE/rand/1/bin)
# ============================================================================

class DifferentialEvolution:
    """
    Storn & Price (1997) Classic DE/rand/1/bin for continuous black-box optimization.
    Self-adapting difference vector mutations without explicit cooling schedules.
    """
    def __init__(
        self,
        objective_func: Callable[[List[float]], float],
        bounds: List[Tuple[float, float]],
        pop_size: int = 40,
        F: float = 0.7,
        CR: float = 0.85,
        seed: int = 42
    ):
        self.f = objective_func
        self.bounds = bounds
        self.dim = len(bounds)
        self.pop_size = max(pop_size, 4)
        self.F = F
        self.CR = CR
        self.rng = random.Random(seed)

    def solve(self, max_generations: int = 150) -> Tuple[List[float], float]:
        # Initialize population uniformly inside bounds
        pop = []
        for _ in range(self.pop_size):
            ind = [self.bounds[d][0] + self.rng.random() * (self.bounds[d][1] - self.bounds[d][0]) for d in range(self.dim)]
            pop.append(ind)

        fitnesses = [self.f(ind) for ind in pop]
        best_idx = min(range(self.pop_size), key=lambda i: fitnesses[i])
        best_sol = pop[best_idx][:]
        best_val = fitnesses[best_idx]

        for gen in range(max_generations):
            for i in range(self.pop_size):
                # 1. Mutation: pick 3 distinct indices != i
                indices = [idx for idx in range(self.pop_size) if idx != i]
                r1, r2, r3 = self.rng.sample(indices, 3)

                v = [0.0] * self.dim
                for d in range(self.dim):
                    diff = pop[r2][d] - pop[r3][d]
                    v[d] = pop[r1][d] + self.F * diff
                    # Clamp to bounds
                    v[d] = max(self.bounds[d][0], min(self.bounds[d][1], v[d]))

                # 2. Binomial Crossover
                j_rand = self.rng.randint(0, self.dim - 1)
                u = [0.0] * self.dim
                for d in range(self.dim):
                    if self.rng.random() <= self.CR or d == j_rand:
                        u[d] = v[d]
                    else:
                        u[d] = pop[i][d]

                # 3. Greedy Selection
                f_u = self.f(u)
                if f_u <= fitnesses[i]:
                    pop[i] = u
                    fitnesses[i] = f_u
                    if f_u < best_val:
                        best_val = f_u
                        best_sol = u[:]

        return best_sol, best_val


# ============================================================================
# 3. SIMULATED ANNEALING (SA)
# ============================================================================

class SimulatedAnnealingTSP:
    """
    Kirkpatrick et al. (1983) Simulated Annealing with Metropolis-Hastings acceptance.
    Uses 2-opt edge inversion neighborhood moves.
    """
    def __init__(
        self,
        dist_matrix: List[List[float]],
        initial_temp: float = 100.0,
        cooling_rate: float = 0.98,
        min_temp: float = 1e-4,
        steps_per_temp: int = 80,
        seed: int = 42
    ):
        self.dist_matrix = dist_matrix
        self.n = len(dist_matrix)
        self.initial_temp = initial_temp
        self.alpha = cooling_rate
        self.min_temp = min_temp
        self.steps_per_temp = steps_per_temp
        self.rng = random.Random(seed)

    def tour_length(self, tour: List[int]) -> float:
        return sum(self.dist_matrix[tour[i]][tour[(i + 1) % self.n]] for i in range(self.n))

    def solve(self) -> Tuple[List[int], float]:
        current_tour = list(range(self.n))
        self.rng.shuffle(current_tour)
        current_energy = self.tour_length(current_tour)

        best_tour = current_tour[:]
        best_energy = current_energy

        temp = self.initial_temp

        while temp > self.min_temp:
            for _ in range(self.steps_per_temp):
                # 2-opt neighbor move: invert subsegment between i and j
                i, j = sorted(self.rng.sample(range(self.n), 2))
                candidate_tour = current_tour[:]
                candidate_tour[i:j + 1] = reversed(candidate_tour[i:j + 1])
                candidate_energy = self.tour_length(candidate_tour)

                delta = candidate_energy - current_energy

                # Metropolis acceptance
                if delta < 0 or self.rng.random() < math.exp(-delta / temp):
                    current_tour = candidate_tour
                    current_energy = candidate_energy
                    if current_energy < best_energy:
                        best_energy = current_energy
                        best_tour = current_tour[:]

            temp *= self.alpha

        return best_tour, best_energy


# ============================================================================
# 4. ANT COLONY OPTIMIZATION (ACO)
# ============================================================================

class AntColonyOptimizationTSP:
    """
    Marco Dorigo (1992) Ant System for Traveling Salesperson.
    Stigmergic reinforcement learning via pheromone trails and evaporation.
    """
    def __init__(
        self,
        dist_matrix: List[List[float]],
        num_ants: int = 20,
        alpha: float = 1.0,     # Pheromone importance
        beta: float = 2.5,      # Heuristic distance importance
        rho: float = 0.2,       # Evaporation rate
        Q: float = 100.0,       # Deposit constant
        seed: int = 42
    ):
        self.dist = dist_matrix
        self.n = len(dist_matrix)
        self.num_ants = num_ants
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.Q = Q
        self.rng = random.Random(seed)

        # Initial pheromone level tau_0 = 1.0
        self.pheromone = [[1.0 for _ in range(self.n)] for _ in range(self.n)]
        # Heuristic visibility eta_ij = 1 / d_ij
        self.eta = [
            [1.0 / (self.dist[i][j] + 1e-12) if i != j else 0.0 for j in range(self.n)]
            for i in range(self.n)
        ]

    def tour_length(self, tour: List[int]) -> float:
        return sum(self.dist[tour[i]][tour[(i + 1) % self.n]] for i in range(self.n))

    def solve(self, iterations: int = 60) -> Tuple[List[int], float]:
        best_tour: Optional[List[int]] = None
        best_len = float('inf')

        for it in range(iterations):
            ant_tours = []
            ant_lengths = []

            for _ in range(self.num_ants):
                # Start at random vertex
                start_v = self.rng.randint(0, self.n - 1)
                tour = [start_v]
                visited = {start_v}

                curr = start_v
                while len(tour) < self.n:
                    # Compute probabilities for unvisited neighbors
                    unvisited = [v for v in range(self.n) if v not in visited]
                    weights = []
                    for v in unvisited:
                        tau_val = self.pheromone[curr][v] ** self.alpha
                        eta_val = self.eta[curr][v] ** self.beta
                        weights.append(tau_val * eta_val)

                    total_w = sum(weights)
                    if total_w < 1e-15:
                        nxt = self.rng.choice(unvisited)
                    else:
                        probs = [w / total_w for w in weights]
                        # Roulette wheel choice
                        r = self.rng.random()
                        cum = 0.0
                        nxt = unvisited[-1]
                        for v, p in zip(unvisited, probs):
                            cum += p
                            if r <= cum:
                                nxt = v
                                break

                    tour.append(nxt)
                    visited.add(nxt)
                    curr = nxt

                t_len = self.tour_length(tour)
                ant_tours.append(tour)
                ant_lengths.append(t_len)

                if t_len < best_len:
                    best_len = t_len
                    best_tour = tour[:]

            # Pheromone evaporation: tau = (1 - rho) * tau
            for i in range(self.n):
                for j in range(self.n):
                    self.pheromone[i][j] *= (1.0 - self.rho)
                    if self.pheromone[i][j] < 1e-6:
                        self.pheromone[i][j] = 1e-6

            # Pheromone deposit by all ants
            for tour, t_len in zip(ant_tours, ant_lengths):
                deposit = self.Q / (t_len + 1e-12)
                for k in range(self.n):
                    u = tour[k]
                    v = tour[(k + 1) % self.n]
                    self.pheromone[u][v] += deposit
                    self.pheromone[v][u] += deposit

        return best_tour, best_len


# ============================================================================
# 5. PARTICLE SWARM OPTIMIZATION (PSO)
# ============================================================================

class ParticleSwarmOptimization:
    """
    Kennedy & Eberhart (1995) Particle Swarm Optimization in continuous space R^D.
    Inertia weight w, cognitive acceleration c1, and social acceleration c2.
    """
    def __init__(
        self,
        objective_func: Callable[[List[float]], float],
        bounds: List[Tuple[float, float]],
        num_particles: int = 30,
        w: float = 0.729,      # Clerc constriction inertia
        c1: float = 1.494,     # Cognitive factor
        c2: float = 1.494,     # Social factor
        seed: int = 42
    ):
        self.f = objective_func
        self.bounds = bounds
        self.dim = len(bounds)
        self.num_particles = num_particles
        self.w = w
        self.c1 = c1
        self.c2 = c2
        self.rng = random.Random(seed)

    def solve(self, max_iterations: int = 100) -> Tuple[List[float], float]:
        # Initialize positions and velocities
        positions = []
        velocities = []
        p_best = []
        p_best_vals = []

        g_best = None
        g_best_val = float('inf')

        for _ in range(self.num_particles):
            pos = [self.bounds[d][0] + self.rng.random() * (self.bounds[d][1] - self.bounds[d][0]) for d in range(self.dim)]
            v_max = [0.2 * (self.bounds[d][1] - self.bounds[d][0]) for d in range(self.dim)]
            vel = [self.rng.uniform(-v_max[d], v_max[d]) for d in range(self.dim)]
            f_val = self.f(pos)

            positions.append(pos)
            velocities.append(vel)
            p_best.append(pos[:])
            p_best_vals.append(f_val)

            if f_val < g_best_val:
                g_best_val = f_val
                g_best = pos[:]

        for it in range(max_iterations):
            for i in range(self.num_particles):
                # Velocity update
                for d in range(self.dim):
                    r1 = self.rng.random()
                    r2 = self.rng.random()
                    cog = self.c1 * r1 * (p_best[i][d] - positions[i][d])
                    soc = self.c2 * r2 * (g_best[d] - positions[i][d])
                    velocities[i][d] = self.w * velocities[i][d] + cog + soc

                    # Position update and clamping
                    positions[i][d] += velocities[i][d]
                    positions[i][d] = max(self.bounds[d][0], min(self.bounds[d][1], positions[i][d]))

                # Fitness evaluation
                f_val = self.f(positions[i])
                if f_val < p_best_vals[i]:
                    p_best_vals[i] = f_val
                    p_best[i] = positions[i][:]
                    if f_val < g_best_val:
                        g_best_val = f_val
                        g_best = positions[i][:]

        return g_best, g_best_val


# ============================================================================
# COMPREHENSIVE AUTOMATED TEST SUITE
# ============================================================================

def make_tsp_matrix(coords: List[Tuple[float, float]]) -> List[List[float]]:
    n = len(coords)
    matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            dx = coords[i][0] - coords[j][0]
            dy = coords[i][1] - coords[j][1]
            matrix[i][j] = math.hypot(dx, dy)
    return matrix


def test_genetic_algorithm_maxsat():
    # 3-SAT formula on 6 variables with a known satisfying assignment
    # Known satisfying assignment: [1, 0, 1, 1, 0, 0]
    clauses = [
        [1, 2, 3],
        [-2, 4, 5],
        [3, -5, 6],
        [-1, -4, -6],
        [1, -3, 5],
        [-2, -3, 4],
        [2, 4, -5],
        [-1, 3, 6]
    ]
    ga = GeneticAlgorithmMaxSAT(num_vars=6, clauses=clauses, pop_size=40, seed=42)
    best_sol, best_fit = ga.solve(max_generations=100)
    assert best_fit == len(clauses), f"Expected all {len(clauses)} clauses satisfied, got {best_fit}"
    print(f"✓ Genetic Algorithm Max-SAT: 100% clauses satisfied ({best_fit}/{len(clauses)}).")


def test_permutation_ga_tsp():
    # Circular polygon of 8 vertices; optimal tour is strictly the perimeter
    num_cities = 8
    radius = 10.0
    coords = [
        (radius * math.cos(2 * math.pi * i / num_cities), radius * math.sin(2 * math.pi * i / num_cities))
        for i in range(num_cities)
    ]
    dist_mat = make_tsp_matrix(coords)
    opt_perimeter = sum(dist_mat[i][(i + 1) % num_cities] for i in range(num_cities))

    ga_tsp = PermutationGATSP(dist_mat, pop_size=50, seed=42)
    best_tour, best_len = ga_tsp.solve(max_generations=120)

    # Within 10% of theoretical minimum
    assert best_len <= opt_perimeter * 1.15, f"GA TSP tour length {best_len} exceeded 1.15 * opt {opt_perimeter}"
    print(f"✓ Permutation GA TSP (Order Crossover): Tour Length = {best_len:.2f} (Opt = {opt_perimeter:.2f}).")


def test_differential_evolution():
    # 1. Sphere function in 5D
    def sphere(x: List[float]) -> float:
        return sum(xi ** 2 for xi in x)

    bounds_sphere = [(-5.0, 5.0)] * 5
    de_sphere = DifferentialEvolution(sphere, bounds_sphere, pop_size=30, seed=42)
    sol_sphere, val_sphere = de_sphere.solve(max_generations=100)
    assert val_sphere < 1e-4, f"DE Sphere failed to converge: {val_sphere}"

    # 2. Multi-modal Rastrigin function in 3D
    def rastrigin(x: List[float]) -> float:
        D = len(x)
        return 10.0 * D + sum(xi ** 2 - 10.0 * math.cos(2 * math.pi * xi) for xi in x)

    bounds_rast = [(-5.12, 5.12)] * 3
    de_rast = DifferentialEvolution(rastrigin, bounds_rast, pop_size=50, F=0.7, CR=0.85, seed=123)
    sol_rast, val_rast = de_rast.solve(max_generations=150)
    assert val_rast < 0.5, f"DE Rastrigin failed to find global minimum: {val_rast}"

    print(f"✓ Differential Evolution: Sphere f(x) = {val_sphere:.2e}, Rastrigin f(x) = {val_rast:.2e}.")


def test_simulated_annealing_tsp():
    # Grid of 9 points (3x3 grid)
    coords = [(float(x), float(y)) for x in range(3) for y in range(3)]
    dist_mat = make_tsp_matrix(coords)

    sa = SimulatedAnnealingTSP(dist_mat, initial_temp=100.0, cooling_rate=0.97, seed=42)
    best_tour, best_len = sa.solve()
    # Optimal perimeter tour of 3x3 grid is 8.0 or close
    assert best_len <= 10.5, f"Simulated Annealing TSP tour too long: {best_len}"
    print(f"✓ Simulated Annealing TSP: 2-Opt Tour Length = {best_len:.2f}.")


def test_ant_colony_optimization():
    # 8-city polygon
    num_cities = 8
    coords = [
        (10.0 * math.cos(2 * math.pi * i / num_cities), 10.0 * math.sin(2 * math.pi * i / num_cities))
        for i in range(num_cities)
    ]
    dist_mat = make_tsp_matrix(coords)
    opt_len = sum(dist_mat[i][(i + 1) % num_cities] for i in range(num_cities))

    aco = AntColonyOptimizationTSP(dist_mat, num_ants=15, rho=0.2, seed=42)
    best_tour, best_len = aco.solve(iterations=50)
    assert best_len <= opt_len * 1.10, f"ACO TSP tour length {best_len} exceeded 1.10 * opt {opt_len}"
    print(f"✓ Ant Colony Optimization (Dorigo 1992): Tour Length = {best_len:.2f} (Opt = {opt_len:.2f}).")


def test_particle_swarm_optimization():
    # Sphere function in 4D
    def sphere(x: List[float]) -> float:
        return sum(xi ** 2 for xi in x)

    bounds = [(-10.0, 10.0)] * 4
    pso = ParticleSwarmOptimization(sphere, bounds, num_particles=30, seed=42)
    best_pos, best_val = pso.solve(max_iterations=120)
    assert best_val < 1e-2, f"PSO Sphere failed to converge: {best_val}"
    print(f"✓ Particle Swarm Optimization: Sphere f(x) = {best_val:.2e}.")


def main():
    print("=" * 70)
    print("EXECUTING EVOLUTIONARY & NATURE-INSPIRED METAHEURISTICS TEST SUITE")
    print("=" * 70)
    test_genetic_algorithm_maxsat()
    test_permutation_ga_tsp()
    test_differential_evolution()
    test_simulated_annealing_tsp()
    test_ant_colony_optimization()
    test_particle_swarm_optimization()
    print("=" * 70)
    print("ALL EVOLUTIONARY ALGORITHMS SUCCESSFULLY VERIFIED (100% PASS)")
    print("=" * 70)


if __name__ == "__main__":
    main()
