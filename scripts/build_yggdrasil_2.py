#!/usr/bin/env python3
"""
build_yggdrasil_2.py
Constructs the full index.html with Yggdrasil 2.0 Multi-Scale Architecture.
"""

import json
import pathlib
import sys
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 1. Load canonical data
sp_path = ROOT / "data" / "study-path.json"
tl_path = ROOT / "data" / "timeline.json"
orig_index_path = ROOT / "index.html"

study_path_raw = sp_path.read_text(encoding="utf-8")
timeline_raw = tl_path.read_text(encoding="utf-8")
orig_index_text = orig_index_path.read_text(encoding="utf-8")

sp_data = json.loads(study_path_raw)
tl_data = json.loads(timeline_raw)

# Extract Roadmap and Timeline HTML and JS from existing index.html
m_rm_html = re.search(r'(<!-- ==================== VIEW B: THE STUDY ROADMAP ==================== -->.*?)(?=<!-- ==================== VIEW A: THE ALGORITHMIC TIMELINE ==================== -->)', orig_index_text, re.DOTALL)
roadmap_html = m_rm_html.group(1) if m_rm_html else ""

m_tl_html = re.search(r'(<!-- ==================== VIEW A: THE ALGORITHMIC TIMELINE ==================== -->.*?)(?=<aside id=[\"\']multiverse-dossier[\"\'])', orig_index_text, re.DOTALL)
timeline_html = m_tl_html.group(1) if m_tl_html else ""

m_rm_tl_js = re.search(r'(function getNodeById\(id\) \{.*?)(?=/\* ==========================================================================\s+YGGDRASIL TREE HIERARCHICAL LAYOUT)', orig_index_text, re.DOTALL)
roadmap_timeline_js = m_rm_tl_js.group(1) if m_rm_tl_js else ""

print("Extracted Roadmap & Timeline components.")

# Verified 69 Typed Relationships across 8 types
RELATIONSHIPS = [
    # SPECIALIZES_IN
    {"id": "rel-01", "source": "02-matroids", "target": "01-greedy", "type": "SPECIALIZES_IN", "rationale": "Matroid theory characterizes the exact algebraic boundary where greedy algorithms yield provably optimal solutions."},
    {"id": "rel-02", "source": "02-cutting-planes", "target": "01-lp", "type": "SPECIALIZES_IN", "rationale": "Chvátal-Gomory cutting planes specialize polyhedral LP relaxation by iteratively eliminating non-integral vertices."},
    {"id": "rel-03", "source": "02-flows-ipm", "target": "01-flows", "type": "SPECIALIZES_IN", "rationale": "Interior-point methods specialize continuous convex barrier formulations to optimize electrical and network flow potentials."},
    {"id": "rel-04", "source": "03-econ-03-algorithmic-contract-theory", "target": "03-econ", "type": "SPECIALIZES_IN", "rationale": "Principal-agent contract design specializes general market design under information asymmetry and moral hazard."},
    {"id": "rel-05", "source": "03-agt-04-mechanism-design-and-auctions", "target": "03-agt", "type": "SPECIALIZES_IN", "rationale": "Truthful auction mechanism design specializes game theory for private valuation environments."},
    {"id": "rel-06", "source": "03-distrib-02-byzantine-agreement-and-blockchains", "target": "03-distrib", "type": "SPECIALIZES_IN", "rationale": "BFT consensus specializes distributed fault tolerance against arbitrary adversarial corruption."},
    {"id": "rel-07", "source": "03-quantum-01-quantum-circuits-and-algorithms", "target": "03-quantum", "type": "SPECIALIZES_IN", "rationale": "Shor and Grover algorithms specialize quantum unitary state evolution for period finding and unstructured database search."},
    {"id": "rel-08", "source": "03-opt-02-riemannian-and-information-geometry", "target": "03-opt", "type": "SPECIALIZES_IN", "rationale": "Optimization on Riemannian manifolds specializes continuous gradient methods to curved non-Euclidean state spaces."},
    {"id": "rel-09", "source": "03-verif-03-program-logics-and-type-theory", "target": "03-verif", "type": "SPECIALIZES_IN", "rationale": "Separation logic specializes Hoare logic for modular reasoning over shared heap memory."},
    {"id": "rel-10", "source": "03-algebra-03-advanced-cryptographic-primitives", "target": "03-algebra", "type": "SPECIALIZES_IN", "rationale": "Lattice-based and post-quantum cryptography specialize algebraic number theory and ring structures."},
    {"id": "rel-11", "source": "03-info-02-channel-coding-and-capacity", "target": "03-info", "type": "SPECIALIZES_IN", "rationale": "Channel capacity bounds specialize Shannon entropy to reliable communication over noisy physical channels."},
    {"id": "rel-12", "source": "03-geom-02-topological-data-analysis-and-persistence", "target": "03-geom", "type": "SPECIALIZES_IN", "rationale": "Persistent homology specializes computational geometry by extracting multi-scale algebraic topological invariants."},

    # PREREQUISITE_OF
    {"id": "rel-13", "source": "00-math", "target": "00-graphs", "type": "PREREQUISITE_OF", "rationale": "Combinatorics, sets, relations, and proof methods form the axiomatic basis of graph theory."},
    {"id": "rel-14", "source": "00-ds", "target": "01-greedy", "type": "PREREQUISITE_OF", "rationale": "Priority queues, heaps, and disjoint-set union-find are required for Kruskal and Prim algorithms."},
    {"id": "rel-15", "source": "00-graphs", "target": "01-flows", "type": "PREREQUISITE_OF", "rationale": "Residual networks, augmenting paths, and cuts rely directly on graph representations."},
    {"id": "rel-16", "source": "00-sorting", "target": "01-dyc", "type": "PREREQUISITE_OF", "rationale": "Divide-and-conquer recurrences are introduced and analyzed through merge sort and quicksort."},
    {"id": "rel-17", "source": "01-lp", "target": "02-sdp-sos", "type": "PREREQUISITE_OF", "rationale": "Semidefinite programming and Sum-of-Squares hierarchies extend linear programming duality to positive semidefinite matrices."},
    {"id": "rel-18", "source": "01-lp", "target": "03-econ", "type": "PREREQUISITE_OF", "rationale": "Walrasian equilibrium prices and market clearing conditions are derived from linear programming duality and convex separation."},
    {"id": "rel-19", "source": "01-np", "target": "02-fpt", "type": "PREREQUISITE_OF", "rationale": "Fixed-parameter tractability provides exact algorithmic frameworks to solve NP-hard problems parameterized by structural invariants."},
    {"id": "rel-20", "source": "01-rand", "target": "02-streaming", "type": "PREREQUISITE_OF", "rationale": "Chernoff-Hoeffding concentration bounds and hash families are essential for sketching data streams."},
    {"id": "rel-21", "source": "01-flows", "target": "03-distrib", "type": "PREREQUISITE_OF", "rationale": "Network topology and max-flow min-cut duality underpin distributed communication capacity and fault-tolerant routing."},
    {"id": "rel-22", "source": "01-dyc", "target": "03-quantum", "type": "PREREQUISITE_OF", "rationale": "Quantum Fourier Transform and phase estimation follow recursive divide-and-conquer butterfly decompositions."},

    # HISTORICALLY_DERIVED_FROM
    {"id": "rel-23", "source": "01-dyc", "target": "00-sorting", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Divide-and-conquer formal paradigm was crystallized by von Neumann 1945 EDVAC Merge Sort analysis."},
    {"id": "rel-24", "source": "01-lp", "target": "00-math", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Linear programming originated in Kantorovich 1939 production planning and Dantzig 1947 Simplex algorithm."},
    {"id": "rel-25", "source": "03-computability", "target": "00-math", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Computability theory was founded by Alan Turing and Alonzo Church in 1936 to resolve Hilbert Entscheidungsproblem."},
    {"id": "rel-26", "source": "03-quantum", "target": "03-computability", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Feynman and Deutsch proposed quantum computers in the 1980s to simulate quantum physics beyond classical Turing bounds."},
    {"id": "rel-27", "source": "03-info", "target": "01-rand", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Claude Shannon founded information theory in 1948 by introducing entropy as probabilistic uncertainty."},
    {"id": "rel-28", "source": "03-agt", "target": "03-econ", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Algorithmic Game Theory emerged in the late 1990s as theoretical computer scientists analyzed Internet routing and auctions using Nash equilibria."},
    {"id": "rel-29", "source": "02-fine-grained", "target": "01-np", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Fine-grained complexity arose from the inability to prove P != NP, introducing conditional lower bounds based on SETH, 3SUM, and APSP."},
    {"id": "rel-30", "source": "03-phys", "target": "01-rand", "type": "HISTORICALLY_DERIVED_FROM", "rationale": "Markov Chain Monte Carlo and Gibbs sampling were derived from statistical mechanics models of spin glasses and Ising lattices."},

    # SHARES_MATHEMATICS_WITH
    {"id": "rel-31", "source": "01-flows", "target": "01-lp", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Network flow is a totally unimodular linear program whose dual corresponds to minimum cut."},
    {"id": "rel-32", "source": "02-flows-ipm", "target": "03-opt", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Almost-linear flow algorithms use interior-point log barriers and Laplacian system solvers on Riemannian energy surfaces."},
    {"id": "rel-33", "source": "02-embeddings", "target": "03-geom", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Metric embeddings (Bourgain, JL lemma) share high-dimensional convex geometry and metric space distortion bounds."},
    {"id": "rel-34", "source": "03-quantum", "target": "03-algebra", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Quantum computation uses tensor products, unitary matrices, and representation theory of finite abelian groups."},
    {"id": "rel-35", "source": "03-phys", "target": "03-evolutionary", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Simulated annealing and population dynamics share Boltzmann-Gibbs probability distributions and energy landscapes."},
    {"id": "rel-36", "source": "03-verif", "target": "03-log", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Automated theorem proving and SMT solvers share Boolean satisfiability (SAT), resolution, and propositional proof complexity."},
    {"id": "rel-37", "source": "03-info", "target": "02-streaming", "type": "SHARES_MATHEMATICS_WITH", "rationale": "Streaming space lower bounds are proven using Shannon mutual information and communication complexity."},
    {"id": "rel-38", "source": "04-hdx", "target": "03-geom", "type": "SHARES_MATHEMATICS_WITH", "rationale": "High-dimensional expanders share simplicial complex topology, Hodge theory, and spectral graph expansion."},

    # APPLIES_TO
    {"id": "rel-39", "source": "01-flows", "target": "03-econ", "type": "APPLIES_TO", "rationale": "Bipartite matching and max-flow compute maximum weight matchings in kidney exchange and student admissions."},
    {"id": "rel-40", "source": "02-online", "target": "03-agt", "type": "APPLIES_TO", "rationale": "No-regret online learning algorithms converge to coarse correlated equilibria in repeated matrix games."},
    {"id": "rel-41", "source": "02-streaming", "target": "03-distrib", "type": "APPLIES_TO", "rationale": "Count-Min sketch and HyperLogLog estimate telemetry cardinality in massive distributed edge nodes."},
    {"id": "rel-42", "source": "01-approx", "target": "03-geom", "type": "APPLIES_TO", "rationale": "Geometric approximation schemes (PTAS) solve Euclidean Traveling Salesperson and facility location problems."},
    {"id": "rel-43", "source": "03-verif", "target": "03-distrib", "type": "APPLIES_TO", "rationale": "Model checking and TLA+ formal verification prove safety and liveness invariants of Paxos and Raft protocols."},
    {"id": "rel-44", "source": "03-algebra", "target": "03-distrib", "type": "APPLIES_TO", "rationale": "Threshold signatures, secret sharing, and verifiable random functions secure distributed consensus."},
    {"id": "rel-45", "source": "03-opt", "target": "03-cogsci", "type": "APPLIES_TO", "rationale": "First-order convex and non-convex gradient descent underpins policy gradient and deep reinforcement learning."},
    {"id": "rel-46", "source": "02-matroids", "target": "03-info", "type": "APPLIES_TO", "rationale": "Matroid intersection computes optimal network coding and multi-source independent message capacities."},

    # INTERACTS_WITH
    {"id": "rel-47", "source": "01-np", "target": "03-log", "type": "INTERACTS_WITH", "rationale": "NP vs coNP and polynomial hierarchy collapse conjectures directly govern proof complexity lower bounds."},
    {"id": "rel-48", "source": "03-quantum", "target": "03-algebra", "type": "INTERACTS_WITH", "rationale": "Shor polynomial-time factoring quantum algorithm breaks RSA and discrete log classical cryptography."},
    {"id": "rel-49", "source": "03-distrib", "target": "03-agt", "type": "INTERACTS_WITH", "rationale": "Incentive-compatible consensus bridges Byzantine fault tolerance with rational game-theoretic miners."},
    {"id": "rel-50", "source": "02-fine-grained", "target": "03-geom", "type": "INTERACTS_WITH", "rationale": "3SUM conjecture proves quadratic lower bounds for planar affine degeneracy and segment intersection."},
    {"id": "rel-51", "source": "02-fpt", "target": "01-approx", "type": "INTERACTS_WITH", "rationale": "Parameterized approximation algorithms explore whether FPT algorithms can achieve approximation ratios impossible in polynomial time."},
    {"id": "rel-52", "source": "03-cogsci", "target": "03-agt", "type": "INTERACTS_WITH", "rationale": "Multi-agent reinforcement learning explores equilibrium emergence in decentralized competitive environments."},
    {"id": "rel-53", "source": "04-barriers", "target": "03-computability", "type": "INTERACTS_WITH", "rationale": "Relativization, natural proofs, and algebrization barriers circumscribe proof techniques separating complexity classes."},

    # UNLOCKS
    {"id": "rel-54", "source": "00-math", "target": "01-rand", "type": "UNLOCKS", "rationale": "Probability theory, Markov/Chebyshev inequalities unlock randomized algorithm analysis."},
    {"id": "rel-55", "source": "01-np", "target": "01-approx", "type": "UNLOCKS", "rationale": "NP-completeness unlocks the discipline of polynomial-time approximation algorithms for intractable problems."},
    {"id": "rel-56", "source": "01-flows", "target": "02-flows-ipm", "type": "UNLOCKS", "rationale": "Classical Ford-Fulkerson and push-relabel unlock interior point and Laplacian solvers for almost-linear-time max flow."},
    {"id": "rel-57", "source": "01-greedy", "target": "02-matroids", "type": "UNLOCKS", "rationale": "Greedy choice property unlocks matroid greedy, matroid intersection, and submodular optimization."},
    {"id": "rel-58", "source": "01-rand", "target": "02-sublinear", "type": "UNLOCKS", "rationale": "Random sampling and property testing unlock sublinear-time decision algorithms."},
    {"id": "rel-59", "source": "02-flows-ipm", "target": "04-flows-sssp", "type": "UNLOCKS", "rationale": "Almost-linear flow techniques directly unlock the FOCS 2022 / STOC 2025 negative weight SSSP breakthroughs."},
    {"id": "rel-60", "source": "02-online", "target": "04-ds-online", "type": "UNLOCKS", "rationale": "Online competitive analysis unlocks modern learning-augmented and dynamic data structure frontiers."},
    {"id": "rel-61", "source": "03-computability", "target": "04-space", "type": "UNLOCKS", "rationale": "Turing machine space bounds and Savitch theorem unlock L vs NL and log-space barrier frontiers."},

    # GENERALIZES
    {"id": "rel-62", "source": "02-sdp-sos", "target": "01-lp", "type": "GENERALIZES", "rationale": "Semidefinite programming optimizes linear functions over the spectrahedron cone, generalizing polyhedral linear programs."},
    {"id": "rel-63", "source": "02-matroids", "target": "01-greedy", "type": "GENERALIZES", "rationale": "Matroid independence systems formalize the exact necessary and sufficient structure for greedy optimality."},
    {"id": "rel-64", "source": "03-opt", "target": "01-lp", "type": "GENERALIZES", "rationale": "Continuous non-linear and convex optimization generalizes linear programming to arbitrary convex domains."},
    {"id": "rel-65", "source": "03-quantum", "target": "03-computability", "type": "GENERALIZES", "rationale": "Quantum Turing machines and circuit models generalize classical probabilistic computation with complex amplitudes."},
    {"id": "rel-66", "source": "02-fpt", "target": "01-np", "type": "GENERALIZES", "rationale": "Parameterized complexity generalizes NP-completeness into the W[1]-hierarchy and fine-grained kernelization."},
    {"id": "rel-67", "source": "03-econ", "target": "01-flows", "type": "GENERALIZES", "rationale": "Market equilibrium with linear utilities and Arrow-Debreu exchange generalizes maximum flow and circulation."},
    {"id": "rel-68", "source": "03-info", "target": "00-sorting", "type": "GENERALIZES", "rationale": "Shannon information-theoretic entropy generalizes comparison tree lower bounds log2(n!) to arbitrary message alphabets."},
    {"id": "rel-69", "source": "04-hdx", "target": "00-graphs", "type": "GENERALIZES", "rationale": "High-dimensional expanders generalize 1-dimensional graph spectral expansion to k-dimensional simplicial complexes."}
]

# 14 Disciplines
DISCIPLINES = [
    {
        "id": "03-econ", "code": "03.01", "name": "Economics & Market Design", "color": "#f59e0b", "icon": "[ECON]",
        "rootPillar": "01-lp", "monographPath": "03-beyond-tda/branches/01-economics-and-market-design/README.md",
        "pythonPath": "03-beyond-tda/branches/01-economics-and-market-design/market_design.py",
        "slidesPath": "slides/beyond-tda/01-economics-and-market-design.html",
        "description": "General equilibrium models (Arrow-Debreu), fair division (EF1, EFX), and principal-agent contract theory under moral hazard.",
        "subBranches": ["03-econ-01-general-equilibrium-and-markets", "03-econ-02-fair-division-and-social-choice", "03-econ-03-algorithmic-contract-theory"]
    },
    {
        "id": "03-agt", "code": "03.02", "name": "Algorithmic Game Theory & Mechanism Design", "color": "#eab308", "icon": "[AGT]",
        "rootPillar": "01-lp", "monographPath": "03-beyond-tda/branches/02-algorithmic-game-theory/README.md",
        "pythonPath": "03-beyond-tda/branches/02-algorithmic-game-theory/game_theory_algorithms.py",
        "slidesPath": "slides/beyond-tda/02-algorithmic-game-theory.html",
        "description": "PPAD-completeness of Nash equilibria, Price of Anarchy in selfish routing, and truthful VCG auction mechanisms.",
        "subBranches": ["03-agt-01-strategic-games-and-equilibria", "03-agt-02-complexity-of-equilibria", "03-agt-03-price-of-anarchy-and-congestion", "03-agt-04-mechanism-design-and-auctions"]
    },
    {
        "id": "03-distrib", "code": "03.03", "name": "Distributed Systems & Consensus", "color": "#f97316", "icon": "[DIST]",
        "rootPillar": "01-flows", "monographPath": "03-beyond-tda/branches/03-distributed-systems/README.md",
        "pythonPath": "03-beyond-tda/branches/03-distributed-systems/distributed_consensus.py",
        "slidesPath": "slides/beyond-tda/03-distributed-systems.html",
        "description": "FLP impossibility, Paxos and Raft State Machine Replication, PBFT consensus, and self-stabilizing networks.",
        "subBranches": ["03-distrib-01-classical-consensus-and-smr", "03-distrib-02-byzantine-agreement-and-blockchains", "03-distrib-03-self-stabilization-and-p2p"]
    },
    {
        "id": "03-quantum", "code": "03.04", "name": "Quantum Computation & Info", "color": "#a855f7", "icon": "[QTM]",
        "rootPillar": "01-dyc", "monographPath": "03-beyond-tda/branches/04-quantum-computation/README.md",
        "pythonPath": "03-beyond-tda/branches/04-quantum-computation/quantum_algorithms.py",
        "slidesPath": "slides/beyond-tda/04-quantum-computation.html",
        "description": "Quantum circuit model, Shor polynomial factoring, Grover quadratic search, CSS quantum error correction, and QMA.",
        "subBranches": ["03-quantum-01-quantum-circuits-and-algorithms", "03-quantum-02-quantum-information-and-error-correction", "03-quantum-03-hamiltonian-complexity-and-qma"]
    },
    {
        "id": "03-opt", "code": "03.05", "name": "Continuous Optimization & Manifolds", "color": "#fbbf24", "icon": "[OPT]",
        "rootPillar": "01-lp", "monographPath": "03-beyond-tda/branches/05-continuous-optimization/README.md",
        "pythonPath": "03-beyond-tda/branches/05-continuous-optimization/continuous_optimization.py",
        "slidesPath": "slides/beyond-tda/05-continuous-optimization.html",
        "description": "First-order gradient descent, Nesterov acceleration, Riemannian manifold optimization, and Wasserstein optimal transport.",
        "subBranches": ["03-opt-01-first-order-and-interior-point", "03-opt-02-riemannian-and-information-geometry", "03-opt-03-optimal-transport-and-wasserstein"]
    },
    {
        "id": "03-verif", "code": "03.06", "name": "Formal Verification & Program Logics", "color": "#3b82f6", "icon": "[VERIF]",
        "rootPillar": "01-bt", "monographPath": "03-beyond-tda/branches/06-formal-verification/README.md",
        "pythonPath": "03-beyond-tda/branches/06-formal-verification/verification_algorithms.py",
        "slidesPath": "slides/beyond-tda/06-formal-verification.html",
        "description": "CDCL SAT solving, SMT theories (DPLL(T)), abstract interpretation, model checking (LTL/CTL), and separation logic.",
        "subBranches": ["03-verif-01-sat-smt-and-decision-procedures", "03-verif-02-abstract-interpretation-and-model-checking", "03-verif-03-program-logics-and-type-theory"]
    },
    {
        "id": "03-algebra", "code": "03.07", "name": "Algebra, Number Theory & Cryptography", "color": "#6366f1", "icon": "[ALG]",
        "rootPillar": "01-dyc", "monographPath": "03-beyond-tda/branches/07-algebraic-algorithms/README.md",
        "pythonPath": "03-beyond-tda/branches/07-algebraic-algorithms/algebraic_algorithms.py",
        "slidesPath": "slides/beyond-tda/07-algebraic-algorithms.html",
        "description": "Berlekamp polynomial factorization, Lenstra-Lenstra-Lovasz (LLL) lattice basis reduction, and Learning With Errors (LWE).",
        "subBranches": ["03-algebra-01-symbolic-computation-and-polynomials", "03-algebra-02-computational-number-theory-and-lattices", "03-algebra-03-advanced-cryptographic-primitives"]
    },
    {
        "id": "03-info", "code": "03.08", "name": "Information Theory & Coding", "color": "#14b8a6", "icon": "[INF]",
        "rootPillar": "01-greedy", "monographPath": "03-beyond-tda/branches/08-information-theory/README.md",
        "pythonPath": "03-beyond-tda/branches/08-information-theory/information_theory.py",
        "slidesPath": "slides/beyond-tda/08-information-theory.html",
        "description": "Shannon entropy, Huffman coding, channel capacity, LDPC belief propagation, polar codes, and Kolmogorov complexity.",
        "subBranches": ["03-info-01-shannon-entropy-and-source-coding", "03-info-02-channel-coding-and-capacity", "03-info-03-algorithmic-information-and-kolmogorov"]
    },
    {
        "id": "03-geom", "code": "03.09", "name": "Computational Geometry & TDA", "color": "#84cc16", "icon": "[GEOM]",
        "rootPillar": "01-dyc", "monographPath": "03-beyond-tda/branches/09-computational-geometry/README.md",
        "pythonPath": "03-beyond-tda/branches/09-computational-geometry/computational_geometry.py",
        "slidesPath": "slides/beyond-tda/09-computational-geometry.html",
        "description": "Convex hulls, Voronoi/Delaunay triangulations, Vietoris-Rips filtration, and persistent homology persistence diagrams.",
        "subBranches": ["03-geom-01-discrete-and-computational-geometry", "03-geom-02-topological-data-analysis-and-persistence", "03-geom-03-geometric-deep-learning-and-sheaves"]
    },
    {
        "id": "03-log", "code": "03.10", "name": "Proof Complexity & Verifiable Computation", "color": "#ec4899", "icon": "[LOG]",
        "rootPillar": "01-np", "monographPath": "03-beyond-tda/branches/10-proof-complexity/README.md",
        "pythonPath": "03-beyond-tda/branches/10-proof-complexity/proof_complexity.py",
        "slidesPath": "slides/beyond-tda/10-proof-complexity.html",
        "description": "Propositional resolution width lower bounds, Cutting Planes, Nullstellensatz, and non-interactive zero-knowledge SNARKs.",
        "subBranches": ["03-log-01-propositional-proof-systems", "03-log-02-algebraic-and-geometric-proofs", "03-log-03-interactive-proofs-and-snarks"]
    },
    {
        "id": "03-phys", "code": "03.11", "name": "Statistical Physics & Random Structures", "color": "#06b6d4", "icon": "[PHYS]",
        "rootPillar": "01-rand", "monographPath": "03-beyond-tda/branches/11-statistical-physics/README.md",
        "pythonPath": "03-beyond-tda/branches/11-statistical-physics/statistical_physics.py",
        "slidesPath": "slides/beyond-tda/11-statistical-physics.html",
        "description": "Ising models, Glauber dynamics rapid mixing, coupling from the past, cavity method, and random graph phase transitions.",
        "subBranches": ["03-phys-01-spin-systems-and-gibbs-sampling", "03-phys-02-phase-transitions-and-percolation", "03-phys-03-disordered-systems-and-spin-glasses"]
    },
    {
        "id": "03-evolutionary", "code": "03.12", "name": "Evolutionary & Nature-Inspired Search", "color": "#10b981", "icon": "[EVO]",
        "rootPillar": "01-rand", "monographPath": "03-beyond-tda/branches/12-evolutionary-algorithms/README.md",
        "pythonPath": "03-beyond-tda/branches/12-evolutionary-algorithms/evolutionary_algorithms.py",
        "slidesPath": "slides/beyond-tda/12-evolutionary-algorithms.html",
        "description": "Theoretical runtime analysis of randomized search heuristics, drift analysis, CMA-ES, and multi-objective Pareto optimization.",
        "subBranches": ["03-evolutionary-01-randomized-search-heuristics", "03-evolutionary-02-estimation-of-distribution-algorithms", "03-evolutionary-03-multi-objective-and-continuous-search"]
    },
    {
        "id": "03-cogsci", "code": "03.13", "name": "Cognitive Science & Reinforcement Learning", "color": "#f43f5e", "icon": "[COG]",
        "rootPillar": "01-dp", "monographPath": "03-beyond-tda/branches/13-cognitive-science/README.md",
        "pythonPath": "03-beyond-tda/branches/13-cognitive-science/cognitive_algorithms.py",
        "slidesPath": "slides/beyond-tda/13-cognitive-science.html",
        "description": "Markov Decision Processes, temporal difference learning, policy gradient, deep Q-learning, and rational Bayesian inference.",
        "subBranches": ["03-cogsci-01-reinforcement-learning-foundations", "03-cogsci-02-bayesian-cognitive-models", "03-cogsci-03-neural-algorithmic-reasoning"]
    },
    {
        "id": "03-computability", "code": "03.14", "name": "Computability Theory & Mathematical Logic", "color": "#38bdf8", "icon": "[COMP]",
        "rootPillar": "00-math", "monographPath": "03-beyond-tda/branches/14-computability-theory/README.md",
        "pythonPath": "03-beyond-tda/branches/14-computability-theory/computability_algorithms.py",
        "slidesPath": "slides/beyond-tda/14-computability-theory.html",
        "description": "Turing degrees, Post problem, arithmetical hierarchy, Godel incompleteness, oracle computation, and model theory.",
        "subBranches": ["03-computability-01-turing-degrees-and-oracles", "03-computability-02-arithmetical-and-analytical-hierarchies", "03-computability-03-algorithmic-randomness-and-kolmogorov"]
    }
]

# Classification helper
def get_classification(node_id):
    if node_id.startswith("00-") or node_id in ("03-computability", "03-info"):
        return "Mathematical Foundation"
    elif node_id.startswith("01-") or node_id.startswith("02-") or node_id in ("03-geom", "03-opt", "03-algebra", "03-or"):
        return "Central Algorithmic Discipline"
    elif node_id in ("03-econ", "03-cogsci", "03-robotics", "03-bio", "03-db"):
        return "Application Domain"
    else:
        return "Algorithmic Intensive Neighbor"

for n in sp_data["nodes"]:
    if "knowledgeClassification" not in n:
        n["knowledgeClassification"] = get_classification(n["id"])

print("Ready to generate HTML.")

HTML_TEMPLATE_START = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>theory-of-algorithms — Academic Curriculum &amp; Yggdrasil 2.0 Interface</title>
  <style>
"""

HTML_TEMPLATE_MID = r"""  </style>
</head>
<body>

  <!-- Top Header & Primary Navigation -->
  <header class="top-header">
    <div class="brand-block">
      <div class="brand-logo">TDA</div>
      <div class="brand-title">
        <h1>theory-of-algorithms</h1>
        <p>From Undergraduate Foundations to Contemporary Theoretical Computer Science Research</p>
      </div>
    </div>

    <div class="view-switcher" role="tablist" aria-label="Primary Dashboard Experiences">
      <button id="tab-overview" class="view-btn active" onclick="switchMainView('overview')" role="tab" aria-selected="true">
        <span>◈ View 1: Universe Overview</span>
      </button>
      <button id="tab-explorer" class="view-btn" onclick="switchMainView('explorer')" role="tab" aria-selected="false">
        <span>☊ View 2: Branch Explorer</span>
      </button>
      <button id="tab-connections" class="view-btn" onclick="switchMainView('connections')" role="tab" aria-selected="false">
        <span>☍ View 3: Knowledge Connections</span>
      </button>
      <button id="tab-roadmap" class="view-btn" onclick="switchMainView('roadmap')" role="tab" aria-selected="false">
        <span>§ Topological Study DAG</span>
      </button>
      <button id="tab-timeline" class="view-btn" onclick="switchMainView('timeline')" role="tab" aria-selected="false">
        <span>¶ Algorithmic Timeline</span>
      </button>
    </div>

    <div class="header-actions">
      <a class="nav-pill" href="workspace/README.md">[WORK] Student Workspace</a>
      <a class="nav-pill" href="README.md">[DOCS] Repository Guide</a>
      <a class="nav-pill" href="slides/README.md">[SLIDES] HTML Lecture Slides</a>
      <a class="nav-pill" href="docs/curriculum-map.md">[MAP] Curriculum Map</a>
      <a class="nav-pill" href="docs/bibliography.md">[BIB] Bibliography</a>
      <a class="nav-pill" href="docs/audit/legacy-mathematics.md">[AUDIT] Math Audit</a>
      <button class="nav-pill" onclick="openTopicInspector(selectedNodeId)" style="border-color:var(--accent-primary);color:var(--accent-primary);">[▤ Topic Inspector]</button>
      <button class="nav-pill" id="theme-toggle-btn" onclick="toggleTheme()" title="Switch Dark / Light Mode">◑ Theme</button>
    </div>
  </header>

  <!-- Pinned Hierarchical Breadcrumbs Bar with Real-Time Search -->
  <nav class="yggdrasil-breadcrumb-bar" id="yggdrasil-breadcrumbs" aria-label="Hierarchical Breadcrumbs">
    <div class="breadcrumb-trail" id="breadcrumb-trail">
      <span class="crumb-link" onclick="switchMainView('overview')">◈ Yggdrasil Universe</span>
      <span class="crumb-sep">/</span>
      <span class="crumb-current">Universe Overview</span>
    </div>

    <div class="breadcrumb-actions">
      <div class="search-wrap">
        <input type="text" id="global-search-input" class="search-input" placeholder="Search algorithms, authors, DOIs, concepts..." oninput="handleGlobalSearch(this.value)" autocomplete="off" />
        <div id="search-results-dropdown" class="search-results-dropdown" style="display:none;"></div>
      </div>
      <select id="branch-quick-jump" class="branch-jump-select" onchange="jumpToBranch(this.value)">
        <option value="">Jump to Branch...</option>
      </select>
    </div>
  </nav>

  <!-- Stats Ribbon -->
  <section class="stats-ribbon">
    <div class="stat-card">
      <span class="stat-value">5 Stages (00 → 04)</span>
      <span class="stat-label">Foundations to Frontier</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">219 Verified Solutions</span>
      <span class="stat-label">Stages 00, 01, 02 · 100% Passing Python</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">14 Multiverse Branches</span>
      <span class="stat-label">60 Disciplinary Milestone Tiers</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">47 HTML Slide Decks</span>
      <span class="stat-label">100% Offline Interactive Presentations</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">8 Knowledge Relations</span>
      <span class="stat-label">69 Verified Cross-Paradigm Connections</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">42 Master Tests</span>
      <span class="stat-label">42/42 Unit Tests Certified</span>
    </div>
  </section>

  <!-- Main Dashboard Container -->
  <main class="dashboard-container">

    <!-- ==================== VIEW 1: UNIVERSE OVERVIEW ==================== -->
    <section id="view-overview" class="view-section active" aria-label="View 1: Universe Overview">
      <div class="view-hero">
        <h2>◈ View 1: Yggdrasil Universe Overview (Macro-Cosmos)</h2>
        <p>
          Immediate screen-space legibility at 100% desktop zoom (1920x1080) without manual zoom.
          The complete 5-stage intellectual hierarchy spans from <strong>Axiomatic Subterranean Roots</strong> (Stage 00) through the <strong>Sacred Golden Trunk</strong> (Stage 01 Core TDA) and <strong>The Great Boughs</strong> (Stage 02 Advanced TDA) into <strong>14 Specialized Disciplinary Multiverse Branches</strong> (Stage 03) and <strong>The Research Canopy</strong> (Stage 04 Doctoral Frontiers).
          Sub-branches are collapsed into their respective discipline cards with live badge counters. Click any branch card to drill down into the <strong>Branch Explorer</strong> or click any node to open the <strong>Topic Inspector</strong>.
        </p>

        <div class="overview-toolbar">
          <div class="tier-filter-group" id="overview-tier-filters">
            <button class="tier-btn active" data-tier="all" onclick="filterOverviewTier('all')">[ALL] Entire Universe</button>
            <button class="tier-btn" data-tier="stage-00" onclick="filterOverviewTier('stage-00')">[STAGE 0] Axiomatic Roots</button>
            <button class="tier-btn" data-tier="stage-01" onclick="filterOverviewTier('stage-01')">[STAGE 1] Golden Trunk</button>
            <button class="tier-btn" data-tier="stage-02" onclick="filterOverviewTier('stage-02')">[STAGE 2] Advanced Boughs</button>
            <button class="tier-btn" data-tier="stage-03" onclick="filterOverviewTier('stage-03')">[STAGE 3] 14 Disciplines</button>
            <button class="tier-btn" data-tier="stage-04" onclick="filterOverviewTier('stage-04')">[STAGE 4] Doctoral Canopy</button>
          </div>
          <div style="display:flex;gap:0.5rem;align-items:center;">
            <button class="nav-pill" onclick="switchMainView('explorer')">☊ Open Branch Explorer</button>
            <button class="nav-pill" onclick="switchMainView('connections')">☍ View 8 Knowledge Relations</button>
            <button class="nav-pill" onclick="openTopicInspector(selectedNodeId)" style="border-color:var(--accent-primary);color:var(--accent-primary);">[▤ Dossier]</button>
          </div>
        </div>
      </div>

      <div class="macro-canvas-wrap">
        <svg id="macro-universe-svg" class="macro-svg" viewBox="0 0 1800 950" preserveAspectRatio="xMidYMid meet">
          <defs>
            <filter id="glow-gold" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="6" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
            <filter id="glow-branch" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="5" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
            <linearGradient id="trunk-grad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#fbbf24" stop-opacity="0.9" />
              <stop offset="100%" stop-color="#d97706" stop-opacity="0.9" />
            </linearGradient>
          </defs>
          <g id="macro-grid"></g>
          <g id="macro-conduits"></g>
          <g id="macro-nodes"></g>
        </svg>
      </div>

      <!-- Disciplinary Branch Showcase Grid -->
      <div class="branch-directory-wrap">
        <div class="branch-directory-header">
          <div>
            <h3>◈ The 14 Disciplinary Multiverse Branches — Comprehensive Architecture</h3>
            <p style="font-size:0.84rem;color:var(--text-muted);margin-top:0.2rem;">
              Select any branch to drill down into its dedicated Buchheim hierarchical subtree in the Branch Explorer.
            </p>
          </div>
          <span class="directory-counter-pill" id="branch-count-pill" style="font-size:0.8rem;font-weight:700;color:var(--accent-primary);background:var(--bg-card);border:1px solid var(--border-color);padding:0.3rem 0.7rem;border-radius:6px;">14 Active Disciplines</span>
        </div>
        <div class="branch-grid" id="overview-branch-grid">
          <!-- Dynamically populated -->
        </div>
      </div>
    </section>

    <!-- ==================== VIEW 2: BRANCH EXPLORER ==================== -->
    <section id="view-explorer" class="view-section" aria-label="View 2: Branch Explorer">
      <div class="explorer-toolbar">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.6rem;">
          <div>
            <h2 style="font-size:1.25rem;font-weight:700;color:var(--text-primary);">☊ View 2: Disciplinary Branch Explorer (Subtree Drill-Down)</h2>
            <p style="font-size:0.82rem;color:var(--text-muted);">
              Collision-free hierarchical Buchheim-Jünger-Leipert layout computed dynamically for each selected discipline subtree (clearance &ge; 48px).
            </p>
          </div>
          <div style="display:flex;gap:0.4rem;">
            <button class="nav-pill" onclick="navigateSiblingBranch(-1)">&larr; Prev Branch</button>
            <button class="nav-pill" onclick="navigateSiblingBranch(1)">Next Branch &rarr;</button>
          </div>
        </div>

        <div class="branch-pills-row" id="explorer-branch-pills">
          <!-- Populated dynamically -->
        </div>

        <div class="active-branch-banner" id="active-branch-banner">
          <!-- Populated dynamically -->
        </div>
      </div>

      <div class="explorer-canvas-wrap" id="explorer-canvas-wrap">
        <!-- Floating HUD -->
        <div class="canvas-hud">
          <button class="hud-btn" onclick="zoomExplorer(0.8)" title="Zoom In">[+] In</button>
          <button class="hud-btn" onclick="zoomExplorer(1.25)" title="Zoom Out">[−] Out</button>
          <button class="hud-btn" onclick="resetExplorerZoom()" title="Reset Zoom">[1:1] Reset</button>
          <button class="hud-btn" onclick="fitExplorerView()" title="Fit to Viewport">[Fit View]</button>
          <button class="hud-btn" onclick="toggleCanvasFullscreen()" title="Toggle Fullscreen">[⛶ Fullscreen]</button>
          <button class="hud-btn" onclick="openTopicInspector(selectedNodeId)" style="color:var(--accent-primary);border-color:var(--accent-primary);">[▤ Dossier]</button>
        </div>

        <!-- Floating Minimap -->
        <div class="canvas-minimap" id="explorer-minimap" title="Minimap Overview (Click to Pan)">
          <svg id="minimap-svg" class="minimap-svg" viewBox="0 0 1600 700"></svg>
          <div class="minimap-viewport-box" id="minimap-viewport-box"></div>
        </div>

        <svg id="explorer-svg" class="explorer-svg" viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid meet">
          <defs>
            <filter id="exp-glow-gold" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="6" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
            <filter id="exp-glow-branch" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="5" result="blur" />
              <feMerge>
                <feMergeNode in="blur" />
                <feMergeNode in="SourceGraphic" />
              </feMerge>
            </filter>
          </defs>
          <g id="explorer-grid"></g>
          <g id="explorer-conduits"></g>
          <g id="explorer-nodes"></g>
        </svg>
      </div>
    </section>

    <!-- ==================== VIEW 3: KNOWLEDGE CONNECTIONS ==================== -->
    <section id="view-connections" class="view-section" aria-label="View 3: Knowledge Connections">
      <div class="connections-toolbar">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.6rem;">
          <div>
            <h2 style="font-size:1.25rem;font-weight:700;color:var(--text-primary);">☍ View 3: Knowledge Connections &amp; Typed Relationships</h2>
            <p style="font-size:0.82rem;color:var(--text-muted);">
              Interactive graph rendering of the 8 authenticated theoretical relationships across computer science. Toggle relation filters or click any edge to inspect its formal mathematical rationale.
            </p>
          </div>
          <div style="display:flex;gap:0.4rem;align-items:center;">
            <button class="nav-pill" onclick="toggleAllRelationships(true)">Enable All (8)</button>
            <button class="nav-pill" onclick="toggleAllRelationships(false)">Clear All</button>
          </div>
        </div>

        <div class="rel-filters-row" id="rel-filter-buttons">
          <!-- Populated dynamically -->
        </div>
      </div>

      <div class="connections-workspace">
        <div class="connections-canvas-wrap">
          <svg id="connections-svg" class="connections-svg" viewBox="0 0 1600 800" preserveAspectRatio="xMidYMid meet">
            <defs>
              <!-- Arrow markers for each relationship type -->
              <marker id="arrow-SPECIALIZES_IN" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#c084fc" />
              </marker>
              <marker id="arrow-PREREQUISITE_OF" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#f59e0b" />
              </marker>
              <marker id="arrow-HISTORICALLY_DERIVED_FROM" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#f97316" />
              </marker>
              <marker id="arrow-SHARES_MATHEMATICS_WITH" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#06b6d4" />
              </marker>
              <marker id="arrow-APPLIES_TO" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#10b981" />
              </marker>
              <marker id="arrow-INTERACTS_WITH" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#38bdf8" />
              </marker>
              <marker id="arrow-UNLOCKS" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#818cf8" />
              </marker>
              <marker id="arrow-GENERALIZES" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
                <polygon points="0 1.5, 7 4.5, 0 7.5" fill="#fb7185" />
              </marker>
            </defs>
            <g id="conn-grid"></g>
            <g id="conn-edges"></g>
            <g id="conn-nodes"></g>
          </svg>
        </div>

        <!-- Visual Path Explanation Panel -->
        <aside class="path-explanation-panel" id="path-explanation-panel">
          <div class="path-panel-header">
            <span class="path-panel-title">☍ Knowledge Path Explanation</span>
            <button class="nav-pill" onclick="resetPathExplanation()" style="padding:0.2rem 0.5rem;font-size:0.75rem;">Reset</button>
          </div>
          <div class="path-panel-body" id="path-explanation-content">
            <p class="path-placeholder">
              Select or hover any typed relationship edge in the graph to inspect its source, target, and formal mathematical rationale.
            </p>
          </div>
        </aside>
      </div>
    </section>

"""

print("Defined HTML template start and view structures.")

HTML_DRAWER_AND_FOOTER = r"""
    <!-- ==================== VIEW 4: TOPIC INSPECTOR SLIDE-OUT DRAWER ==================== -->
    <aside id="topic-inspector-drawer" class="slide-drawer" aria-live="polite">
      <div class="drawer-header">
        <div class="drawer-header-title" id="inspector-header-title">◈ Topic Telemetry &amp; Primary Artifact Dossier</div>
        <button class="drawer-close-btn" onclick="closeDrawer()">✕ Close</button>
      </div>
      <div class="drawer-body" id="topic-inspector-content">
        <!-- Dynamically populated -->
      </div>
    </aside>

    <div id="drawer-backdrop" class="drawer-backdrop" onclick="closeDrawer()"></div>
  </main>

  <footer class="app-footer">
    <div><strong>Theory of Algorithms</strong> &mdash; Rigorous Academic Curriculum, Research Universe &amp; Interactive Yggdrasil 2.0</div>
    <div>Verified through November 2026 &middot; Pure Vanilla Offline Execution &middot; Zero Remote Dependencies</div>
  </footer>
"""

print("Defined drawer and footer templates.")

# Write the Master Assembly Script
CSS_CONTENT = r"""
    :root {
      --bg-primary: #080c16;
      --bg-secondary: #0e1626;
      --bg-card: #141e33;
      --bg-elevated: #1b2844;
      --text-primary: #f8fafc;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --border-color: #243452;
      --border-focus: #38bdf8;
      --accent-primary: #38bdf8;
      --accent-secondary: #818cf8;
      --accent-emerald: #34d399;
      --accent-amber: #fbbf24;
      --accent-rose: #fb7185;
      --accent-purple: #c084fc;
      --shadow-lg: 0 16px 36px rgba(0, 0, 0, 0.55);
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, monospace;
      --font-serif: 'Merriweather', 'Georgia', serif;

      /* 8 Relationship Colors */
      --rel-specializes: #c084fc;
      --rel-prereq: #f59e0b;
      --rel-history: #f97316;
      --rel-math: #06b6d4;
      --rel-applies: #10b981;
      --rel-interacts: #38bdf8;
      --rel-unlocks: #818cf8;
      --rel-generalizes: #fb7185;

      /* Branch Colors */
      --branch-econ: #f59e0b;
      --branch-agt: #eab308;
      --branch-distrib: #f97316;
      --branch-quantum: #a855f7;
      --branch-opt: #fbbf24;
      --branch-verif: #3b82f6;
      --branch-algebra: #6366f1;
      --branch-info: #14b8a6;
      --branch-geom: #84cc16;
      --branch-log: #ec4899;
      --branch-phys: #06b6d4;
      --branch-evolutionary: #10b981;
      --branch-cogsci: #f43f5e;
      --branch-computability: #38bdf8;
    }

    [data-theme="light"] {
      --bg-primary: #f8fafc;
      --bg-secondary: #ffffff;
      --bg-card: #ffffff;
      --bg-elevated: #f1f5f9;
      --text-primary: #0f172a;
      --text-secondary: #334155;
      --text-muted: #64748b;
      --border-color: #cbd5e1;
      --border-focus: #0284c7;
      --accent-primary: #0284c7;
      --accent-secondary: #4f46e5;
      --accent-emerald: #059669;
      --accent-amber: #d97706;
      --accent-rose: #e11d48;
      --accent-purple: #7c3aed;
      --shadow-lg: 0 10px 25px rgba(15, 23, 42, 0.08);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background-color: var(--bg-primary);
      color: var(--text-primary);
      font-family: var(--font-sans);
      line-height: 1.6;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    a { color: var(--accent-primary); text-decoration: none; }
    a:hover { text-decoration: underline; }

    /* Top Header & Navigation */
    header.top-header {
      background-color: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 0.8rem 1.8rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .brand-block { display: flex; align-items: center; gap: 0.9rem; }
    .brand-logo {
      background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
      color: #080c16;
      font-weight: 800;
      font-size: 1.15rem;
      padding: 0.35rem 0.65rem;
      border-radius: 6px;
      letter-spacing: 0.05em;
    }
    .brand-title h1 { font-size: 1.15rem; font-weight: 700; color: var(--text-primary); }
    .brand-title p { font-size: 0.8rem; color: var(--text-muted); }

    .view-switcher {
      display: flex;
      background-color: var(--bg-primary);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.25rem;
      gap: 0.25rem;
    }
    .view-btn {
      background: none;
      border: none;
      color: var(--text-secondary);
      font-size: 0.82rem;
      font-weight: 600;
      padding: 0.45rem 0.9rem;
      border-radius: 6px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.45rem;
      transition: all 0.15s ease;
    }
    .view-btn:hover { background-color: var(--bg-elevated); color: var(--text-primary); }
    .view-btn.active {
      background-color: var(--accent-primary);
      color: #080c16;
      box-shadow: 0 2px 8px rgba(56, 189, 248, 0.35);
    }

    .header-actions { display: flex; align-items: center; gap: 0.5rem; flex-wrap: wrap; }
    .nav-pill {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.78rem;
      font-weight: 600;
      padding: 0.35rem 0.75rem;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }
    .nav-pill:hover {
      background-color: var(--bg-elevated);
      color: var(--text-primary);
      border-color: var(--accent-primary);
      text-decoration: none;
    }

    /* Pinned Breadcrumbs Bar */
    .yggdrasil-breadcrumb-bar {
      background-color: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 0.55rem 1.8rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.8rem;
      position: sticky;
      top: 0;
      z-index: 90;
      box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .breadcrumb-trail {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      font-size: 0.84rem;
      color: var(--text-muted);
    }
    .crumb-link {
      color: var(--accent-primary);
      cursor: pointer;
      font-weight: 500;
    }
    .crumb-link:hover { text-decoration: underline; }
    .crumb-sep { color: var(--text-muted); opacity: 0.5; }
    .crumb-current { color: var(--text-primary); font-weight: 600; }

    .breadcrumb-actions {
      display: flex;
      align-items: center;
      gap: 0.6rem;
      position: relative;
    }
    .search-wrap { position: relative; }
    .search-input {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      font-size: 0.82rem;
      padding: 0.4rem 0.85rem;
      border-radius: 6px;
      width: 260px;
      outline: none;
      transition: border-color 0.15s ease;
    }
    .search-input:focus { border-color: var(--accent-primary); box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2); }
    .search-results-dropdown {
      position: absolute;
      top: 100%;
      left: 0;
      right: 0;
      margin-top: 0.35rem;
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      max-height: 380px;
      overflow-y: auto;
      z-index: 200;
      box-shadow: var(--shadow-lg);
    }
    .search-result-item {
      padding: 0.55rem 0.85rem;
      border-bottom: 1px solid var(--border-color);
      cursor: pointer;
      display: flex;
      flex-direction: column;
      gap: 0.2rem;
    }
    .search-result-item:hover { background-color: var(--bg-elevated); }
    .search-result-header { display: flex; justify-content: space-between; align-items: center; }
    .search-result-code { font-size: 0.75rem; font-weight: 700; color: var(--accent-primary); }
    .search-result-stage { font-size: 0.7rem; color: var(--text-muted); }
    .search-result-title { font-size: 0.85rem; font-weight: 600; color: var(--text-primary); }

    .branch-jump-select {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      font-size: 0.82rem;
      padding: 0.4rem 0.75rem;
      border-radius: 6px;
      cursor: pointer;
      outline: none;
    }

    /* Stats Ribbon */
    .stats-ribbon {
      background-color: var(--bg-primary);
      border-bottom: 1px solid var(--border-color);
      padding: 0.75rem 1.8rem;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 1rem;
    }
    .stat-card {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.65rem 0.95rem;
      display: flex;
      flex-direction: column;
    }
    .stat-value { font-size: 1.05rem; font-weight: 700; color: var(--accent-primary); }
    .stat-label { font-size: 0.75rem; color: var(--text-muted); margin-top: 0.15rem; }

    /* Dashboard Container & Views */
    main.dashboard-container { flex: 1; display: flex; flex-direction: column; position: relative; }
    .view-section { display: none; width: 100%; flex: 1; }
    .view-section.active { display: flex; flex-direction: column; }

    /* Hero Banners */
    .view-hero {
      background-color: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 1.2rem 1.8rem;
    }
    .view-hero h2 { font-size: 1.35rem; font-weight: 700; color: var(--text-primary); margin-bottom: 0.4rem; }
    .view-hero p { font-size: 0.88rem; color: var(--text-secondary); max-width: 1300px; line-height: 1.5; }

    /* View 1: Universe Overview */
    .overview-toolbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.8rem;
      margin-top: 1rem;
    }
    .tier-filter-group { display: flex; flex-wrap: wrap; gap: 0.4rem; }
    .tier-btn {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.76rem;
      font-weight: 600;
      padding: 0.32rem 0.65rem;
      border-radius: 5px;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .tier-btn:hover { background-color: var(--bg-elevated); color: var(--text-primary); }
    .tier-btn.active {
      background-color: var(--accent-amber);
      color: #080c16;
      border-color: var(--accent-amber);
    }

    .macro-canvas-wrap {
      width: 100%;
      height: 720px;
      background-color: var(--bg-primary);
      position: relative;
      overflow: hidden;
      border-bottom: 1px solid var(--border-color);
    }
    .macro-svg {
      width: 100%;
      height: 100%;
      display: block;
    }

    /* View 2: Branch Explorer */
    .explorer-toolbar {
      background-color: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 0.8rem 1.8rem;
      display: flex;
      flex-direction: column;
      gap: 0.8rem;
    }
    .branch-pills-row {
      display: flex;
      gap: 0.4rem;
      overflow-x: auto;
      padding-bottom: 0.4rem;
    }
    .branch-pill {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.75rem;
      font-weight: 600;
      padding: 0.35rem 0.7rem;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }
    .branch-pill:hover { background-color: var(--bg-elevated); color: var(--text-primary); }
    .branch-pill.active {
      background-color: var(--pill-color, var(--accent-primary));
      color: #080c16;
      border-color: var(--pill-color, var(--accent-primary));
      font-weight: 700;
    }

    .active-branch-banner {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      border-left: 5px solid var(--active-branch-color, var(--accent-amber));
      border-radius: 8px;
      padding: 0.85rem 1.2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .banner-title-block h3 { font-size: 1.15rem; color: var(--text-primary); font-weight: 700; }
    .banner-title-block p { font-size: 0.82rem; color: var(--text-secondary); margin-top: 0.2rem; }
    .banner-origin-pill {
      display: inline-block;
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--accent-amber);
      background-color: rgba(251, 191, 36, 0.12);
      border: 1px solid rgba(251, 191, 36, 0.35);
      border-radius: 4px;
      padding: 0.15rem 0.5rem;
      margin-bottom: 0.25rem;
    }
    .banner-actions { display: flex; gap: 0.5rem; flex-wrap: wrap; }

    .explorer-canvas-wrap {
      width: 100%;
      height: 700px;
      background-color: var(--bg-primary);
      position: relative;
      overflow: hidden;
      cursor: grab;
      border-bottom: 1px solid var(--border-color);
    }
    .explorer-canvas-wrap:active { cursor: grabbing; }
    .explorer-svg { width: 100%; height: 100%; display: block; }

    /* Canvas Floating HUD */
    .canvas-hud {
      position: absolute;
      top: 16px;
      right: 20px;
      display: flex;
      gap: 0.4rem;
      background: rgba(14, 22, 38, 0.88);
      backdrop-filter: blur(8px);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.35rem 0.55rem;
      z-index: 30;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
    }
    .hud-btn {
      background: none;
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.75rem;
      font-weight: 600;
      padding: 0.3rem 0.6rem;
      border-radius: 5px;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .hud-btn:hover { background-color: var(--bg-elevated); color: var(--text-primary); border-color: var(--accent-primary); }

    /* Minimap Component */
    .canvas-minimap {
      position: absolute;
      bottom: 20px;
      right: 20px;
      width: 220px;
      height: 120px;
      background: rgba(8, 12, 22, 0.92);
      backdrop-filter: blur(8px);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      overflow: hidden;
      z-index: 30;
      box-shadow: var(--shadow-lg);
      cursor: pointer;
    }
    .minimap-svg { width: 100%; height: 100%; display: block; }
    .minimap-viewport-box {
      position: absolute;
      border: 2px solid var(--accent-primary);
      background: rgba(56, 189, 248, 0.15);
      border-radius: 3px;
      pointer-events: none;
    }

    /* View 3: Knowledge Connections */
    .connections-toolbar {
      background-color: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 0.85rem 1.8rem;
      display: flex;
      flex-direction: column;
      gap: 0.8rem;
    }
    .rel-filters-row {
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      align-items: center;
    }
    .rel-filter-btn {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.75rem;
      font-weight: 600;
      padding: 0.35rem 0.7rem;
      border-radius: 6px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      transition: all 0.15s ease;
    }
    .rel-filter-btn:hover { background-color: var(--bg-elevated); color: var(--text-primary); }
    .rel-filter-btn.active {
      background-color: var(--rel-color, var(--accent-secondary));
      color: #080c16;
      border-color: var(--rel-color, var(--accent-secondary));
      font-weight: 700;
    }
    .rel-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background-color: var(--rel-color, var(--accent-primary));
    }

    .connections-workspace {
      display: flex;
      flex: 1;
      min-height: 720px;
      position: relative;
    }
    .connections-canvas-wrap {
      flex: 1;
      height: 720px;
      background-color: var(--bg-primary);
      position: relative;
      overflow: hidden;
      border-right: 1px solid var(--border-color);
    }
    .connections-svg { width: 100%; height: 100%; display: block; }

    /* Visual Path Explanation Panel */
    .path-explanation-panel {
      width: 440px;
      background-color: var(--bg-secondary);
      border-left: 1px solid var(--border-color);
      display: flex;
      flex-direction: column;
      overflow-y: auto;
    }
    .path-panel-header {
      padding: 1rem 1.2rem;
      border-bottom: 1px solid var(--border-color);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .path-panel-title { font-size: 0.95rem; font-weight: 700; color: var(--text-primary); }
    .path-panel-body { padding: 1.2rem; display: flex; flex-direction: column; gap: 1rem; }
    .path-placeholder { color: var(--text-muted); font-size: 0.85rem; line-height: 1.5; font-style: italic; }

    .path-flow-card {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }
    .path-nodes-flow {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.5rem;
    }
    .path-node-box {
      width: 100%;
      background-color: var(--bg-elevated);
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 0.6rem 0.85rem;
      cursor: pointer;
    }
    .path-node-box:hover { border-color: var(--accent-primary); }
    .path-node-code { font-size: 0.72rem; font-weight: 700; color: var(--accent-primary); }
    .path-node-title { font-size: 0.88rem; font-weight: 600; color: var(--text-primary); }
    .path-rel-badge {
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 700;
      color: #080c16;
      background-color: var(--badge-color, var(--accent-primary));
      padding: 0.25rem 0.75rem;
      border-radius: 20px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }
    .path-rationale-box {
      background-color: var(--bg-elevated);
      border-left: 3px solid var(--badge-color, var(--accent-primary));
      border-radius: 4px;
      padding: 0.75rem;
      font-size: 0.84rem;
      line-height: 1.5;
      color: var(--text-secondary);
    }
    .path-action-btns { display: flex; gap: 0.5rem; margin-top: 0.4rem; }

    /* Disciplinary Branch Directory Grid (View 1 & Showcase) */
    .branch-directory-wrap {
      padding: 2rem 1.8rem;
      background-color: var(--bg-primary);
      border-top: 1px solid var(--border-color);
    }
    .branch-directory-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1.4rem;
    }
    .branch-directory-header h3 { font-size: 1.2rem; font-weight: 700; color: var(--text-primary); }
    .branch-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 1.2rem;
    }
    .branch-card {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      border-top: 4px solid var(--card-color, var(--accent-primary));
      border-radius: 8px;
      padding: 1.2rem;
      display: flex;
      flex-direction: column;
      gap: 0.8rem;
      box-shadow: 0 4px 12px rgba(0,0,0,0.1);
      transition: transform 0.15s ease, border-color 0.15s ease;
    }
    .branch-card:hover {
      transform: translateY(-3px);
      border-color: var(--card-color, var(--accent-primary));
      box-shadow: var(--shadow-lg);
    }
    .branch-card-header { display: flex; justify-content: space-between; align-items: flex-start; }
    .branch-card-icon {
      font-size: 0.8rem;
      font-weight: 800;
      color: var(--card-color, var(--accent-primary));
      background: rgba(255,255,255,0.05);
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
    }
    .branch-card-title { font-size: 1.05rem; font-weight: 700; color: var(--text-primary); }
    .branch-card-divergence {
      font-size: 0.75rem;
      color: var(--accent-amber);
      font-weight: 600;
    }
    .branch-card-desc { font-size: 0.82rem; color: var(--text-secondary); line-height: 1.45; }
    .branch-card-sublist {
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
      border-top: 1px solid var(--border-color);
      padding-top: 0.6rem;
    }
    .branch-sub-item {
      font-size: 0.78rem;
      color: var(--text-muted);
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }
    .branch-sub-item:hover { color: var(--accent-primary); text-decoration: underline; }
    .branch-card-actions {
      display: flex;
      gap: 0.5rem;
      margin-top: auto;
      padding-top: 0.6rem;
      border-top: 1px solid var(--border-color);
    }

    /* View 4: Topic Inspector Slide-Out Drawer */
    .slide-drawer {
      position: fixed;
      top: 0;
      right: -600px;
      width: 580px;
      max-width: 90vw;
      height: 100vh;
      background-color: var(--bg-secondary);
      border-left: 1px solid var(--border-color);
      box-shadow: -10px 0 35px rgba(0, 0, 0, 0.65);
      z-index: 1000;
      display: flex;
      flex-direction: column;
      transition: right 0.28s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .slide-drawer.open { right: 0; }
    .drawer-backdrop {
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background: rgba(0, 0, 0, 0.55);
      backdrop-filter: blur(3px);
      z-index: 999;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.25s ease;
    }
    .drawer-backdrop.open { opacity: 1; pointer-events: auto; }

    .drawer-header {
      padding: 1.2rem 1.6rem;
      border-bottom: 1px solid var(--border-color);
      display: flex;
      justify-content: space-between;
      align-items: center;
      background-color: var(--bg-elevated);
    }
    .drawer-header-title { font-size: 1.05rem; font-weight: 700; color: var(--text-primary); }
    .drawer-close-btn {
      background: none;
      border: 1px solid var(--border-color);
      color: var(--text-muted);
      font-size: 0.8rem;
      font-weight: 600;
      padding: 0.35rem 0.65rem;
      border-radius: 5px;
      cursor: pointer;
    }
    .drawer-close-btn:hover { background-color: var(--bg-card); color: var(--text-primary); }
    .drawer-body {
      flex: 1;
      padding: 1.6rem;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 1.4rem;
    }

    .dossier-pill-row { display: flex; flex-wrap: wrap; gap: 0.4rem; align-items: center; }
    .dossier-stage-pill {
      font-size: 0.72rem;
      font-weight: 700;
      padding: 0.2rem 0.55rem;
      border-radius: 4px;
      background-color: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: var(--accent-primary);
    }
    .dossier-classification-pill {
      font-size: 0.72rem;
      font-weight: 700;
      padding: 0.2rem 0.55rem;
      border-radius: 4px;
      background-color: rgba(168, 85, 247, 0.12);
      border: 1px solid rgba(168, 85, 247, 0.35);
      color: var(--accent-purple);
    }

    .dossier-section {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .dossier-section h4 {
      font-size: 0.85rem;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      border-bottom: 1px solid var(--border-color);
      padding-bottom: 0.35rem;
    }
    .dossier-section p { font-size: 0.86rem; color: var(--text-secondary); line-height: 1.5; }

    .chip-list { display: flex; flex-wrap: wrap; gap: 0.4rem; }
    .nav-chip {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.76rem;
      font-weight: 600;
      padding: 0.25rem 0.6rem;
      border-radius: 5px;
      cursor: pointer;
    }
    .nav-chip:hover { border-color: var(--accent-primary); color: var(--text-primary); }

    .resource-links-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.55rem;
    }
    .resource-link-btn {
      background-color: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      font-size: 0.78rem;
      font-weight: 600;
      padding: 0.5rem 0.75rem;
      border-radius: 6px;
      text-align: center;
      transition: all 0.15s ease;
      display: inline-block;
    }
    .resource-link-btn:hover {
      background-color: var(--bg-elevated);
      border-color: var(--accent-primary);
      text-decoration: none;
    }

    /* Footer */
    footer.app-footer {
      background-color: var(--bg-secondary);
      border-top: 1px solid var(--border-color);
      padding: 1.2rem 1.8rem;
      font-size: 0.8rem;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.8rem;
    }

    /* Responsive adjustments */
    @media (max-width: 1024px) {
      .connections-workspace { flex-direction: column; }
      .path-explanation-panel { width: 100%; height: 320px; }
      .search-input { width: 180px; }
    }
"""

def generate_master_index():
    print("Beginning master index.html assembly...")

    # Master CSS embedded directly

    css_content = CSS_CONTENT

    # Embed JSON blocks
    embedded_timeline = json.dumps(tl_data)
    embedded_study_path = json.dumps(sp_data)
    embedded_relationships = json.dumps(RELATIONSHIPS)

    # JavaScript Engine
    js_content = r"""
    /* Data Initialization */
    let TIMELINE_DATA = JSON.parse(document.getElementById('embedded-timeline-data').textContent);
    let STUDY_PATH_DATA = JSON.parse(document.getElementById('embedded-study-path-data').textContent);
    let RELATIONSHIPS_DATA = JSON.parse(document.getElementById('embedded-relationships-data').textContent);

    const DISCIPLINES = """ + json.dumps(DISCIPLINES) + r""";
    const DISCIPLINE_MAP = {};
    DISCIPLINES.forEach(d => { DISCIPLINE_MAP[d.id] = d; });

    let currentMainView = 'overview';
    let activeBranchId = '03-econ';
    let selectedNodeId = '00-math';
    let selectedMilestoneId = TIMELINE_DATA.length > 2 ? TIMELINE_DATA[TIMELINE_DATA.length - 2].id : TIMELINE_DATA[0].id;
    let activeOverviewTier = 'all';
    let activeRelationshipTypes = new Set(['SPECIALIZES_IN', 'PREREQUISITE_OF', 'HISTORICALLY_DERIVED_FROM', 'SHARES_MATHEMATICS_WITH', 'APPLIES_TO', 'INTERACTS_WITH', 'UNLOCKS', 'GENERALIZES']);
    let activeConnectionsStage = 'all';
    let searchQuery = '';

    let explorerCamera = { scale: 1.0, panX: 0, panY: 0 };
    let isExplorerPanning = false;
    let panStartX = 0;
    let panStartY = 0;

    /* Theme Management (WCAG AA Compliant) */
    function toggleTheme() {
      const html = document.documentElement;
      const current = html.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      try { localStorage.setItem('tda-theme', next); } catch (e) {}
    }

    /* Drawer Management */
    function openDrawer(drawerId = 'topic-inspector-drawer') {
      document.querySelectorAll('.slide-drawer').forEach(d => {
        if (d.id !== drawerId) d.classList.remove('open');
      });
      const drawer = document.getElementById(drawerId);
      const backdrop = document.getElementById('drawer-backdrop');
      if (drawer) drawer.classList.add('open');
      if (backdrop) backdrop.classList.add('open');
    }

    function closeDrawer(drawerId) {
      if (drawerId) {
        const drawer = document.getElementById(drawerId);
        if (drawer) drawer.classList.remove('open');
      } else {
        document.querySelectorAll('.slide-drawer').forEach(d => d.classList.remove('open'));
      }
      const anyOpen = document.querySelector('.slide-drawer.open');
      const backdrop = document.getElementById('drawer-backdrop');
      if (backdrop && !anyOpen) backdrop.classList.remove('open');
    }

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        closeDrawer();
        const dd = document.getElementById('search-results-dropdown');
        if (dd) dd.style.display = 'none';
      }
    });

    /* Node & Classification Helpers */
    function getNodeById(id) {
      return STUDY_PATH_DATA.nodes.find(n => n.id === id);
    }

    function getNodeColor(node) {
      if (!node) return '#38bdf8';
      if (node.stage === '00-prerequisites') return '#38bdf8';
      if (node.stage === '01-core-tda') return '#fbbf24';
      if (node.stage === '02-advanced-tda') return '#a855f7';
      if (node.stage === '04-research-frontier') return '#f43f5e';
      if (node.stage === '03-beyond-tda') {
        const dId = node.parentBranchId || node.id;
        if (DISCIPLINE_MAP[dId]) return DISCIPLINE_MAP[dId].color;
        return '#10b981';
      }
      return '#38bdf8';
    }

    function getClassification(nodeId) {
      const node = getNodeById(nodeId);
      if (node && node.knowledgeClassification) return node.knowledgeClassification;
      if (nodeId.startsWith('00-') || nodeId === '03-computability' || nodeId === '03-info') {
        return 'Mathematical Foundation';
      }
      if (nodeId.startsWith('01-') || nodeId.startsWith('02-') || nodeId === '03-geom' || nodeId === '03-opt' || nodeId === '03-algebra') {
        return 'Central Algorithmic Discipline';
      }
      if (nodeId === '03-econ' || nodeId === '03-cogsci') {
        return 'Application Domain';
      }
      return 'Algorithmic Intensive Neighbor';
    }

    /* Primary View Switching */
    function switchMainView(viewId) {
      currentMainView = viewId;
      const tabs = ['overview', 'explorer', 'connections', 'roadmap', 'timeline'];
      tabs.forEach(t => {
        const btn = document.getElementById(`tab-${t}`);
        const sec = document.getElementById(`view-${t}`);
        if (btn) {
          btn.classList.toggle('active', t === viewId);
          btn.setAttribute('aria-selected', t === viewId ? 'true' : 'false');
        }
        if (sec) sec.classList.toggle('active', t === viewId);
      });

      updateBreadcrumbs();

      if (viewId === 'overview') {
        renderUniverseOverview();
        renderOverviewBranchGrid();
      } else if (viewId === 'explorer') {
        renderBranchExplorer();
      } else if (viewId === 'connections') {
        renderKnowledgeConnections();
      } else if (viewId === 'roadmap') {
        renderRoadmap();
      } else if (viewId === 'timeline') {
        renderTimeline();
      }
    }

    /* Backwards-compatible dispatch */
    function switchView(viewId) {
      if (viewId === 'multiverse' || viewId === 'overview') switchMainView('overview');
      else if (viewId === 'explorer') switchMainView('explorer');
      else if (viewId === 'connections') switchMainView('connections');
      else if (viewId === 'roadmap') switchMainView('roadmap');
      else if (viewId === 'timeline') switchMainView('timeline');
    }

    /* Breadcrumbs Management */
    function updateBreadcrumbs() {
      const trailEl = document.getElementById('breadcrumb-trail');
      if (!trailEl) return;

      let html = `<span class="crumb-link" onclick="switchMainView('overview')">◈ Yggdrasil Universe</span>`;

      if (currentMainView === 'overview') {
        html += ` <span class="crumb-sep">/</span> <span class="crumb-current">Universe Overview (Macro-Cosmos)</span>`;
      } else if (currentMainView === 'explorer') {
        const d = DISCIPLINE_MAP[activeBranchId] || DISCIPLINES[0];
        html += ` <span class="crumb-sep">/</span> <span class="crumb-link" onclick="switchMainView('overview')">Stage 03 Disciplines</span>`;
        html += ` <span class="crumb-sep">/</span> <span class="crumb-current">${d.name} (${d.code})</span>`;
        if (selectedNodeId && selectedNodeId !== d.id) {
          const n = getNodeById(selectedNodeId);
          if (n) html += ` <span class="crumb-sep">/</span> <span class="crumb-current" style="color:var(--accent-primary);">${n.title}</span>`;
        }
      } else if (currentMainView === 'connections') {
        html += ` <span class="crumb-sep">/</span> <span class="crumb-current">Knowledge Connections (8 Typed Relationships)</span>`;
      } else if (currentMainView === 'roadmap') {
        html += ` <span class="crumb-sep">/</span> <span class="crumb-current">Topological Study DAG</span>`;
      } else if (currentMainView === 'timeline') {
        html += ` <span class="crumb-sep">/</span> <span class="crumb-current">Algorithmic Timeline</span>`;
      }

      trailEl.innerHTML = html;
    }

    /* Global Search Engine */
    function handleGlobalSearch(query) {
      searchQuery = (query || '').trim().toLowerCase();
      const dd = document.getElementById('search-results-dropdown');
      if (!dd) return;

      if (!searchQuery) {
        dd.style.display = 'none';
        dd.innerHTML = '';
        return;
      }

      const results = STUDY_PATH_DATA.nodes.filter(n => {
        const text = [n.id, n.code, n.title, n.whyLearnFirst, (n.mathRequired || []).join(' ')].join(' ').toLowerCase();
        return text.includes(searchQuery);
      }).slice(0, 8);

      if (results.length === 0) {
        dd.innerHTML = `<div style="padding:0.75rem;font-size:0.8rem;color:var(--text-muted);text-align:center;">No matching topics found for "${query}"</div>`;
        dd.style.display = 'block';
        return;
      }

      let html = '';
      results.forEach(n => {
        html += `
          <div class="search-result-item" onclick="selectSearchResult('${n.id}')">
            <div class="search-result-header">
              <span class="search-result-code">${n.code || n.id}</span>
              <span class="search-result-stage">${n.stageLabel || n.stage}</span>
            </div>
            <div class="search-result-title">${n.title}</div>
          </div>
        `;
      });

      dd.innerHTML = html;
      dd.style.display = 'block';

      if (currentMainView === 'overview') renderUniverseOverview();
      else if (currentMainView === 'explorer') renderBranchExplorer();
      else if (currentMainView === 'connections') renderKnowledgeConnections();
    }

    function selectSearchResult(nodeId) {
      const dd = document.getElementById('search-results-dropdown');
      if (dd) dd.style.display = 'none';
      const inp = document.getElementById('global-search-input');
      if (inp) inp.value = '';
      searchQuery = '';

      selectedNodeId = nodeId;
      const node = getNodeById(nodeId);
      if (!node) return;

      if (node.stage === '03-beyond-tda') {
        const branchId = node.parentBranchId || node.id;
        if (DISCIPLINE_MAP[branchId]) {
          activeBranchId = branchId;
          switchMainView('explorer');
          openTopicInspector(nodeId);
          return;
        }
      }

      openTopicInspector(nodeId);
    }

    function jumpToBranch(branchId) {
      if (!branchId) return;
      activeBranchId = branchId;
      switchMainView('explorer');
      const sel = document.getElementById('branch-quick-jump');
      if (sel) sel.value = '';
    }

    function navigateSiblingBranch(delta) {
      const idx = DISCIPLINES.findIndex(d => d.id === activeBranchId);
      if (idx === -1) return;
      let nextIdx = (idx + delta + DISCIPLINES.length) % DISCIPLINES.length;
      selectBranch(DISCIPLINES[nextIdx].id);
    }

    /* Buchheim-Jünger-Leipert Layout Algorithm */
    class YggdrasilLayoutNode {
      constructor(data, width = 260, height = 90, depth = 0) {
        this.data = data;
        this.id = data.id;
        this.width = width;
        this.height = height;
        this.depth = depth;
        this.children = [];
        this.parent = null;
        this.prelim = 0.0;
        this.mod = 0.0;
        this.x = 0.0;
        this.y = 0.0;
        this.thread = null;
        this.ancestor = this;
        this.change = 0.0;
        this.shift = 0.0;
        this.number = 0;
      }
      addChild(child) {
        child.parent = this;
        child.number = this.children.length + 1;
        child.depth = this.depth + 1;
        this.children.push(child);
      }
      leftSibling() {
        if (this.parent && this.number > 1) {
          return this.parent.children[this.number - 2];
        }
        return null;
      }
      leftmostSibling() {
        if (this.parent && this.parent.children.length > 0 && this.parent.children[0] !== this) {
          return this.parent.children[0];
        }
        return null;
      }
      nextRight() {
        return this.children.length > 0 ? this.children[this.children.length - 1] : this.thread;
      }
      nextLeft() {
        return this.children.length > 0 ? this.children[0] : this.thread;
      }
    }

    function computePlacardDimensions(title, code = '', meta = '') {
      const charW = 7.6;
      const contentW = Math.max((title || '').length * charW, (code || '').length * charW, (meta || '').length * 6.5);
      const width = Math.max(240, Math.min(360, contentW + 36));
      const height = 86;
      return { width, height };
    }

    function runBuchheimLayout(root, minSep = 48.0) {
      function apportion(v, defaultAncestor) {
        const w = v.leftSibling();
        if (w) {
          let vip = v;
          let vop = v;
          let vim = w;
          let vom = v.leftmostSibling();
          let sip = vip.mod;
          let sop = vop.mod;
          let sim = vim.mod;
          let som = vom.mod;
          while (vim.nextRight() && vip.nextLeft()) {
            vim = vim.nextRight();
            vip = vip.nextLeft();
            vom = vom.nextLeft();
            vop = vop.nextRight();
            vop.ancestor = v;
            const shift = (vim.prelim + sim) - (vip.prelim + sip) + (vim.width + vip.width) / 2.0 + minSep;
            if (shift > 0) {
              const a = (vim.ancestor && vim.ancestor.parent === v.parent) ? vim.ancestor : defaultAncestor;
              moveSubtree(a, v, shift);
              sip += shift;
              sop += shift;
            }
            sim += vim.mod;
            sip += vip.mod;
            som += vom.mod;
            sop += vop.mod;
          }
          if (vim.nextRight() && !vop.nextRight()) {
            vop.thread = vim.nextRight();
            vop.mod += sim - sop;
          }
          if (vip.nextLeft() && !vom.nextLeft()) {
            vom.thread = vip.nextLeft();
            vom.mod += sip - som;
            defaultAncestor = v;
          }
        }
        return defaultAncestor;
      }

      function moveSubtree(wl, wr, shift) {
        const subtrees = wr.number - wl.number;
        if (subtrees > 0) {
          wr.change -= shift / subtrees;
          wr.shift += shift;
          wl.change += shift / subtrees;
          wr.prelim += shift;
          wr.mod += shift;
        }
      }

      function executeShifts(v) {
        let shift = 0.0;
        let change = 0.0;
        for (let i = v.children.length - 1; i >= 0; i--) {
          const child = v.children[i];
          child.prelim += shift;
          child.mod += shift;
          change += child.change;
          shift += child.shift + change;
        }
      }

      function firstWalk(v) {
        if (v.children.length === 0) {
          const w = v.leftSibling();
          v.prelim = w ? w.prelim + (w.width + v.width) / 2.0 + minSep : 0.0;
        } else {
          let defaultAncestor = v.children[0];
          for (let i = 0; i < v.children.length; i++) {
            firstWalk(v.children[i]);
            defaultAncestor = apportion(v.children[i], defaultAncestor);
          }
          executeShifts(v);
          const midpoint = (v.children[0].prelim + v.children[v.children.length - 1].prelim) / 2.0;
          const w = v.leftSibling();
          if (w) {
            v.prelim = w.prelim + (w.width + v.width) / 2.0 + minSep;
            v.mod = v.prelim - midpoint;
          } else {
            v.prelim = midpoint;
          }
        }
      }

      const levelY = { 0: 90, 1: 270, 2: 460, 3: 650, 4: 840 };

      function secondWalk(v, m = 0.0, depth = 0) {
        v.x = v.prelim + m;
        v.y = levelY[depth] || (depth * 200 + 80);
        for (let i = 0; i < v.children.length; i++) {
          secondWalk(v.children[i], m + v.mod, depth + 1);
        }
      }

      firstWalk(root);
      secondWalk(root, 0.0, 0);

      // Sweepline relaxation ensuring clearance >= 48px
      const byDepth = {};
      function collect(node) {
        if (!byDepth[node.depth]) byDepth[node.depth] = [];
        byDepth[node.depth].push(node);
        node.children.forEach(collect);
      }
      collect(root);

      Object.keys(byDepth).forEach(d => {
        const levelNodes = byDepth[d];
        levelNodes.sort((a, b) => a.x - b.x);
        for (let i = 0; i < levelNodes.length - 1; i++) {
          const n1 = levelNodes[i];
          const n2 = levelNodes[i + 1];
          const clearance = (n2.x - n2.width / 2.0) - (n1.x + n1.width / 2.0);
          if (clearance < 48.0) {
            const shiftNeeded = 48.0 - clearance;
            for (let j = i + 1; j < levelNodes.length; j++) {
              levelNodes[j].x += shiftNeeded;
            }
          }
        }
      });
    }

    /* ==========================================================================
       VIEW 1 ENGINE: UNIVERSE OVERVIEW (MACRO-COSMOS)
       ========================================================================== */
    function filterOverviewTier(tier) {
      activeOverviewTier = tier;
      document.querySelectorAll('#overview-tier-filters .tier-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-tier') === tier);
      });
      renderUniverseOverview();
    }

    function renderUniverseOverview() {
      const svg = document.getElementById('macro-universe-svg');
      const gridG = document.getElementById('macro-grid');
      const conduitsG = document.getElementById('macro-conduits');
      const nodesG = document.getElementById('macro-nodes');
      if (!svg || !gridG || !conduitsG || !nodesG) return;

      gridG.innerHTML = '';
      conduitsG.innerHTML = '';
      nodesG.innerHTML = '';

      // Grid background lines
      for (let y of [70, 250, 450, 680, 870]) {
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', '40');
        line.setAttribute('y1', String(y));
        line.setAttribute('x2', '1760');
        line.setAttribute('y2', String(y));
        line.setAttribute('stroke', 'rgba(255, 255, 255, 0.03)');
        line.setAttribute('stroke-dasharray', '4 8');
        gridG.appendChild(line);
      }

      // Macro Nodes definition
      const macroNodes = [];
      const macroEdges = [];

      // Stage 00 (Axiomatic Roots): 5 nodes
      const s00 = ['00-math', '00-ds', '00-graphs', '00-sorting', '00-diag'];
      s00.forEach((id, idx) => {
        const n = getNodeById(id);
        if (!n) return;
        const x = 200 + idx * 350;
        macroNodes.push({ id, code: n.code, title: n.title, stage: 'stage-00', x, y: 70, width: 260, height: 65, color: '#38bdf8' });
      });

      // Stage 01 (Golden Trunk): 9 core pillars
      const s01 = ['01-dyc', '01-greedy', '01-bt', '01-dp', '01-lp', '01-flows', '01-np', '01-approx', '01-rand'];
      s01.forEach((id, idx) => {
        const n = getNodeById(id);
        if (!n) return;
        const x = 120 + idx * 195;
        macroNodes.push({ id, code: n.code, title: n.title, stage: 'stage-01', x, y: 250, width: 165, height: 68, color: '#fbbf24' });
      });

      // Stage 02 (Advanced Boughs): 11 pillars
      const s02 = ['02-matroids', '02-fpt', '02-sdp-sos', '02-cutting-planes', '02-flows-ipm', '02-online', '02-dynamic-graphs', '02-streaming', '02-sublinear', '02-embeddings', '02-fine-grained'];
      s02.forEach((id, idx) => {
        const n = getNodeById(id);
        if (!n) return;
        const x = 90 + idx * 162;
        macroNodes.push({ id, code: n.code, title: n.title, stage: 'stage-02', x, y: 450, width: 145, height: 68, color: '#a855f7' });
      });

      // Stage 03 (Multiverse Hubs): 14 disciplines
      DISCIPLINES.forEach((d, idx) => {
        const row = idx < 7 ? 0 : 1;
        const col = idx < 7 ? idx : idx - 7;
        const x = 130 + col * 255;
        const y = row === 0 ? 650 : 755;
        macroNodes.push({
          id: d.id,
          code: d.code,
          title: d.name,
          stage: 'stage-03',
          x,
          y,
          width: 235,
          height: 72,
          color: d.color,
          isBranchHub: true,
          badge: `✦ ${d.subBranches.length} sub-branches · Drill Down ☊`,
          rootPillar: d.rootPillar
        });
      });

      // Stage 04 (Doctoral Canopy): 8 frontier clusters
      const s04 = ['04-flows-sssp', '04-space', '04-hdx', '04-ds-online', '04-barriers', '04-quantum', '04-open-problems', '04-phd-pathways'];
      s04.forEach((id, idx) => {
        const n = getNodeById(id);
        if (!n) return;
        const x = 120 + idx * 220;
        macroNodes.push({ id, code: n.code, title: n.title, stage: 'stage-04', x, y: 885, width: 195, height: 60, color: '#f43f5e' });
      });

      const macroNodeMap = {};
      macroNodes.forEach(mn => { macroNodeMap[mn.id] = mn; });

      // Build Macro Conduits
      const macroConnections = [
        ['00-sorting', '01-dyc'], ['00-ds', '01-greedy'], ['00-graphs', '01-bt'],
        ['00-graphs', '01-dp'], ['00-math', '01-lp'], ['00-graphs', '01-flows'],
        ['00-graphs', '01-np'], ['00-ds', '01-approx'], ['00-math', '01-rand'],
        ['01-greedy', '02-matroids'], ['01-bt', '02-fpt'], ['01-lp', '02-sdp-sos'],
        ['01-lp', '02-cutting-planes'], ['01-flows', '02-flows-ipm'], ['01-greedy', '02-online'],
        ['01-bt', '02-dynamic-graphs'], ['01-rand', '02-streaming'], ['01-rand', '02-sublinear'],
        ['01-approx', '02-embeddings'], ['01-np', '02-fine-grained'],
        ['01-lp', '03-econ'], ['01-lp', '03-agt'], ['01-flows', '03-distrib'],
        ['01-dyc', '03-quantum'], ['01-lp', '03-opt'], ['01-bt', '03-verif'],
        ['01-dyc', '03-algebra'], ['01-greedy', '03-info'], ['01-dyc', '03-geom'],
        ['01-np', '03-log'], ['01-rand', '03-phys'], ['01-rand', '03-evolutionary'],
        ['01-dp', '03-cogsci'], ['00-math', '03-computability'],
        ['02-flows-ipm', '04-flows-sssp'], ['03-computability', '04-space'],
        ['03-quantum', '04-hdx'], ['02-online', '04-ds-online'],
        ['03-log', '04-barriers'], ['03-quantum', '04-quantum'],
        ['04-barriers', '04-open-problems'], ['04-open-problems', '04-phd-pathways']
      ];

      macroConnections.forEach(([srcId, tgtId]) => {
        const u = macroNodeMap[srcId];
        const v = macroNodeMap[tgtId];
        if (!u || !v) return;

        const isDimmed = activeOverviewTier !== 'all' && (u.stage !== activeOverviewTier && v.stage !== activeOverviewTier);
        const pathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        const startX = u.x;
        const startY = u.y + u.height / 2;
        const endX = v.x;
        const endY = v.y - v.height / 2;
        const dy = endY - startY;
        const cp1X = startX;
        const cp1Y = startY + dy * 0.5;
        const cp2X = endX;
        const cp2Y = endY - dy * 0.5;

        pathEl.setAttribute('d', `M ${startX} ${startY} C ${cp1X} ${cp1Y}, ${cp2X} ${cp2Y}, ${endX} ${endY}`);
        pathEl.setAttribute('stroke', v.color || '#38bdf8');
        pathEl.setAttribute('stroke-width', '2.2');
        pathEl.setAttribute('fill', 'none');
        pathEl.setAttribute('stroke-opacity', isDimmed ? '0.12' : '0.65');
        conduitsG.appendChild(pathEl);
      });

      // Render Macro Placards
      macroNodes.forEach(node => {
        const isDimmed = activeOverviewTier !== 'all' && node.stage !== activeOverviewTier;
        const isSelected = selectedNodeId === node.id;
        const matchesSearch = searchQuery && (node.title.toLowerCase().includes(searchQuery) || node.code.toLowerCase().includes(searchQuery));

        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('transform', `translate(${node.x}, ${node.y})`);
        g.style.cursor = 'pointer';
        g.style.opacity = isDimmed ? '0.2' : '1.0';

        g.onclick = () => {
          if (node.isBranchHub) {
            selectBranch(node.id);
            switchMainView('explorer');
          } else {
            selectedNodeId = node.id;
            openTopicInspector(node.id);
          }
        };

        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        rect.setAttribute('x', String(-node.width / 2));
        rect.setAttribute('y', String(-node.height / 2));
        rect.setAttribute('width', String(node.width));
        rect.setAttribute('height', String(node.height));
        rect.setAttribute('rx', '8');
        rect.setAttribute('ry', '8');
        rect.setAttribute('fill', isSelected ? 'rgba(15, 23, 42, 0.98)' : 'rgba(8, 12, 22, 0.92)');
        rect.setAttribute('stroke', matchesSearch ? '#38bdf8' : (isSelected ? '#fbbf24' : node.color));
        rect.setAttribute('stroke-width', isSelected || matchesSearch ? '2.8' : '1.6');
        if (isSelected) rect.setAttribute('filter', 'url(#glow-gold)');
        g.appendChild(rect);

        // Code label
        const tCode = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tCode.setAttribute('x', String(-node.width / 2 + 12));
        tCode.setAttribute('y', String(-node.height / 2 + 18));
        tCode.setAttribute('fill', node.color);
        tCode.setAttribute('font-size', '11px');
        tCode.setAttribute('font-weight', '700');
        tCode.textContent = node.code;
        g.appendChild(tCode);

        // Title label
        const tTitle = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tTitle.setAttribute('x', String(-node.width / 2 + 12));
        tTitle.setAttribute('y', String(-node.height / 2 + 38));
        tTitle.setAttribute('fill', '#f8fafc');
        tTitle.setAttribute('font-size', '13px');
        tTitle.setAttribute('font-weight', '600');
        const maxChars = Math.floor((node.width - 24) / 7.6);
        tTitle.textContent = node.title.length > maxChars ? node.title.slice(0, maxChars - 1) + '…' : node.title;
        g.appendChild(tTitle);

        // Badge or classification
        const tBadge = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tBadge.setAttribute('x', String(-node.width / 2 + 12));
        tBadge.setAttribute('y', String(-node.height / 2 + 56));
        tBadge.setAttribute('fill', node.isBranchHub ? '#fbbf24' : '#94a3b8');
        tBadge.setAttribute('font-size', '10.5px');
        tBadge.setAttribute('font-weight', node.isBranchHub ? '700' : '500');
        tBadge.textContent = node.badge || getClassification(node.id);
        g.appendChild(tBadge);

        const svgTitle = document.createElementNS('http://www.w3.org/2000/svg', 'title');
        svgTitle.textContent = `${node.code}: ${node.title}\nClick to inspect or drill down.`;
        g.appendChild(svgTitle);

        nodesG.appendChild(g);
      });
    }

    function renderOverviewBranchGrid() {
      const grid = document.getElementById('overview-branch-grid');
      if (!grid) return;

      let html = '';
      DISCIPLINES.forEach(d => {
        const rootNode = getNodeById(d.rootPillar);
        const rootTitle = rootNode ? rootNode.title : d.rootPillar;

        let subListHtml = '';
        d.subBranches.forEach(sbId => {
          const sbNode = getNodeById(sbId);
          if (sbNode) {
            subListHtml += `
              <div class="branch-sub-item" onclick="event.stopPropagation(); selectedNodeId='${sbId}'; openTopicInspector('${sbId}');">
                <span style="color:${d.color};font-weight:700;">${sbNode.code}</span>
                <span>${sbNode.title}</span>
              </div>
            `;
          }
        });

        html += `
          <div class="branch-card" style="--card-color:${d.color};">
            <div class="branch-card-header">
              <span class="branch-card-icon">${d.icon}</span>
              <span class="branch-card-divergence">Diverges: ${rootTitle}</span>
            </div>
            <div class="branch-card-title">${d.name} (${d.code})</div>
            <div class="branch-card-desc">${d.description}</div>
            <div class="branch-card-sublist">
              <div style="font-size:0.75rem;font-weight:700;color:var(--text-muted);margin-bottom:0.2rem;">SUB-BRANCHES (${d.subBranches.length}):</div>
              ${subListHtml}
            </div>
            <div class="branch-card-actions">
              <button class="nav-pill" style="border-color:${d.color};color:${d.color};" onclick="selectBranch('${d.id}'); switchMainView('explorer');">☊ Explore Subtree</button>
              <button class="nav-pill" onclick="selectedNodeId='${d.id}'; openTopicInspector('${d.id}');">[▤ Inspect]</button>
              <a class="nav-pill" href="${d.slidesPath}" target="_blank">[↗ Slides]</a>
            </div>
          </div>
        `;
      });

      grid.innerHTML = html;
    }

    /* ==========================================================================
       VIEW 2 ENGINE: BRANCH EXPLORER (SUBTREE BUCHHEIM LAYOUT)
       ========================================================================== */
    function selectBranch(branchId) {
      activeBranchId = branchId;
      updateBreadcrumbs();
      renderBranchExplorer();
    }

    function renderBranchExplorer() {
      const branch = DISCIPLINE_MAP[activeBranchId] || DISCIPLINES[0];

      // Update pills
      const pillsRow = document.getElementById('explorer-branch-pills');
      if (pillsRow) {
        let pillsHtml = '';
        DISCIPLINES.forEach(d => {
          const isActive = d.id === activeBranchId;
          pillsHtml += `
            <button class="branch-pill ${isActive ? 'active' : ''}" style="--pill-color:${d.color};" onclick="selectBranch('${d.id}')">
              ${d.icon} ${d.name.split(' ')[0]}
            </button>
          `;
        });
        pillsRow.innerHTML = pillsHtml;
      }

      // Update Active Branch Banner
      const banner = document.getElementById('active-branch-banner');
      if (banner) {
        const rootNode = getNodeById(branch.rootPillar);
        const rootTitle = rootNode ? rootNode.title : branch.rootPillar;
        banner.style.setProperty('--active-branch-color', branch.color);
        banner.innerHTML = `
          <div class="banner-title-block">
            <span class="banner-origin-pill">Divergence Root: ${branch.rootPillar} &middot; ${rootTitle}</span>
            <h3>${branch.icon} ${branch.name} (${branch.code})</h3>
            <p>${branch.description}</p>
          </div>
          <div class="banner-actions">
            <button class="nav-pill" style="border-color:${branch.color};color:${branch.color};" onclick="selectedNodeId='${branch.id}'; openTopicInspector('${branch.id}');">[▤ Branch Dossier]</button>
            <a class="nav-pill" href="${branch.monographPath}" target="_blank">[DOCS Monograph]</a>
            <a class="nav-pill" href="${branch.slidesPath}" target="_blank">[↗ Lecture Slides]</a>
            <button class="nav-pill" onclick="switchMainView('connections')">☍ View Relationships</button>
          </div>
        `;
      }

      // Build Subtree
      const rootNodeData = getNodeById(branch.rootPillar) || { id: branch.rootPillar, title: 'Divergence Root', code: branch.rootPillar, stage: '01-core-tda' };
      const branchHubData = getNodeById(branch.id) || { id: branch.id, title: branch.name, code: branch.code, stage: '03-beyond-tda' };

      const rootDim = computePlacardDimensions(rootNodeData.title, rootNodeData.code);
      const subtreeRoot = new YggdrasilLayoutNode(rootNodeData, rootDim.width, 86, 0);

      const hubDim = computePlacardDimensions(branchHubData.title, branchHubData.code);
      const hubNode = new YggdrasilLayoutNode(branchHubData, hubDim.width + 20, 86, 1);
      subtreeRoot.addChild(hubNode);

      branch.subBranches.forEach(sbId => {
        const sbData = getNodeById(sbId) || { id: sbId, title: sbId, code: '', stage: '03-beyond-tda' };
        const sbDim = computePlacardDimensions(sbData.title, sbData.code);
        const sbNode = new YggdrasilLayoutNode(sbData, sbDim.width, 86, 2);
        hubNode.addChild(sbNode);
      });

      // Run Buchheim algorithm on subtree
      runBuchheimLayout(subtreeRoot, 54.0);

      // Collect all subtree nodes
      const subtreeNodes = [];
      function collect(node) {
        subtreeNodes.push(node);
        node.children.forEach(collect);
      }
      collect(subtreeRoot);

      // Calculate subtree bounds
      let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
      subtreeNodes.forEach(n => {
        minX = Math.min(minX, n.x - n.width / 2);
        maxX = Math.max(maxX, n.x + n.width / 2);
        minY = Math.min(minY, n.y - n.height / 2);
        maxY = Math.max(maxY, n.y + n.height / 2);
      });

      const padX = 120;
      const padY = 80;
      const subW = Math.max(1200, maxX - minX + padX * 2);
      const subH = Math.max(650, maxY - minY + padY * 2);
      const midX = (minX + maxX) / 2;

      // Render Subtree SVG
      const svg = document.getElementById('explorer-svg');
      const gridG = document.getElementById('explorer-grid');
      const conduitsG = document.getElementById('explorer-conduits');
      const nodesG = document.getElementById('explorer-nodes');
      if (!svg || !gridG || !conduitsG || !nodesG) return;

      svg.setAttribute('viewBox', `${midX - subW / 2} 0 ${subW} ${subH}`);
      gridG.innerHTML = '';
      conduitsG.innerHTML = '';
      nodesG.innerHTML = '';

      // Grid backdrop
      for (let y of [90, 270, 460]) {
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', String(midX - subW / 2));
        line.setAttribute('y1', String(y));
        line.setAttribute('x2', String(midX + subW / 2));
        line.setAttribute('y2', String(y));
        line.setAttribute('stroke', 'rgba(255, 255, 255, 0.03)');
        line.setAttribute('stroke-dasharray', '4 8');
        gridG.appendChild(line);
      }

      // Conduits
      function renderConduits(parent) {
        parent.children.forEach(child => {
          const pathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
          const startX = parent.x;
          const startY = parent.y + parent.height / 2;
          const endX = child.x;
          const endY = child.y - child.height / 2;
          const dy = endY - startY;
          const cp1X = startX;
          const cp1Y = startY + dy * 0.5;
          const cp2X = endX;
          const cp2Y = endY - dy * 0.5;

          pathEl.setAttribute('d', `M ${startX} ${startY} C ${cp1X} ${cp1Y}, ${cp2X} ${cp2Y}, ${endX} ${endY}`);
          pathEl.setAttribute('stroke', branch.color || '#38bdf8');
          pathEl.setAttribute('stroke-width', '3');
          pathEl.setAttribute('fill', 'none');
          pathEl.setAttribute('stroke-opacity', '0.75');
          conduitsG.appendChild(pathEl);

          renderConduits(child);
        });
      }
      renderConduits(subtreeRoot);

      // Node Placards
      subtreeNodes.forEach(node => {
        const isSelected = selectedNodeId === node.id;
        const color = node.depth === 0 ? '#fbbf24' : branch.color;

        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('transform', `translate(${node.x}, ${node.y})`);
        g.style.cursor = 'pointer';

        g.onclick = () => {
          selectedNodeId = node.id;
          updateBreadcrumbs();
          renderBranchExplorer();
          openTopicInspector(node.id);
        };

        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        rect.setAttribute('x', String(-node.width / 2));
        rect.setAttribute('y', String(-node.height / 2));
        rect.setAttribute('width', String(node.width));
        rect.setAttribute('height', String(node.height));
        rect.setAttribute('rx', '10');
        rect.setAttribute('ry', '10');
        rect.setAttribute('fill', isSelected ? 'rgba(15, 23, 42, 0.98)' : 'rgba(8, 12, 22, 0.94)');
        rect.setAttribute('stroke', isSelected ? '#fbbf24' : color);
        rect.setAttribute('stroke-width', isSelected ? '3' : '1.8');
        if (isSelected) rect.setAttribute('filter', 'url(#exp-glow-gold)');
        g.appendChild(rect);

        // Code label
        const tCode = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tCode.setAttribute('x', String(-node.width / 2 + 14));
        tCode.setAttribute('y', String(-node.height / 2 + 22));
        tCode.setAttribute('fill', color);
        tCode.setAttribute('font-size', '12px');
        tCode.setAttribute('font-weight', '700');
        tCode.textContent = node.data.code || node.id;
        g.appendChild(tCode);

        // Title label
        const tTitle = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tTitle.setAttribute('x', String(-node.width / 2 + 14));
        tTitle.setAttribute('y', String(-node.height / 2 + 46));
        tTitle.setAttribute('fill', '#f8fafc');
        tTitle.setAttribute('font-size', '14px');
        tTitle.setAttribute('font-weight', '600');
        const maxChars = Math.floor((node.width - 28) / 7.8);
        tTitle.textContent = (node.data.title || '').length > maxChars ? node.data.title.slice(0, maxChars - 1) + '…' : node.data.title;
        g.appendChild(tTitle);

        // Meta / Classification label
        const tMeta = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tMeta.setAttribute('x', String(-node.width / 2 + 14));
        tMeta.setAttribute('y', String(-node.height / 2 + 68));
        tMeta.setAttribute('fill', '#94a3b8');
        tMeta.setAttribute('font-size', '11px');
        tMeta.textContent = getClassification(node.id);
        g.appendChild(tMeta);

        nodesG.appendChild(g);
      });

      // Update Minimap
      updateExplorerMinimap(subW, subH, midX);
    }

    /* Minimap Update */
    function updateExplorerMinimap(subW, subH, midX) {
      const minimapSvg = document.getElementById('minimap-svg');
      const box = document.getElementById('minimap-viewport-box');
      if (!minimapSvg || !box) return;

      minimapSvg.setAttribute('viewBox', `${midX - subW / 2} 0 ${subW} ${subH}`);
      minimapSvg.innerHTML = '';

      const branch = DISCIPLINE_MAP[activeBranchId] || DISCIPLINES[0];
      const circlesG = document.createElementNS('http://www.w3.org/2000/svg', 'g');

      // Draw simplified minimap dots
      circlesG.innerHTML = `
        <circle cx="${midX}" cy="90" r="14" fill="#fbbf24" />
        <circle cx="${midX}" cy="270" r="18" fill="${branch.color}" />
      `;
      minimapSvg.appendChild(circlesG);

      box.style.left = '10%';
      box.style.top = '10%';
      box.style.width = '80%';
      box.style.height = '80%';
    }

    function zoomExplorer(factor) {
      const svg = document.getElementById('explorer-svg');
      if (!svg) return;
      const vb = svg.viewBox.baseVal;
      const newW = vb.width * factor;
      const newH = vb.height * factor;
      vb.x += (vb.width - newW) / 2;
      vb.y += (vb.height - newH) / 2;
      vb.width = newW;
      vb.height = newH;
    }

    function resetExplorerZoom() {
      renderBranchExplorer();
    }

    function fitExplorerView() {
      renderBranchExplorer();
    }

    function toggleCanvasFullscreen() {
      const wrap = document.getElementById('explorer-canvas-wrap');
      if (!wrap) return;
      if (!document.fullscreenElement) {
        wrap.requestFullscreen().catch(() => {});
      } else {
        document.exitFullscreen().catch(() => {});
      }
    }

    /* ==========================================================================
       VIEW 3 ENGINE: KNOWLEDGE CONNECTIONS (8 TYPED RELATIONSHIPS)
       ========================================================================== */
    const REL_COLORS = {
      'SPECIALIZES_IN': '#c084fc',
      'PREREQUISITE_OF': '#f59e0b',
      'HISTORICALLY_DERIVED_FROM': '#f97316',
      'SHARES_MATHEMATICS_WITH': '#06b6d4',
      'APPLIES_TO': '#10b981',
      'INTERACTS_WITH': '#38bdf8',
      'UNLOCKS': '#818cf8',
      'GENERALIZES': '#fb7185'
    };

    function toggleRelationshipType(relType) {
      if (activeRelationshipTypes.has(relType)) {
        activeRelationshipTypes.delete(relType);
      } else {
        activeRelationshipTypes.add(relType);
      }
      renderKnowledgeConnections();
    }

    function toggleAllRelationships(enable) {
      if (enable) {
        activeRelationshipTypes = new Set(Object.keys(REL_COLORS));
      } else {
        activeRelationshipTypes.clear();
      }
      renderKnowledgeConnections();
    }

    function renderKnowledgeConnections() {
      // Update Buttons Row
      const btnRow = document.getElementById('rel-filter-buttons');
      if (btnRow) {
        let html = '';
        Object.entries(REL_COLORS).forEach(([type, color]) => {
          const isActive = activeRelationshipTypes.has(type);
          const count = RELATIONSHIPS_DATA.filter(r => r.type === type).length;
          html += `
            <button class="rel-filter-btn ${isActive ? 'active' : ''}" style="--rel-color:${color};" onclick="toggleRelationshipType('${type}')">
              <span class="rel-dot" style="--rel-color:${color};"></span>
              <span>${type} (${count})</span>
            </button>
          `;
        });
        btnRow.innerHTML = html;
      }

      // Render Graph SVG
      const svg = document.getElementById('connections-svg');
      const gridG = document.getElementById('conn-grid');
      const edgesG = document.getElementById('conn-edges');
      const nodesG = document.getElementById('conn-nodes');
      if (!svg || !gridG || !edgesG || !nodesG) return;

      gridG.innerHTML = '';
      edgesG.innerHTML = '';
      nodesG.innerHTML = '';

      // Stage columns
      const stageColumns = {
        '00-prerequisites': { x: 180, label: 'Stage 00 · Foundations' },
        '01-core-tda': { x: 540, label: 'Stage 01 · Core TDA' },
        '02-advanced-tda': { x: 920, label: 'Stage 02 · Advanced TDA' },
        '03-beyond-tda': { x: 1300, label: 'Stage 03 & 04 · Multiverse & Frontier' },
        '04-research-frontier': { x: 1300, label: 'Stage 03 & 04 · Multiverse & Frontier' }
      };

      // Collect unique nodes present in relationships
      const activeEdges = RELATIONSHIPS_DATA.filter(r => activeRelationshipTypes.has(r.type));
      const activeNodeIds = new Set();
      activeEdges.forEach(e => {
        activeNodeIds.add(e.source);
        activeNodeIds.add(e.target);
      });

      // Position nodes by stage
      const nodePositions = {};
      const stageBuckets = { '00-prerequisites': [], '01-core-tda': [], '02-advanced-tda': [], '03-beyond-tda': [], '04-research-frontier': [] };

      activeNodeIds.forEach(id => {
        const n = getNodeById(id);
        if (n && stageBuckets[n.stage]) {
          stageBuckets[n.stage].push(n);
        }
      });

      Object.entries(stageBuckets).forEach(([stage, nodes]) => {
        const col = stageColumns[stage];
        const dy = 740 / (nodes.length + 1);
        nodes.forEach((n, idx) => {
          nodePositions[n.id] = {
            id: n.id,
            title: n.title,
            code: n.code,
            x: col.x,
            y: 60 + (idx + 1) * dy,
            stage: n.stage
          };
        });
      });

      // Draw Edges
      activeEdges.forEach(edge => {
        const u = nodePositions[edge.source];
        const v = nodePositions[edge.target];
        if (!u || !v) return;

        const pathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        const startX = u.x + 90;
        const startY = u.y;
        const endX = v.x - 90;
        const endY = v.y;
        const dx = endX - startX;
        const cp1X = startX + dx * 0.5;
        const cp1Y = startY;
        const cp2X = endX - dx * 0.5;
        const cp2Y = endY;

        pathEl.setAttribute('d', `M ${startX} ${startY} C ${cp1X} ${cp1Y}, ${cp2X} ${cp2Y}, ${endX} ${endY}`);
        pathEl.setAttribute('stroke', REL_COLORS[edge.type] || '#38bdf8');
        pathEl.setAttribute('stroke-width', '2.2');
        pathEl.setAttribute('fill', 'none');
        pathEl.setAttribute('stroke-opacity', '0.7');
        pathEl.setAttribute('marker-end', `url(#arrow-${edge.type})`);
        pathEl.style.cursor = 'pointer';

        pathEl.onclick = () => showPathExplanation(edge);
        pathEl.onmouseenter = () => pathEl.setAttribute('stroke-width', '4');
        pathEl.onmouseleave = () => pathEl.setAttribute('stroke-width', '2.2');

        edgesG.appendChild(pathEl);
      });

      // Draw Nodes
      Object.values(nodePositions).forEach(node => {
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('transform', `translate(${node.x}, ${node.y})`);
        g.style.cursor = 'pointer';

        g.onclick = () => {
          selectedNodeId = node.id;
          openTopicInspector(node.id);
        };

        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        rect.setAttribute('x', '-85');
        rect.setAttribute('y', '-22');
        rect.setAttribute('width', '170');
        rect.setAttribute('height', '44');
        rect.setAttribute('rx', '6');
        rect.setAttribute('ry', '6');
        rect.setAttribute('fill', '#141e33');
        rect.setAttribute('stroke', getNodeColor(getNodeById(node.id)));
        rect.setAttribute('stroke-width', '1.6');
        g.appendChild(rect);

        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', '0');
        text.setAttribute('y', '4');
        text.setAttribute('text-anchor', 'middle');
        text.setAttribute('fill', '#f8fafc');
        text.setAttribute('font-size', '11.5px');
        text.setAttribute('font-weight', '600');
        const maxChars = 20;
        text.textContent = node.title.length > maxChars ? node.title.slice(0, maxChars - 1) + '…' : node.title;
        g.appendChild(text);

        nodesG.appendChild(g);
      });
    }

    function showPathExplanation(edge) {
      const panel = document.getElementById('path-explanation-content');
      if (!panel) return;

      const src = getNodeById(edge.source) || { id: edge.source, title: edge.source, code: '' };
      const tgt = getNodeById(edge.target) || { id: edge.target, title: edge.target, code: '' };
      const color = REL_COLORS[edge.type] || '#38bdf8';

      panel.innerHTML = `
        <div class="path-flow-card">
          <div class="path-nodes-flow">
            <div class="path-node-box" onclick="selectedNodeId='${src.id}'; openTopicInspector('${src.id}');">
              <div class="path-node-code">${src.code || src.id}</div>
              <div class="path-node-title">${src.title}</div>
            </div>

            <div class="path-rel-badge" style="--badge-color:${color};">
              &darr; ${edge.type} &darr;
            </div>

            <div class="path-node-box" onclick="selectedNodeId='${tgt.id}'; openTopicInspector('${tgt.id}');">
              <div class="path-node-code">${tgt.code || tgt.id}</div>
              <div class="path-node-title">${tgt.title}</div>
            </div>
          </div>

          <div class="path-rationale-box" style="--badge-color:${color};">
            <strong>Formal Mathematical Rationale:</strong><br/>
            ${edge.rationale}
          </div>

          <div class="path-action-btns">
            <button class="nav-pill" onclick="selectSearchResult('${src.id}')">Inspect Source</button>
            <button class="nav-pill" onclick="selectSearchResult('${tgt.id}')">Inspect Target</button>
          </div>
        </div>
      `;
    }

    function resetPathExplanation() {
      const panel = document.getElementById('path-explanation-content');
      if (panel) {
        panel.innerHTML = `<p class="path-placeholder">Select or hover any typed relationship edge in the graph to inspect its source, target, and formal mathematical rationale.</p>`;
      }
    }

    /* ==========================================================================
       VIEW 4 ENGINE: TOPIC INSPECTOR SLIDE-OUT DRAWER
       ========================================================================== */
    function openTopicInspector(nodeId) {
      selectedNodeId = nodeId;
      const node = getNodeById(nodeId);
      if (!node) return;

      const headerTitle = document.getElementById('inspector-header-title');
      if (headerTitle) {
        headerTitle.innerHTML = `◈ ${node.code || node.id}: ${node.title}`;
      }

      const content = document.getElementById('topic-inspector-content');
      if (!content) return;

      const classification = getClassification(nodeId);

      // Prerequisites chips
      let prereqChips = '';
      (node.prerequisites || []).forEach(pId => {
        const pNode = getNodeById(pId);
        prereqChips += `<span class="nav-chip" onclick="openTopicInspector('${pId}')">${pNode ? pNode.title : pId}</span>`;
      });
      if (!prereqChips) prereqChips = '<span style="color:var(--text-muted);font-size:0.8rem;">None (Axiomatic Foundation)</span>';

      // Unlocks chips
      let unlockChips = '';
      (node.unlocks || []).forEach(uId => {
        const uNode = getNodeById(uId);
        unlockChips += `<span class="nav-chip" onclick="openTopicInspector('${uId}')">${uNode ? uNode.title : uId}</span>`;
      });
      if (!unlockChips) unlockChips = '<span style="color:var(--text-muted);font-size:0.8rem;">Research Frontier Terminal</span>';

      // Related typed relationships
      const incomingRels = RELATIONSHIPS_DATA.filter(r => r.target === nodeId);
      const outgoingRels = RELATIONSHIPS_DATA.filter(r => r.source === nodeId);

      let relsHtml = '';
      if (outgoingRels.length > 0 || incomingRels.length > 0) {
        outgoingRels.forEach(r => {
          const tgt = getNodeById(r.target) || { title: r.target };
          relsHtml += `
            <div style="font-size:0.82rem;padding:0.4rem;background:var(--bg-elevated);border-radius:4px;margin-bottom:0.35rem;">
              <span style="font-weight:700;color:${REL_COLORS[r.type]};">${r.type}</span> &rarr; <strong>${tgt.title}</strong><br/>
              <span style="color:var(--text-secondary);font-size:0.78rem;">${r.rationale}</span>
            </div>
          `;
        });
        incomingRels.forEach(r => {
          const src = getNodeById(r.source) || { title: r.source };
          relsHtml += `
            <div style="font-size:0.82rem;padding:0.4rem;background:var(--bg-elevated);border-radius:4px;margin-bottom:0.35rem;">
              <strong>${src.title}</strong> &rarr; <span style="font-weight:700;color:${REL_COLORS[r.type]};">${r.type}</span> &rarr; [This Topic]<br/>
              <span style="color:var(--text-secondary);font-size:0.78rem;">${r.rationale}</span>
            </div>
          `;
        });
      } else {
        relsHtml = '<span style="color:var(--text-muted);font-size:0.8rem;">No cross-paradigm relations indexed.</span>';
      }

      // Local Deliverable links
      const res = node.resources || {};
      let linksHtml = '';
      if (res.theory || res.readme) linksHtml += `<a class="resource-link-btn" href="${res.theory || res.readme}" target="_blank">[DOCS Monograph]</a>`;
      if (res.python) linksHtml += `<a class="resource-link-btn" href="${res.python}" target="_blank">[CODE Python]</a>`;
      if (res.exercises || res.problems) linksHtml += `<a class="resource-link-btn" href="${res.exercises || res.problems}" target="_blank">[EXERCISES Suite]</a>`;
      if (res.slides) linksHtml += `<a class="resource-link-btn" href="${res.slides}" target="_blank">[SLIDES Deck]</a>`;

      content.innerHTML = `
        <div class="dossier-pill-row">
          <span class="dossier-stage-pill">${node.stageLabel || node.stage}</span>
          <span class="dossier-classification-pill">${classification}</span>
        </div>

        <div class="dossier-section">
          <h4>Pedagogical Concept &amp; Motivation</h4>
          <p>${node.whyLearnFirst || 'Foundational curriculum module.'}</p>
        </div>

        <div class="dossier-section">
          <h4>Mathematical Prerequisites</h4>
          <div class="chip-list">${prereqChips}</div>
        </div>

        <div class="dossier-section">
          <h4>Subsequent Progression &amp; Unlocked Horizons</h4>
          <div class="chip-list">${unlockChips}</div>
        </div>

        <div class="dossier-section">
          <h4>Typed Knowledge Connections (${outgoingRels.length + incomingRels.length})</h4>
          ${relsHtml}
        </div>

        <div class="dossier-section">
          <h4>Direct Workspace Deliverables</h4>
          <div class="resource-links-grid">${linksHtml}</div>
        </div>
      `;

      openDrawer('topic-inspector-drawer');
    }

    /* Master Init */
    (function init() {
      try {
        const savedTheme = localStorage.getItem('tda-theme');
        if (savedTheme === 'light' || savedTheme === 'dark') {
          document.documentElement.setAttribute('data-theme', savedTheme);
        }
      } catch (e) {}

      // Populate Quick Jump selector
      const jumpSel = document.getElementById('branch-quick-jump');
      if (jumpSel) {
        DISCIPLINES.forEach(d => {
          const opt = document.createElement('option');
          opt.value = d.id;
          opt.textContent = `${d.code} · ${d.name}`;
          jumpSel.appendChild(opt);
        });
      }

      switchMainView('overview');
    })();
"""

    # Combine everything
    full_html = (
        HTML_TEMPLATE_START +
        css_content +
        HTML_TEMPLATE_MID +
        roadmap_html +
        timeline_html +
        HTML_DRAWER_AND_FOOTER +
        f'\n  <script id="embedded-timeline-data" type="application/json">{embedded_timeline}</script>\n' +
        f'  <script id="embedded-study-path-data" type="application/json">{embedded_study_path}</script>\n' +
        f'  <script id="embedded-relationships-data" type="application/json">{embedded_relationships}</script>\n' +
        '  <script>\n' +
        roadmap_timeline_js + '\n' +
        js_content + '\n' +
        '  </script>\n</body>\n</html>'
    )

    out_path = ROOT / "index.html"
    out_path.write_text(full_html, encoding="utf-8")
    print(f"Successfully wrote index.html ({len(full_html)} chars, {len(full_html.splitlines())} lines)!")

if __name__ == "__main__":
    generate_master_index()
