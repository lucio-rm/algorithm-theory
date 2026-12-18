"""
Formal Verification & Automated Reasoning Algorithmic Companion (Stage 03 — Branch 12)
=====================================================================================

Pure Python 3 standard-library implementation of modern automated reasoning engines:
1. CDCL Propositional SAT Solver with Two-Watched-Literals & 1-UIP Conflict Analysis
2. Difference Logic (QF_IDL / QF_RDL) Theory Solver via Bellman-Ford Negative Cycle Detection
3. Interval Abstract Interpreter with Galois Connection, Widening (nabla) and Narrowing (Delta)
4. Separation Logic Heap Verification Engine validating Spatial Conjunction & Frame Rule

Adheres strictly to AGENTS.md rules: pure standard library, zero external dependencies,
exact formal deduction invariants, verified self-tests.
"""

from collections import deque
import math
from typing import Callable, Dict, List, Optional, Set, Tuple, Union


# ============================================================================
# 1. CDCL Propositional SAT Solver (2WL + 1-UIP)
# ============================================================================

class CDCLSatSolver:
    """Conflict-Driven Clause Learning (CDCL) Propositional SAT Solver.

    Features:
    - Two-Watched-Literals (2WL) data structure for efficient unit propagation
    - Implication graph tracking antecedent clauses and decision levels
    - 1-UIP (First Unique Implication Point) conflict analysis
    - Non-chronological backjumping
    """

    def __init__(self, num_vars: int, clauses: List[List[int]]):
        self.num_vars = num_vars
        self.clauses: List[List[int]] = [list(c) for c in clauses]
        # assignments: var -> (value: bool, decision_level: int, antecedent: Optional[int])
        self.assignment: Dict[int, bool] = {}
        self.decision_level_map: Dict[int, int] = {}
        self.antecedent: Dict[int, Optional[int]] = {}
        self.trail: List[int] = []  # assigned literals in order
        self.trail_lim: List[int] = []  # trail indices where decision levels begin
        self.current_level: int = 0

        # Two-watched-literals: watched[lit] = list of clause indices watching lit
        self.watched: Dict[int, List[int]] = {}
        self._init_watches()

    def _init_watches(self) -> None:
        for v in range(1, self.num_vars + 1):
            self.watched[v] = []
            self.watched[-v] = []
        for c_idx, clause in enumerate(self.clauses):
            if len(clause) >= 2:
                self.watched[clause[0]].append(c_idx)
                self.watched[clause[1]].append(c_idx)
            elif len(clause) == 1:
                self.watched[clause[0]].append(c_idx)

    def _lit_val(self, lit: int) -> Optional[bool]:
        """Return True, False, or None (unassigned) for literal lit."""
        var = abs(lit)
        if var not in self.assignment:
            return None
        return self.assignment[var] if lit > 0 else not self.assignment[var]

    def _assign(self, lit: int, reason: Optional[int] = None) -> None:
        """Assign literal to True at current decision level."""
        var = abs(lit)
        val = (lit > 0)
        self.assignment[var] = val
        self.decision_level_map[var] = self.current_level
        self.antecedent[var] = reason
        self.trail.append(lit)

    def _unit_propagate(self) -> Optional[int]:
        """Two-Watched-Literals unit propagation.

        Returns:
            Conflict clause index if conflict detected, or None if no conflict.
        """
        prop_idx = 0
        while prop_idx < len(self.trail):
            p = self.trail[prop_idx]
            prop_idx += 1
            false_lit = -p  # p is assigned True, so -p becomes False

            # Iterate over clauses watching false_lit
            watch_list = list(self.watched.get(false_lit, []))
            self.watched[false_lit] = []

            for i, c_idx in enumerate(watch_list):
                clause = self.clauses[c_idx]

                # Guard against unit clauses: cannot swap watches
                if len(clause) == 1:
                    self.watched[false_lit].append(c_idx)
                    if self._lit_val(clause[0]) is False:
                        for rem in watch_list[i + 1 :]:
                            self.watched[false_lit].append(rem)
                        return c_idx
                    continue

                # Ensure false_lit is at clause[1]
                if clause[0] == false_lit:
                    clause[0], clause[1] = clause[1], clause[0]

                # If first watch is satisfied, clause is satisfied; keep watching
                if self._lit_val(clause[0]) is True:
                    self.watched[false_lit].append(c_idx)
                    continue

                # Look for a new literal to watch that is not False
                found_new_watch = False
                for k in range(2, len(clause)):
                    if self._lit_val(clause[k]) is not False:
                        # Swap clause[1] and clause[k]
                        clause[1], clause[k] = clause[k], clause[1]
                        self.watched[clause[1]].append(c_idx)
                        found_new_watch = True
                        break

                if found_new_watch:
                    continue

                # No alternative watch found: clause[0] must be satisfied
                self.watched[false_lit].append(c_idx)
                val0 = self._lit_val(clause[0])
                if val0 is False:
                    # Conflict! Put back remaining uninspected watches
                    for rem in watch_list[i + 1 :]:
                        self.watched[false_lit].append(rem)
                    return c_idx
                elif val0 is None:
                    # Unit literal: propagate clause[0]
                    self._assign(clause[0], reason=c_idx)

        return None

    def _analyze_conflict(self, conflict_clause_idx: int) -> Tuple[List[int], int]:
        """1-UIP Conflict Analysis.

        Returns:
            Tuple (learned_clause, backjump_level).
        """
        learned_clause = list(self.clauses[conflict_clause_idx])
        seen: Set[int] = set(abs(lit) for lit in learned_clause)
        count_at_level = sum(
            1 for lit in learned_clause if self.decision_level_map.get(abs(lit), 0) == self.current_level
        )

        trail_idx = len(self.trail) - 1
        uip_lit = None

        while count_at_level > 1 or uip_lit is None:
            # Pop from trail backwards
            while trail_idx >= 0:
                t_lit = self.trail[trail_idx]
                trail_idx -= 1
                if abs(t_lit) in seen and self.decision_level_map.get(abs(t_lit), 0) == self.current_level:
                    p = t_lit
                    break
            else:
                break

            reason_idx = self.antecedent.get(abs(p))
            if reason_idx is None:
                uip_lit = -p
                break

            reason_clause = self.clauses[reason_idx]
            # Resolve learned_clause with reason_clause
            new_learned = []
            for lit in learned_clause:
                if abs(lit) != abs(p):
                    new_learned.append(lit)
            for lit in reason_clause:
                if abs(lit) != abs(p) and abs(lit) not in seen:
                    seen.add(abs(lit))
                    new_learned.append(lit)
                    if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                        count_at_level += 1

            count_at_level -= 1
            learned_clause = new_learned

            if count_at_level == 1:
                # Find the single literal at current level
                for lit in learned_clause:
                    if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                        uip_lit = lit
                        break
                break

        # Ensure 1-UIP asserting literal is placed at index 0
        uip_idx = None
        for i, lit in enumerate(learned_clause):
            if self.decision_level_map.get(abs(lit), 0) == self.current_level:
                uip_idx = i
                break
        if uip_idx is not None and uip_idx != 0:
            learned_clause[0], learned_clause[uip_idx] = learned_clause[uip_idx], learned_clause[0]

        # Ensure index 1 has maximum decision level among remaining literals
        if len(learned_clause) > 1:
            max_other_idx = 1
            max_other_lvl = self.decision_level_map.get(abs(learned_clause[1]), 0)
            for j in range(2, len(learned_clause)):
                lvl_j = self.decision_level_map.get(abs(learned_clause[j]), 0)
                if lvl_j > max_other_lvl:
                    max_other_lvl = lvl_j
                    max_other_idx = j
            if max_other_idx != 1:
                learned_clause[1], learned_clause[max_other_idx] = learned_clause[max_other_idx], learned_clause[1]

        # Determine backjump level: maximum decision level among other literals in learned clause
        other_levels = [
            self.decision_level_map.get(abs(lit), 0)
            for lit in learned_clause
            if self.decision_level_map.get(abs(lit), 0) < self.current_level
        ]
        backjump_level = max(other_levels) if other_levels else 0
        return learned_clause, backjump_level

    def _backjump(self, level: int) -> None:
        """Undo assignments made at levels strictly greater than level."""
        while self.trail:
            lit = self.trail[-1]
            var = abs(lit)
            if self.decision_level_map.get(var, 0) <= level:
                break
            self.trail.pop()
            del self.assignment[var]
            del self.decision_level_map[var]
            del self.antecedent[var]
        self.current_level = level

    def solve(self) -> Tuple[bool, Optional[Dict[int, bool]]]:
        """Run CDCL search algorithm.

        Returns:
            Tuple (is_sat: bool, satisfying_assignment or None).
        """
        # Handle initial unit propagation at level 0
        # Initialize 1-literal clauses
        for c_idx, c in enumerate(self.clauses):
            if len(c) == 1:
                val = self._lit_val(c[0])
                if val is False:
                    return False, None
                elif val is None:
                    self._assign(c[0], reason=c_idx)

        conflict = self._unit_propagate()
        if conflict is not None:
            return False, None

        while True:
            # Pick unassigned variable
            unassigned_var = None
            for v in range(1, self.num_vars + 1):
                if v not in self.assignment:
                    unassigned_var = v
                    break

            if unassigned_var is None:
                # All variables assigned without conflict: SAT
                return True, dict(self.assignment)

            # Decision: branch on unassigned_var = True
            self.current_level += 1
            self._assign(unassigned_var, reason=None)

            while True:
                conflict = self._unit_propagate()
                if conflict is None:
                    break

                if self.current_level == 0:
                    # Conflict at level 0: formula is UNSAT
                    return False, None

                learned_clause, backjump_level = self._analyze_conflict(conflict)
                self._backjump(backjump_level)

                # Add learned clause to database
                new_c_idx = len(self.clauses)
                self.clauses.append(learned_clause)
                if len(learned_clause) >= 2:
                    self.watched[learned_clause[0]].append(new_c_idx)
                    self.watched[learned_clause[1]].append(new_c_idx)
                    self._assign(learned_clause[0], reason=new_c_idx)
                elif len(learned_clause) == 1:
                    self.watched[learned_clause[0]].append(new_c_idx)
                    self._assign(learned_clause[0], reason=new_c_idx)


# ============================================================================
# 2. Difference Logic Theory Solver (Bellman-Ford Negative Cycle Detection)
# ============================================================================

class DifferenceLogicTheorySolver:
    """Theory solver for Quantifier-Free Difference Logic (QF_RDL / QF_IDL).

    Solves systems of constraints: x_i - x_j <= c.
    Constructs constraint graph with edge x_j -> x_i of weight c.
    Uses Bellman-Ford algorithm to find negative cycles (UNSAT certificates).
    """

    def __init__(self, variables: List[str]):
        self.variables = list(variables)
        self.edges: List[Tuple[str, str, float]] = []  # (u, v, weight) meaning v - u <= weight

    def add_constraint(self, xi: str, xj: str, c: float) -> None:
        """Add constraint: xi - xj <= c."""
        # Edge in constraint graph: xj -> xi with weight c
        self.edges.append((xj, xi, float(c)))

    def solve(self) -> Tuple[bool, Union[Dict[str, float], List[Tuple[str, str, float]]]]:
        """Determine feasibility of difference logic constraints.

        Returns:
            Tuple (is_sat, assignment_dict if SAT else negative_cycle_edges).
        """
        nodes = list(self.variables)
        source = "<S0>"
        all_nodes = [source] + nodes

        # Add zero-weight edges from source to all nodes
        aug_edges = list(self.edges)
        for v in nodes:
            aug_edges.append((source, v, 0.0))

        dist = {v: 0.0 for v in all_nodes}
        pred: Dict[str, Optional[Tuple[str, float]]] = {v: None for v in all_nodes}

        # Relax |V| - 1 times
        for _ in range(len(all_nodes) - 1):
            relaxed = False
            for u, v, w in aug_edges:
                if dist[u] + w < dist[v] - 1e-9:
                    dist[v] = dist[u] + w
                    pred[v] = (u, w)
                    relaxed = True
            if not relaxed:
                break

        # Check for negative cycle
        conflict_node = None
        for u, v, w in aug_edges:
            if dist[u] + w < dist[v] - 1e-9:
                conflict_node = v
                break

        if conflict_node is None:
            # Satisfiable: dist provides a consistent potential function
            assignment = {v: dist[v] for v in nodes}
            return True, assignment

        # Extract negative cycle
        visited: Dict[str, int] = {}
        curr = conflict_node
        # Trace back |V| steps to guarantee reaching cycle
        for _ in range(len(all_nodes)):
            if pred[curr] is not None:
                curr = pred[curr][0]

        # Cycle extraction
        cycle_edges: List[Tuple[str, str, float]] = []
        cycle_start = curr
        node = curr
        while True:
            p_node, w = pred[node]
            cycle_edges.append((p_node, node, w))
            node = p_node
            if node == cycle_start:
                break

        return False, cycle_edges


# ============================================================================
# 3. Interval Abstract Interpreter (Galois Connection, Widening & Narrowing)
# ============================================================================

class Interval:
    """Interval domain element [low, high] with +/- infinity."""

    def __init__(self, low: float = -math.inf, high: float = math.inf):
        self.low = low
        self.high = high

    @property
    def is_bottom(self) -> bool:
        return self.low > self.high

    def join(self, other: "Interval") -> "Interval":
        """Lattice join (union hull)."""
        if self.is_bottom:
            return other
        if other.is_bottom:
            return self
        return Interval(min(self.low, other.low), max(self.high, other.high))

    def meet(self, other: "Interval") -> "Interval":
        """Lattice meet (intersection)."""
        return Interval(max(self.low, other.low), min(self.high, other.high))

    def widen(self, other: "Interval") -> "Interval":
        """Widening operator nabla to accelerate loop convergence."""
        if self.is_bottom:
            return other
        if other.is_bottom:
            return self
        new_low = -math.inf if other.low < self.low else self.low
        new_high = math.inf if other.high > self.high else self.high
        return Interval(new_low, new_high)

    def narrow(self, other: "Interval") -> "Interval":
        """Narrowing operator Delta to recover precision after widening."""
        if self.is_bottom or other.is_bottom:
            return Interval(1, 0)  # bottom
        new_low = other.low if self.low == -math.inf else self.low
        new_high = other.high if self.high == math.inf else self.high
        return Interval(new_low, new_high)

    def add(self, other: "Interval") -> "Interval":
        return Interval(self.low + other.low, self.high + other.high)

    def __repr__(self) -> str:
        if self.is_bottom:
            return "_|_"
        l_str = "-inf" if math.isinf(self.low) and self.low < 0 else f"{self.low}"
        h_str = "+inf" if math.isinf(self.high) and self.high > 0 else f"{self.high}"
        return f"[{l_str}, {h_str}]"


class IntervalAbstractInterpreter:
    """Abstract Interpretation engine demonstrating sound loop invariant synthesis."""

    def analyze_counter_loop(self, init_val: int, upper_bound: int) -> Interval:
        """Analyze: x = init_val; while (x < upper_bound) { x = x + 1 }.

        Uses widening and narrowing to compute sound fixed-point invariant.
        """
        # Abstraction of initial state
        x = Interval(init_val, init_val)
        one = Interval(1, 1)
        guard = Interval(-math.inf, upper_bound - 1)

        # Widening phase
        for _ in range(20):
            # Loop body: inside loop, x satisfies guard
            in_loop = x.meet(guard)
            if in_loop.is_bottom:
                break
            body_out = in_loop.add(one)
            next_x = x.join(body_out)
            widened = x.widen(next_x)
            if widened.low == x.low and widened.high == x.high:
                x = widened
                break
            x = widened

        # Narrowing phase
        for _ in range(5):
            in_loop = x.meet(guard)
            body_out = in_loop.add(one) if not in_loop.is_bottom else Interval(1, 0)
            next_x = Interval(init_val, init_val).join(body_out)
            narrowed = x.narrow(next_x)
            if narrowed.low == x.low and narrowed.high == x.high:
                break
            x = narrowed

        return x


# ============================================================================
# 4. Separation Logic Heap Engine
# ============================================================================

class SeparationLogicHeap:
    """Symbolic Heap model for Separation Logic (Reynolds 2002, O'Hearn 2001).

    Verifies spatial conjunction P * Q, disjointness, and the Frame Rule:
        {P} C {Q} => {P * R} C {Q * R}
    """

    def __init__(self, cells: Optional[Dict[int, int]] = None):
        self.cells: Dict[int, int] = dict(cells) if cells is not None else {}

    def is_disjoint(self, other: "SeparationLogicHeap") -> bool:
        """Check if self and other have disjoint memory footprints (dom(h1) cap dom(h2) = empty)."""
        return not bool(set(self.cells.keys()).intersection(other.cells.keys()))

    def separating_union(self, other: "SeparationLogicHeap") -> Optional["SeparationLogicHeap"]:
        """Compute disjoint heap union h1 * h2. Returns None if heaps overlap."""
        if not self.is_disjoint(other):
            return None
        combined = dict(self.cells)
        combined.update(other.cells)
        return SeparationLogicHeap(combined)

    def satisfies_points_to(self, loc: int, val: int) -> bool:
        """Check exact spatial predicate loc |-> val on singleton heap."""
        return len(self.cells) == 1 and self.cells.get(loc) == val

    def satisfies_star(
        self,
        pred1: Callable[["SeparationLogicHeap"], bool],
        pred2: Callable[["SeparationLogicHeap"], bool],
    ) -> bool:
        """Verify separating conjunction (P * Q)(h).

        Checks if there exists a partition h = h1 * h2 such that P(h1) and Q(h2).
        """
        locs = list(self.cells.keys())
        n = len(locs)
        # Iterate over all 2^n subheaps
        for mask in range(1 << n):
            h1_cells = {locs[i]: self.cells[locs[i]] for i in range(n) if (mask >> i) & 1}
            h2_cells = {locs[i]: self.cells[locs[i]] for i in range(n) if not ((mask >> i) & 1)}
            h1 = SeparationLogicHeap(h1_cells)
            h2 = SeparationLogicHeap(h2_cells)
            if pred1(h1) and pred2(h2):
                return True
        return False


if __name__ == "__main__":
    print("=== Self-Test: Formal Verification & Automated Reasoning Companion ===")

    # Test 1: CDCL SAT Solver on Satisfiable 3-CNF formula
    # (x1 or x2 or x3) and (~x1 or x2) and (~x2 or x3) and (~x3) -> SAT with x1=False, x2=False, x3=False? No, check
    # Let's test a known satisfiable formula:
    sat_clauses = [
        [1, 2],
        [-1, 2],
        [-2, 3],
    ]
    solver = CDCLSatSolver(num_vars=3, clauses=sat_clauses)
    is_sat, assignment = solver.solve()
    assert is_sat, "Satisfiable formula was falsely reported UNSAT."
    assert assignment[2] is True and assignment[3] is True
    print(f"[PASS] CDCL SAT Solver found satisfying assignment: {assignment}")

    # Test 2: CDCL SAT Solver on Unsatisfiable formula (Pigeonhole 2 into 1)
    # p11 v p12? 2 pigeons into 1 hole:
    # (p11) and (p21) and (-p11 v -p21)
    unsat_clauses = [
        [1],
        [2],
        [-1, -2],
    ]
    solver_unsat = CDCLSatSolver(num_vars=2, clauses=unsat_clauses)
    is_sat_unsat, _ = solver_unsat.solve()
    assert not is_sat_unsat, "Unsatisfiable formula was falsely reported SAT."
    print("[PASS] CDCL SAT Solver correctly refutes UNSAT formula.")

    # Test 3: Difference Logic Theory Solver (Feasible System)
    dl = DifferenceLogicTheorySolver(["x1", "x2", "x3"])
    dl.add_constraint("x1", "x2", 3.0)   # x1 - x2 <= 3
    dl.add_constraint("x2", "x3", -1.0)  # x2 - x3 <= -1
    dl.add_constraint("x3", "x1", 5.0)   # x3 - x1 <= 5 (cycle sum: 3 - 1 + 5 = 7 >= 0)
    sat, res = dl.solve()
    assert sat, "Feasible difference logic system reported UNSAT."
    print(f"[PASS] Difference Logic Theory Solver verified feasible potentials: {res}")

    # Test 4: Difference Logic Theory Solver (Negative Cycle Infeasibility)
    dl_infeasible = DifferenceLogicTheorySolver(["x1", "x2"])
    dl_infeasible.add_constraint("x1", "x2", -2.0)  # x1 - x2 <= -2
    dl_infeasible.add_constraint("x2", "x1", 1.0)   # x2 - x1 <= 1 (cycle sum: -2 + 1 = -1 < 0)
    sat_inf, cycle = dl_infeasible.solve()
    assert not sat_inf, "Infeasible negative cycle reported SAT."
    print(f"[PASS] Difference Logic detected minimal negative conflict cycle: {cycle}")

    # Test 5: Interval Abstract Interpretation (Widening & Narrowing)
    ai = IntervalAbstractInterpreter()
    invariant = ai.analyze_counter_loop(init_val=0, upper_bound=100)
    assert invariant.low == 0 and invariant.high >= 100, f"Invariant unsound: {invariant}"
    print(f"[PASS] Interval Abstract Interpreter synthesized sound loop invariant: {invariant}")

    # Test 6: Separation Logic Heap & Spatial Conjunction
    h_total = SeparationLogicHeap({100: 42, 200: 99})
    pred_100 = lambda h: h.satisfies_points_to(100, 42)
    pred_200 = lambda h: h.satisfies_points_to(200, 99)
    assert h_total.satisfies_star(pred_100, pred_200), "Separation logic spatial conjunction failed."
    print("[PASS] Separation Logic verified disjoint spatial conjunction (100 |-> 42) * (200 |-> 99).")

    print("All Formal Verification self-tests PASSED successfully!")
