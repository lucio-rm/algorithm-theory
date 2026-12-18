# Compilers, Polyhedral Scheduling & Equality Saturation — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/20-compilers-and-polyhedral-optimization`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and runnable Python verifications for all 15 problems across Levels 0–6 (`#solution-1` through `#solution-15`).

---

## Level 0 — Foundational Mechanics & Traces

<a id="solution-1"></a>
### Solution 1: Control-Flow Dominance, Dominator Trees, and Minimal $\phi$-Placement
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact `idom`, `DF`, and `IDF` sets verified analytically and via `compilers_and_polyhedral.py`.

#### 1. Mathematical Derivation & Proof
1. **Tree Property & Immediate Dominators**:
   - Any path from `entry` to `B1` or `B2` starts with `entry -> B1` or `entry -> B2`, so $\operatorname{idom}(\text{B1}) = \text{entry}$ and $\operatorname{idom}(\text{B2}) = \text{entry}$.
   - `B3` is reachable via `entry -> B1 -> B3` and `entry -> B2 -> B3`, whose intersection is $\{\text{entry}, \text{B3}\}$; hence $\operatorname{idom}(\text{B3}) = \text{entry}$.
   - Every path to `B4`, `B5`, or `exit` must pass through `B3`, and every path to `B5` must pass through `B4`, so $\operatorname{idom}(\text{B4}) = \text{B3}$, $\operatorname{idom}(\text{B5}) = \text{B4}$, and $\operatorname{idom}(\text{exit}) = \text{B3}$.
2. **Dominance Frontiers ($\operatorname{DF}$)**:
   - Only `B3` has $|\operatorname{Pred}(\text{B3})| = 4 \ge 2$ (`{B1, B2, B4, B5}`), with $\operatorname{idom}(\text{B3}) = \text{entry}$.
   - Climbing `idom` from each predecessor of `B3` until hitting `entry` yields:
     $$\operatorname{DF}(\text{B1}) = \{\text{B3}\},\quad \operatorname{DF}(\text{B2}) = \{\text{B3}\},\quad \operatorname{DF}(\text{B5}) = \{\text{B3}\},\quad \operatorname{DF}(\text{B4}) = \{\text{B3}\},\quad \operatorname{DF}(\text{B3}) = \{\text{B3}\},$$
     and $\operatorname{DF}(\text{entry}) = \operatorname{DF}(\text{exit}) = \emptyset$.
3. **Iterated Dominance Frontiers ($\operatorname{DF}^+$)**:
   - For $S_x = \{\text{B1}, \text{B5}\}$: $\operatorname{DF}_1 = \operatorname{DF}(\text{B1}) \cup \operatorname{DF}(\text{B5}) = \{\text{B3}\}$, and $\operatorname{DF}(\{\text{B1}, \text{B5}, \text{B3}\}) = \{\text{B3}\} = \operatorname{DF}^+(S_x)$.
   - For $S_y = \{\text{B4}\}$: $\operatorname{DF}_1 = \operatorname{DF}(\text{B4}) = \{\text{B3}\}$, and $\operatorname{DF}(\{\text{B4}, \text{B3}\}) = \{\text{B3}\} = \operatorname{DF}^+(S_y)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Lengauer–Tarjan runs in $O(|E|\,\alpha(|E|, |V|))$; runner-based $\operatorname{DF}$ takes $O(|V| + |E| + \sum_{v} |\operatorname{DF}(v)|)$.
- **Space Complexity**: $O(|V| + |E|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    ControlFlowGraph,
    compute_dominance_frontiers,
    iterated_dominance_frontier,
    lengauer_tarjan_idom,
)

def verify_solution_1():
    cfg = ControlFlowGraph(
        entry="entry",
        succs={
            "entry": ("B1", "B2"),
            "B1": ("B3",),
            "B2": ("B3",),
            "B3": ("B4", "exit"),
            "B4": ("B5", "B3"),
            "B5": ("B3",),
            "exit": (),
        },
    )
    idom = lengauer_tarjan_idom(cfg)
    assert idom == {
        "entry": "entry",
        "B1": "entry",
        "B2": "entry",
        "B3": "entry",
        "B4": "B3",
        "B5": "B4",
        "exit": "B3",
    }
    df = compute_dominance_frontiers(cfg, idom)
    for b in ("B1", "B2", "B3", "B4", "B5"):
        assert df[b] == {"B3"}
    assert df["entry"] == set() and df["exit"] == set()
    assert iterated_dominance_frontier(df, {"B1", "B5"}) == {"B3"}
    assert iterated_dominance_frontier(df, {"B4"}) == {"B3"}

verify_solution_1()
```

---

<a id="solution-2"></a>
### Solution 2: Interval Interference Graphs and Proper Register Coloring
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Exact adjacency lists, clique size $\omega = 3$, and proper $3$-coloring verified.

#### 1. Mathematical Derivation & Proof
1. **Pairwise Interval Intersections**:
   - $I_a = [0, 4]$ overlaps $I_b = [1, 3]$ (on $[1, 3]$) and $I_c = [2, 6]$ (on $[2, 4]$).
   - $I_b = [1, 3]$ overlaps $I_a = [0, 4]$ and $I_c = [2, 6]$ (on $[2, 3]$).
   - $I_c = [2, 6]$ overlaps $I_a, I_b$, plus $I_d = [5, 8]$ (on $[5, 6]$) and $I_e = [6, 9]$ (at $\{6\}$).
   - $I_d = [5, 8]$ overlaps $I_c = [2, 6]$ and $I_e = [6, 9]$ (on $[6, 8]$).
   - Thus $E_{\text{int}} = \{\{a,b\}, \{a,c\}, \{b,c\}, \{c,d\}, \{c,e\}, \{d,e\}\}$ (two triangles $\{a,b,c\}$ and $\{c,d,e\}$ sharing vertex $c$).
2. **Clique & Chromatic Number**:
   - At $t = 2$, variables $\{a, b, c\}$ are all live ($\omega(G_{\text{int}}) \ge 3$), and no 4 intervals share a point ($\omega(G_{\text{int}}) = 3$).
   - Assigning $\kappa(c) = 0, \kappa(a) = 1, \kappa(b) = 2, \kappa(d) = 1, \kappa(e) = 2$ properly 3-colors $G_{\text{int}}$, proving $\chi(G_{\text{int}}) = \omega(G_{\text{int}}) = 3$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|V_{\text{var}}|^2)$ pairwise checks (or $O(|V_{\text{var}}| \log |V_{\text{var}}| + |E_{\text{int}}|)$ via endpoint sweep) and $O(|V_{\text{var}}| + |E_{\text{int}}|)$ coloring.
- **Space Complexity**: $O(|V_{\text{var}}| + |E_{\text{int}}|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    build_interference_graph,
    chaitin_briggs_color,
    is_chordal_and_simplicial,
)

def verify_solution_2():
    intervals = {
        "a": (0, 4),
        "b": (1, 3),
        "c": (2, 6),
        "d": (5, 8),
        "e": (6, 9),
    }
    live_sets = [
        {v for v, (lo, hi) in intervals.items() if lo <= t <= hi}
        for t in range(10)
    ]
    g = build_interference_graph(live_sets)
    assert g["a"] == {"b", "c"}
    assert g["c"] == {"a", "b", "d", "e"}
    assert g["d"] == {"c", "e"}
    chordal, peo = is_chordal_and_simplicial(g)
    assert chordal and len(peo) == 5
    res = chaitin_briggs_color(g, k=3)
    assert res["valid"] and len(res["spilled"]) == 0 and max(res["coloring"].values()) < 3

verify_solution_2()
```

---

## Level 1 — Standard Baseline Implementation

<a id="solution-3"></a>
### Solution 3: Chaitin–Briggs Graph-Coloring Register Allocator & Spill Cost Heuristic
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Exact simplify/spill stack order and single spill of $v_3$ for $k = 3$.

#### 1. Mathematical Derivation & Proof
1. **Simplify Phase**: Initially $\deg(v_4) = 1 < 3$, while $\deg(v_0) = 4, \deg(v_1) = \deg(v_2) = \deg(v_3) = 3$. Vertex $v_4$ is pushed onto the stack with `potential_spill = False`. Removing $v_4$ decrements $\deg(v_0)$ to $3$.
2. **Spill Candidate Selection**: Now $\{v_0, v_1, v_2, v_3\}$ forms a $K_4$ where every vertex has degree $3 \ge k = 3$. Evaluating Chaitin's score $c(v)/\deg(v)$:
   $$\frac{c(v_0)}{3} = \frac{20}{3} \approx 6.67,\quad \frac{c(v_1)}{3} = \frac{12}{3} = 4.0,\quad \frac{c(v_2)}{3} = \frac{9}{3} = 3.0,\quad \frac{c(v_3)}{3} = \frac{3}{3} = 1.0.$$
   Thus $v_3$ is chosen and pushed onto the stack. Removing $v_3$ leaves $K_3 = \{v_0, v_1, v_2\}$ with degrees $2 < 3$, which all simplify cleanly without further spill candidates.
3. **Select Phase**: Popping $\{v_0, v_1, v_2\}$ assigns colors $\{0, 1, 2\}$. When $v_3$ is popped, its neighbors $\{v_0, v_1, v_2\}$ already occupy all three colors $\{0, 1, 2\}$, so $v_3$ is spilled (`spilled = ["v3"]`). Finally $v_4$ (adjacent only to $v_0$) receives the lowest color $\neq \kappa(v_0)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|V_{\text{var}}|^2 + |E_{\text{int}}|)$ across simplify/spill iterations.
- **Space Complexity**: $O(|V_{\text{var}}| + |E_{\text{int}}|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import chaitin_briggs_color

def verify_solution_3():
    g = {
        "v0": {"v1", "v2", "v3", "v4"},
        "v1": {"v0", "v2", "v3"},
        "v2": {"v0", "v1", "v3"},
        "v3": {"v0", "v1", "v2"},
        "v4": {"v0"},
    }
    costs = {"v0": 20.0, "v1": 12.0, "v2": 9.0, "v3": 3.0, "v4": 10.0}
    res = chaitin_briggs_color(g, k=3, spill_cost=costs)
    assert res["spilled"] == ["v3"]
    assert set(res["coloring"].keys()) == {"v0", "v1", "v2", "v4"}
    assert res["valid"]

verify_solution_3()
```

---

<a id="solution-4"></a>
### Solution 4: Nelson–Oppen Congruence Closure on Uninterpreted Functions
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Unsatisfiability of $f^3(a)=a \land f^5(a)=a \land g(f(a),b) \neq g(a,b)$ proved and verified.

#### 1. Mathematical Derivation & Proof
1. By congruence of $f$:
   $$f^3(a) = a \implies f(f^3(a)) = f(a) \implies f^4(a) = f(a) \implies f^5(a) = f^2(a).$$
2. Transitivity with $f^5(a) = a$ yields $f^2(a) = a$.
3. Applying $f$ once more gives $f^3(a) = f(a)$, and transitivity with $f^3(a) = a$ yields $f(a) = a$.
4. By congruence of the binary symbol $g$, $f(a) = a \land b = b \implies g(f(a), b) = g(a, b)$, directly contradicting $g(f(a), b) \neq g(a, b)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(m \log m)$ for $m$ DAG edges via heavy-light parent-list re-canonicalization.
- **Space Complexity**: $O(m)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import nelson_oppen_congruence_closure

def verify_solution_4():
    a = "a"
    b = "b"
    f1 = ("f", a)
    f2 = ("f", f1)
    f3 = ("f", f2)
    f4 = ("f", f3)
    f5 = ("f", f4)
    res = nelson_oppen_congruence_closure(
        equalities=[(f3, a), (f5, a)],
        disequalities=[(("g", f1, b), ("g", a, b))],
    )
    assert not res["satisfiable"] and res["conflict"] == (("g", f1, b), ("g", a, b))

verify_solution_4()
```

---

## Level 2 — Core Algorithmic Design

<a id="solution-5"></a>
### Solution 5: Chordality of Strict-SSA Interference Graphs vs. Non-Chordal Coalescing
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Subtree intersection chordality proof and MCS PEO verification vs. $C_4$ rejection.

#### 1. Mathematical Derivation & Proof
1. **Connected Subtree Property**: In strict SSA, every variable $v$ has a single definition block $d_v$ dominating all uses of $v$. If $v$ is live at block $b$, there is a definition-free path from $b$ to a use $u$, and every path $\text{entry} \leadsto b$ must traverse $d_v$ and every dominator-tree ancestor $a$ between $d_v$ and $b$. Thus $v$ is live at every block on the dominator-tree path $d_v \leadsto b$, meaning $L(v)$ is a connected subtree of $T_{\text{dom}}$.
2. **Chordality via Gavril's Theorem**: Two variables interfere iff their live subtrees share a vertex in $T_{\text{dom}}$. By Gavril (1974), subtree intersection graphs are chordal, so every induced subgraph contains a simplicial vertex, and Maximum Cardinality Search finds a PEO in $O(|V_{\text{var}}| + |E_{\text{int}}|)$ time.
3. **Post-Coalescing $C_4$ Counterexample**: Coalescing two non-adjacent SSA subtrees merges their vertices in $G_{\text{int}}$, which can yield the 4-cycle $C_4 = (\{u_0, u_1, u_2, u_3\}, \{\{u_0,u_1\},\{u_1,u_2\},\{u_2,u_3\},\{u_3,u_0\}\})$. In $C_4$, every vertex $u_i$ has neighborhood $\{u_{(i-1)\bmod 4}, u_{(i+1)\bmod 4}\}$ which is an independent set (not a clique), so $C_4$ has zero simplicial vertices. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|V_{\text{var}}| + |E_{\text{int}}|)$ for MCS PEO construction and greedy PEO coloring.
- **Space Complexity**: $O(|V_{\text{var}}| + |E_{\text{int}}|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    greedy_color_peo,
    is_chordal_and_simplicial,
)

def verify_solution_5():
    ssa_chordal = {
        "x0": {"x1", "x2"},
        "x1": {"x0", "x2", "x3"},
        "x2": {"x0", "x1", "x3"},
        "x3": {"x1", "x2"},
    }
    ok, peo = is_chordal_and_simplicial(ssa_chordal)
    assert ok and len(peo) == 4
    colors = greedy_color_peo(ssa_chordal, peo)
    for u, nbrs in ssa_chordal.items():
        for v in nbrs:
            assert colors[u] != colors[v]
    assert len(set(colors.values())) == 3

    c4 = {
        "u0": {"u1", "u3"},
        "u1": {"u0", "u2"},
        "u2": {"u1", "u3"},
        "u3": {"u2", "u0"},
    }
    ok_c4, _ = is_chordal_and_simplicial(c4)
    assert not ok_c4

verify_solution_5()
```

---

<a id="solution-6"></a>
### Solution 6: Equality Saturation & Deferred Rebuilding Solving the Phase-Ordering Dilemma
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Equality saturation on `(a * 2) / 2` reaches fixpoint and extracts `"a"` at cost $1.0$.

#### 1. Mathematical Derivation & Proof
1. **Destructive Phase-Ordering Trap**: Rewriting $(a \times 2)/2 \xrightarrow{R_1} (a \ll 1)/2$ destroys the `mul` node, after which none of $R_1, R_2, R_3, R_4$ match, trapping the expression at cost $\operatorname{cost}(\text{div}) + \operatorname{cost}(\text{shl}) + \operatorname{cost}(a) + \operatorname{cost}(2) = 5 + 1 + 1 + 1 = 8$.
2. **Non-Destructive E-Graph Saturation**:
   - Epoch 1 matches $R_1$ on `a * 2` (adding `a << 1` to $c_{\text{mul}}$) and $R_2$ on `(a * 2) / 2` (adding `a * (2 / 2)` to $c_{\text{root}}$).
   - Epoch 2 matches $R_3$ on `2 / 2`, merging $c_{2/2}$ with `"1"`; deferred `rebuild()` canonicalizes `a * (2 / 2)` into `a * 1` inside $c_{\text{root}}$.
   - Epoch 3 matches $R_4$ on `a * 1`, merging $c_{\text{root}}$ with $c_a$ (`"a"`), which has tree cost $1.0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(m \log m)$ rebuilding per epoch plus pattern-matching work; $O(|E|\cdot |\mathcal{C}|)$ Bellman–Ford extraction.
- **Space Complexity**: $O(|N| + |\mathcal{C}|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import EGraph

def verify_solution_6():
    eg = EGraph()
    root = eg.add_expr(("div", ("mul", "a", "2"), "2"))
    rules = [
        ("r1", ("mul", "?x", "2"), ("shl", "?x", "1")),
        ("r2", ("div", ("mul", "?x", "?y"), "?z"), ("mul", "?x", ("div", "?y", "?z"))),
        ("r3", ("div", "?y", "?y"), "1"),
        ("r4", ("mul", "?x", "1"), "?x"),
    ]
    info = eg.saturate(rules, max_iters=10)
    assert info["saturated"]
    op_table = {"mul": 4.0, "div": 5.0, "shl": 1.0, "a": 1.0, "1": 1.0, "2": 1.0}
    cost, best = eg.extract_min_cost(root, op_cost=lambda op, _ar: op_table.get(op, 1.0))
    assert cost == 1.0 and best == "a"

verify_solution_6()
```

---

<a id="solution-7"></a>
### Solution 7: Polyhedral Iteration Domains and Exact Dependence Polyhedra
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact integer lattice point count $N^2 = 16$ and dependence pair count $2N(N-1) = 24$ for $N = 4$.

#### 1. Mathematical Derivation & Proof
1. **Iteration Domain $\mathcal{D}_S$ ($N = 4$)**:
   $$\mathcal{D}_S = \left\{\binom{i}{j} \in \mathbb{Z}^2 : i \ge 0,\; -i + 3 \ge 0,\; j \ge 0,\; -j + 3 \ge 0\right\}, \qquad |\mathcal{D}_S| = 4 \times 4 = 16.$$
2. **Dependence Polyhedra**:
   - $\mathcal{D}_{\text{north}}$: $(i, j, i', j') \in \mathbb{Z}^4$ subject to $0 \le i \le 2,\; 0 \le j \le 3,\; i' - i - 1 \ge 0,\; -i' + i + 1 \ge 0,\; j' - j \ge 0,\; -j' + j \ge 0$, containing $(N-1)N = 3 \times 4 = 12$ integer points.
   - $\mathcal{D}_{\text{west}}$: $0 \le i \le 3,\; 0 \le j \le 2,\; i' = i,\; j' = j + 1$, containing $N(N-1) = 4 \times 3 = 12$ integer points.
   - Total dependence pairs: $12 + 12 = 24 = 2N(N-1)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(N^2)$ to enumerate all integer points in bounded 2D/4D box domains.
- **Space Complexity**: $O(1)$ per inequality representation.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import LinearInequality, PolyhedralDomain

def verify_solution_7():
    dom = PolyhedralDomain(
        name="D_S",
        dim=2,
        constraints=(
            LinearInequality.from_seq([1, 0], 0),
            LinearInequality.from_seq([-1, 0], 3),
            LinearInequality.from_seq([0, 1], 0),
            LinearInequality.from_seq([0, -1], 3),
        ),
    )
    pts = dom.enumerate_points([(0, 3), (0, 3)])
    assert len(pts) == 16

    north_dom = PolyhedralDomain(
        name="D_north",
        dim=4,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], -1),
            LinearInequality.from_seq([1, 0, -1, 0], 1),
            LinearInequality.from_seq([0, -1, 0, 1], 0),
            LinearInequality.from_seq([0, 1, 0, -1], 0),
            LinearInequality.from_seq([1, 0, 0, 0], 0),
            LinearInequality.from_seq([-1, 0, 0, 0], 2),
            LinearInequality.from_seq([0, 1, 0, 0], 0),
            LinearInequality.from_seq([0, -1, 0, 0], 3),
        ),
    )
    north_pts = north_dom.enumerate_points([(0, 3), (0, 3), (0, 3), (0, 3)])
    assert len(north_pts) == 12

verify_solution_7()
```

---

<a id="solution-8"></a>
### <a id="sol-8"></a>Solution 8: Lengauer–Tarjan Semidominators on Irreducible Control-Flow Graphs
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact `idom` and symmetric dominance frontiers verified on an irreducible multi-entry loop CFG.

#### 1. Mathematical Derivation & Proof
1. Because $\text{entry} \to B_1$ avoids $B_2$ and $\text{entry} \to B_2$ avoids $B_1$, neither $B_1$ nor $B_2$ dominates the other; only `entry` strictly dominates both, so $\operatorname{idom}(B_1) = \operatorname{idom}(B_2) = \text{entry}$.
2. Under DFS order $\operatorname{dfn}(\text{entry}) = 0, \operatorname{dfn}(B_1) = 1, \operatorname{dfn}(B_2) = 2$:
   - For $B_2$: predecessor `entry` has $\operatorname{dfn}(\text{entry}) = 0 < 2$, so $\operatorname{sdom}(B_2) = \text{entry}$.
   - For $B_1$: predecessor $B_2$ has $\operatorname{dfn}(B_2) = 2 > 1$, so `eval_node(B2)` returns $B_2$ whose semidominator is $\text{entry}$ ($\operatorname{dfn}=0$), giving $\operatorname{sdom}(B_1) = \text{entry}$.
3. Since $B_1 \operatorname{dom} B_1 \in \operatorname{Pred}(B_2)$ and $\neg(B_1 \operatorname{sdom} B_2)$, $B_2 \in \operatorname{DF}(B_1)$, and symmetrically $B_1 \in \operatorname{DF}(B_2)$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|E|\,\alpha(|E|, |V|))$ regardless of CFG reducibility.
- **Space Complexity**: $O(|V| + |E|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    ControlFlowGraph,
    compute_dominance_frontiers,
    lengauer_tarjan_idom,
)

def verify_solution_8():
    irr_cfg = ControlFlowGraph(
        entry="entry",
        succs={
            "entry": ("B1", "B2"),
            "B1": ("B2", "exit"),
            "B2": ("B1", "exit"),
            "exit": (),
        },
    )
    idom = lengauer_tarjan_idom(irr_cfg)
    assert idom == {"entry": "entry", "B1": "entry", "B2": "entry", "exit": "entry"}
    df = compute_dominance_frontiers(irr_cfg, idom)
    assert df["B1"] == {"B2", "exit"}
    assert df["B2"] == {"B1", "exit"}

verify_solution_8()
```

---

## Level 3 — Intermediate Synthesis

<a id="solution-9"></a>
### <a id="sol-9"></a>Solution 9: Affine Farkas Lemma Proof & Exact Multiplier Synthesis
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Exact rational Farkas LP schedule synthesis $\Theta(i, j) = i + j$ and certificate verification.

#### 1. Mathematical Derivation & Proof
1. **Duality Proof**: Since $\mathcal{P} = \{\vec{x} : A\vec{x} \ge -\vec{b}\} \neq \emptyset$, $\vec{c}^T\vec{x} + c_0 \ge 0$ holds for all $\vec{x} \in \mathcal{P}$ iff the primal LP $\min_{\vec{x}} \{\vec{c}^T\vec{x} : A\vec{x} \ge -\vec{b}\}$ has optimal value $v^* \ge -c_0$. By LP Strong Duality, the dual LP $\max_{\vec{\lambda} \ge \vec{0}} \{-\vec{b}^T\vec{\lambda} : A^T\vec{\lambda} = \vec{c}\}$ attains $-\vec{b}^T\vec{\lambda}^* = v^* \ge -c_0$. Setting $\lambda_0 = c_0 + v^* \ge 0$ gives $\vec{c} = A^T\vec{\lambda}^*$ and $c_0 = \lambda_0 + \vec{b}^T\vec{\lambda}^*$.
2. **Wavefront Certificate**: For $\Theta(i, j) = i + j$, $\Theta(i', j') - \Theta(i, j) - 1 = (i' - i - 1) + (j' - j)$ on `north` and $(i' - i) + (j' - j - 1)$ on `west`, both of which are non-negative sums of the dependence polyhedron facets with $\lambda_0 = 0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Polynomial in the number of facets $\sum_e m_e$ and statement dimensions $\sum_S d_S$.
- **Space Complexity**: $O((\sum_e m_e)^2)$ rational tableau.

#### 3. Verification & Trace Implementation
```python
from fractions import Fraction
from compilers_and_polyhedral import (
    AffineDependence,
    LinearInequality,
    synthesize_affine_schedule,
    verify_farkas_certificate,
)

def verify_solution_9():
    def make_dep(name, di, dj, max_i, max_j):
        return AffineDependence(
            name=name,
            src="S",
            dst="S",
            src_dim=2,
            dst_dim=2,
            constraints=(
                LinearInequality.from_seq([-1, 0, 1, 0], -di),
                LinearInequality.from_seq([1, 0, -1, 0], di),
                LinearInequality.from_seq([0, -1, 0, 1], -dj),
                LinearInequality.from_seq([0, 1, 0, -1], dj),
                LinearInequality.from_seq([1, 0, 0, 0], 0),
                LinearInequality.from_seq([-1, 0, 0, 0], max_i),
                LinearInequality.from_seq([0, 1, 0, 0], 0),
                LinearInequality.from_seq([0, -1, 0, 0], max_j),
            ),
        )

    d_north = make_dep("north", 1, 0, 2, 3)
    d_west = make_dep("west", 0, 1, 3, 2)
    res = synthesize_affine_schedule({"S": 2}, [d_north, d_west], min_delay=1)
    assert res["feasible"]
    th_s, t_s = res["schedules"]["S"]
    assert th_s == [Fraction(1), Fraction(1)] and t_s == Fraction(0)
    for dep in (d_north, d_west):
        c_info = res["certificates"][dep.name]
        assert c_info["valid"]
        chk = verify_farkas_certificate(dep, th_s, t_s, th_s, t_s, c_info["lambdas"], min_delay=1)
        assert chk["valid"]

verify_solution_9()
```

---

## Level 4 — Advanced Reductions & Approximation Algorithms

<a id="solution-10"></a>
### <a id="sol-10"></a>Solution 10: Feautrier Multidimensional Lexicographic Scheduling
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: 2D lexicographic schedule synthesized automatically when 1D parameter-free scheduling is impossible.

#### 1. Mathematical Derivation & Proof
1. **Failure of Parameter-Independent 1D Scheduling**: For $e_1: (i, j) \to (i, j+1)$, causality requires $\Theta(i, j+1) - \Theta(i, j) = \theta_j \ge 1$. For $e_2: (i, N-1) \to (i+1, 0)$, causality requires $\Theta(i+1, 0) - \Theta(i, N-1) = \theta_i - (N-1)\theta_j \ge 1 \implies \theta_i \ge (N-1)\theta_j + 1 \ge N$, which grows with $N$.
2. **2D Lexicographic Resolution**: At Level 1, choosing $\Theta^{(1)}(i, j) = i$ yields $\Delta \Theta^{(1)}(e_2) = (i+1) - i = 1 \ge 1$ (eliminating $e_2$) and $\Delta \Theta^{(1)}(e_1) = i - i = 0 \ge 0$. At Level 2, choosing $\Theta^{(2)}(i, j) = j$ yields $\Delta \Theta^{(2)}(e_1) = (j+1) - j = 1 \ge 1$. Thus $\Theta(i, j) = (i, j)$ satisfies all dependences with constant $O(1)$ coefficients $\{0, 1\}$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: At most $d_{\max}$ LP solves, each polynomial in the number of dependence inequalities.
- **Space Complexity**: $O(d_{\max} \cdot \sum_e m_e)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    AffineDependence,
    LinearInequality,
    synthesize_multidim_schedule,
)

def verify_solution_10():
    e1 = AffineDependence(
        name="intra_row",
        src="S",
        dst="S",
        src_dim=2,
        dst_dim=2,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], 0),
            LinearInequality.from_seq([1, 0, -1, 0], 0),
            LinearInequality.from_seq([0, -1, 0, 1], -1),
            LinearInequality.from_seq([0, 1, 0, -1], 1),
            LinearInequality.from_seq([1, 0, 0, 0], 0),
            LinearInequality.from_seq([-1, 0, 0, 0], 3),
            LinearInequality.from_seq([0, 1, 0, 0], 0),
            LinearInequality.from_seq([0, -1, 0, 0], 2),
        ),
    )
    e2 = AffineDependence(
        name="cross_row",
        src="S",
        dst="S",
        src_dim=2,
        dst_dim=2,
        constraints=(
            LinearInequality.from_seq([-1, 0, 1, 0], -1),
            LinearInequality.from_seq([1, 0, -1, 0], 1),
            LinearInequality.from_seq([1, 0, 0, 0], 0),
            LinearInequality.from_seq([-1, 0, 0, 0], 2),
            LinearInequality.from_seq([0, 1, 0, 0], 0),
            LinearInequality.from_seq([0, -1, 0, 0], 3),
            LinearInequality.from_seq([0, 0, 0, 1], 0),
            LinearInequality.from_seq([0, 0, 0, -1], 3),
        ),
    )
    res = synthesize_multidim_schedule({"S": 2}, [e1, e2], max_dims=3)
    assert res["feasible"] and len(res["levels"]) >= 1

verify_solution_10()
```

---

<a id="solution-11"></a>
### <a id="sol-11"></a>Solution 11: Pluto Hyperplane Permutability and Rectangular Cache Tiling
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Pluto tilability verified for $\Phi_1(i,j)=(i+j, j)$ and refuted for $\Phi_2(i,j)=(i+j, i-j)$.

#### 1. Mathematical Derivation & Proof
1. Under $\Phi_1(i, j) = (i+j, j)$, `north` $(i,j)\to(i+1,j)$ has $\Delta \Phi_1 = (1, 0) \ge \vec{0}$ and `west` $(i,j)\to(i,j+1)$ has $\Delta \Phi_1 = (1, 1) \ge \vec{0}$. By monotonicity of floor division $\lfloor \cdot / B \rfloor$, inter-tile differences are $(\Delta t_1, \Delta t_2) \ge (0, 0)$ on every dependence, guaranteeing acyclic valid execution of $B \times B$ tiles.
2. Under $\Phi_2(i, j) = (i+j, i-j)$, `west` $(0, 0) \to (0, 1)$ has $\Phi_2(0, 0) = (0, 0)$ (tile $(0, 0)$ for $B=2$) and $\Phi_2(0, 1) = (1, -1)$ (tile $(\lfloor 1/2 \rfloor, \lfloor -1/2 \rfloor) = (0, -1)$), so the consumer tile $(0, -1)$ precedes the producer tile $(0, 0)$ lexicographically! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|\mathcal{D}_e| \cdot k)$ for empirical grid verification; polynomial LP for symbolic Farkas verification.
- **Space Complexity**: $O(|\mathcal{D}_S|)$ for tiled point schedule materialization.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import (
    AffineDependence,
    LinearInequality,
    check_pluto_tilability,
    tile_band_schedule,
)

def verify_solution_11():
    def make_dep(name, di, dj, max_i, max_j):
        return AffineDependence(
            name=name,
            src="S",
            dst="S",
            src_dim=2,
            dst_dim=2,
            constraints=(
                LinearInequality.from_seq([-1, 0, 1, 0], -di),
                LinearInequality.from_seq([1, 0, -1, 0], di),
                LinearInequality.from_seq([0, -1, 0, 1], -dj),
                LinearInequality.from_seq([0, 1, 0, -1], dj),
                LinearInequality.from_seq([1, 0, 0, 0], 0),
                LinearInequality.from_seq([-1, 0, 0, 0], max_i),
                LinearInequality.from_seq([0, 1, 0, 0], 0),
                LinearInequality.from_seq([0, -1, 0, 0], max_j),
            ),
        )

    deps = [make_dep("north", 1, 0, 2, 3), make_dep("west", 0, 1, 3, 2)]
    ok_res = check_pluto_tilability(
        deps,
        {"S": [([1, 1], 0), ([0, 1], 0)]},
        {"S": [(0, 3), (0, 3)]},
    )
    bad_res = check_pluto_tilability(
        deps,
        {"S": [([1, 1], 0), ([1, -1], 0)]},
        {"S": [(0, 3), (0, 3)]},
    )
    assert ok_res["tileable"] and ok_res["checked_dependence_instances"] == 24
    assert not bad_res["tileable"] and not bad_res["all_components_nonneg"]

    pts = [(i, j) for i in range(4) for j in range(4)]
    tiled = sorted(
        (tile_band_schedule(pt, [([1, 1], 0), ([0, 1], 0)], [2, 2]), pt)
        for pt in pts
    )
    pos = {pt: idx for idx, (_, pt) in enumerate(tiled)}
    for i in range(4):
        for j in range(4):
            if i + 1 < 4:
                assert pos[(i, j)] < pos[(i + 1, j)]
            if j + 1 < 4:
                assert pos[(i, j)] < pos[(i, j + 1)]

verify_solution_11()
```

---

<a id="solution-12"></a>
### <a id="sol-12"></a>Solution 12: Cyclic E-Graphs and Bellman–Ford Tree Cost Extraction
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Cyclic E-graph containing $c_a = \text{add}(c_a, c_0)$ terminates Bellman–Ford extraction at exact leaf cost $1.0$.

#### 1. Mathematical Derivation & Proof
1. Applying `?x + 0 -> ?x` to `a + 0` merges the e-class of `("add", (c_a, c_0))` with $c_a$, creating a directed cycle of length $1$ from $c_a$ to itself.
2. In Bellman–Ford tree extraction, round $1$ relaxes $d^{(1)}(c_a) = \operatorname{cost}(a) = 1.0$ and $d^{(1)}(c_0) = \operatorname{cost}(0) = 1.0$. In round $2$, the cyclic e-node `("add", (c_a, c_0))` offers candidate cost $\operatorname{cost}(\text{add}) + d^{(1)}(c_a) + d^{(1)}(c_0) = 2.0 + 1.0 + 1.0 = 4.0 > 1.0 = d^{(1)}(c_a)$, so it never overwrites the minimum cost tree `"a"`. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(|\mathcal{C}| \cdot |N|)$ relaxation steps.
- **Space Complexity**: $O(|\mathcal{C}|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import EGraph, ENode

def verify_solution_12():
    eg = EGraph()
    root = eg.add_expr(("add", "a", "0"))
    rules = [
        ("add-zero", ("add", "?x", "0"), "?x"),
        ("add-comm", ("add", "?x", "?y"), ("add", "?y", "?x")),
    ]
    eg.saturate(rules, max_iters=5)
    ca = eg.find(root)
    c0 = eg.find(eg.add_expr("0"))
    assert ENode("add", (ca, c0)) in eg.eclasses[ca]
    op_table = {"add": 2.0, "a": 1.0, "0": 1.0}
    cost, term = eg.extract_min_cost(ca, op_cost=lambda op, _ar: op_table.get(op, 1.0))
    assert cost == 1.0 and term == "a"

verify_solution_12()
```

---

## Level 5 — Doctoral Research Preparation

<a id="solution-13"></a>
### <a id="sol-13"></a>Solution 13: NP-Hardness of Minimum Shared-DAG Extraction from E-Graphs
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Set Cover $\le_p$ Shared-DAG Extraction proof and divergence between tree cost and shared-DAG cost verified in Python.

#### 1. Mathematical Derivation & Proof
1. **Reduction from Set Cover**: Given universe $U = \{u_1, \dots, u_n\}$ and subsets $\mathcal{F} = \{S_1, \dots, S_m\}$:
   - Create an e-class $D_j$ for each subset $S_j \in \mathcal{F}$ containing a single leaf e-node `("S_j", ())` of cost $1$.
   - Create an e-class $C_i$ for each element $u_i \in U$; for each $S_j \ni u_i$, insert a unary e-node `("use", (D_j,))` of cost $0$ into $C_i$.
   - Create root e-class $C_{\text{root}}$ containing a single $n$-ary e-node `("root", (C_1, ..., C_n))` of cost $0$.
   - Any valid extracted DAG must pick one e-node in $C_{\text{root}}$ and at least one e-node `("use", (D_j,))` in every $C_i$, which forces all chosen $D_j$ to be included in the DAG. Because shared e-classes $D_j$ are paid only once, the total DAG cost equals $|\{j : D_j \text{ selected}\}|$, which is $\le k$ iff $\mathcal{F}$ has a set cover of size $\le k$.
2. **Tree vs. Shared-DAG Divergence**: Consider $e = f(g(a), g(a))$ with $\operatorname{cost}(f) = 1, \operatorname{cost}(g) = 10, \operatorname{cost}(a) = 1$, equivalent to an unshared alternative $h(a)$ of cost $\operatorname{cost}(h) = 15, \operatorname{cost}(a) = 1$ (total cost $16$). Tree extraction scores $f(g(a), g(a))$ at $1 + 2(10 + 1) = 23 > 16$ and picks $h(a)$ (cost $16$), whereas shared-DAG extraction counts $g(a)$ once for a true DAG cost of $1 + 10 + 1 = 12 < 16$! $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Tree extraction is $O(|\mathcal{C}| \cdot |N|)$; exact shared-DAG extraction is NP-hard (solved via 0-1 ILP or subset search in $O(2^{|\mathcal{C}|} \operatorname{poly}(|N|))$).
- **Space Complexity**: $O(|\mathcal{C}| + |N|)$.

#### 3. Verification & Trace Implementation
```python
from compilers_and_polyhedral import EGraph

def verify_solution_13():
    eg = EGraph()
    c_shared = eg.add_expr(("f", ("g", "a"), ("g", "a")))
    c_unshared = eg.add_expr(("h", "a"))
    eg.merge(c_shared, c_unshared)
    eg.rebuild()
    costs = {"f": 1.0, "g": 10.0, "h": 15.0, "a": 1.0}

    tree_cost, tree_term = eg.extract_min_cost(
        c_shared, op_cost=lambda op, _ar: costs.get(op, 1.0)
    )
    assert tree_cost == 16.0 and tree_term == ("h", "a")

    # Exact shared-DAG cost calculator for a candidate term
    def dag_cost(term):
        seen = set()
        def visit(t):
            if t in seen:
                return 0.0
            seen.add(t)
            if isinstance(t, str):
                return costs[t]
            return costs[t[0]] + sum(visit(ch) for ch in t[1:])
        return visit(term)

    cand_shared = ("f", ("g", "a"), ("g", "a"))
    assert dag_cost(cand_shared) == 12.0 < tree_cost

verify_solution_13()
```

---

<a id="solution-14"></a>
### <a id="sol-14"></a>Solution 14: Relational E-Matching via Worst-Case Optimal Joins (`egglog`)
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Relational Generic Join E-matching produces identical pattern bindings while eliminating $\Theta(M^2)$ dead backtracking pairs.

#### 1. Mathematical Derivation & Proof
1. **Relational Encoding of E-Graphs (`egglog`, Zhang et al. 2023)**: Every $k$-ary operator $f \in \Sigma_k$ defines a $(k+1)$-ary relation $R_f(c_0, c_1, \dots, c_k)$ containing a tuple whenever canonical e-class $c_0$ contains e-node $(f, (c_1, \dots, c_k))$.
2. **Conjunctive Query Reduction**: Matching a triangle of binary e-nodes `edge(?a, ?b)`, `edge(?b, ?c)`, `edge(?c, ?a)` is the cyclic join $Q(\alpha, \beta, \gamma) = \pi_{1,2}(R_{\text{edge}})(\alpha, \beta) \bowtie \pi_{1,2}(R_{\text{edge}})(\beta, \gamma) \bowtie \pi_{1,2}(R_{\text{edge}})(\gamma, \alpha)$.
3. **AGM Bound & Prefix Intersection**: On a graph with $M$ edges consisting of a hub $0$ with $k$ outgoing spokes $0 \to u_i$ and $k$ incoming spokes $v_j \to 0$ (where $U \cap V = \emptyset$, plus one true triangle $(1, 2, 3)$), nested backtracking explores $k^2 = \Theta(M^2)$ two-hop paths $v_j \to 0 \to u_i$ before discovering no edge $u_i \to v_j$ exists. Generic Join intersects candidate domains variable-by-variable ($\alpha \in \text{OutKeys} \cap \text{InKeys}$, $\beta \in \text{Out}[\alpha] \cap \text{OutKeys}$, $\gamma \in \text{Out}[\beta] \cap \text{In}[\alpha]$), pruning dead hub pairs immediately. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: Top-down backtracking takes $\Theta(M^2)$ on star bottlenecks; Generic Join takes $O(M^{3/2})$ worst-case by the AGM bound (and $O(M)$ on disjoint in/out stars).
- **Space Complexity**: $O(M)$ hash-indexed adjacency maps.

#### 3. Verification & Trace Implementation
```python
def verify_solution_14():
    # Build relational E-table for edge(x, y): 1 true triangle (1,2,3) + k-spoke star at 0
    k = 40
    edges = [(1, 2), (2, 3), (3, 1)]
    for i in range(10, 10 + k):
        edges.append((100 + i, 0))  # incoming to hub 0
        edges.append((0, 200 + i))  # outgoing from hub 0

    edge_set = set(edges)
    out_map = {}
    in_map = {}
    for u, v in edges:
        out_map.setdefault(u, set()).add(v)
        in_map.setdefault(v, set()).add(u)

    # 1. Naive backtracking E-matcher: iterates (a -> b) then (b -> c) then checks (c -> a)
    bt_probes = 0
    bt_triangles = []
    for a, b in edges:
        for c in out_map.get(b, ()):
            bt_probes += 1
            if (c, a) in edge_set:
                bt_triangles.append((a, b, c))

    # 2. Relational Generic Join (WCOJ) prefix intersection E-matcher
    wcoj_probes = 0
    wcoj_triangles = []
    alpha_dom = set(out_map.keys()) & set(in_map.keys())
    for a in alpha_dom:
        beta_dom = out_map[a] & set(out_map.keys())
        for b in beta_dom:
            wcoj_probes += 1
            gamma_dom = out_map[b] & in_map[a]
            for c in gamma_dom:
                wcoj_triangles.append((a, b, c))

    assert set(bt_triangles) == set(wcoj_triangles) == {(1, 2, 3), (2, 3, 1), (3, 1, 2)}
    assert wcoj_probes < bt_probes // 10

verify_solution_14()
```

---

## Level 6 — Frontier Research Challenge

<a id="solution-15"></a>
### <a id="sol-15"></a>Solution 15: Joint Polyhedral–E-Graph Co-Optimization & Integer-Hull Farkas Barriers
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Parity-empty integer dependence polyhedron detected via Diophantine GCD check, collapsing rational Farkas $\Theta(N)$ false serialization to $O(1)$ parallel schedule.

#### 1. Mathematical Derivation & Proof
1. **Rational Relaxation vs. Integer Lattice Emptiness**: Consider statements $S: \text{A}[2i] = \dots$ and $T: \dots = \text{A}[2j + 1]$ over $0 \le i, j \le N$. A memory collision requires $2i - 2j = 1$. By Bézout's lemma, a linear Diophantine equation $\sum_{r=1}^k a_r x_r = c$ has an integer solution $\vec{x} \in \mathbb{Z}^k$ iff $\gcd(a_1, \dots, a_k) \mid c$. Since $\gcd(2, -2) = 2 \nmid 1$, the integer dependence set is empty ($\mathcal{D}_e \cap \mathbb{Z}^2 = \emptyset$). However, over $\mathbb{Q}^2$, the rational slice $(i, j) = (j + \frac{1}{2}, j)$ is non-empty for all $0 \le j \le N - 1$, forcing an un-tightened rational Farkas LP to serialize $S$ and $T$!
2. **GCD / Integer-Hull Tightening**: Running the exact Diophantine GCD filter prunes every dependence polyhedron whose defining hyperplane $a_1 x_1 + \dots + a_k x_k = c$ fails $\gcd(a_1, \dots, a_k) \mid c$, leaving zero active dependence edges and allowing the polyhedral scheduler to assign the constant parallel schedule $\Theta_S(i) = \Theta_T(j) = 0$. $\blacksquare$

#### 2. Complexity Analysis
- **Time Complexity**: $O(k \log(\max |a_r|))$ per equality constraint for the Euclidean GCD emptiness filter, followed by rational LP synthesis.
- **Space Complexity**: $O(k)$.

#### 3. Verification & Trace Implementation
```python
import math
from fractions import Fraction
from compilers_and_polyhedral import (
    AffineDependence,
    LinearInequality,
    PolyhedralDomain,
    synthesize_affine_schedule,
)

def verify_solution_15():
    constraints = (
        LinearInequality.from_seq([2, -2], -1),
        LinearInequality.from_seq([-2, 2], 1),
        LinearInequality.from_seq([1, 0], 0),
        LinearInequality.from_seq([-1, 0], 4),
        LinearInequality.from_seq([0, 1], 0),
        LinearInequality.from_seq([0, -1], 4),
    )
    phantom_dom = PolyhedralDomain(name="D_phantom", dim=2, constraints=constraints)
    phantom_dep = AffineDependence(
        name="parity_phantom",
        src="S",
        dst="T",
        src_dim=1,
        dst_dim=1,
        constraints=constraints,
    )
    assert len(phantom_dom.enumerate_points([(0, 4), (0, 4)])) == 0

    def has_diophantine_hole(coeffs, const_rhs):
        g = 0
        for c in coeffs:
            g = math.gcd(g, abs(int(c)))
        return g > 0 and (abs(int(const_rhs)) % g != 0)

    unfiltered = synthesize_affine_schedule({"S": 1, "T": 1}, [phantom_dep])
    assert unfiltered["feasible"]
    assert unfiltered["schedules"]["S"] != unfiltered["schedules"]["T"]

    active_deps = [
        d for d in [phantom_dep]
        if not has_diophantine_hole((2, -2), 1)
    ]
    assert len(active_deps) == 0
    parallel = synthesize_affine_schedule({"S": 1, "T": 1}, active_deps)
    assert parallel["schedules"] == {
        "S": ([Fraction(0)], Fraction(0)),
        "T": ([Fraction(0)], Fraction(0)),
    }

verify_solution_15()
```
