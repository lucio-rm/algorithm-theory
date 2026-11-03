"""
Reductions and Complexity: 2-SAT Solver, NP Verifiers, and Reduction Gadgets
Module 01.07 - Core Theory of Algorithms

This module provides standard-library implementations of:
1. 2-SAT linear-time solver via Implication Graph and Tarjan's/Kosaraju's SCC algorithm.
2. Polynomial-Time Verifiers for NP problems (3-SAT, Vertex Cover, Independent Set,
   Clique, Hamiltonian Cycle, Subset Sum).
3. Executable Karp Reduction Gadgets:
   - 3-SAT -> Independent Set
   - Independent Set -> Vertex Cover
   - Vertex Cover -> Set Cover
   - 3-SAT -> Subset Sum
   - Tseitin transformation (Circuit-SAT -> 3-SAT)
4. End-to-end pipeline: solves a 3-SAT instance by reducing to Vertex Cover, solving via
   exhaustive search/ILP, and pulling back the certificate.
"""

from typing import List, Tuple, Dict, Set, Optional, Any
from collections import defaultdict, deque


# =====================================================================
# 1. 2-SAT Solver via Implication Graph and Strongly Connected Components
# =====================================================================

class TwoSATSolver:
    """
    Solves 2-SAT in O(V + E) time using Kosaraju's Strongly Connected Components
    algorithm on the implication graph.

    A 2-CNF formula is a conjunction of clauses of the form (lit1 OR lit2).
    A literal is an integer: x > 0 denotes variable x, x < 0 denotes NOT |x|.
    Variable indices are 1-indexed.
    """

    def __init__(self, num_vars: int):
        self.n = num_vars
        self.adj = defaultdict(list)
        self.rev_adj = defaultdict(list)
        self.clauses: List[Tuple[int, int]] = []

    def _neg(self, lit: int) -> int:
        return -lit

    def add_clause(self, lit1: int, lit2: int) -> None:
        """
        Adds clause (lit1 OR lit2).
        Equivalent to implications:
          NOT lit1 => lit2
          NOT lit2 => lit1
        """
        self.clauses.append((lit1, lit2))
        # (~lit1 => lit2)
        self.adj[self._neg(lit1)].append(lit2)
        self.rev_adj[lit2].append(self._neg(lit1))
        # (~lit2 => lit1)
        self.adj[self._neg(lit2)].append(lit1)
        self.rev_adj[lit1].append(self._neg(lit2))

    def solve(self) -> Tuple[bool, Optional[Dict[int, bool]]]:
        """
        Returns (is_satisfiable, assignment).
        If unsatisfiable, assignment is None.
        If satisfiable, assignment maps variable index (1..n) -> bool.
        """
        # All literal nodes that exist
        all_lits: List[int] = []
        for i in range(1, self.n + 1):
            all_lits.append(i)
            all_lits.append(-i)

        # Step 1: Kosaraju First Pass (Order by finishing times on original graph)
        visited: Set[int] = set()
        finish_stack: List[int] = []

        def dfs1(u: int) -> None:
            visited.add(u)
            for v in self.adj[u]:
                if v not in visited:
                    dfs1(v)
            finish_stack.append(u)

        for lit in all_lits:
            if lit not in visited:
                dfs1(lit)

        # Step 2: Kosaraju Second Pass (DFS on reversed graph in reverse finishing order)
        scc_id: Dict[int, int] = {}
        current_scc = 0

        def dfs2(u: int, comp_id: int) -> None:
            scc_id[u] = comp_id
            for v in self.rev_adj[u]:
                if v not in scc_id:
                    dfs2(v, comp_id)

        while finish_stack:
            root = finish_stack.pop()
            if root not in scc_id:
                dfs2(root, current_scc)
                current_scc += 1

        # Step 3: Check satisfiability
        # If x and ~x belong to the same SCC, formula is UNSAT.
        for i in range(1, self.n + 1):
            if scc_id[i] == scc_id[-i]:
                return False, None

        # Step 4: Construct satisfying assignment
        # In Kosaraju's algorithm, comp_id is assigned in topological order of the
        # condensation graph: if SCC_A => SCC_B, then scc_id[A] < scc_id[B].
        # In 2-SAT, we must assign True to the literal that is topologically further
        # downstream (closer to a sink, with larger scc_id) so that setting it to True
        # does not propagate and force any contradictions.
        # Thus, if scc_id[x] > scc_id[-x], we assign x = True.
        assignment: Dict[int, bool] = {}
        for i in range(1, self.n + 1):
            assignment[i] = (scc_id[i] > scc_id[-i])

        return True, assignment


# =====================================================================
# 2. Polynomial-Time Verifiers for NP Problems
# =====================================================================

class Verifiers:
    """
    Polynomial-time verification algorithms demonstrating NP certificate checking.
    """

    @staticmethod
    def verify_3sat(clauses: List[Tuple[int, int, int]], assignment: Dict[int, bool]) -> bool:
        """
        Verifies if an assignment satisfies a 3-CNF formula.
        O(m) where m is the number of clauses.
        """
        for c in clauses:
            satisfied = False
            for lit in c:
                var = abs(lit)
                val = assignment.get(var, False)
                literal_val = val if lit > 0 else (not val)
                if literal_val:
                    satisfied = True
                    break
            if not satisfied:
                return False
        return True

    @staticmethod
    def verify_vertex_cover(edges: List[Tuple[int, int]], cover: Set[int], k: int) -> bool:
        """
        Verifies if 'cover' is a valid vertex cover of size <= k.
        O(V + E) verification time.
        """
        if len(cover) > k:
            return False
        for u, v in edges:
            if u not in cover and v not in cover:
                return False
        return True

    @staticmethod
    def verify_independent_set(edges: List[Tuple[int, int]], ind_set: Set[int], k: int) -> bool:
        """
        Verifies if 'ind_set' is an independent set of size >= k.
        O(V + E) verification time.
        """
        if len(ind_set) < k:
            return False
        for u, v in edges:
            if u in ind_set and v in ind_set:
                return False
        return True

    @staticmethod
    def verify_clique(adj: Dict[int, Set[int]], clique: Set[int], k: int) -> bool:
        """
        Verifies if 'clique' is a complete subgraph of size >= k.
        O(k^2) <= O(V^2) verification time.
        """
        if len(clique) < k:
            return False
        nodes = list(clique)
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                u, v = nodes[i], nodes[j]
                if v not in adj.get(u, set()):
                    return False
        return True

    @staticmethod
    def verify_hamiltonian_cycle(n: int, edges: List[Tuple[int, int]], cycle: List[int]) -> bool:
        """
        Verifies if 'cycle' is a valid Hamiltonian cycle in graph of n vertices (0..n-1).
        O(n) verification time.
        """
        if len(cycle) != n:
            return False
        if len(set(cycle)) != n:
            return False
        edge_set = set()
        for u, v in edges:
            edge_set.add((u, v))
            edge_set.add((v, u))
        for i in range(n):
            u = cycle[i]
            v = cycle[(i + 1) % n]
            if (u, v) not in edge_set:
                return False
        return True

    @staticmethod
    def verify_subset_sum(numbers: List[int], target: int, chosen_indices: List[int]) -> bool:
        """
        Verifies if the subset of numbers at 'chosen_indices' sums exactly to target.
        O(n) verification time.
        """
        if len(chosen_indices) != len(set(chosen_indices)):
            return False
        s = sum(numbers[i] for i in chosen_indices if 0 <= i < len(numbers))
        return s == target


# =====================================================================
# 3. Executable Reduction Gadgets
# =====================================================================

class Reductions:
    """
    Executable polynomial-time Karp reductions and certificate mappings.
    """

    @staticmethod
    def sat3_to_independent_set(num_vars: int, clauses: List[Tuple[int, int, int]]) -> Tuple[List[str], List[Tuple[str, str]], int]:
        """
        Karp Reduction: 3-SAT <=p Independent Set.
        Given a 3-CNF formula with m clauses, produces a graph G = (V, E) and target k = m:
        1. For each clause c_i = (l_{i,1} or l_{i,2} or l_{i,3}), create a triangle of 3 nodes:
           (c_i, 1), (c_i, 2), (c_i, 3).
        2. Within each clause triangle, all 3 vertices are mutually adjacent (forces picking <= 1 node per clause).
        3. Between distinct clause triangles, add an edge between any pair of conflicting literals:
           l_{i, a} == - l_{j, b}.

        Returns (vertices, edges, k = len(clauses)).
        """
        vertices: List[str] = []
        edges: List[Tuple[str, str]] = []
        k = len(clauses)

        # 1. Create nodes and intra-clause triangle edges
        for c_idx, clause in enumerate(clauses):
            node_names = [f"c{c_idx}_pos{pos}_{lit}" for pos, lit in enumerate(clause)]
            vertices.extend(node_names)
            # Triangle edges
            edges.append((node_names[0], node_names[1]))
            edges.append((node_names[1], node_names[2]))
            edges.append((node_names[0], node_names[2]))

        # 2. Add inter-clause conflicting literal edges
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                for pos1, lit1 in enumerate(clauses[i]):
                    for pos2, lit2 in enumerate(clauses[j]):
                        if lit1 == -lit2:
                            u = f"c{i}_pos{pos1}_{lit1}"
                            v = f"c{j}_pos{pos2}_{lit2}"
                            edges.append((u, v))

        return vertices, edges, k

    @staticmethod
    def certificate_sat3_to_is(clauses: List[Tuple[int, int, int]], assignment: Dict[int, bool]) -> Set[str]:
        """
        Maps a satisfying 3-SAT assignment to an Independent Set of size m.
        For each clause, pick the first literal evaluated to True.
        """
        ind_set = set()
        for c_idx, clause in enumerate(clauses):
            chosen = False
            for pos, lit in enumerate(clause):
                var = abs(lit)
                val = assignment.get(var, False)
                lit_val = val if lit > 0 else (not val)
                if lit_val and not chosen:
                    ind_set.add(f"c{c_idx}_pos{pos}_{lit}")
                    chosen = True
        return ind_set

    @staticmethod
    def certificate_is_to_sat3(ind_set: Set[str], num_vars: int) -> Dict[int, bool]:
        """
        Pulls back an Independent Set of size m to a satisfying 3-SAT assignment.
        """
        assignment: Dict[int, bool] = {}
        for node in ind_set:
            parts = node.split("_")
            lit = int(parts[2])
            var = abs(lit)
            assignment[var] = (lit > 0)
        # Any unassigned variables can be assigned False by default
        for i in range(1, num_vars + 1):
            if i not in assignment:
                assignment[i] = False
        return assignment

    @staticmethod
    def independent_set_to_vertex_cover(vertices: List[str], edges: List[Tuple[str, str]], k_is: int) -> Tuple[List[str], List[Tuple[str, str]], int]:
        """
        Karp Reduction: Independent Set <=p Vertex Cover.
        Theorem: S is an Independent Set in G = (V, E) iff V \\ S is a Vertex Cover.
        Given (G, k_is), output (G, k_vc = |V| - k_is).
        """
        k_vc = len(vertices) - k_is
        return vertices, edges, k_vc

    @staticmethod
    def vertex_cover_to_set_cover(vertices: List[str], edges: List[Tuple[str, str]], k_vc: int) -> Tuple[List[str], Dict[str, Set[str]], int]:
        """
        Karp Reduction: Vertex Cover <=p Set Cover.
        Universe U = E (the edges of G).
        For each vertex v in V, subset S_v = {e in E : e incident to v}.
        Target k = k_vc.
        """
        # Universe elements: represent each edge as string "u--v"
        universe = [f"{min(u,v)}--{max(u,v)}" for u, v in edges]
        subsets: Dict[str, Set[str]] = {}
        for v in vertices:
            subsets[v] = set()
        for u, v in edges:
            edge_name = f"{min(u,v)}--{max(u,v)}"
            subsets[u].add(edge_name)
            subsets[v].add(edge_name)
        return universe, subsets, k_vc

    @staticmethod
    def sat3_to_subset_sum(num_vars: int, clauses: List[Tuple[int, int, int]]) -> Tuple[List[int], int]:
        """
        Karp Reduction: 3-SAT <=p Subset Sum.
        Constructs numbers in base 10 (or base 4/10 to avoid carries):
        - For each variable x_i (1..n):
          v_i and v'_i (representing x_i and NOT x_i).
          Each has n + m digits.
          In variable digit i: v_i and v'_i have digit 1.
          In clause digit j: v_i has 1 if x_i in C_j; v'_i has 1 if NOT x_i in C_j.
        - For each clause C_j (1..m):
          Slack numbers s_j, s'_j with digit 1 in clause j and 0 elsewhere.
        - Target W:
          Has digit 1 in all n variable positions.
          Has digit 3 (or 4) in all m clause positions.
        """
        n = num_vars
        m = len(clauses)
        total_digits = n + m

        numbers = []

        # Helper to build integer from digit list (high digit first)
        def to_num(digits: List[int]) -> int:
            val = 0
            for d in digits:
                val = val * 10 + d
            return val

        # Variable numbers
        for i in range(1, n + 1):
            # v_i (true)
            digits_true = [0] * total_digits
            digits_true[i - 1] = 1
            # v'_i (false)
            digits_false = [0] * total_digits
            digits_false[i - 1] = 1

            for j, c in enumerate(clauses):
                clause_pos = n + j
                if i in c:
                    digits_true[clause_pos] = 1
                if -i in c:
                    digits_false[clause_pos] = 1

            numbers.append(to_num(digits_true))
            numbers.append(to_num(digits_false))

        # Slack numbers for each clause
        for j in range(m):
            digits_s1 = [0] * total_digits
            digits_s1[n + j] = 1
            digits_s2 = [0] * total_digits
            digits_s2[n + j] = 2  # can also use two 1s; with 1 and 2, any sum 1..3 can reach 3!
            numbers.append(to_num(digits_s1))
            numbers.append(to_num(digits_s2))

        # Target number W
        target_digits = [1] * n + [3] * m
        target_w = to_num(target_digits)

        return numbers, target_w

    @staticmethod
    def tseitin_transformation(gate_type: str, inputs: List[int], output_var: int) -> List[Tuple[int, ...]]:
        """
        Produces 3-CNF clauses equivalent to output_var <=> GATE(inputs).
        Standard building block for Circuit-SAT -> 3-SAT.
        Supported gates: 'AND', 'OR', 'NOT'.
        """
        clauses = []
        if gate_type == 'AND':
            # out <=> (in1 AND in2)
            # out => in1  (~out OR in1)
            # out => in2  (~out OR in2)
            # (in1 AND in2) => out  (~in1 OR ~in2 OR out)
            u, v = inputs[0], inputs[1]
            out = output_var
            clauses.append((-out, u))
            clauses.append((-out, v))
            clauses.append((-u, -v, out))
        elif gate_type == 'OR':
            # out <=> (in1 OR in2)
            # in1 => out  (~in1 OR out)
            # in2 => out  (~in2 OR out)
            # out => (in1 OR in2)  (~out OR in1 OR in2)
            u, v = inputs[0], inputs[1]
            out = output_var
            clauses.append((-u, out))
            clauses.append((-v, out))
            clauses.append((-out, u, v))
        elif gate_type == 'NOT':
            # out <=> NOT in1
            u = inputs[0]
            out = output_var
            clauses.append((-out, -u))
            clauses.append((out, u))
        return clauses


# =====================================================================
# 4. Exact Solvers for Small Instances (to test reductions end-to-end)
# =====================================================================

def solve_vertex_cover_branch_and_bound(vertices: List[str], edges: List[Tuple[str, str]], k: int) -> Optional[Set[str]]:
    """
    Branch-and-Bound / Kernelization solver for Vertex Cover in O(2^k * E) time.
    Returns a vertex cover of size <= k if one exists, else None.
    """
    edge_set = [(u, v) for u, v in edges]

    def search(rem_edges: List[Tuple[str, str]], budget: int, current_cover: Set[str]) -> Optional[Set[str]]:
        if not rem_edges:
            return current_cover
        if budget == 0:
            return None

        # Pick an uncovered edge (u, v)
        u, v = rem_edges[0]

        # Branch 1: include u in cover
        rem_u = [e for e in rem_edges if e[0] != u and e[1] != u]
        res_u = search(rem_u, budget - 1, current_cover | {u})
        if res_u is not None:
            return res_u

        # Branch 2: include v in cover
        rem_v = [e for e in rem_edges if e[0] != v and e[1] != v]
        res_v = search(rem_v, budget - 1, current_cover | {v})
        if res_v is not None:
            return res_v

        return None

    return search(edge_set, k, set())


# =====================================================================
# 5. Self-Tests and Verification
# =====================================================================

def test_2sat():
    print("Testing 2-SAT Solver...")
    # Satisfiable instance: (x1 or x2) and (~x1 or x2) and (x1 or ~x2)
    # Solution must have x2 = True, x1 can be True
    solver = TwoSATSolver(2)
    solver.add_clause(1, 2)
    solver.add_clause(-1, 2)
    solver.add_clause(1, -2)
    sat, assign = solver.solve()
    assert sat is True
    assert assign[2] is True

    # Unsatisfiable instance: (x1 or x1) and (~x1 or ~x1)
    solver2 = TwoSATSolver(1)
    solver2.add_clause(1, 1)
    solver2.add_clause(-1, -1)
    sat2, assign2 = solver2.solve()
    assert sat2 is False
    assert assign2 is None

    # Unsatisfiable cycle: x1 => x2, x2 => ~x1, ~x1 => ~x2, ~x2 => x1
    solver3 = TwoSATSolver(2)
    solver3.add_clause(-1, 2)    # x1 => x2
    solver3.add_clause(-2, -1)   # x2 => ~x1
    solver3.add_clause(1, -2)    # ~x1 => ~x2
    solver3.add_clause(2, 1)     # ~x2 => x1
    sat3, assign3 = solver3.solve()
    assert sat3 is False
    print("  2-SAT tests passed.")


def test_verifiers():
    print("Testing Verifiers...")
    # 3-SAT Verifier
    clauses = [(1, 2, -3), (-1, -2, 3), (2, 3, 1)]
    assign = {1: True, 2: False, 3: False}
    assert Verifiers.verify_3sat(clauses, assign) is True
    assign_bad = {1: False, 2: False, 3: True}
    assert Verifiers.verify_3sat(clauses, assign_bad) is False

    # Vertex Cover & Independent Set Verifier
    edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
    vc = {1, 3}  # Covers (1,2), (2,3), (3,4), (4,1), (1,3)
    assert Verifiers.verify_vertex_cover(edges, vc, k=2) is True
    assert Verifiers.verify_vertex_cover(edges, {1}, k=2) is False

    is_set = {2, 4}  # No edge between 2 and 4
    assert Verifiers.verify_independent_set(edges, is_set, k=2) is True
    assert Verifiers.verify_independent_set(edges, {1, 2}, k=2) is False

    # Hamiltonian Cycle Verifier
    cycle = [0, 1, 2, 3]
    h_edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    assert Verifiers.verify_hamiltonian_cycle(4, h_edges, cycle) is True
    assert Verifiers.verify_hamiltonian_cycle(4, h_edges, [0, 2, 1, 3]) is False

    # Subset Sum Verifier
    nums = [3, 7, 14, 22, 35]
    assert Verifiers.verify_subset_sum(nums, 29, [1, 3]) is True  # 7 + 22 = 29
    assert Verifiers.verify_subset_sum(nums, 30, [1, 3]) is False
    print("  Verifier tests passed.")


def test_end_to_end_reduction():
    print("Testing End-to-End Karp Reductions...")
    # 3-SAT instance with 3 variables and 3 clauses:
    # C1: (x1 or x2 or x3)
    # C2: (~x1 or ~x2 or x3)
    # C3: (~x1 or x2 or ~x3)
    # Satisfying assignment: x1=True, x2=True, x3=True -> C1 ok, C2 ok (x3), C3 ok (x2)
    num_vars = 3
    clauses = [
        (1, 2, 3),
        (-1, -2, 3),
        (-1, 2, -3)
    ]

    # Step 1: Reduce 3-SAT to Independent Set
    verts, edges, k_is = Reductions.sat3_to_independent_set(num_vars, clauses)
    assert len(verts) == 3 * len(clauses)  # 9 vertices
    assert k_is == 3

    # Step 2: Reduce Independent Set to Vertex Cover
    vc_verts, vc_edges, k_vc = Reductions.independent_set_to_vertex_cover(verts, edges, k_is)
    assert k_vc == 9 - 3  # 6

    # Step 3: Solve Vertex Cover using FPT Branch-and-Bound
    cover = solve_vertex_cover_branch_and_bound(vc_verts, vc_edges, k_vc)
    assert cover is not None
    assert len(cover) <= k_vc
    assert Verifiers.verify_vertex_cover(vc_edges, cover, k_vc)

    # Step 4: Map VC back to Independent Set: S = V \ VC
    found_is = set(vc_verts) - cover
    assert len(found_is) >= k_is
    assert Verifiers.verify_independent_set(edges, found_is, k_is)

    # Step 5: Map Independent Set back to 3-SAT assignment
    sat_assign = Reductions.certificate_is_to_sat3(found_is, num_vars)
    assert Verifiers.verify_3sat(clauses, sat_assign)
    print(f"  Satisfying assignment extracted via VC reduction: {sat_assign}")

    # Step 6: Test 3-SAT to Subset Sum reduction
    sub_nums, target = Reductions.sat3_to_subset_sum(num_vars, clauses)
    # Check that lengths and target digits are correct
    assert len(sub_nums) == 2 * num_vars + 2 * len(clauses)
    assert target > 0

    print("  Reduction tests passed successfully!")


if __name__ == "__main__":
    test_2sat()
    test_verifiers()
    test_end_to_end_reduction()
    print("All Reductions and Complexity tests passed!")
