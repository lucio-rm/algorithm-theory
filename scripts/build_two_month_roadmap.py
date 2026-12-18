#!/usr/bin/env python3
"""
build_two_month_roadmap.py
Deterministic generator for the canonical Eight-Week (56-Day) Two-Month Master Study Roadmap.

Reads:
  - data/study-path.json (153 canonical curriculum nodes & typed DAG)
  - data/references.json (357 verified bibliographic works)

Generates:
  - data/two-month-roadmap.json (machine-readable canonical roadmap embedded into View B)
  - docs/two-month-master-roadmap.md (human-readable printable study companion)

Design guarantees:
  - Covers 100% of all 153 canonical nodes in strict topological order (day(prereq) <= day(node)).
  - Provides 4 explicit realistic workload scenarios (3h, 4h [Recommended Default], 5h, 6h/day),
    summing cleanly across all 56 days to 168h, 224h, 280h, and 336h net focused study hours.
  - Every file path, slide deck, exercise set, hint file (where separate), solution file, Python
    module, and literature reference ID is verified against disk and data/references.json.
  - Zero vague placeholders; explicit honest breadth-vs-depth targets (never claiming doctoral
    mastery of all 27 specializations in 8 weeks).
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SP_PATH = ROOT / "data" / "study-path.json"
REF_PATH = ROOT / "data" / "references.json"
OUT_JSON = ROOT / "data" / "two-month-roadmap.json"
OUT_MD = ROOT / "docs" / "two-month-master-roadmap.md"


def load_data():
    sp = json.loads(SP_PATH.read_text(encoding="utf-8"))
    refs = json.loads(REF_PATH.read_text(encoding="utf-8"))
    node_map = {n["id"]: n for n in sp["nodes"]}
    ref_map = {r["id"]: r for r in refs}
    return sp, node_map, refs, ref_map


def expand_hub_and_subs(hub_ids: list[str], node_map: dict) -> list[str]:
    out = []
    for hid in hub_ids:
        out.append(hid)
        for sb in node_map[hid].get("subBranches", []):
            out.append(sb)
    return out


def format_plain_math(text: str) -> str:
    """Convert raw curly-brace ^{...} / _{...} in imported bibliography strings into clean readable Unicode/parentheses."""
    s = str(text or "")
    s = s.replace("m^{1+o(1)}", "m¹⁺ᵒ⁽¹⁾")
    s = s.replace("sqrt{n}", "√n")
    # Iteratively replace nested ^{...} and _{...} with ^(...) and _(...)
    for _ in range(4):
        ns = re.sub(r"\^\{([^{}]+)\}", r"^(\1)", s)
        ns = re.sub(r"_\{([^{}]+)\}", r"_(\1)", ns)
        if ns == s:
            break
        s = ns
    return s


def match_references_for_nodes(node_ids: list[str], node_map: dict, refs: list[dict]) -> list[dict]:
    """Deterministically link 2–4 verified references from data/references.json to each day."""
    keywords: set[str] = set()
    repo_prefixes: set[str] = set()
    stages: set[str] = set()
    for nid in node_ids:
        n = node_map[nid]
        stages.add(n["stage"])
        res = n.get("resources", {})
        for k in ("readme", "theory"):
            p = res.get(k, "")
            if p:
                parts = p.split("/")
                if len(parts) >= 2:
                    repo_prefixes.add("/".join(parts[:2]))
                if len(parts) >= 3 and parts[1] == "branches":
                    repo_prefixes.add("/".join(parts[:3]))
        for tok in re.findall(r"[A-Za-z][A-Za-z0-9\-]{3,}", n["title"] + " " + " ".join(n.get("recommendedReadings", []))):
            low = tok.lower()
            if low not in {
                "with", "from", "that", "this", "into", "over", "under", "theory",
                "algorithms", "algorithm", "models", "model", "level", "stage",
                "core", "advanced", "modern", "foundations", "introduction", "chapter",
                "chapters", "edition", "branch", "sub-branch", "beyond", "connected",
            }:
                keywords.add(low)

    scored = []
    for r in refs:
        score = 0
        rl = r.get("repo_link") or ""
        if any(rl.startswith(pref) for pref in repo_prefixes):
            score += 50
        blob = " ".join(
            [
                r.get("title", ""),
                " ".join(r.get("authors", [])),
                r.get("area", ""),
                r.get("paradigm", ""),
                r.get("summary", ""),
            ]
        ).lower()
        hits = sum(1 for kw in keywords if kw in blob)
        score += min(hits * 4, 24)
        if r.get("stage") in stages:
            score += 6
        if r.get("type") in ("book", "textbook", "paper", "journal", "conference"):
            score += 2
        if score > 0:
            scored.append((score, r["year"] if isinstance(r.get("year"), int) else 2000, r["id"], r))

    scored.sort(key=lambda t: (-t[0], -t[1], t[2]))
    chosen = []
    seen = set()
    for _, _, rid, r in scored:
        if rid in seen:
            continue
        seen.add(rid)
        essential = len(chosen) < 2
        chosen.append(
            {
                "refId": rid,
                "title": format_plain_math(r["title"]),
                "authors": ", ".join(r.get("authors", [])),
                "year": r.get("year"),
                "venue": r.get("venue") or "Published Source",
                "url": r.get("url") or (f"https://doi.org/{r['doi']}" if r.get("doi") else ""),
                "doi": r.get("doi"),
                "priority": "essential" if essential else "supplementary",
                "whyIncluded": format_plain_math((r.get("whyItMatters") or r.get("summary") or "Canonical primary source in repository bibliography.")[:220]),
            }
        )
        if len(chosen) >= 3:
            break

    # Fallback to CLRS / Kleinberg-Tardos if ever empty (never expected)
    if not chosen and refs:
        r = refs[0]
        chosen.append(
            {
                "refId": r["id"],
                "title": r["title"],
                "authors": ", ".join(r.get("authors", [])),
                "year": r.get("year"),
                "venue": r.get("venue") or "Published Source",
                "url": r.get("url") or "",
                "doi": r.get("doi"),
                "priority": "essential",
                "whyIncluded": "Foundational canonical reference from repository bibliography.",
            }
        )
    return chosen


def scenario_hours(day_type: str) -> dict[str, dict[str, float]]:
    """Return exact activity breakdowns summing identically to 3.0, 4.0, 5.0, and 6.0 hours."""
    if day_type == "study":
        return {
            "3h": {"total": 3.0, "reading": 0.6, "lecture": 0.6, "exercises": 0.7, "implementation": 0.6, "review": 0.3, "assessment": 0.0, "buffer": 0.2},
            "4h": {"total": 4.0, "reading": 0.9, "lecture": 0.7, "exercises": 1.0, "implementation": 0.8, "review": 0.4, "assessment": 0.0, "buffer": 0.2},
            "5h": {"total": 5.0, "reading": 1.1, "lecture": 0.8, "exercises": 1.3, "implementation": 1.0, "review": 0.5, "assessment": 0.0, "buffer": 0.3},
            "6h": {"total": 6.0, "reading": 1.3, "lecture": 0.9, "exercises": 1.6, "implementation": 1.3, "review": 0.6, "assessment": 0.0, "buffer": 0.3},
        }
    if day_type == "review-buffer":
        return {
            "3h": {"total": 3.0, "reading": 0.2, "lecture": 0.2, "exercises": 0.6, "implementation": 0.7, "review": 0.8, "assessment": 0.0, "buffer": 0.5},
            "4h": {"total": 4.0, "reading": 0.3, "lecture": 0.3, "exercises": 0.8, "implementation": 1.0, "review": 1.0, "assessment": 0.0, "buffer": 0.6},
            "5h": {"total": 5.0, "reading": 0.4, "lecture": 0.3, "exercises": 1.1, "implementation": 1.3, "review": 1.2, "assessment": 0.0, "buffer": 0.7},
            "6h": {"total": 6.0, "reading": 0.5, "lecture": 0.4, "exercises": 1.3, "implementation": 1.6, "review": 1.4, "assessment": 0.0, "buffer": 0.8},
        }
    if day_type == "weekly-assessment":
        return {
            "3h": {"total": 3.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.5, "implementation": 0.5, "review": 0.5, "assessment": 1.2, "buffer": 0.3},
            "4h": {"total": 4.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.7, "implementation": 0.7, "review": 0.6, "assessment": 1.6, "buffer": 0.4},
            "5h": {"total": 5.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.9, "implementation": 0.9, "review": 0.8, "assessment": 2.0, "buffer": 0.4},
            "6h": {"total": 6.0, "reading": 0.0, "lecture": 0.0, "exercises": 1.1, "implementation": 1.1, "review": 0.9, "assessment": 2.4, "buffer": 0.5},
        }
    # final-assessment
    return {
        "3h": {"total": 3.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.3, "implementation": 0.5, "review": 0.4, "assessment": 1.6, "buffer": 0.2},
        "4h": {"total": 4.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.4, "implementation": 0.7, "review": 0.5, "assessment": 2.1, "buffer": 0.3},
        "5h": {"total": 5.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.5, "implementation": 0.9, "review": 0.6, "assessment": 2.6, "buffer": 0.4},
        "6h": {"total": 6.0, "reading": 0.0, "lecture": 0.0, "exercises": 0.6, "implementation": 1.1, "review": 0.7, "assessment": 3.1, "buffer": 0.5},
    }


def build_day_specs(node_map: dict) -> list[dict]:
    """Define the 56-day schedule covering all 153 canonical nodes in strict topological order."""
    ex = lambda hubs: expand_hub_and_subs(hubs, node_map)

    return [
        # ---------------- WEEK 1: Pre-TDA Roots & First Core Paradigms ----------------
        {
            "day": 1, "week": 1, "dayType": "study", "tier": "mandatory-core",
            "title": "Axiomatic Proof Techniques, Asymptotics, Recurrences & Discrete Probability",
            "nodeIds": ["00-math"],
            "depthTarget": "Deep foundational mastery (Level 0–1): loop invariants, strong induction, Master/Akra-Bazzi recurrences, potential-function amortization, and Markov/Chebyshev bounds.",
            "exerciseSelection": "Exercises 1, 3, 5, 8 (induction, Master/Akra-Bazzi recurrences, potential amortization)",
            "proofFocus": "Reconstruct the Master Theorem three-case recursion-tree derivation and dynamic-array potential Phi(n, m) = 2n - m proof from memory.",
            "reviewActivity": "Flash-recall exact formal definitions of O, Omega, Theta, o, omega without consulting notes.",
            "deliverable": "Written recurrence proofs and passing execution of math_and_recurrences.py self-tests.",
            "masteryCriteria": "Solve 3/4 assigned exercises without looking at solutions.md and state all hypotheses of the Master and Akra-Bazzi theorems.",
            "remediationIfFailed": "Re-work Exercises 1–4 in 00-prerequisites/mathematical-foundations/exercises/problems.md during Day 6 catch-up buffer before advancing past Week 1.",
        },
        {
            "day": 2, "week": 1, "dayType": "study", "tier": "mandatory-core",
            "title": "Core Data Structures: Open-Addressing Hashing, AVL Trees, Heaps & Union-Find",
            "nodeIds": ["00-ds"],
            "depthTarget": "Deep foundational mastery (Level 0–1): prove AVL O(log n) height, Floyd O(n) heapify, tombstone deletion invariants, and Disjoint-Set Union with path compression.",
            "exerciseSelection": "Exercises 1, 4, 7, 10 (tombstone hashing, AVL rotations, Floyd O(n) proof, Union-Find rank invariants)",
            "proofFocus": "Prove bottom-up Floyd Heapify runs in Θ(n) via ∑_(h=0..⌊log₂ n⌋) ⌈n / 2^(h+1)⌉ · h ≤ 2n and prove AVL Fibonacci height bound.",
            "reviewActivity": "10-minute spaced recall of Day 1 Master Theorem cases and amortized potential invariant.",
            "deliverable": "Verified AVL rotation traces, Floyd heapify proof, and passing run of data_structures.py.",
            "masteryCriteria": "Implement or trace LL/RR/LR/RL rotations and pass all assertions in data_structures.py.",
            "remediationIfFailed": "Re-read 00-prerequisites/data-structures/theory/fundamentals.md sections on AVL & Union-Find and trace 2 small insertions by hand.",
        },
        {
            "day": 3, "week": 1, "dayType": "study", "tier": "mandatory-core",
            "title": "Graph Traversals, SCCs, Shortest Paths, MSTs & Sorting Lower Bounds",
            "nodeIds": ["00-graphs", "00-sorting"],
            "depthTarget": "Deep foundational mastery (Level 0–1): BFS/DFS edge classification, Tarjan SCC, Dijkstra vs. Bellman-Ford counterexamples, Kruskal/Prim cut property, and Omega(n log n) comparison sorting lower bound.",
            "exerciseSelection": "Graph Foundations Exercises 1, 4, 8; Elementary Algorithms Exercises 1, 5, 9",
            "proofFocus": "Prove the Cut Property for MSTs, the DFS parenthesis theorem, and the decision-tree Stirling lower bound log2(n!) = Omega(n log n).",
            "reviewActivity": "Spaced recall of Day 2 Union-Find path compression and heap decrease-key complexity.",
            "deliverable": "4-vertex negative-edge counterexample breaking Dijkstra, Tarjan SCC trace, and passing graph_algorithms.py + sorting_and_searching.py.",
            "masteryCriteria": "Correctly classify all 4 DFS edge types, prove why counting/radix sort bypasses Omega(n log n), and verify both Python modules.",
            "remediationIfFailed": "Re-trace BFS shortest-path invariant and DFS lowlink calculation using slides/prerequisites/00c-graph-foundations.html.",
        },
        {
            "day": 4, "week": 1, "dayType": "study", "tier": "mandatory-core",
            "title": "Stage 00 Diagnostic Gate & Divide and Conquer (FFT, Karatsuba, Median-of-Medians)",
            "nodeIds": ["00-diag", "01-dyc"],
            "depthTarget": "Deep foundational mastery (Level 1–2): pass Stage 00 readiness diagnostic and master recursive splitting, Karatsuba, Cooley-Tukey FFT roots of unity, and linear-time BFPRT selection.",
            "exerciseSelection": "Diagnostic Problems 1, 3, 5; Divide & Conquer Exercises 1, 4, 8, 12",
            "proofFocus": "Derive the T(n) <= T(ceil(n/5)) + T(7n/10 + 6) + O(n) = O(n) linear selection bound and FFT butterfly root-of-unity cancellation lemma.",
            "reviewActivity": "Spaced recall of Day 3 MST Cut Property and Dijkstra priority-queue bound.",
            "deliverable": "Completed diagnostic checkpoint + executed divide_and_conquer.py verification suite.",
            "masteryCriteria": "Score >= 80% on Stage 00 diagnostic problems and derive FFT O(n log n) and Karatsuba O(n^(log₂ 3)) recurrences cleanly.",
            "remediationIfFailed": "Pause Stage 01 progression during Day 6 buffer to reinforce any failed Stage 00 diagnostic item (non-skippable trunk prerequisite).",
        },
        {
            "day": 5, "week": 1, "dayType": "study", "tier": "mandatory-core",
            "title": "Greedy Algorithms, Exchange Arguments, Huffman Coding & Interval Scheduling",
            "nodeIds": ["01-greedy"],
            "depthTarget": "Deep foundational mastery (Level 1–2): greedy-choice property, stays-ahead and exchange proofs, Huffman prefix optimality, and explicit counterexamples where greedy fails (0/1 Knapsack, non-canonical coin change).",
            "exerciseSelection": "Greedy Exercises 1, 4, 7, 11 (interval scheduling, earliest-deadline lateness, Huffman tree, counterexample construction)",
            "proofFocus": "Complete the formal exchange proof that earliest-finish-time interval scheduling is optimal and that two least-frequent symbols can be deepest siblings in an optimal prefix code.",
            "reviewActivity": "Spaced recall of Day 4 BFPRT 3/10-7/10 median bound and FFT convolution workflow.",
            "deliverable": "Two written exchange proofs, one greedy-failure counterexample, and verified greedy_algorithms.py run.",
            "masteryCriteria": "Distinguish valid exchange arguments from flawed local-optima claims and verify greedy_algorithms.py tests.",
            "remediationIfFailed": "Re-study slides/core-tda/02-greedy-algorithms.html exchange-argument template and re-attempt Greedy Exercises 4 and 7.",
        },
        {
            "day": 6, "week": 1, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 1 Spaced-Repetition Review, Closed-Book Proofs & Catch-Up Buffer",
            "nodeIds": [],
            "reviewNodes": ["00-math", "00-ds", "00-graphs", "00-sorting", "00-diag", "01-dyc", "01-greedy"],
            "depthTarget": "Consolidation & practical synthesis: lock in Stage 00 + Divide & Conquer + Greedy via recall-without-notes and Python verification drills before Week 2.",
            "exerciseSelection": "Interleaved review: 1 problem each from 00-math (Ex 2), 00-graphs (Ex 6), 01-dyc (Ex 6), 01-greedy (Ex 9)",
            "proofFocus": "Closed-book reconstruction of AVL height, MST Cut Property, BFPRT linear recurrence, and Greedy interval-scheduling exchange argument.",
            "reviewActivity": "Spaced-repetition synthesis of Days 1–5 plus re-running Stage 00 + divide_and_conquer.py + greedy_algorithms.py verification checks.",
            "deliverable": "Closed-book proof sheet + verified Week 1 Python module runs across Stage 00, D&C, and Greedy.",
            "masteryCriteria": "Zero unresolved Week 1 prerequisite gaps and clean closed-book derivations of recurrences, AVL height, MST cut property, and exchange proofs.",
            "remediationIfFailed": "Use buffer hours to complete any unattempted mandatory-core exercises from Days 1–5 before Day 7 assessment.",
        },
        {
            "day": 7, "week": 1, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 1 Readiness Gate Assessment (Stage 00 + Divide & Conquer + Greedy)",
            "nodeIds": [],
            "reviewNodes": ["00-math", "00-ds", "00-graphs", "00-sorting", "00-diag", "01-dyc", "01-greedy"],
            "depthTarget": "Timed self-assessment gate validating Stage 00 fluency and first two Core TDA paradigms before entering DP, LP, and Flows.",
            "exerciseSelection": "Timed 90-minute set: 00-diag (Ex 4), 01-dyc (Ex 10), 01-greedy (Ex 12)",
            "proofFocus": "Write one complete proof of correctness (exchange argument) and one complete recurrence derivation under timed conditions.",
            "reviewActivity": "Grade answers strictly against solutions.md and log every missed step into needs-review.",
            "deliverable": "Graded Week 1 diagnostic scorecard with readiness decision (Proceed to Week 2 vs. Revisit).",
            "masteryCriteria": ">= 75% accuracy on timed proofs/complexity bounds and 100% passing unit tests for Stage 00 + D&C + Greedy.",
            "remediationIfFailed": "Mark weak Week 1 nodes as 'needs-review' in View B and allocate 45 minutes on Day 13 buffer before moving into Stage 02.",
        },

        # ---------------- WEEK 2: Core TDA Spine Completion ----------------
        {
            "day": 8, "week": 2, "dayType": "study", "tier": "mandatory-core",
            "title": "Backtracking, Branch-and-Bound & Dynamic Programming (Bellman, Knuth, Bitmask)",
            "nodeIds": ["01-bt", "01-dp"],
            "depthTarget": "Deep foundational mastery (Level 1–2): state-space pruning/bounding functions, optimal substructure vs. overlapping subproblems, DAG topological DP evaluation, and Knuth quadrangle inequality.",
            "exerciseSelection": "Backtracking Exercises 1, 5, 9; Dynamic Programming Exercises 1, 5, 9, 13",
            "proofFocus": "Prove optimal substructure for Edit Distance and verify Knuth's Quadrangle Inequality + monotonicity conditions for O(n^2) optimal BST.",
            "reviewActivity": "10-minute spaced recall of Greedy vs. DP distinction on 0/1 Knapsack and weighted interval scheduling.",
            "deliverable": "Written DP recurrences with base cases/evaluation order and passing backtracking.py + dynamic_programming.py.",
            "masteryCriteria": "Formulate state, transition, base cases, and space-compression cleanly for 3 DP problems and prune a Branch-and-Bound tree accurately.",
            "remediationIfFailed": "Re-study slides/core-tda/04-dynamic-programming.html and work DP Exercises 2–4 before starting LP duality.",
        },
        {
            "day": 9, "week": 2, "dayType": "study", "tier": "mandatory-core",
            "title": "Linear Programming, Two-Phase Simplex, Farkas Lemma & Strong Duality",
            "nodeIds": ["01-lp"],
            "depthTarget": "Deep foundational mastery (Level 1–2): standard form, Phase 1 feasibility with sign-corrected auxiliary matrix, Weak/Strong Duality, Complementary Slackness, and Ellipsoid vs. Simplex complexity.",
            "exerciseSelection": "Linear Programming Exercises 1, 4, 7, 11 (dual formulation, tableau pivot, complementary slackness, Klee-Minty awareness)",
            "proofFocus": "Prove Weak Duality (c^T x <= b^T y) directly from Ax <= b, A^T y >= c, x, y >= 0, and verify Complementary Slackness optimality certification.",
            "reviewActivity": "Spaced recall of Day 8 DP state-space DAG structure and Knuth optimization conditions.",
            "deliverable": "Hand-worked primal-dual conversion + complementary slackness check + passing simplex_and_duality.py run.",
            "masteryCriteria": "Convert arbitrary LPs to duals without sign errors and certify an optimal solution using complementary slackness.",
            "remediationIfFailed": "Review 01-core-tda/linear-programming/theory/fundamentals.md Section on Phase 1 & Duality and re-do LP Exercises 1 & 4.",
        },
        {
            "day": 10, "week": 2, "dayType": "study", "tier": "mandatory-core",
            "title": "Network Flows, Max-Flow Min-Cut, Edmonds-Karp, Dinic & Bipartite Matching",
            "nodeIds": ["01-flows"],
            "depthTarget": "Deep foundational mastery (Level 1–2): residual networks, Ford-Fulkerson Max-Flow Min-Cut theorem, Edmonds-Karp O(V E^2), Dinic O(V^2 E) / O(E sqrt(V)) unit networks, and Konig/Hall reductions.",
            "exerciseSelection": "Network Flows Exercises 1, 4, 8, 12 (augmenting paths, min-cut extraction, circulation with demands, project selection)",
            "proofFocus": "Prove the Max-Flow Min-Cut equivalence via reachability from s in the final residual graph G_f and prove non-decreasing BFS level distance in Edmonds-Karp.",
            "reviewActivity": "Spaced recall of Day 9 Strong Duality and how Max-Flow / Min-Cut is a primal-dual LP pair.",
            "deliverable": "Complete Max-Flow Min-Cut proof, one circulation reduction, and passing network_flows.py run.",
            "masteryCriteria": "Extract a minimum s-t cut from a residual graph and prove why unit-capacity Dinic runs in O(E sqrt(V)).",
            "remediationIfFailed": "Trace the Dinic level graph and blocking flow example in slides/core-tda/06-network-flows.html.",
        },
        {
            "day": 11, "week": 2, "dayType": "study", "tier": "mandatory-core",
            "title": "Reductions, Cook-Levin, Karp's 21 NP-Complete Problems & PSPACE/coNP",
            "nodeIds": ["01-np"],
            "depthTarget": "Deep foundational mastery (Level 1–2): polynomial-time Karp reductions (correct direction!), verifier characterization of NP, 3-SAT -> Clique/IS/VC/Subset-Sum/Hamiltonian-Cycle chains, and weak vs. strong NP-hardness.",
            "exerciseSelection": "NP-Completeness Exercises 1, 4, 8, 12 (certificate design, reduction direction, 3-SAT gadgets, pseudo-polynomial distinction)",
            "proofFocus": "Write both forward (yes -> yes) and backward (no -> no / contrapositive) correctness directions for 3-SAT <=_p Independent Set <=_p Vertex Cover.",
            "reviewActivity": "Spaced recall of Day 10 Max-Flow Min-Cut residual reachability and polynomial-time bipartite matching.",
            "deliverable": "Two complete two-direction Karp reductions and passing reductions_and_2sat.py verification.",
            "masteryCriteria": "Never invert reduction direction; prove both membership in NP and polynomial-time reduction correctness.",
            "remediationIfFailed": "Review slides/core-tda/07-reductions-and-complexity.html reduction checklist and redo Exercises 4 and 8.",
        },
        {
            "day": 12, "week": 2, "dayType": "study", "tier": "mandatory-core",
            "title": "Approximation Algorithms (LP Rounding, Primal-Dual, FPTAS) & Randomized Concentration",
            "nodeIds": ["01-approx", "01-rand"],
            "depthTarget": "Deep foundational mastery (Level 1–2): 2-approx Vertex Cover, ln n Set Cover, Metric TSP Christofides, Knapsack FPTAS, Las Vegas vs. Monte Carlo, Karger min-cut, and Chernoff/Hoeffding concentration.",
            "exerciseSelection": "Approximation Exercises 1, 5, 10; Randomized Algorithms Exercises 1, 5, 10",
            "proofFocus": "Prove 2-approximation via LP rounding for Weighted Vertex Cover and prove Karger's contraction succeeds with probability >= 2/(n(n-1)).",
            "reviewActivity": "Spaced recall of Day 11 NP-completeness and why hardness of approximation arises from gap-preserving reductions.",
            "deliverable": "LP-rounding & Chernoff tail proofs + passing approximation_algorithms.py and randomized_algorithms.py runs.",
            "masteryCriteria": "Distinguish PTAS vs. FPTAS, Las Vegas vs. Monte Carlo, and apply multiplicative Chernoff bounds accurately.",
            "remediationIfFailed": "Re-work slides/core-tda/08-approximation-algorithms.html and slides/core-tda/09-randomized-algorithms.html worked examples.",
        },
        {
            "day": 13, "week": 2, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 2 Cumulative Core TDA Review, Paradigm Triage & Catch-Up Buffer",
            "nodeIds": [],
            "reviewNodes": ["01-bt", "01-dp", "01-lp", "01-flows", "01-np", "01-approx", "01-rand"],
            "depthTarget": "Consolidation & practical synthesis: integrate Backtracking, DP, LP Duality, Network Flows, NP-Completeness, Approximation, and Randomized Concentration before Stage 02.",
            "exerciseSelection": "Interleaved review: 01-dp (Ex 7), 01-lp (Ex 6), 01-flows (Ex 7), 01-np (Ex 6), 01-rand (Ex 7)",
            "proofFocus": "Closed-book reconstruction of Strong Duality intuition, Max-Flow Min-Cut, LP-rounding 2-approximation, and a 3-SAT Karp reduction.",
            "reviewActivity": "Spaced-repetition synthesis of all 9 Core TDA paradigms + audit of Stage 01 Python modules via tests/test_all_algorithms.py.",
            "deliverable": "Core TDA paradigm comparison table + verified execution of Stage 01 Python modules.",
            "masteryCriteria": "Given an unseen optimization problem, justify whether Greedy, DP, Flows, LP, FPTAS, or NP-hardness applies.",
            "remediationIfFailed": "Dedicate Day 13 buffer to closing any remaining gaps in LP duality, flows, or NP reduction direction.",
        },
        {
            "day": 14, "week": 2, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 2 Core TDA Mastery Gate Assessment (All 9 Stage 01 Paradigms)",
            "nodeIds": [],
            "reviewNodes": ["01-dyc", "01-greedy", "01-bt", "01-dp", "01-lp", "01-flows", "01-np", "01-approx", "01-rand"],
            "depthTarget": "Comprehensive Stage 01 Core TDA checkpoint before unlocking Stage 02 Advanced TDA bridges.",
            "exerciseSelection": "Timed 100-minute exam: 01-dp (Ex 11), 01-flows (Ex 11), 01-np (Ex 10), 01-approx (Ex 9), 01-rand (Ex 9)",
            "proofFocus": "Complete one timed NP-completeness proof and one timed approximation ratio or randomized success-probability proof.",
            "reviewActivity": "Cross-check against solutions.md; run python3 -B -m unittest tests/test_all_algorithms.py.",
            "deliverable": "Scored Stage 01 Core TDA exam report + updated View B topic statuses.",
            "masteryCriteria": ">= 75% across all 5 timed problems and all 9 Core TDA Python modules verified.",
            "remediationIfFailed": "Flag weak paradigms 'needs-review' and revisit their fundamentals.md before relying on them in Stage 02 (e.g., LP before SDP/Cutting Planes).",
        },

        # ---------------- WEEK 3: Advanced TDA Bridges (All 11 Stage 02 Nodes) ----------------
        {
            "day": 15, "week": 3, "dayType": "study", "tier": "mandatory-core",
            "title": "Matroids, Submodular Optimization & Parameterized Complexity (FPT & Treewidth)",
            "nodeIds": ["02-matroids", "02-fpt"],
            "depthTarget": "Solid working mastery (Level 3): matroid exchange/Rado-Edmonds theorem, matroid intersection, (1 - 1/e) greedy submodular maximization, kernelization (Buss/Crown), bounded search trees, and treewidth DP.",
            "exerciseSelection": "Matroids Exercises 1, 4, 8; Parameterized Algorithms Exercises 1, 4, 8",
            "proofFocus": "Prove the Nemhauser-Wolsey-Fisher (1 - 1/e) bound for monotone submodular maximization under cardinality constraint and the Buss kernel for k-Vertex Cover.",
            "reviewActivity": "10-minute spaced recall connecting Greedy (Day 5) -> Matroids and Backtracking/NP (Days 8, 11) -> FPT.",
            "deliverable": "Written (1 - 1/e) telescoping proof, treewidth DP transition, and passing submodular_and_matroids.py + 02-advanced-tda/parameterized-algorithms-and-treewidth/algorithm.py.",
            "masteryCriteria": "Identify matroid vs. non-matroid independence systems and distinguish FPT vs. XP vs. W[1]-hard complexity.",
            "remediationIfFailed": "Re-study slides/advanced-tda/01-advanced-algorithmic-paradigms.html and slides/advanced-tda/02-spectral-graph-theory-and-submodular-optimization.html.",
        },
        {
            "day": 16, "week": 3, "dayType": "study", "tier": "mandatory-core",
            "title": "Semidefinite Programming, Sum-of-Squares & Cutting Planes / Lift-and-Project",
            "nodeIds": ["02-sdp-sos", "02-cutting-planes"],
            "depthTarget": "Solid working mastery (Level 3): Goemans-Williamson 0.878 MAX-CUT SDP rounding, SoS pseudo-expectations, Gomory-Chvatal cuts, Sherali-Adams / Lovasz-Schrijver hierarchies, and integrality gaps.",
            "exerciseSelection": "SDP/SoS Exercises 1, 4, 8; Cutting Planes Exercises 1, 4, 8",
            "proofFocus": "Derive the Goemans-Williamson hyperplane rounding probability arccos(v_i . v_j) / pi >= 0.87856 * (1 - v_i . v_j)/2 and Gomory cut validity.",
            "reviewActivity": "Spaced recall of Day 9 LP Duality and how SDP generalizes nonnegative orthant R_+^n to PSD cone S_+^n.",
            "deliverable": "GW rounding derivation, 1 Chvatal-Gomory cut calculation, and passing 02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py + 02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/algorithm.py runs.",
            "masteryCriteria": "Explain integrality gaps cleanly and trace one cutting-plane separation round.",
            "remediationIfFailed": "Re-read 02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md and 02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md worked examples.",
        },
        {
            "day": 17, "week": 3, "dayType": "study", "tier": "mandatory-core",
            "title": "Electrical & Almost-Linear-Time Flows (IPM) & Online / Learning-Augmented Algorithms",
            "nodeIds": ["02-flows-ipm", "02-online"],
            "depthTarget": "Solid working mastery (Level 3): graph Laplacians L = B^T W B, electrical flows, IPM path-following paradigm (FOCS 2022 m¹⁺ᵒ⁽¹⁾ overview), competitive analysis (ski rental, paging, Yao's minimax), and consistency/robustness with ML predictions.",
            "exerciseSelection": "Dynamic/Almost-Linear Flows Exercises 1, 4, 8; Online Algorithms Exercises 1, 4, 8",
            "proofFocus": "Prove Thomson's Principle (electrical flows minimize energy) and the 2-competitive / (e/(e-1))-randomized competitive ratio for Ski Rental.",
            "reviewActivity": "Spaced recall of Day 10 Dinic augmenting paths vs. continuous interior-point flow updates.",
            "deliverable": "Laplacian electrical flow check + Ski Rental competitive proof + passing 02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py & 02-advanced-tda/online-and-learning-augmented-algorithms/algorithm.py.",
            "masteryCriteria": "Formulate Laplacian L = B^T W B accurately and compute consistency/robustness tradeoffs for predicted ski rental.",
            "remediationIfFailed": "Inspect slides/advanced-tda/07-dynamic-and-nearly-linear-flows.html and slides/advanced-tda/08-online-and-learning-augmented-algorithms.html.",
        },
        {
            "day": 18, "week": 3, "dayType": "study", "tier": "mandatory-core",
            "title": "Dynamic Graphs, Streaming Linear Sketches & Sublinear Property Testing",
            "nodeIds": ["02-dynamic-graphs", "02-streaming", "02-sublinear"],
            "depthTarget": "Structured depth (Level 3): Euler Tour Trees / Link-Cut intuition, cell-probe lower bounds, Morris/AMS/Count-Min/Flajolet-Martin streaming sketches, and BLR linearity / graph property testing.",
            "exerciseSelection": "Dynamic Graphs Ex 1, 4; Streaming Ex 1, 4, 7; Sublinear Ex 1, 4",
            "proofFocus": "Prove AMS F_2 unbiasedness and variance bound via 4-wise independent hash families, and Count-Min error <= eps * ||x||_1 with probability >= 1 - delta.",
            "reviewActivity": "Spaced recall of Day 12 Markov/Chebyshev/Chernoff concentration used inside streaming/sublinear proofs.",
            "deliverable": "AMS variance derivation + passing runs of dynamic_connectivity.py, streaming_sketches.py, and 02-advanced-tda/sublinear-algorithms-and-property-testing/algorithm.py.",
            "masteryCriteria": "Explain why 4-wise independence suffices for AMS F_2 and distinguish one-sided vs. two-sided error property testers.",
            "remediationIfFailed": "Re-work Count-Min and AMS exercises on Day 20 buffer before advancing into Multiverse branches.",
        },
        {
            "day": 19, "week": 3, "dayType": "study", "tier": "mandatory-core",
            "title": "Metric Embeddings (Bourgain, JL, FRT) & Fine-Grained Complexity (SETH, 3SUM, APSP)",
            "nodeIds": ["02-embeddings", "02-fine-grained"],
            "depthTarget": "Solid working mastery (Level 3): Johnson-Lindenstrauss O(ε⁻² log n) dimension reduction, Bourgain O(log n) L_1 embedding, FRT probabilistic trees, and fine-grained reductions from OV/SETH, 3SUM, and APSP.",
            "exerciseSelection": "Metric Embeddings Exercises 1, 4, 8; Fine-Grained Complexity Exercises 1, 4, 8",
            "proofFocus": "Trace the Johnson-Lindenstrauss Gaussian concentration lemma and the SETH -> Orthogonal Vectors -> Edit Distance conditional n²⁻ᵒ⁽¹⁾ lower bound chain.",
            "reviewActivity": "Spaced recall of Day 11 NP-completeness vs. polynomial-time fine-grained reductions.",
            "deliverable": "JL distortion check + OV reduction diagram + passing 02-advanced-tda/metric-embeddings-bourgain-and-frt/algorithm.py and 02-advanced-tda/fine-grained-complexity/algorithm.py runs.",
            "masteryCriteria": "Explain why a truly subquadratic Edit Distance algorithm would refute SETH via Orthogonal Vectors.",
            "remediationIfFailed": "Re-read slides/advanced-tda/04-metric-embeddings-and-dimension-reduction.html and slides/core-tda/07b-space-complexity-and-fine-grained.html.",
        },
        {
            "day": 20, "week": 3, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 3 Cumulative Trunk Synthesis (All 25 Common Trunk Nodes) & Catch-Up Buffer",
            "nodeIds": [],
            "reviewNodes": ["02-matroids", "02-fpt", "02-sdp-sos", "02-cutting-planes", "02-flows-ipm", "02-online", "02-dynamic-graphs", "02-streaming", "02-sublinear", "02-embeddings", "02-fine-grained"],
            "depthTarget": "Common Trunk consolidation (25/25 trunk nodes across Stages 00–02) preparing prerequisites for Core Capstones 01–03 (Weeks 4–6) and the Stage 03 Multiverse.",
            "exerciseSelection": "Interleaved Stage 02 review: Matroids (Ex 6), SDP (Ex 5), Streaming (Ex 6), Fine-Grained (Ex 6)",
            "proofFocus": "Closed-book synthesis comparing LP vs. SDP vs. SoS relaxations and NP-hardness vs. SETH/APSP/3SUM hardness.",
            "reviewActivity": "Audit all 11 Stage 02 Python modules via python3 -B -m unittest tests/test_all_algorithms.py and review the 7 divergence gates into Stage 03.",
            "deliverable": "Completed 25-node Common Foundational Trunk summary sheet + verified Stage 02 Python suite.",
            "masteryCriteria": "All 11 Stage 02 bridges verified and all 7 genuine divergence gates from Stages 00–02 clearly mapped.",
            "remediationIfFailed": "Use Day 20 buffer to patch any Stage 02 bridge marked 'needs-review' before entering Stage 03 Multiverse and Capstones 01–03.",
        },
        {
            "day": 21, "week": 3, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 3 Advanced TDA Gate Assessment (Common Foundational Trunk 25/25 Readiness)",
            "nodeIds": [],
            "reviewNodes": ["02-matroids", "02-fpt", "02-sdp-sos", "02-cutting-planes", "02-flows-ipm", "02-online", "02-dynamic-graphs", "02-streaming", "02-sublinear", "02-embeddings", "02-fine-grained"],
            "depthTarget": "End-of-Trunk verification gate confirming readiness to branch across all 27 Stage 03 specialized disciplines.",
            "exerciseSelection": "Timed 100-minute exam: Matroids (Ex 9), FPT (Ex 9), Flows-IPM (Ex 7), Embeddings (Ex 7), Fine-Grained (Ex 9)",
            "proofFocus": "Timed reconstruction of one sublinear/streaming tail bound and one fine-grained or SDP approximation argument.",
            "reviewActivity": "Check all 5 solutions against solutions.md and update View B progress states across all 25 trunk nodes.",
            "deliverable": "Graded Week 3 Trunk Gate report confirming readiness for Stage 03 Multiverse.",
            "masteryCriteria": ">= 75% on timed problems; all 25 trunk nodes at least 'studied' and core paradigms 'practiced' or 'assessed'.",
            "remediationIfFailed": "Switch View B Catch-Up Filter to 'Core + Recommended Depth' in Week 4 while revisiting weak Stage 02 topics.",
        },

        # ---------------- WEEK 4: Multiverse Wave I (Branches 01-07) ----------------
        {
            "day": 22, "week": 4, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 01: Economics & Market Design (Walrasian, Fisher/Eisenberg-Gale, Fair Division & Contracts)",
            "nodeIds": ex(["03-econ"]),
            "depthTarget": "Breadth-first multiverse mastery (10-point package): Arrow-Debreu / Fisher convex programming, EF1/EFX envy-free allocation, Arrow/Gibbard-Satterthwaite impossibility, and linear contracts.",
            "exerciseSelection": "Branch 01 Exercises 1, 4, 8 (Eisenberg-Gale KKT conditions, round-robin EF1 proof, contract principal-agent optimization)",
            "proofFocus": "Verify KKT market-clearing conditions of the Eisenberg-Gale convex program for linear Fisher markets.",
            "reviewActivity": "10-minute recall linking LP Duality (Day 9) & Matroids (Day 15) to Walrasian prices.",
            "deliverable": "Worked Fisher market example + verified market_design.py self-tests.",
            "masteryCriteria": "Explain EF1 vs. EFX, derive Fisher equilibrium prices on a 2x2 instance, and run market_design.py.",
            "remediationIfFailed": "Review slides/beyond-tda/01-economics-and-market-design.html and re-solve Exercises 1 & 4 on Day 27 buffer.",
        },
        {
            "day": 23, "week": 4, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 02: Algorithmic Game Theory (Nash, PPAD, Price of Anarchy & Myerson/VCG Auctions)",
            "nodeIds": ex(["03-agt"]),
            "depthTarget": "Breadth-first multiverse mastery (10-point package): Nash/correlated equilibria, PPAD-completeness intuition, Roughgarden-Tardos 4/3 routing PoA, VCG truthfulness, and Myerson virtual valuations.",
            "exerciseSelection": "Branch 02 Exercises 1, 4, 8, 11 (Braess paradox & 4/3 PoA, VCG payment calculation, Myerson reserve price)",
            "proofFocus": "Prove VCG dominant-strategy incentive compatibility (DSIC) and Roughgarden's smoothness inequality for affine congestion games (PoA <= 4/3).",
            "reviewActivity": "Spaced recall connecting Day 22 market clearing with Day 23 strategic incentives.",
            "deliverable": "VCG DSIC proof + Braess paradox example + verified game_theory_algorithms.py run.",
            "masteryCriteria": "Compute VCG payments on a 3-bidder instance and prove why second-price / VCG is truthful.",
            "remediationIfFailed": "Re-study slides/beyond-tda/02-algorithmic-game-theory.html and Branch 02 hints.md.",
        },
        {
            "day": 24, "week": 4, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 03 (Distributed Consensus: FLP, Paxos/Raft, PBFT) & Branch 04 (Quantum Computation: QFT, Shor, QEC, QMA)",
            "nodeIds": ex(["03-distrib", "03-quantum"]),
            "depthTarget": "Breadth-first multiverse mastery: FLP asynchronous impossibility, 3f+1 Byzantine quorum intersection, Lamport clocks; QFT/Grover/Shor circuits, stabilizer QEC codes, and Local Hamiltonian QMA.",
            "exerciseSelection": "Branch 03 Exercises 1, 4, 8; Branch 04 Exercises 1, 4, 8",
            "proofFocus": "Prove Byzantine quorum intersection (n >= 3f + 1 guarantees an honest node in every two quorums of size n - f) and Grover amplitude rotation angle theta.",
            "reviewActivity": "Spaced recall linking Stage 00/01 Graphs & Flows to Branch 03 FLP/PBFT (forward-linking to Capstone 03 on Day 41) and FFT (Day 4) to QFT.",
            "deliverable": "3f+1 quorum proof + 2-qubit QFT/Grover trace + verified distributed_consensus.py & quantum_computation.py.",
            "masteryCriteria": "State exact FLP impossibility hypotheses and distinguish BQP, QMA, and classical randomized classes.",
            "remediationIfFailed": "Revisit slides/beyond-tda/03-distributed-systems-and-consensus.html and 04-quantum-computation-and-information.html.",
        },
        {
            "day": 25, "week": 4, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 05 (Continuous Optimization & Manifolds) & Branch 06 (Formal Verification, SAT/SMT & Program Logics)",
            "nodeIds": ex(["03-opt", "03-verif"]),
            "depthTarget": "Breadth-first multiverse mastery: Nesterov acceleration, Frank-Wolfe, Sinkhorn entropic optimal transport, Riemannian retraction; CDCL clause learning, Nelson-Oppen SMT, abstract interpretation, and Hoare/Separation logic.",
            "exerciseSelection": "Branch 05 Exercises 1, 4, 7; Branch 06 Exercises 1, 4, 7",
            "proofFocus": "Derive O(1/T) gradient descent smoothness bound for L-smooth convex functions and trace one CDCL 1-UIP conflict clause derivation.",
            "reviewActivity": "Spaced recall linking Backtracking/DPLL (Day 8) -> CDCL/SMT and LP/SDP (Days 9, 16) -> Mirror/Nesterov methods.",
            "deliverable": "1-UIP CDCL trace + Sinkhorn/GD verification in continuous_optimization_and_info_geometry.py & formal_verification.py.",
            "masteryCriteria": "Explain why CDCL learns asserting clauses and contrast L-smooth vs. mu-strongly convex convergence rates.",
            "remediationIfFailed": "Inspect slides/beyond-tda/05-continuous-optimization-and-manifolds.html and 06-formal-verification-and-program-logics.html.",
        },
        {
            "day": 26, "week": 4, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 07: Algebra, Computational Number Theory, Lattices (LLL) & Post-Quantum Cryptography",
            "nodeIds": ex(["03-algebra"]),
            "depthTarget": "Breadth-first multiverse mastery (10-point package): Miller-Rabin/AKS primality, modular FFT/NTT, LLL lattice basis reduction, LWE/ML-KEM foundations, and zero-knowledge/FHE overview.",
            "exerciseSelection": "Branch 07 Exercises 1, 4, 8, 11 (Miller-Rabin Carmichael witness, LLL Lovasz condition, LWE decision-search intuition)",
            "proofFocus": "Prove the LLL first-vector approximation bound ‖b₁‖ ≤ 2^((n−1)/2) λ₁(L) from size-reduction and the Lovasz condition.",
            "reviewActivity": "Spaced recall linking FFT (Day 4) & Shor factoring (Day 24) to post-quantum lattice cryptography.",
            "deliverable": "LLL Lovasz bound derivation + passing algebra_and_cryptography.py self-tests.",
            "masteryCriteria": "Trace a 2D Gauss/LLL lattice reduction step and explain why Shor breaks RSA/ECC but not known LWE lattices.",
            "remediationIfFailed": "Re-study slides/beyond-tda/07-algebra-number-theory-and-cryptography.html and Branch 07 hints.md.",
        },
        {
            "day": 27, "week": 4, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 4 Wave I Review, Catch-Up Buffer & Capstone 01 (Stream Telemetry — 6h)",
            "nodeIds": [],
            "reviewNodes": ["03-econ", "03-agt", "03-distrib", "03-quantum", "03-opt", "03-verif", "03-algebra"],
            "projectPath": "workspace/projects/01-stream-telemetry/README.md",
            "projectPython": "workspace/projects/01-stream-telemetry/stream_telemetry.py",
            "depthTarget": "Retention & synthesis across Branches 01–07 + execute Capstone 01 (Part 1 of the 20h Two-Month Core Capstone Subset, after prerequisites 00-ds, 01-rand, and 02-streaming).",
            "exerciseSelection": "Interleaved review: 1 problem each from Branches 01 (Ex 3), 02 (Ex 5), 03 (Ex 5), 04 (Ex 5), 07 (Ex 5)",
            "proofFocus": "Closed-book comparison of 4 impossibility/lower-bound theorems (Arrow, FLP, Grover Ω(√N), LLL) plus Count-Min & HyperLogLog error guarantees.",
            "reviewActivity": "Recall-without-notes 10-point mastery check for Branches 01–07 + execute & benchmark workspace/projects/01-stream-telemetry/stream_telemetry.py.",
            "deliverable": "Wave I comparative matrix + passing Capstone 01 (test_stream_telemetry.py) verification run.",
            "masteryCriteria": "Capstone 01 passes 100% of tests (HyperLogLog, Count-Min Sketch, Top-K Heap) and all 7 Wave I branch hubs are at least 'studied'.",
            "remediationIfFailed": "Use Catch-Up mode to complete Capstone 01 and Mandatory-Core branches (03, 04, 07) first, deferring supplementary depth to Weeks 9–24.",
        },
        {
            "day": 28, "week": 4, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 4 Readiness Gate Assessment (Multiverse Wave I: Branches 01–07)",
            "nodeIds": [],
            "reviewNodes": ["03-econ", "03-agt", "03-distrib", "03-quantum", "03-opt", "03-verif", "03-algebra"],
            "depthTarget": "Verify breadth-first competence across Branches 01–07 before advancing to Wave II.",
            "exerciseSelection": "Timed 90-minute set: 03-agt (Ex 6), 03-distrib (Ex 6), 03-quantum (Ex 6), 03-verif (Ex 5), 03-algebra (Ex 6)",
            "proofFocus": "Write 1 complete timed proof (VCG truthfulness, 3f+1 quorum intersection, or LLL bound).",
            "reviewActivity": "Grade against each branch's solutions.md and verify Wave I checkpoints chk-03-econ .. chk-03-algebra in View B.",
            "deliverable": "Week 4 graded scorecard and updated View B progress meters.",
            "masteryCriteria": ">= 75% on timed set and ability to explain one nontrivial worked example per branch (01–07).",
            "remediationIfFailed": "Mark weak Wave I branches 'needs-review' and schedule 30-minute refreshers during Day 34 buffer.",
        },

        # ---------------- WEEK 5: Multiverse Wave II (Branches 08-14) ----------------
        {
            "day": 29, "week": 5, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 08 (Information Theory & Coding) & Branch 09 (Computational Geometry & TDA)",
            "nodeIds": ex(["03-info", "03-geom"]),
            "depthTarget": "Breadth-first multiverse mastery: Shannon entropy/KL divergence, Kraft-McMillan, channel capacity, LDPC/Polar codes; convex hull/Voronoi/Delaunay, sweepline intersections, and persistent homology.",
            "exerciseSelection": "Branch 08 Exercises 1, 4, 8; Branch 09 Exercises 1, 4, 8",
            "proofFocus": "Prove Gibbs' inequality D_KL(P || Q) >= 0 via Jensen's inequality and prove the empty-circle Delaunay duality property.",
            "reviewActivity": "Spaced recall linking Huffman (Day 5) -> Shannon Source Coding and D&C/Embeddings (Days 4, 19) -> Computational Geometry.",
            "deliverable": "KL non-negativity proof + Voronoi/Delaunay trace + passing information_and_coding.py & geometry_and_tda.py.",
            "masteryCriteria": "Compute Shannon entropy & BSC capacity and trace Bentley-Ottmann / persistence pairing on a small complex.",
            "remediationIfFailed": "Review slides/beyond-tda/08-information-theory-and-coding.html and 09-computational-geometry-and-tda.html.",
        },
        {
            "day": 30, "week": 5, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 10 (Proof Complexity, IP=PSPACE, PCP & SNARKs) & Branch 11 (Statistical Physics, MCMC & Random Graphs)",
            "nodeIds": ex(["03-log", "03-phys"]),
            "depthTarget": "Breadth-first multiverse mastery: Resolution width-size tradeoffs (Ben-Sasson-Wigderson), Sum-Check / IP=PSPACE, PCP theorem, SNARK soundness; Gibbs/Ising partition functions, Glauber mixing/conductance, and Erdos-Renyi phase transitions.",
            "exerciseSelection": "Branch 10 Exercises 1, 4, 8; Branch 11 Exercises 1, 4, 8",
            "proofFocus": "Trace one round of the Lund-Fortnow-Karloff-Nisan Sum-Check protocol and verify detailed balance pi(x)P(x,y) = pi(y)P(y,x) for Metropolis-Hastings.",
            "reviewActivity": "Spaced recall linking NP verifiers (Day 11) -> IP/PCP and Chernoff bounds (Day 12) -> G(n,p) giant component threshold.",
            "deliverable": "Sum-Check trace + Metropolis detailed-balance proof + verified proof_complexity_and_ip.py & statistical_physics_and_random_structures.py.",
            "masteryCriteria": "Explain why PCP implies hardness of MAX-3SAT approximation and how Cheeger conductance governs MCMC mixing.",
            "remediationIfFailed": "Revisit slides/beyond-tda/10-proof-complexity-and-verifiable-computation.html and 11-statistical-physics-and-random-structures.html.",
        },
        {
            "day": 31, "week": 5, "dayType": "study", "tier": "optional-advanced",
            "title": "Branch 12: Evolutionary Computation, Swarm Intelligence & Drift Theory",
            "nodeIds": ex(["03-evolutionary"]),
            "depthTarget": "Breadth-first multiverse mastery: (1+1)-EA on OneMax/LeadingOnes/Jump_k, CMA-ES covariance adaptation, ACO pheromone updates, and additive/multiplicative drift theorems.",
            "exerciseSelection": "Branch 12 Exercises 1, 4, 8 (coupon-collector OneMax O(n log n), multiplicative drift bound, Jump_k escaping trap)",
            "proofFocus": "Apply the Multiplicative Drift Theorem to prove E[T] = O(n log n) for (1+1)-EA on OneMax.",
            "reviewActivity": "Spaced recall comparing randomized local search (Branch 12) vs. Metropolis MCMC (Day 30).",
            "deliverable": "Multiplicative drift proof + passing evolutionary_algorithms.py run.",
            "masteryCriteria": "Derive expected hitting time on OneMax and contrast runtime on Jump_k vs. standard local optima.",
            "remediationIfFailed": "Review slides/beyond-tda/12-evolutionary-and-nature-inspired-search.html and Branch 12 hints.md.",
        },
        {
            "day": 32, "week": 5, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 13: Cognitive Science, Reinforcement Learning Theory & Multi-Agent Dynamics",
            "nodeIds": ex(["03-cogsci"]),
            "depthTarget": "Breadth-first multiverse mastery: Bellman contraction in MDPs, Value/Policy Iteration, Q-learning/TD convergence, Hopfield energy Lyapunov functions, and No-Regret / Multiplicative Weights dynamics.",
            "exerciseSelection": "Branch 13 Exercises 1, 4, 8 (Bellman gamma-contraction proof, Hopfield energy descent, Hedge regret bound)",
            "proofFocus": "Prove the Bellman optimality operator T* is a gamma-contraction in L_infinity norm via |max_a f(a) - max_a g(a)| <= max_a |f(a) - g(a)|.",
            "reviewActivity": "Spaced recall linking DP (Day 8) & Online Algorithms (Day 17) to MDPs and Hedge no-regret learning.",
            "deliverable": "Bellman contraction proof + verified cognitive_and_rl.py self-tests.",
            "masteryCriteria": "Prove Bellman contraction and explain why no-regret play converges to Coarse Correlated Equilibria.",
            "remediationIfFailed": "Inspect slides/beyond-tda/13-cognitive-science-and-reinforcement-learning.html and Branch 13 hints.md.",
        },
        {
            "day": 33, "week": 5, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 14: Computability Theory, Rice's Theorem, Turing Degrees & Godel Incompleteness",
            "nodeIds": ex(["03-computability"]),
            "depthTarget": "Breadth-first multiverse mastery: Turing machines, diagonalization & Halting undecidability, Rice's theorem, Post's correspondence/arithmetical hierarchy, and Godel First/Second Incompleteness.",
            "exerciseSelection": "Branch 14 Exercises 1, 4, 8, 11 (diagonalization, Rice's theorem applicability vs. non-semantic properties, Kleene recursion theorem)",
            "proofFocus": "Prove Rice's Theorem for every non-trivial semantic property of recursively enumerable languages via reduction from A_TM.",
            "reviewActivity": "Spaced recall separating undecidability (Branch 14) from NP-hardness (Day 11) and proof length (Day 30).",
            "deliverable": "Complete Rice's Theorem proof + counterexample showing syntactic property where Rice does not apply + computability_and_logic.py run.",
            "masteryCriteria": "Distinguish decidable, recognizable (r.e.), co-r.e., and arithmetical hierarchy levels cleanly.",
            "remediationIfFailed": "Re-study slides/beyond-tda/14-computability-theory-and-mathematical-logic.html and Branch 14 hints.md.",
        },
        {
            "day": 34, "week": 5, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 5 Wave II Review, Catch-Up Buffer & Capstone 02 (Dispatch Pacing — 6h)",
            "nodeIds": [],
            "reviewNodes": ["03-info", "03-geom", "03-log", "03-phys", "03-evolutionary", "03-cogsci", "03-computability"],
            "projectPath": "workspace/projects/02-dispatch-pacing/README.md",
            "projectPython": "workspace/projects/02-dispatch-pacing/dispatch_pacing.py",
            "depthTarget": "Consolidate Branches 08–14 + execute Capstone 02 (Part 2 of the 20h Two-Month Core Capstone Subset, after prerequisites 01-flows, 01-lp, and 02-online).",
            "exerciseSelection": "Interleaved review: 03-info (Ex 5), 03-geom (Ex 5), 03-log (Ex 5), 03-cogsci (Ex 5), 03-computability (Ex 5)",
            "proofFocus": "Closed-book reconstruction of Gibbs' inequality, Bellman contraction, Rice's Theorem, and Mehta dual-pacing competitive intuition.",
            "reviewActivity": "Execute Capstone 02 (workspace/projects/02-dispatch-pacing/dispatch_pacing.py) + verify all 7 Wave II Python engines.",
            "deliverable": "Wave II synthesis table + passing Capstone 02 (test_dispatch_pacing.py) benchmark and test suite.",
            "masteryCriteria": "Capstone 02 passes 100% of Hungarian & dual-pacing tests and all mandatory Wave II topics are practiced.",
            "remediationIfFailed": "Prioritize Capstone 02 and Mandatory-Core branches (08, 09, 14) in Catch-Up mode and defer optional Branch 12 deep dives to post-8-week plan.",
        },
        {
            "day": 35, "week": 5, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 5 Readiness Gate Assessment (Multiverse Wave II: Branches 08–14)",
            "nodeIds": [],
            "reviewNodes": ["03-info", "03-geom", "03-log", "03-phys", "03-evolutionary", "03-cogsci", "03-computability"],
            "depthTarget": "Validate breadth-first mastery of Branches 08–14 before Wave III.",
            "exerciseSelection": "Timed 90-minute set: 03-info (Ex 6), 03-geom (Ex 6), 03-log (Ex 6), 03-phys (Ex 6), 03-computability (Ex 6)",
            "proofFocus": "Timed proof of either Rice's Theorem or Gibbs' inequality + Sum-Check soundness error bound.",
            "reviewActivity": "Grade against solutions.md and check Wave II checkpoints chk-03-info .. chk-03-computability.",
            "deliverable": "Graded Week 5 report + updated View B progress meters.",
            "masteryCriteria": ">= 75% on timed set and ability to contrast computability, proof complexity, and information limits.",
            "remediationIfFailed": "Mark weak Wave II branches 'needs-review' and schedule targeted 30-minute review during Day 41 buffer.",
        },

        # ---------------- WEEK 6: Multiverse Wave III (Branches 15-21) ----------------
        {
            "day": 36, "week": 6, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 15 (Randomized Numerical Linear Algebra) & Branch 16 (Database Theory & WCOJ)",
            "nodeIds": ex(["03-rnla", "03-dbtheory"]),
            "depthTarget": "Breadth-first multiverse mastery: Oblivious Subspace Embeddings (CountSketch/SRHT), Hutchinson trace estimation, spectral sparsification; AGM bound, Yannakakis acyclic joins, and Generic Join (WCOJ).",
            "exerciseSelection": "Branch 15 Exercises 1, 4, 8; Branch 16 Exercises 1, 4, 8",
            "proofFocus": "Prove the AGM fractional edge-cover upper bound for triangle queries (|Q| ≤ N^(3/2)) and subspace-embedding distortion for least-squares regression.",
            "reviewActivity": "Spaced recall linking JL Embeddings (Day 19) -> RandNLA and Backtracking/Treewidth (Days 8, 15) -> Yannakakis/WCOJ.",
            "deliverable": "AGM triangle proof + passing randomized_linear_algebra.py & worst_case_optimal_joins.py self-tests.",
            "masteryCriteria": "Explain why pairwise join plans blow up to O(N^2) on triangles while WCOJ matches O(N^(3/2)).",
            "remediationIfFailed": "Re-study slides/beyond-tda/15-randomized-numerical-linear-algebra.html and 16-database-theory-and-worst-case-optimal-joins.html.",
        },
        {
            "day": 37, "week": 6, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 17 (Algorithmic Robotics & Motion Planning) & Branch 18 (Computational Biology & Genomics)",
            "nodeIds": ex(["03-robotics", "03-compbio"]),
            "depthTarget": "Breadth-first multiverse mastery: configuration spaces, Minkowski sums, PRM/RRT* asymptotic optimality, LQR; Needleman-Wunsch/Smith-Waterman alignment, Baum-Welch HMM, and de Bruijn Eulerian genome assembly.",
            "exerciseSelection": "Branch 17 Exercises 1, 4, 7; Branch 18 Exercises 1, 4, 7",
            "proofFocus": "Prove RRT Voronoi bias intuition & Minkowski sum obstacle expansion, and prove why Eulerian trails on k-mer de Bruijn graphs bypass Hamiltonian NP-hardness.",
            "reviewActivity": "Spaced recall linking Computational Geometry (Day 29) -> Robotics and DP/Graphs (Days 3, 8) -> Genomics.",
            "deliverable": "De Bruijn assembly trace + C-space Minkowski example + verified robotics_motion_planning.py & computational_biology.py.",
            "masteryCriteria": "Trace affine-gap sequence alignment and explain probabilistic completeness of PRM/RRT.",
            "remediationIfFailed": "Review slides/beyond-tda/17-algorithmic-robotics-and-motion-planning.html and 18-computational-biology-and-genomics.html.",
        },
        {
            "day": 38, "week": 6, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 19: Operations Research, Branch-and-Price, Column Generation & Scheduling",
            "nodeIds": ex(["03-or"]),
            "depthTarget": "Breadth-first multiverse mastery: Dantzig-Wolfe decomposition, column generation pricing subproblems (cutting stock), Benders decomposition, stochastic/robust optimization, and Graham scheduling bounds.",
            "exerciseSelection": "Branch 19 Exercises 1, 4, 8 (reduced-cost pricing oracle, cutting-stock column generation, list scheduling 2 - 1/m)",
            "proofFocus": "Prove Graham's (2 - 1/m)-approximation ratio for list scheduling on m identical machines and derive the column-generation pricing optimality condition.",
            "reviewActivity": "Spaced recall linking LP Duality (Day 9) & Cutting Planes (Day 16) to Dantzig-Wolfe / Branch-and-Price.",
            "deliverable": "Column-generation pricing derivation + passing combinatorial_optimization.py self-tests.",
            "masteryCriteria": "Formulate a master/pricing decomposition for Cutting Stock and prove Graham's (2 - 1/m) bound.",
            "remediationIfFailed": "Revisit slides/beyond-tda/19-operations-research-and-combinatorial-optimization.html and Branch 19 hints.md.",
        },
        {
            "day": 39, "week": 6, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 20: Compilers, SSA Dominance Frontiers, E-Graphs & Polyhedral Loop Optimization",
            "nodeIds": ex(["03-compilers"]),
            "depthTarget": "Breadth-first multiverse mastery: Lengauer-Tarjan dominator trees, Cytron SSA phi-placement, Chaitin-Briggs graph-coloring register allocation, equality saturation (e-graphs + Union-Find), and polyhedral affine scheduling.",
            "exerciseSelection": "Branch 20 Exercises 1, 4, 8 (dominance frontier phi-nodes, Kempe interference coloring, e-graph congruence closure)",
            "proofFocus": "Prove correctness of Chaitin's simplify rule (degree < K vertices are always K-colorable) and trace congruence closure in an e-graph.",
            "reviewActivity": "Spaced recall linking DFS/Graphs (Day 3), Union-Find (Day 2), and ILP (Day 9) to SSA, e-graphs, and polyhedral compilation.",
            "deliverable": "SSA dominance-frontier table + e-graph rewrite trace + passing compilers_and_polyhedral.py self-tests.",
            "masteryCriteria": "Compute dominance frontiers on a 6-block CFG and explain how e-graphs avoid phase-ordering traps.",
            "remediationIfFailed": "Inspect slides/beyond-tda/20-compilers-and-polyhedral-optimization.html and Branch 20 hints.md.",
        },
        {
            "day": 40, "week": 6, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 21: Information Retrieval, BM25, LSH, HNSW & DiskANN Vector Search",
            "nodeIds": ex(["03-ir"]),
            "depthTarget": "Breadth-first multiverse mastery: inverted-index WAND pruning, BM25 probabilistic scoring, Indyk-Motwani Locality-Sensitive Hashing (rho exponent), HNSW navigable small-world layers, and Vamana/DiskANN product quantization.",
            "exerciseSelection": "Branch 21 Exercises 1, 4, 8 (BM25 saturation curve, LSH amplification (1 - (1-p^k)^L), HNSW greedy routing)",
            "proofFocus": "Derive the LSH S-curve threshold and prove sublinear O(n^rho) query complexity for (r, cr, p_1, p_2)-sensitive hash families with rho = ln(1/p_1)/ln(1/p_2).",
            "reviewActivity": "Spaced recall linking Hashing (Day 2) & Metric Embeddings (Day 19) to LSH and HNSW graph indexing.",
            "deliverable": "LSH rho derivation + passing ir_and_vector_search.py self-tests.",
            "masteryCriteria": "Tune (k, L) LSH parameters for target recall and explain HNSW vs. DiskANN memory-I/O tradeoffs.",
            "remediationIfFailed": "Review slides/beyond-tda/21-information-retrieval-and-vector-search.html and Branch 21 hints.md.",
        },
        {
            "day": 41, "week": 6, "dayType": "review-buffer", "tier": "recommended-depth",
            "title": "Week 6 Wave III Review, Buffer & Capstone 03 (Distributed Consensus — 20h Core Subset Complete)",
            "nodeIds": [],
            "reviewNodes": ["03-rnla", "03-dbtheory", "03-robotics", "03-compbio", "03-or", "03-compilers", "03-ir"],
            "projectPath": "workspace/projects/03-distributed-consensus/README.md",
            "projectPython": "workspace/projects/03-distributed-consensus/consensus_engine.py",
            "depthTarget": "Consolidate Systems Wave III (Branches 15–21) + complete Capstone 03 (finishing the 20h Two-Month Core Capstone Subset: Projects 01–03, after prerequisite 03-distrib on Day 24).",
            "exerciseSelection": "Interleaved review: 03-rnla (Ex 5), 03-dbtheory (Ex 5), 03-or (Ex 5), 03-compilers (Ex 5), 03-ir (Ex 5)",
            "proofFocus": "Closed-book reconstruction of AGM triangle bound, Chaitin K-coloring simplify step, LSH rho exponent, and Raft quorum safety invariants.",
            "reviewActivity": "Run python3 -B workspace/projects/test_all_projects.py (certifying Projects 01–03) and run all 7 Wave III Python engines.",
            "deliverable": "Wave III architectural synthesis table + passing Capstone 03 (test_consensus_engine.py) verification run.",
            "masteryCriteria": "Projects 01–03 all verified (20h Core Capstone Subset complete) and all Mandatory-Core Wave III branches (15, 16, 21) practiced.",
            "remediationIfFailed": "In 3h/day Catch-Up mode, finish Branches 15, 16, 21 first and schedule Capstone 03 into Week 9 bridge per docs/projects-catalog.md.",
        },
        {
            "day": 42, "week": 6, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 6 Readiness Gate Assessment (Multiverse Wave III: Branches 15–21)",
            "nodeIds": [],
            "reviewNodes": ["03-rnla", "03-dbtheory", "03-robotics", "03-compbio", "03-or", "03-compilers", "03-ir"],
            "depthTarget": "Validate Wave III mastery before completing the final 6 branches and 9 monographs in Week 7.",
            "exerciseSelection": "Timed 90-minute set: 03-rnla (Ex 6), 03-dbtheory (Ex 6), 03-or (Ex 6), 03-compilers (Ex 6), 03-ir (Ex 6)",
            "proofFocus": "Write 1 complete timed proof (AGM bound, Graham (2-1/m), or LSH sublinear exponent).",
            "reviewActivity": "Grade against solutions.md and verify Wave III checkpoints chk-03-rnla .. chk-03-ir in View B.",
            "deliverable": "Graded Week 6 report + updated View B progress meters.",
            "masteryCriteria": ">= 75% on timed problems and clean execution of Wave III code checks.",
            "remediationIfFailed": "Flag missed Wave III topics 'needs-review' and revisit during Day 48 buffer.",
        },

        # ---------------- WEEK 7: Multiverse Wave IV (Branches 22-27 + 9 Monographs) ----------------
        {
            "day": 43, "week": 7, "dayType": "study", "tier": "recommended-depth",
            "title": "Branch 22 (Computer Networks & Routing Algebras) & Branch 23 (Scientific Computing & PDE Solvers)",
            "nodeIds": ex(["03-networks", "03-scicomp"]),
            "depthTarget": "Breadth-first multiverse mastery: Sobrinho routing algebras (monotonicity & isotonicity), Kelly NUM primal-dual congestion control, Oblivious Routing; Fast Multipole Method (FMM), Algebraic Multigrid (AMG), and SDD Laplacian solvers.",
            "exerciseSelection": "Branch 22 Exercises 1, 4, 8; Branch 23 Exercises 1, 4, 8",
            "proofFocus": "Prove that strict monotonicity + isotonicity in Sobrinho's routing algebra guarantees Dijkstra convergence, and explain why FMM reduces N-body evaluation from O(N^2) to O(N).",
            "reviewActivity": "Spaced recall linking Dijkstra/Flows (Days 3, 10) -> Networks and RandNLA/Laplacians (Days 17, 36) -> Scientific Computing.",
            "deliverable": "Sobrinho algebra counterexample (non-isotonic BGP) + passing networks_and_routing.py & scicomp_and_pde_solvers.py.",
            "masteryCriteria": "Construct a non-isotonic routing widget where shortest-path optimality fails and explain multigrid smoothing + coarse-grid correction.",
            "remediationIfFailed": "Review slides/beyond-tda/22-computer-networks-and-routing-algebras.html and 23-scientific-computing-and-pde-solvers.html.",
        },
        {
            "day": 44, "week": 7, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 24 (Parallel Work-Span & Cache-Oblivious I/O) & Branch 25 (Strings, Suffix Trees, SA-IS & BWT)",
            "nodeIds": ex(["03-parallel", "03-strings"]),
            "depthTarget": "Breadth-first multiverse mastery: Brent's Theorem T_p <= W/p + D, Blelloch parallel prefix scan, Frigo-Leiserson-Prokop cache-oblivious funnelsort & tall-cache assumption; KMP/Z/Aho-Corasick, Ukkonen suffix trees, SA-IS, Kasai LCP, BWT, and O(1) RMQ LCE.",
            "exerciseSelection": "Branch 24 Exercises 1, 4, 8; Branch 25 Exercises 1, 4, 8",
            "proofFocus": "Prove Brent's Work-Span scheduling theorem T_p <= (W - D)/p + D and Kasai's amortized O(n) LCP construction (h decreases by at most 1 per step).",
            "reviewActivity": "Spaced recall linking Sorting/D&C (Days 3–4) -> Funnelsort/Work-Span and Fine-Grained (Day 19) -> Strings.",
            "deliverable": "Brent + Kasai proofs + passing parallel_and_cache_oblivious.py & string_algorithms.py runs.",
            "masteryCriteria": "Derive work/span of Blelloch scan and trace BWT Last-First (LF) backward search on a short string.",
            "remediationIfFailed": "Inspect slides/beyond-tda/24-parallel-and-cache-oblivious-algorithms.html and 25-string-algorithms-and-suffix-structures.html.",
        },
        {
            "day": 45, "week": 7, "dayType": "study", "tier": "mandatory-core",
            "title": "Branch 26 (Algebraic Complexity & Tensor Rank) & Branch 27 (Distributed & MPC Graph Algorithms)",
            "nodeIds": ex(["03-algcomp", "03-distgraph"]),
            "depthTarget": "Breadth-first multiverse mastery: VP vs. VNP (Berkowitz det vs. Ryser perm), Strassen/Bini rank vs. border rank, Schonhage Sum Inequality, Schwartz-Zippel PIT; LOCAL (Cole-Vishkin, Linial, Luby MIS, Rozhon-Ghaffari), CONGEST (GHS/Kutten-Peleg, Das Sarma lower bound), and MPC graph exponentiation.",
            "exerciseSelection": "Branch 26 Exercises 1, 3, 6, 8; Branch 27 Exercises 1, 3, 5, 7",
            "proofFocus": "Prove Schwartz-Zippel by induction on variables n and prove Cole-Vishkin properness + O(log* n) color reduction on an oriented cycle.",
            "reviewActivity": "Spaced recall linking Branch 07 Algebra (Day 26) -> Branch 26 and Branches 03 & 24 (Days 24, 44) -> Branch 27.",
            "deliverable": "Schwartz-Zippel & Cole-Vishkin proofs + verified algebraic_complexity.py & distributed_graph_algorithms.py runs.",
            "masteryCriteria": "Explain R(W) = 3 > 2 = R_bar(W) border-rank separation and contrast LOCAL vs. CONGEST vs. MPC bottlenecks.",
            "remediationIfFailed": "Review slides/beyond-tda/26-algebraic-complexity-and-tensor-rank.html and 27-distributed-and-parallel-graph-algorithms.html.",
        },
        {
            "day": 46, "week": 7, "dayType": "study", "tier": "recommended-depth",
            "title": "Connected Monographs 03.OF.1 – 03.OF.5 (Persistence, Differential Privacy, Conformal, IRL & Lattices)",
            "nodeIds": ["03-of-persistence", "03-of-privacy", "03-of-conformal", "03-of-irl", "03-of-lattice"],
            "depthTarget": "Breadth-first interdisciplinary exposure (Level 4): bottleneck stability in TDA, (eps, delta)-DP Laplace/Gaussian & binary-tree continual counting, split conformal coverage 1 - alpha, MaxEnt IRL, and LWE/BKZ lattices.",
            "exerciseSelection": "Self-check derivations in 03-beyond-tda/other-fields/README.md (Persistence, Privacy, Conformal, IRL, Lattice sections) + verify corresponding functions in other_fields_algorithms.py",
            "proofFocus": "Prove the 1 - alpha finite-sample coverage guarantee of Split Conformal Prediction under exchangeability and Laplace mechanism eps-DP via sensitivity Delta_1 f.",
            "reviewActivity": "Spaced recall linking Geometry (Day 29), Info Theory (Day 29), RL (Day 32), and Algebra (Day 26) to 03.OF.1–03.OF.5.",
            "deliverable": "Written Laplace DP + Conformal exchangeability proofs + verified other_fields_algorithms.py run.",
            "masteryCriteria": "State exact assumptions (exchangeability, global l_1 sensitivity, persistence stability) for each of the 5 monographs.",
            "remediationIfFailed": "Re-read monographs 01–05 listed in 03-beyond-tda/other-fields/README.md and re-run other_fields_algorithms.py.",
        },
        {
            "day": 47, "week": 7, "dayType": "study", "tier": "recommended-depth",
            "title": "Connected Monographs 03.OF.6 – 03.OF.9 (OCO/Mirror Descent, Spectral Layouts, Bandits & Tropical Algebra)",
            "nodeIds": ["03-of-oco", "03-of-spectral", "03-of-bandits", "03-of-tropical"],
            "depthTarget": "Breadth-first interdisciplinary exposure (Level 4): Online Convex Optimization O(sqrt(T)) Mirror Descent Bregman regret, Cheeger spectral inequality & Tutte layouts, UCB/Whittle restless bandits, and Tropical min-plus shortest-path eigenproblems.",
            "exerciseSelection": "Self-check derivations in 03-beyond-tda/other-fields/ (06..09 monographs) + execute all tests in other_fields_algorithms.py",
            "proofFocus": "Derive the Mirror Descent three-point Bregman identity and verify that tropical matrix powering A^(⊗k) computes k-hop shortest paths.",
            "reviewActivity": "Spaced recall linking Online (Day 17), Opt (Day 25), RandNLA (Day 36), and DP/Econ (Days 8, 22) to 03.OF.6–03.OF.9.",
            "deliverable": "Bregman regret sketch + tropical shortest-path check + full pass of other_fields_algorithms.py.",
            "masteryCriteria": "Connect all 9 monographs cleanly to their Stage 01/02/03 root pillars.",
            "remediationIfFailed": "Re-read monographs 06–09 listed in 03-beyond-tda/other-fields/README.md and review their paired branch slide decks.",
        },
        {
            "day": 48, "week": 7, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Week 7 Complete Multiverse Synthesis (All 27 Branches + 9 Monographs) & Catch-Up Buffer",
            "nodeIds": [],
            "reviewNodes": ["03-networks", "03-scicomp", "03-parallel", "03-strings", "03-algcomp", "03-distgraph", "03-of-persistence", "03-of-privacy", "03-of-conformal", "03-of-irl", "03-of-lattice", "03-of-oco", "03-of-spectral", "03-of-bandits", "03-of-tropical"],
            "depthTarget": "Complete Stage 03 Multiverse consolidation (118/118 Stage 03 nodes covered) and cross-branch architecture synthesis before entering Stage 04 Doctoral Frontiers.",
            "exerciseSelection": "Interleaved Wave IV drill: 03-parallel (Ex 5), 03-strings (Ex 5), 03-algcomp (Ex 5), 03-distgraph (Ex 6)",
            "proofFocus": "Closed-book synthesis comparing 6 complexity/barrier models: NP, Fine-Grained SETH, Algebraic VP/VNP, LOCAL log* n, CONGEST sqrt(n)+D, and I/O Cache-Oblivious.",
            "reviewActivity": "Verify all 27 branch Python scripts + other_fields_algorithms.py pass via python3 -B -m unittest discover -s tests.",
            "deliverable": "Complete 27-branch + 9-monograph concept map + verified Wave IV Python runs.",
            "masteryCriteria": "All 118 Stage 03 nodes mapped in View B with clear honesty between practiced core vs. breadth-exposed specialties.",
            "remediationIfFailed": "Use Day 48 buffer to resolve any remaining Mandatory-Core Wave IV items (Branches 24, 25, 26, 27).",
        },
        {
            "day": 49, "week": 7, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Week 7 Multiverse Completion Gate Assessment (Wave IV + Cross-Branch Selection)",
            "nodeIds": [],
            "reviewNodes": ["03-networks", "03-scicomp", "03-parallel", "03-strings", "03-algcomp", "03-distgraph", "03-of-spectral", "03-of-oco"],
            "depthTarget": "Confirm full breadth readiness across the 27-branch Multiverse before Stage 04 Frontier week.",
            "exerciseSelection": "Timed 90-minute set: 03-parallel (Ex 6), 03-strings (Ex 6), 03-algcomp (Ex 7), 03-distgraph (Ex 8)",
            "proofFocus": "Timed proof of Schwartz-Zippel or Cole-Vishkin properness + Kasai LCP linearity.",
            "reviewActivity": "Grade against solutions.md and verify checkpoints chk-03-networks .. chk-03-other-fields in View B.",
            "deliverable": "Week 7 graded scorecard confirming 143/153 pre-frontier curriculum nodes completed.",
            "masteryCriteria": ">= 75% on timed problems and ability to select the right specialized branch for real-world algorithmic problems.",
            "remediationIfFailed": "Mark weak Wave IV nodes 'needs-review' and schedule targeted revision on Day 54.",
        },

        # ---------------- WEEK 8: Doctoral Research Frontier & Final Assessment ----------------
        {
            "day": 50, "week": 8, "dayType": "study", "tier": "mandatory-core",
            "title": "Stage 04 Frontier I: Modern Flows/SSSP (2022–2026), Space-Time Compression & HDX / Quantum LDPC",
            "nodeIds": ["04-flows-sssp", "04-space", "04-hdx"],
            "depthTarget": "Research literacy (Level 5 exposure — NOT doctoral mastery): understand key breakthroughs, hypotheses, and models in Chen et al. m¹⁺ᵒ⁽¹⁾ flows, Duan et al. STOC 2025 SSSP sorting barrier, Williams STOC 2025 O(sqrt(t log t)) space, and Panteleev-Kalachev good qLDPC.",
            "exerciseSelection": "Stage 04 Frontier Replication Check: inspect & run flow/space/HDX prototypes in 04-research-frontier/frontier_replications.py and read Level 6 Dossiers 1–3",
            "proofFocus": "Audit the exact model assumptions separating Duan et al. (STOC 2025, comparison-addition directed SSSP) from Thorup's integer word-RAM SSSP and Dijkstra's sorting barrier.",
            "reviewActivity": "Spaced recall connecting Stage 02 Flows/IPM (Day 17), Branch 04 QEC (Day 24), and Branch 14 Computability (Day 33).",
            "deliverable": "Structured reading brief (problem, main theorem, assumptions, open gap) for 04-flows-sssp, 04-space, 04-hdx + passing frontier_replications.py.",
            "masteryCriteria": "State exact theorem hypotheses & epistemic status (peer-reviewed vs. preprint vs. open) without conflating models.",
            "remediationIfFailed": "Re-study slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html slides 1–7.",
        },
        {
            "day": 51, "week": 8, "dayType": "study", "tier": "recommended-depth",
            "title": "Stage 04 Frontier II: Modern Data Structures/Online (Elastic Hashing) & Complexity Barriers",
            "nodeIds": ["04-ds-online", "04-barriers"],
            "depthTarget": "Research literacy (Level 5 exposure): Farach-Colton–Krapivin–Kuszmaul (FOCS 2024) Elastic Hashing beating Yao's probe barrier, learning-augmented caching, and Relativization / Natural Proofs / Algebrization + LST 2025 algebraic barriers.",
            "exerciseSelection": "Inspect & run elastic hashing / barrier demonstrations in 04-research-frontier/frontier_replications.py and read Level 6 Dossiers 4–6",
            "proofFocus": "Contrast Yao's greedy open-addressing Omega(log(1/delta)) probe bound against Elastic Hashing's non-greedy O(1) amortized / O(log^2(1/delta)) worst-case guarantee.",
            "reviewActivity": "Spaced recall connecting Core Hashing (Day 2), Online (Day 17), and Algebraic Complexity (Day 45).",
            "deliverable": "Barrier comparison matrix (Relativization, Natural Proofs, Algebrization) + Elastic Hashing simulation verification.",
            "masteryCriteria": "Explain why each of the 3 classical complexity barriers rules out broad families of P vs. NP proof strategies.",
            "remediationIfFailed": "Review 04-research-frontier/research-areas/README.md and slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html.",
        },
        {
            "day": 52, "week": 8, "dayType": "study", "tier": "recommended-depth",
            "title": "Stage 04 Frontier III: Quantum Frontiers, Evolutionary Theory & 18 Level 6 Open Problem Dossiers",
            "nodeIds": ["04-quantum", "04-evolutionary", "04-open-problems"],
            "depthTarget": "Research literacy (Level 5–6 exposure): NLTS theorem (Anshu-Breuckmann-Nirkhe STOC 2023), quantum advantage / fault-tolerance boundaries, black-box drift frontiers, and navigating the 18 Level 6 open problem dossiers.",
            "exerciseSelection": "Select 2 Level 6 dossiers from 04-research-frontier/open-problems/level-6-frontier-dossiers.md and map known theorems vs. unresolved gaps + verify frontier_replications.py",
            "proofFocus": "Distinguish proven theorems, conditional hypotheses (SETH/1-vs-2-Cycle/UGC), and genuine unresolved questions across your 2 chosen dossiers.",
            "reviewActivity": "Spaced recall linking Quantum (Day 24) & Evolutionary Drift (Day 31) to Stage 04 frontier gaps.",
            "deliverable": "Annotated frontier gap brief on 2 selected Level 6 dossiers specifying required background and known barriers.",
            "masteryCriteria": "Correctly classify every claim in your brief as Proven, Conditional, Preprint, or Open Problem.",
            "remediationIfFailed": "Re-read 04-research-frontier/open-problems/level-6-frontier-dossiers.md introduction and methodological taxonomy.",
        },
        {
            "day": 53, "week": 8, "dayType": "study", "tier": "mandatory-core",
            "title": "Stage 04 Frontier IV: Level 5 Doctoral Thesis Assignments (18) & Primary Literature Replication",
            "nodeIds": ["04-phd-pathways", "04-research-papers"],
            "depthTarget": "Research literacy & continuation design: understand how to read STOC/FOCS/SODA papers critically, replicate lemmas/algorithms in Python, and choose 1 Level 5 thesis assignment + verified contact outreach plan for post-8-week study.",
            "exerciseSelection": "Select 1 Level 5 assignment from 04-research-frontier/phd-pathways/level-5-doctoral-thesis-assignments.md, inspect 04-research-frontier/research-papers/README.md, and identify 2 relevant researchers in contacts/academic_contacts.md",
            "proofFocus": "Draft a 1-page replication plan for one landmark paper listing its exact model, main lemma chain, and falsifiable Python experiment.",
            "reviewActivity": "Audit data/references.json and research-ledger/ledger.md to trace primary sources for your chosen specialization.",
            "deliverable": "Personal Post-Two-Month Research Specialization Plan selecting 1 Level 5 assignment + 2–3 primary papers + target capstone (Projects 04–11).",
            "masteryCriteria": "Concrete, realistic Weeks 9–24 continuation plan grounded in actual repository modules and verified references.",
            "remediationIfFailed": "Review 04-research-frontier/phd-pathways/README.md and contacts/academic_contacts.md outreach guidelines.",
        },
        {
            "day": 54, "week": 8, "dayType": "review-buffer", "tier": "mandatory-core",
            "title": "Full-Curriculum Spaced-Repetition Synthesis & Proof Reconstruction Without Notes",
            "nodeIds": [],
            "reviewNodes": ["00-math", "01-dp", "01-lp", "01-flows", "01-np", "01-rand", "02-matroids", "02-sdp-sos", "02-fine-grained", "03-algcomp", "03-distgraph", "04-barriers"],
            "depthTarget": "Closed-book cumulative retention across all 5 stages (153 nodes) before Days 55–56 final assessments.",
            "exerciseSelection": "Closed-book proof & complexity drill across Stages 00–04 (1 proof from each stage: induction/recurrence, Max-Flow Min-Cut, (1-1/e) or GW/AMS, Schwartz-Zippel or Cole-Vishkin, barrier comparison)",
            "proofFocus": "Reconstruct 5 landmark proofs across all 5 stages strictly without consulting notes, then audit every logical jump.",
            "reviewActivity": "Clear remaining 'needs-review' tags on Mandatory-Core nodes in View B.",
            "deliverable": "5 closed-book proof reconstructions with self-graded gap annotations.",
            "masteryCriteria": "Accurate hypotheses, quantifiers, and induction/duality invariants on at least 4/5 closed-book proofs.",
            "remediationIfFailed": "Targeted 60-minute revision of any failed core proof before attempting Day 56 final assessment.",
        },
        {
            "day": 55, "week": 8, "dayType": "weekly-assessment", "tier": "mandatory-core",
            "title": "Practical Python Implementation & Cross-Branch Algorithm Selection Assessment",
            "nodeIds": [],
            "reviewNodes": ["00-ds", "01-dyc", "01-flows", "01-approx", "02-streaming", "03-strings", "03-algcomp", "03-distgraph"],
            "depthTarget": "Hands-on engineering assessment: implement/verify algorithms under time constraints and diagnose unseen problems across all 27 branches.",
            "exerciseSelection": "Timed practical drill: implement 1 Core TDA algorithm (Dinic or Dijkstra + negative-edge check) and 1 Stage 02/03 algorithm (AMS F_2 sketch, KMP, or Schwartz-Zippel PIT) from scratch and validate against repository test suites",
            "proofFocus": "Verify time & space complexity empirically and prove loop invariants for your from-scratch implementations.",
            "reviewActivity": "Run python3 -B -m unittest discover -s tests and python3 -B workspace/projects/test_all_projects.py.",
            "deliverable": "Working from-scratch Python implementations + cross-branch problem-triage matrix (10 unseen scenarios mapped to paradigms/branches).",
            "masteryCriteria": "Implementations pass edge-case & randomized oracle checks against repository reference implementations.",
            "remediationIfFailed": "Log implementation weaknesses for targeted practice in Weeks 9–12.",
        },
        {
            "day": 56, "week": 8, "dayType": "final-assessment", "tier": "mandatory-core",
            "title": "End-of-Program 9-Dimension Final Assessment & Post-Two-Month Continuation Plan",
            "nodeIds": [],
            "reviewNodes": ["00-math", "01-dp", "01-lp", "01-flows", "01-np", "02-flows-ipm", "02-fine-grained", "03-algcomp", "03-distgraph", "04-open-problems", "04-phd-pathways", "04-research-papers"],
            "depthTarget": "Honest diagnostic capstone evaluating 9 distinct dimensions — exposing true strengths and explicit post-8-week gaps.",
            "exerciseSelection": "9-Dimension Final Assessment rubric covering Conceptual Knowledge, Algorithm Selection, Algorithm Design, Proofs of Correctness, Complexity Analysis, Problem-Solving, Python Implementation, Cross-Branch Connections, and Research Literacy",
            "proofFocus": "Complete the 2-hour comprehensive written/coding final exam and audit every score dimension honestly against the mastery rubric.",
            "reviewActivity": "Export final View B progress JSON backup and finalize your personalized Weeks 9–24 continuation track.",
            "deliverable": "Scored 9-Dimension Final Readiness Profile + Exported View B JSON Backup + Weeks 9–24 Deepening Roadmap.",
            "masteryCriteria": ">= 75% overall across the 9 dimensions, honest gap inventory of non-mastered Stage 03–04 branches, and concrete post-two-month study plan.",
            "remediationIfFailed": "Any dimension scoring < 70% becomes the mandatory first 2-week block of your Post-Two-Month Continuation Plan before entering Capstones 04–11 or Level 5 theses.",
        },
    ]


def collect_day_resources(spec: dict, node_map: dict, refs: list[dict]) -> dict:
    nids = spec["nodeIds"]
    lookup_ids = nids if nids else spec.get("reviewNodes", [])
    lectures: list[str] = []
    theories: list[str] = []
    exercise_assignments: list[dict] = []
    python_paths: list[str] = []

    seen_l, seen_t, seen_p, seen_py = set(), set(), set(), set()

    for nid in lookup_ids:
        n = node_map[nid]
        res = n.get("resources", {})
        sl = res.get("slides")
        if sl and sl not in seen_l and (ROOT / sl).is_file():
            seen_l.add(sl)
            lectures.append(sl)
        th = res.get("theory") or res.get("readme")
        if th and th not in seen_t and (ROOT / th).is_file():
            seen_t.add(th)
            theories.append(th)
        prob = res.get("problems")
        if prob and prob not in seen_p and (ROOT / prob).is_file():
            seen_p.add(prob)
            sol = res.get("solutions")
            hints_path = None
            if prob.endswith("problems.md"):
                hints_candidate = prob[:-len("problems.md")] + "hints.md"
                if (ROOT / hints_candidate).is_file():
                    hints_path = hints_candidate
            assert hints_path is None or hints_path != prob, f"hintsPath aliased problemsPath on {nid}"
            exercise_assignments.append(
                {
                    "nodeId": nid,
                    "nodeCode": n["code"],
                    "problemsPath": prob,
                    "hintsPath": hints_path,
                    "solutionsPath": sol if (sol and (ROOT / sol).is_file()) else None,
                }
            )
        py = res.get("python")
        if py and py not in seen_py and (ROOT / py).is_file():
            seen_py.add(py)
            python_paths.append(py)

    # Day 4 pairs 00-diag (which aliases 00-ds's data_structures.py) with 01-dyc: prioritize divide_and_conquer.py
    if spec["day"] == 4:
        dyc_py = "01-core-tda/divide-and-conquer/python/divide_and_conquer.py"
        assert dyc_py in python_paths, f"Expected {dyc_py} in Day 4 python_paths: {python_paths}"
        python_paths.remove(dyc_py)
        python_paths.insert(0, dyc_py)

    # Cap review-day slide/theory/python lists cleanly while retaining ALL review exerciseAssignments
    if not nids:
        lectures = lectures[:4]
        theories = theories[:4]
        python_paths = python_paths[:3]

    if spec.get("projectPath"):
        assert (ROOT / spec["projectPath"]).is_file(), f"Missing projectPath on Day {spec['day']}: {spec['projectPath']}"
        if spec["projectPath"] not in theories:
            theories.insert(0, spec["projectPath"])
    if spec.get("projectPython"):
        assert (ROOT / spec["projectPython"]).is_file(), f"Missing projectPython on Day {spec['day']}: {spec['projectPython']}"
        if spec["projectPython"] not in python_paths:
            python_paths.insert(0, spec["projectPython"])

    # Ensure every day has at least 1 concrete lecture, theory, and implementation reference
    if not lectures:
        fallback_slide = "slides/research-frontier/01-contemporary-breakthroughs-2022-2026.html"
        if (ROOT / fallback_slide).is_file():
            lectures.append(fallback_slide)
    if not python_paths:
        fallback_py = "04-research-frontier/frontier_replications.py"
        if (ROOT / fallback_py).is_file():
            python_paths.append(fallback_py)

    primary_py = python_paths[0]
    impl_cmd = f"python3 -B {primary_py}"
    if spec["day"] in (55, 56):
        impl_cmd = "python3 -B -m unittest discover -s tests && python3 -B workspace/projects/test_all_projects.py"

    objectives = []
    if nids:
        for nid in nids:
            n = node_map[nid]
            if not n.get("parentBranchId"):
                objectives.append(f"[{n['code']}] {n['title']}: {n['whyLearnFirst']}")
    if not objectives:
        objectives.append(spec["depthTarget"])

    # Determine non-skippable prerequisites across the day's nodes
    prereq_set = set()
    for nid in nids:
        for p in node_map[nid].get("prerequisites", []):
            if p not in nids:
                prereq_set.add(p)

    return {
        "day": spec["day"],
        "week": spec["week"],
        "dayType": spec["dayType"],
        "tier": spec["tier"],
        "title": spec["title"],
        "nodeIds": nids,
        "reviewNodeIds": spec.get("reviewNodes", []),
        "prerequisiteNodeIds": sorted(prereq_set),
        "learningObjectives": objectives[:4],
        "depthTarget": spec["depthTarget"],
        "lecturePaths": lectures,
        "theoryPaths": theories[:6],
        "exerciseSelection": spec["exerciseSelection"],
        "exerciseAssignments": exercise_assignments,
        "implementationTask": {
            "pythonPaths": python_paths,
            "primaryPath": primary_py,
            "command": impl_cmd,
        },
        "proofOrDerivation": spec["proofFocus"],
        "literatureRefs": match_references_for_nodes(lookup_ids, node_map, refs),
        "reviewActivity": spec["reviewActivity"],
        "hoursByScenario": scenario_hours(spec["dayType"]),
        "expectedDeliverable": spec["deliverable"],
        "masteryCriteria": spec["masteryCriteria"],
        "remediationIfFailed": spec["remediationIfFailed"],
        "projectPath": spec.get("projectPath"),
    }


def build_roadmap():
    sp, node_map, refs, ref_map = load_data()
    specs = build_day_specs(node_map)
    assert len(specs) == 56, f"Expected 56 days, got {len(specs)}"

    days = [collect_day_resources(s, node_map, refs) for s in specs]

    # Verify 100% node coverage & topological ordering across all 153 nodes
    first_day: dict[str, int] = {}
    for d in days:
        for nid in d["nodeIds"]:
            assert nid in node_map, f"Unknown node {nid} on day {d['day']}"
            assert nid not in first_day, f"Duplicate primary schedule for node {nid}"
            first_day[nid] = d["day"]

    missing = set(node_map.keys()) - set(first_day.keys())
    assert not missing, f"Unscheduled canonical nodes: {sorted(missing)}"

    for nid, day_num in first_day.items():
        for p in node_map[nid].get("prerequisites", []):
            assert first_day[p] <= day_num, (
                f"Topological order violation: prereq {p} (Day {first_day[p]}) > {nid} (Day {day_num})"
            )

    # Compute exact scenario totals across all 56 days
    scenario_defs = [
        {
            "id": "3h",
            "label": "3h / day — Minimum Viable Breadth",
            "dailyFocusedHours": 3.0,
            "recommended": False,
            "breakProtocol": "Three 50-min focused blocks + 10-min breaks (3.5h wall-clock).",
            "outcomeSummary": "Covers 100% of all 153 nodes in strict prerequisite order with solid Core TDA mastery (Stages 00–01), working familiarity with Stage 02 bridges, and structured conceptual exposure across all 27 Multiverse branches and Stage 04. Best for full-time workers/students with tight daily limits.",
        },
        {
            "id": "4h",
            "label": "4h / day — Recommended Sustainable Default",
            "dailyFocusedHours": 4.0,
            "recommended": True,
            "breakProtocol": "Four 50-min focused blocks + 10-min breaks + 20-min mid-session reset (5.0h wall-clock).",
            "outcomeSummary": "Optimal sustainable balance of depth and retention: strong proof & implementation mastery of Stages 00–02 (25 trunk nodes + Capstones 01–03), full 10-point breadth mastery package across all 27 Stage 03 branches and 9 monographs, and verified research literacy across Stage 04 without burnout.",
        },
        {
            "id": "5h",
            "label": "5h / day — Intensive Academic Track",
            "dailyFocusedHours": 5.0,
            "recommended": False,
            "breakProtocol": "Five 50-min focused blocks split into morning (3 blocks) and afternoon (2 blocks) (~6.5h wall-clock).",
            "outcomeSummary": "Enables solving additional Level 3–4 exercises per branch, deeper sub-branch proof reconstructions, and starting 1–2 extra intermediate capstones (Projects 04–07) alongside the mandatory core subset.",
        },
        {
            "id": "6h",
            "label": "6h / day — Full-Time Immersion Track",
            "dailyFocusedHours": 6.0,
            "recommended": False,
            "breakProtocol": "Six 50-min focused blocks across 2–3 daily sessions with mandatory weekly rest buffers (~7.5–8h wall-clock).",
            "outcomeSummary": "Maximum defensible 8-week depth: deep exercise completion across Core/Advanced TDA, thorough sub-branch engagement across all 27 disciplines, and initial prototyping of a Level 5 doctoral replication assignment. Still NOT a substitute for multi-year doctoral training.",
        },
    ]

    for sc in scenario_defs:
        sid = sc["id"]
        totals = {k: 0.0 for k in ("total", "reading", "lecture", "exercises", "implementation", "review", "assessment", "buffer")}
        for d in days:
            hs = d["hoursByScenario"][sid]
            check_sum = round(
                hs["reading"] + hs["lecture"] + hs["exercises"] + hs["implementation"] + hs["review"] + hs["assessment"] + hs["buffer"],
                4,
            )
            assert abs(check_sum - hs["total"]) < 1e-6, f"Day {d['day']} {sid} hour mismatch: {check_sum} != {hs['total']}"
            for k in totals:
                totals[k] = round(totals[k] + hs[k], 2)
        assert abs(totals["total"] - 56 * sc["dailyFocusedHours"]) < 1e-6
        sc["totalHours"] = totals["total"]
        sc["breakdownHours"] = {k: totals[k] for k in totals if k != "total"}

    weeks = [
        {"week": 1, "title": "Week 1: Pre-TDA Roots & First Core Paradigms", "focus": "Stage 00 (5 nodes) + Divide & Conquer + Greedy + Closed-Book Trunk Drills", "days": [1, 2, 3, 4, 5, 6, 7], "assessmentDay": 7, "bufferDay": 6},
        {"week": 2, "title": "Week 2: Core TDA Spine Completion", "focus": "Backtracking, DP, LP Duality, Network Flows, NP-Completeness, Approximation & Randomized Algorithms", "days": [8, 9, 10, 11, 12, 13, 14], "assessmentDay": 14, "bufferDay": 13},
        {"week": 3, "title": "Week 3: Advanced TDA Bridges (Common Trunk 25/25)", "focus": "All 11 Stage 02 bridges (Matroids through Fine-Grained Complexity) & 25-Node Common Trunk Synthesis", "days": [15, 16, 17, 18, 19, 20, 21], "assessmentDay": 21, "bufferDay": 20},
        {"week": 4, "title": "Week 4: Multiverse Wave I (Branches 01–07) & Capstone 01", "focus": "Economics, AGT, Distributed Consensus, Quantum, Continuous Opt, Verification, Algebra/Crypto + Capstone 01 (Stream Telemetry, 6h)", "days": [22, 23, 24, 25, 26, 27, 28], "assessmentDay": 28, "bufferDay": 27},
        {"week": 5, "title": "Week 5: Multiverse Wave II (Branches 08–14) & Capstone 02", "focus": "Information Theory, Computational Geometry, Proof Complexity, Stat Physics, Evolutionary, RL, Computability + Capstone 02 (Dispatch Pacing, 6h)", "days": [29, 30, 31, 32, 33, 34, 35], "assessmentDay": 35, "bufferDay": 34},
        {"week": 6, "title": "Week 6: Multiverse Wave III (Branches 15–21) & Capstone 03", "focus": "RandNLA, Databases/WCOJ, Robotics, CompBio, Operations Research, Compilers, IR & Vector Search + Capstone 03 (Distributed Consensus, 8h)", "days": [36, 37, 38, 39, 40, 41, 42], "assessmentDay": 42, "bufferDay": 41},
        {"week": 7, "title": "Week 7: Multiverse Wave IV (Branches 22–27 + 9 Monographs)", "focus": "Networks, SciComp, Parallel/I/O, Strings, Algebraic Complexity, Distributed/MPC Graphs + 03.OF.1–03.OF.9", "days": [43, 44, 45, 46, 47, 48, 49], "assessmentDay": 49, "bufferDay": 48},
        {"week": 8, "title": "Week 8: Doctoral Research Frontier & Final Assessment", "focus": "All 10 Stage 04 nodes, Closed-Book Proof Synthesis, Implementation Exam & 9-Dimension Final Assessment", "days": [50, 51, 52, 53, 54, 55, 56], "assessmentDay": 56, "bufferDay": 54},
    ]

    final_assessment_dimensions = [
        {"id": "dim-conceptual", "name": "1. Conceptual Knowledge", "weightPct": 12, "evaluation": "Define core models, invariants, and problem families across Stages 00–04 without notes."},
        {"id": "dim-selection", "name": "2. Algorithm Selection", "weightPct": 12, "evaluation": "Map 10 unseen engineering/theoretical specifications to the tightest paradigm, branch, and data structure."},
        {"id": "dim-design", "name": "3. Algorithm Design", "weightPct": 12, "evaluation": "Design original reductions, DP transitions, or randomized/approximation schemes for novel variants."},
        {"id": "dim-proofs", "name": "4. Proofs of Correctness", "weightPct": 14, "evaluation": "Construct airtight induction, exchange, duality, or invariant proofs with explicit quantifiers."},
        {"id": "dim-complexity", "name": "5. Complexity Analysis", "weightPct": 12, "evaluation": "Derive recurrences, amortized potentials, probabilistic bounds, and lower bounds rigorously."},
        {"id": "dim-solving", "name": "6. Problem-Solving", "weightPct": 10, "evaluation": "Solve timed unseen Level 2–4 exercises without hints, documenting failure cases and counterexamples."},
        {"id": "dim-python", "name": "7. Python Implementation", "weightPct": 12, "evaluation": "Implement clean stdlib Python engines passing edge-case, invariance, and oracle test suites."},
        {"id": "dim-crossbranch", "name": "8. Cross-Branch Connections", "weightPct": 8, "evaluation": "Trace mathematical transfers across branches (e.g., LP -> Flows -> Markets -> IPM; FFT -> QFT -> NTT)."},
        {"id": "dim-research", "name": "9. Research Literacy", "weightPct": 8, "evaluation": "Distinguish proven theorems, conditional hypotheses, preprints, and open barriers in primary papers."},
    ]

    continuation_plan = [
        {
            "phase": "Weeks 9–12: Deepening Core Gaps & Intermediate Capstones",
            "estimatedHours": "60–90h",
            "actions": [
                "Remediate every dimension scoring < 75% on the Day 56 9-Dimension Final Assessment.",
                "Complete 2–3 intermediate projects from workspace/projects/ (Projects 04-smt-solver, 05-spectral-graph-partitioner, 07-randnla-sketch-engine, or 09-suffix-and-dp-sequence-engine).",
                "Solve remaining Level 3–4 exercises across Stage 02 Advanced TDA bridges.",
            ],
        },
        {
            "phase": "Weeks 13–18: Two-Branch Specialization & Advanced Capstones",
            "estimatedHours": "90–140h",
            "actions": [
                "Choose 2 primary Stage 03 branches aligned with your academic or engineering goals and complete all 15 graded exercises + all 3–4 sub-branch treatises in depth.",
                "Build 2 advanced capstones from Projects 06-quantum-error-correction, 08-wcoj-triangle-query-engine, 10-egraph-and-polyhedral-optimizer, or 11-vector-ann-and-lsh-router.",
            ],
        },
        {
            "phase": "Weeks 19–24: Level 5 Doctoral Replication & Verified Academic Outreach",
            "estimatedHours": "100–160h",
            "actions": [
                "Execute 1 complete 15-point Level 5 doctoral thesis assignment from 04-research-frontier/phd-pathways/level-5-doctoral-thesis-assignments.md.",
                "Study 1–2 corresponding Level 6 dossiers from 04-research-frontier/open-problems/level-6-frontier-dossiers.md and replicate primary lemmas from original STOC/FOCS/SODA papers.",
                "After reading primary papers and completing replication notes, formulate specific technical questions for relevant researchers documented in contacts/academic_contacts.md.",
            ],
        },
    ]

    roadmap = {
        "schemaVersion": "1.0.0",
        "generatedDate": "2026-12-14",
        "title": "Two-Month (8-Week / 56-Day) Master Study Roadmap — Theory of Algorithms",
        "honestScopeDisclosure": (
            "Eight weeks (56 calendar days) is engineered to give you a rigorous, verifiable map of the entire 153-node "
            "curated Theory of Algorithms ecosystem: deep proof and implementation mastery across the 25-node Common Foundational "
            "Trunk (Stages 00–02 + Core Capstones 01–03), a structured 10-point breadth-first mastery package across all 27 Stage 03 "
            "specialized branches and 9 connected monographs, and primary-source research literacy across Stage 04. Two months is "
            "NOT sufficient for doctoral-level mastery of all 27 specializations; Weeks 9–24 provide the explicit post-program deepening path."
        ),
        "calendarSummary": {
            "totalCalendarDays": 56,
            "totalWeeks": 8,
            "activeStudyDays": sum(1 for d in days if d["dayType"] == "study"),
            "reviewBufferDays": sum(1 for d in days if d["dayType"] == "review-buffer"),
            "assessmentDays": sum(1 for d in days if d["dayType"] in ("weekly-assessment", "final-assessment")),
            "totalCanonicalNodesCovered": len(first_day),
            "defaultScenario": "4h",
            "twoMonthCoreCapstoneSubset": [
                "workspace/projects/01-stream-telemetry/README.md",
                "workspace/projects/02-dispatch-pacing/README.md",
                "workspace/projects/03-distributed-consensus/README.md",
            ],
            "twoMonthCoreCapstoneHours": 20,
        },
        "adaptationRules": {
            "mandatoryCore": "Never skip Stages 00–02 (Days 1–21) or Mandatory-Core days (Branches 03, 04, 07, 08, 09, 14, 15, 16, 21, 24, 25, 26, 27 + Stage 04 synthesis). Prerequisites are enforced by DAG topology.",
            "compressible": "When falling behind by 1–3 days, switch to the 3h scenario and defer supplementary exercises on Recommended-Depth days while preserving lectures, key definitions, 1 worked example, and 1 Python run.",
            "postponable": "Optional-Advanced depth dives (e.g., extra Level 4–5 branch exercises, Branch 12 extended drift proofs, Projects 04–11) can be moved cleanly to the Weeks 9–24 Continuation Plan without breaking overall coverage.",
            "parallelizable": "Once Week 3 (Common Trunk) is passed, Wave I–IV Stage 03 branches without cross-dependencies (e.g., Branches 04, 06, 08, 14, 16, 18, 20) can be reordered or studied in parallel without violating prerequisites.",
        },
        "scenarios": scenario_defs,
        "weeks": weeks,
        "days": days,
        "finalAssessment": {
            "day": 56,
            "passingThresholdPct": 75,
            "dimensions": final_assessment_dimensions,
        },
        "postTwoMonthContinuation": continuation_plan,
    }

    # Strict build-time verification: every referenced .py/.html/.md file token exists on disk & zero raw ^{}/_{}
    all_py_names = {p.name for p in ROOT.rglob("*.py") if ".git" not in p.parts}
    all_html_names = {p.name for p in (ROOT / "slides").rglob("*.html")} | {"index.html"}
    for d in days:
        text_fields = [
            d["title"], d["depthTarget"], d["exerciseSelection"], d["proofOrDerivation"],
            d["reviewActivity"], d["expectedDeliverable"], d["masteryCriteria"], d["remediationIfFailed"],
        ]
        for txt in text_fields:
            for m in re.finditer(r"([A-Za-z0-9_\-/]+\.(?:py|html|md))\b", txt):
                tok = m.group(1)
                if "/" in tok:
                    assert (ROOT / tok).is_file(), f"Day {d['day']} references missing relative path: {tok}"
                elif tok.endswith(".py"):
                    assert tok in all_py_names, f"Day {d['day']} references unknown .py basename: {tok}"
                elif tok.endswith(".html"):
                    assert tok in all_html_names, f"Day {d['day']} references unknown .html basename: {tok}"
    # Verify Core Capstones 01-03 strictly follow their DAG prerequisites
    capstone_prereqs = {
        "workspace/projects/01-stream-telemetry/README.md": ["00-ds", "01-rand", "02-streaming"],
        "workspace/projects/02-dispatch-pacing/README.md": ["01-flows", "01-lp", "02-online"],
        "workspace/projects/03-distributed-consensus/README.md": ["00-graphs", "01-flows", "03-distrib"],
    }
    for d in days:
        pp = d.get("projectPath")
        if pp in capstone_prereqs:
            for req in capstone_prereqs[pp]:
                assert first_day[req] < d["day"], (
                    f"Capstone prerequisite violation: {pp} scheduled on Day {d['day']} before {req} (Day {first_day[req]})"
                )
    serialized_rm = json.dumps(roadmap, indent=2, ensure_ascii=False) + "\n"
    raw_brace = re.findall(r"(\^\{|_\{)", serialized_rm)
    assert not raw_brace, f"Raw curly-brace sub/sup found in two-month-roadmap.json: {raw_brace}"

    OUT_JSON.write_text(serialized_rm, encoding="utf-8")
    write_markdown_companion(roadmap, node_map)
    print(
        f"Generated {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}: "
        f"{len(days)} days, {len(first_day)}/153 canonical nodes covered (0 topological violations)."
    )


def write_markdown_companion(rm: dict, node_map: dict):
    lines = [
        "# Two-Month (8-Week / 56-Day) Master Study Roadmap",
        "",
        "> **Canonical Companion to View B in [`index.html`](../index.html)**  ",
        "> **Machine-Readable Source**: [`data/two-month-roadmap.json`](../data/two-month-roadmap.json)  ",
        "> **Curated Scope**: `153/153` canonical curriculum nodes (`5` Stage 00 + `9` Stage 01 + `11` Stage 02 + `27` Stage 03 Branches + `82` Sub-Branches + `9` Connected Monographs + `10` Stage 04 Frontier) across `56` calendar days (`39` study days, `8` spaced-repetition/catch-up buffer days, `9` weekly/practical/final assessment days).",
        "",
        "## Honest Scope & Mastery Disclosure",
        "",
        rm["honestScopeDisclosure"],
        "",
        "## 1. Workload Scenarios & Realistic Time Model (56 Days)",
        "",
        "Every figure below reflects **net focused study time** (excluding Pomodoro breaks and recovery pauses). All 4 scenarios cover the complete 56-day curriculum in valid prerequisite order; higher daily budgets deepen proof reconstruction, exercise volume, and capstone implementation depth.",
        "",
        "| Scenario | Daily Net Focused | 56-Day Total | Reading | Lectures | Exercises | Python Impl | Review | Assessment | Buffer | Break Protocol |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |",
    ]
    for sc in rm["scenarios"]:
        b = sc["breakdownHours"]
        tag = " **(Recommended Default)**" if sc["recommended"] else ""
        lines.append(
            f"| **{sc['id']}**{tag} | {sc['dailyFocusedHours']:.1f}h | **{sc['totalHours']:.1f}h** | "
            f"{b['reading']:.1f}h | {b['lecture']:.1f}h | {b['exercises']:.1f}h | {b['implementation']:.1f}h | "
            f"{b['review']:.1f}h | {b['assessment']:.1f}h | {b['buffer']:.1f}h | {sc['breakProtocol']} |"
        )

    lines.extend(
        [
            "",
            "### Scenario Outcome Comparison",
            "",
        ]
    )
    for sc in rm["scenarios"]:
        lines.append(f"- **{sc['label']} ({sc['totalHours']:.0f}h)**: {sc['outcomeSummary']}")

    lines.extend(
        [
            "",
            "## 2. Adaptive Schedule & Catch-Up Protocol",
            "",
            f"- **Mandatory Core (Never Skip)**: {rm['adaptationRules']['mandatoryCore']}",
            f"- **Compressible Scope**: {rm['adaptationRules']['compressible']}",
            f"- **Postponable Depth**: {rm['adaptationRules']['postponable']}",
            f"- **Parallelizable Tracks**: {rm['adaptationRules']['parallelizable']}",
            "",
            "## 3. Complete Eight-Week Day-by-Day Schedule (Days 1–56)",
            "",
        ]
    )

    by_week: dict[int, list[dict]] = {}
    for d in rm["days"]:
        by_week.setdefault(d["week"], []).append(d)

    for wk in rm["weeks"]:
        lines.extend(
            [
                f"### {wk['title']}",
                "",
                f"- **Weekly Scope**: {wk['focus']}",
                f"- **Spaced-Repetition / Catch-Up Buffer**: Day {wk['bufferDay']} | **Weekly Readiness Gate**: Day {wk['assessmentDay']}",
                "",
            ]
        )
        for d in by_week[wk["week"]]:
            h4 = d["hoursByScenario"]["4h"]
            node_labels = ", ".join(f"`{node_map[nid]['code']}`" for nid in d["nodeIds"] if not node_map[nid].get("parentBranchId"))
            if not node_labels:
                node_labels = "Cumulative Review / Gate (" + ", ".join(f"`{node_map[nid]['code']}`" for nid in d["reviewNodeIds"][:6]) + ")"
            lines.extend(
                [
                    f"#### Day {d['day']} ({d['dayType']} · `{d['tier']}` · Default 4h: R {h4['reading']}h / L {h4['lecture']}h / E {h4['exercises']}h / P {h4['implementation']}h / Rev {h4['review']}h / A {h4['assessment']}h / Buf {h4['buffer']}h) — {d['title']}",
                    "",
                    f"- **Topics Scheduled**: {node_labels} (`{len(d['nodeIds'])}` primary canonical nodes)",
                    f"- **Depth Target**: {d['depthTarget']}",
                    "- **Lectures**: " + ", ".join(f"[`{pathlib.Path(p).name}`](../{p})" for p in d["lecturePaths"]),
                    "- **Theory / Guides**: " + ", ".join(f"[`{p}`](../{p})" for p in d["theoryPaths"]),
                    f"- **Exercises**: {d['exerciseSelection']}"
                    + (
                        " — "
                        + "; ".join(
                            f"[`problems.md`](../{ea['problemsPath']})"
                            + (f" / [`hints.md`](../{ea['hintsPath']})" if ea["hintsPath"] else "")
                            + (f" / [`solutions.md`](../{ea['solutionsPath']})" if ea["solutionsPath"] else "")
                            for ea in d["exerciseAssignments"]
                        )
                        if d["exerciseAssignments"]
                        else ""
                    ),
                    f"- **Python Implementation**: [`{d['implementationTask']['primaryPath']}`](../{d['implementationTask']['primaryPath']}) — run `{d['implementationTask']['command']}`",
                    f"- **Proof / Mathematical Derivation**: {d['proofOrDerivation']}",
                    "- **Verified Literature**: "
                    + "; ".join(
                        f"**{r['title']}** ({r['authors']}, {r['year']}, `{r['priority']}`)"
                        for r in d["literatureRefs"]
                    ),
                    f"- **Review / Retention**: {d['reviewActivity']}",
                    f"- **Expected Deliverable**: {d['expectedDeliverable']}",
                    f"- **Mastery Criteria**: {d['masteryCriteria']}",
                    f"- **If Gate Fails / Remediation**: {d['remediationIfFailed']}",
                    "",
                ]
            )

    lines.extend(
        [
            "## 4. Day 56 End-of-Program 9-Dimension Final Assessment",
            "",
            f"- **Passing Readiness Threshold**: `{rm['finalAssessment']['passingThresholdPct']}%` overall, with every dimension scoring `< 70%` explicitly routed into Weeks 9–10 remediation.",
            "",
            "| Dimension | Weight | Evaluation Standard |",
            "| :--- | ---: | :--- |",
        ]
    )
    for dim in rm["finalAssessment"]["dimensions"]:
        lines.append(f"| {dim['name']} | {dim['weightPct']}% | {dim['evaluation']} |")

    lines.extend(
        [
            "",
            "## 5. Post-Two-Month Continuation Plan (Weeks 9–24)",
            "",
        ]
    )
    for cp in rm["postTwoMonthContinuation"]:
        lines.append(f"### {cp['phase']} ({cp['estimatedHours']})")
        lines.append("")
        for act in cp["actions"]:
            lines.append(f"- {act}")
        lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build_roadmap()
