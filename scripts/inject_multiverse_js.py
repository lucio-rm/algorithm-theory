#!/usr/bin/env python3
"""
scripts/inject_multiverse_js.py
Injects the comprehensive MULTIVERSE_DATA and the interactive Multiverse canvas controller
into index.html.
"""

import json
import re

def get_multiverse_data():
    return {
        "trunk": [
            {
                "id": "ST-0",
                "code": "00.FOUNDATIONS",
                "title": "Mathematical Foundations & Primitive Structures",
                "x": 150,
                "y": 430,
                "paradigm": "Discrete Math, Proof Invariants & Graphs",
                "summary": "The baseline axiomatic substrate: loop invariants, structural induction, asymptotic notations, amortized potential functions, and graph representations.",
                "branchesOriginated": []
            },
            {
                "id": "ST-1",
                "code": "01.DIVIDE_CONQUER",
                "title": "Divide & Conquer, Recurrences & Spectral FFT",
                "x": 310,
                "y": 430,
                "paradigm": "Divide and Conquer",
                "summary": "State-space splitting, Master Theorem, Strassen matrix multiplication, Karatsuba integer multiplication, Closest Pair, and Fast Fourier Transform.",
                "branchesOriginated": ["quantum", "algebra", "geom"]
            },
            {
                "id": "ST-2",
                "code": "02.GREEDY",
                "title": "Greedy Algorithms, Exchange Arguments & Matroids",
                "x": 470,
                "y": 430,
                "paradigm": "Greedy Choice & Combinatorial Independence",
                "summary": "Optimal local choices via exchange proofs: Interval Scheduling, Huffman prefix-free coding, Kruskal/Prim MST, and Matroid optimization.",
                "branchesOriginated": ["bio", "info"]
            },
            {
                "id": "ST-3",
                "code": "03.DYNAMIC_PROG",
                "title": "Dynamic Programming & DAG Bellman Equations",
                "x": 630,
                "y": 430,
                "paradigm": "Dynamic Programming",
                "summary": "Principle of Optimality, topological ordering of subproblems in DAGs, memoization, Knapsack, Matrix Chain, Sequence Alignment, and Bellman-Ford.",
                "branchesOriginated": ["cogsci"]
            },
            {
                "id": "ST-4",
                "code": "04.LINEAR_PROG",
                "title": "Linear Programming, Polyhedra & Duality",
                "x": 790,
                "y": 430,
                "paradigm": "Convex Polyhedral Optimization",
                "summary": "Simplex edge-walk, Farkas Lemma, Strong Duality, Complementary Slackness, and Interior Point polynomial-time optimization.",
                "branchesOriginated": ["econ"]
            },
            {
                "id": "ST-5",
                "code": "05.NETWORK_FLOWS",
                "title": "Network Flows, Cuts & Min-Max Duality",
                "x": 950,
                "y": 430,
                "paradigm": "Network Flows & Combinatorial Duality",
                "summary": "Ford-Fulkerson, Edmonds-Karp, Dinic blocking flows, Push-Relabel, Bipartite Matching, and Min-Cut path-packing dualities.",
                "branchesOriginated": ["distrib"]
            },
            {
                "id": "ST-6",
                "code": "06.REDUCTIONS_NP",
                "title": "Reductions, Intractability & NP-Completeness",
                "x": 1110,
                "y": 430,
                "paradigm": "Structural & Computational Complexity",
                "summary": "Cook-Levin Theorem, Karp's 21 reductions, polynomial transformations, P vs NP, coNP, and the polynomial hierarchy.",
                "branchesOriginated": ["algebra", "econ"]
            },
            {
                "id": "ST-7",
                "code": "07.APPROXIMATION",
                "title": "Approximation Algorithms & LP Rounding",
                "x": 1270,
                "y": 430,
                "paradigm": "Approximation & Relaxations",
                "summary": "PTAS, FPTAS, Greedy Set Cover H_n, Christofides 3/2 Metric TSP, LP randomized rounding, and Primal-Dual schemata.",
                "branchesOriginated": ["geom"]
            },
            {
                "id": "ST-8",
                "code": "08.RANDOMIZED",
                "title": "Randomized Algorithms, Martingales & Derandomization",
                "x": 1430,
                "y": 430,
                "paradigm": "Randomized Computation & Probabilistic Method",
                "summary": "Las Vegas vs Monte Carlo, Chernoff-Hoeffding concentration bounds, Karger min-cut, Miller-Rabin primality, and the Probabilistic Method.",
                "branchesOriginated": ["quantum", "cogsci"]
            }
        ],
        "branches": [
            {
                "id": "econ",
                "name": "Economics & Algorithmic Game Theory",
                "color": "#f59e0b",
                "glow": "rgba(245, 158, 11, 0.45)",
                "icon": "[ECON]",
                "divergenceAngle": "30° Upward",
                "distance": "Near-Core (LP Duality / PPAD)",
                "rootNodeId": "ST-4",
                "monographPath": "03-beyond-tda/branches/01-economics-and-algorithmic-game-theory.md",
                "description": "Examines computation when input data is owned by self-interested strategic agents whose private utilities must be aligned via auctions, contracts, and market equilibria.",
                "milestones": [
                    {
                        "id": "ECON-1",
                        "title": "Zero-Sum Minimax & Nash Mixed Equilibria",
                        "era": "1928 / 1950",
                        "level": "Level 1: Core Divergence",
                        "authors": "John von Neumann, John F. Nash Jr.",
                        "mechanics": "Minimax theorem establishes that in 2-player zero-sum games, max_x min_y x^T A y = min_y max_x x^T A y, solvable in polynomial time via Linear Programming duality. Nash (1950) proves general finite games possess at least one mixed equilibrium via Kakutani fixed-point theorem.",
                        "whyLearn": "Without equilibrium analysis, any multi-agent algorithm (trading bots, auction platforms, routing protocols) fails because participants anticipate and game the system's deterministic rules.",
                        "industry": "High-frequency trading market making, automated ad exchanges (Google/Meta), multi-agent reinforcement learning (MARL).",
                        "rarity": "Top 0.5% of programmers; ~2,000 game theorists globally.",
                        "doi": "10.1073/pnas.36.1.48",
                        "citation": "J. F. Nash, 'Equilibrium points in n-person games', PNAS 36(1):48-49, 1950.",
                        "books": [
                            {"title": "Nisan, Roughgarden, Tardos, Vazirani, Algorithmic Game Theory", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Roughgarden, Twenty Lectures on Algorithmic Game Theory", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Exact 2-player zero-sum equilibria compute in polynomial time via LP. Nash equilibria always exist in finite games.",
                        "openFrontier": "Can exact pure Nash equilibria in general congestion games with arbitrary player weights be computed in subexponential time?"
                    },
                    {
                        "id": "ECON-2",
                        "title": "Price of Anarchy & Selfish Routing",
                        "era": "1999 / 2002",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Tim Roughgarden, Éva Tardos, Christos Papadimitriou",
                        "mechanics": "Quantifies efficiency loss of selfish decentralized routing: Price of Anarchy = Cost(Worst Nash) / Cost(Social Optimum). Roughgarden & Tardos prove PoA = 4/3 for non-atomic routing with affine latency functions using potential functions and variational inequalities.",
                        "whyLearn": "Proves when central coordination is unnecessary vs when selfish behavior causes catastrophic congestion collapses (Braess's Paradox).",
                        "industry": "Akamai / Cloudflare global CDN routing, Google Maps / Waze traffic routing, BGP internet backbone peering.",
                        "rarity": "Top 0.1% of engineers; ~1,000 network game theorists.",
                        "doi": "10.1145/505241.505243",
                        "citation": "T. Roughgarden & É. Tardos, 'How bad is selfish routing?', J. ACM 49(2):236-259, 2002.",
                        "books": [
                            {"title": "Roughgarden, Selfish Routing and the Price of Anarchy, MIT Press", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "PoA for affine latencies is strictly bounded by 4/3 regardless of network topology. Roughgarden's smoothness framework unifies routing and auctions.",
                        "openFrontier": "Tight Price of Anarchy bounds for non-atomic selfish routing with heterogeneous user values of time."
                    },
                    {
                        "id": "ECON-3",
                        "title": "PPAD-Completeness of Nash Equilibrium",
                        "era": "2006 / 2009",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Constantinos Daskalakis, Paul W. Goldberg, Christos H. Papadimitriou",
                        "mechanics": "Defines complexity class PPAD (Polynomial Parity Arguments on Directed Graphs). Proves computing a Nash equilibrium in 2-player bimatrix games is PPAD-complete via reductions from 2D Brouwer fixed points and End-of-the-Line circuits.",
                        "whyLearn": "Proves that equilibrium computation is computationally hard even though an equilibrium is mathematically guaranteed to exist. Fundamental limitation on predictive economics.",
                        "industry": "Algorithmic economics research, macroeconomic stability analysis, cryptocurrency tokenomics.",
                        "rarity": "Top 0.01% of computer scientists; ~400 complexity theorists worldwide.",
                        "doi": "10.1137/070699652",
                        "citation": "C. Daskalakis, P. W. Goldberg, C. H. Papadimitriou, 'The Complexity of Computing a Nash Equilibrium', SIAM J. Comput. 39(1):195-259, 2009.",
                        "books": [
                            {"title": "Papadimitriou, Computational Complexity, Addison-Wesley", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Computing a 2-player Nash equilibrium is PPAD-complete even for {0, 1} normalized payoffs.",
                        "openFrontier": "Can an epsilon-approximate Nash equilibrium in bimatrix games be computed in polynomial time for any constant epsilon > 0 (current best is 0.3393)?"
                    },
                    {
                        "id": "ECON-4",
                        "title": "Vickrey-Clarke-Groves (VCG) Mechanism Design",
                        "era": "1961 / 1973",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "William Vickrey, Edward H. Clarke, Theodore Groves, Roger Myerson",
                        "mechanics": "Dominant Strategy Incentive Compatible (DSIC) mechanisms. Allocates goods to maximize social surplus sum v_i(x) and charges player i their negative externality on other players: p_i = max sum_{j!=i} v_j(x_{-i}) - sum_{j!=i} v_j(x^*). Myerson's Lemma characterizes all truthful single-parameter auctions via monotonicity.",
                        "whyLearn": "Tells engineers how to build auction protocols where participants have ZERO incentive to lie, snipe, or strategically withhold information.",
                        "industry": "Google / Meta sponsored search ad auctions ($200B+ annual revenue), FCC radio spectrum auctions, electricity grid wholesale markets.",
                        "rarity": "Top 0.05% of software engineers; ~1,200 auction theorists.",
                        "doi": "10.1111/j.1540-6261.1961.tb02789.x",
                        "citation": "W. Vickrey, 'Counterspeculation, auctions, and competitive sealed tenders', J. Finance 16(1):8-37, 1961; R. Myerson, Math. Oper. Res. 6(1):58-73, 1981.",
                        "books": [
                            {"title": "Milgrom, Putting Auction Theory to Work, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Krishna, Auction Theory, Academic Press", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "VCG is the unique truthful mechanism maximizing social welfare over general valuation domains. Myerson's virtual valuation formula maximizes revenue.",
                        "openFrontier": "Optimal multi-item revenue-maximizing mechanism design with correlated bidder valuations remains open and structurally complex."
                    },
                    {
                        "id": "ECON-5",
                        "title": "Algorithmic Contract Theory & Moral Hazard",
                        "era": "2019 / STOC 2024",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Paul Dütting, Tim Roughgarden, Inbal Talgam-Cohen, Michal Feldman",
                        "mechanics": "Formulates principal-agent hidden-action contracts as combinatorial optimization. Principal offers payment scheme alpha(y) for observed outcome y; agent selects costly action a to maximize payoff. Studies approximation guarantees of simple linear contracts vs optimal menu contracts.",
                        "whyLearn": "Models modern gig economy algorithmic incentives (Uber, DoorDash), venture capital funding milestones, and AI agent delegation.",
                        "industry": "Autonomous AI agent workflows, DAO incentive mechanisms, decentralized labor platforms.",
                        "rarity": "Top 0.005% of theorists; ~150 researchers globally.",
                        "doi": "10.1109/FOCS.2019.00032",
                        "citation": "P. Dütting, T. Roughgarden, I. Talgam-Cohen, 'Simple versus Optimal Contracts', FOCS 2019, pp. 320-337.",
                        "books": [
                            {"title": "Bolton & Dewatripont, Contract Theory, MIT Press", "tier": "tier-reference", "label": "FRONTIER ADVANCED REFERENCE"}
                        ],
                        "proven": "Linear contracts achieve an e/(e-1) approx to the optimal contract in multi-action settings without externalities.",
                        "openFrontier": "Parameterized complexity of computing optimal contracts in multi-agent team production with complex agent interaction graphs."
                    }
                ]
            },
            {
                "id": "bio",
                "name": "Biology & Evolutionary Metaheuristics",
                "color": "#10b981",
                "glow": "rgba(16, 185, 129, 0.45)",
                "icon": "[BIO]",
                "divergenceAngle": "75° Downward",
                "distance": "Far Divergence (Empirical / Heuristic)",
                "rootNodeId": "ST-2",
                "monographPath": "03-beyond-tda/branches/02-biology-and-evolutionary-metaheuristics.md",
                "description": "Explores optimization when mathematical objectives are black-box, noisy, and non-differentiable, taking inspiration from natural selection, swarm dynamics, and DNA nanotechnology.",
                "milestones": [
                    {
                        "id": "BIO-1",
                        "title": "Genetic Algorithms & The Schema Theorem",
                        "era": "1975",
                        "level": "Level 1: Core Divergence",
                        "authors": "John H. Holland, David E. Goldberg",
                        "mechanics": "Population-based search using bitstring genotypes, proportional/tournament selection, crossover, and mutation. Holland's Schema Theorem models exponential growth of short, low-order, above-average schema templates across generations.",
                        "whyLearn": "Provides the foundational framework for exploring vast rugged combinatorial search spaces without requiring gradient information.",
                        "industry": "Automated hardware logic synthesis, aerospace structural topology optimization.",
                        "rarity": "Top 5% know heuristic GAs; rigorous drift analysis understood by < 0.05%.",
                        "doi": "10.7551/mitpress/1090.001.0001",
                        "citation": "J. H. Holland, 'Adaptation in Natural and Artificial Systems', Univ. of Michigan Press, 1975.",
                        "books": [
                            {"title": "Goldberg, Genetic Algorithms in Search, Optimization, and Machine Learning", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Eiben & Smith, Introduction to Evolutionary Computing", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Holland's Schema growth inequality under proportional selection. No Free Lunch Theorem (Wolpert & Macready 1997).",
                        "openFrontier": "Proving formal runtime bounds for crossover-driven GAs on hierarchical deceptive combinatorial fitness landscapes."
                    },
                    {
                        "id": "BIO-2",
                        "title": "Simulated Annealing & Logarithmic Cooling",
                        "era": "1983 / 1988",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Scott Kirkpatrick, C. Daniel Gelatt, Mario P. Vecchi, Bruce Hajek",
                        "mechanics": "Physics-inspired Markov chain Monte Carlo local search accepting worsening moves with probability exp(-Delta E / T). Hajek's Theorem proves asymptotic convergence to the global optimum iff temperature cools as T(t) >= d* / ln(t+2), where d* is the critical depth of local traps.",
                        "whyLearn": "The premier provably convergent stochastic metaheuristic for escaping deep local minima in NP-hard combinatorial optimization.",
                        "industry": "VLSI microchip floorplanning (Cadence, Synopsys), protein conformational search, flight crew scheduling.",
                        "rarity": "Top 1% of engineers; ~1,500 stochastic optimization theorists.",
                        "doi": "10.1126/science.220.4598.671",
                        "citation": "S. Kirkpatrick, C. D. Gelatt, M. P. Vecchi, 'Optimization by Simulated Annealing', Science 220:671-680, 1983; B. Hajek, Math. Oper. Res. 13(2):311-329, 1988.",
                        "books": [
                            {"title": "Aarts & Korst, Simulated Annealing and Boltzmann Machines, Wiley", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Global convergence with probability 1 under Hajek logarithmic cooling schedule.",
                        "openFrontier": "Non-asymptotic finite-time concentration bounds on rugged spin-glass combinatorial landscapes."
                    },
                    {
                        "id": "BIO-3",
                        "title": "Ant Colony Optimization & Swarm Intelligence",
                        "era": "1992 / 1995",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Marco Dorigo, James Kennedy, Russell Eberhart",
                        "mechanics": "Stigmergy-based multi-agent search. Ants construct tours stochastically biased by pheromone trails tau_ij and greedy heuristics eta_ij. Pheromones evaporate at rate rho and are reinforced by high-quality solutions.",
                        "whyLearn": "Enables robust decentralized pathfinding and load balancing without a single point of failure or centralized master node.",
                        "industry": "Dynamic telecommunications packet routing, automated warehouse fleet routing (Amazon Kiva robots).",
                        "rarity": "Top 2% of software engineers; ~800 swarm theorists worldwide.",
                        "doi": "10.1109/3477.484436",
                        "citation": "M. Dorigo, V. Maniezzo, A. Colorni, 'Ant system: optimization by a colony of cooperating agents', IEEE Trans. SMC 26(1):29-41, 1996.",
                        "books": [
                            {"title": "Dorigo & Stützle, Ant Colony Optimization, MIT Press", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Convergence of Max-Min Ant System to the optimal tour with probability 1 as iterations -> infty.",
                        "openFrontier": "Proving polynomial runtime bounds for ACO on dynamic graph topology instances."
                    },
                    {
                        "id": "BIO-4",
                        "title": "CMA-ES: Covariance Matrix Adaptation",
                        "era": "2001",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Nikolaus Hansen, Andreas Ostermeier",
                        "mechanics": "The gold standard in continuous black-box optimization. Adapts the full covariance matrix C of a multivariate Gaussian search distribution, learning pairwise variable dependencies and achieving invariance to affine coordinate transformations and monotonic objective scalings.",
                        "whyLearn": "Outperforms gradient-based and heuristic methods on ill-conditioned, non-convex, non-separable continuous functions where gradients do not exist.",
                        "industry": "Aerospace satellite antenna design (NASA ST5), deep learning hyperparameter tuning, robotic locomotion gait optimization.",
                        "rarity": "Top 0.1% of engineers; ~300 researchers worldwide.",
                        "doi": "10.1162/106365601750190398",
                        "citation": "N. Hansen & A. Ostermeier, 'Completely Derandomized Self-Adaptation in Evolution Strategies', Evol. Comput. 9(2):159-195, 2001.",
                        "books": [
                            {"title": "Auger & Doerr (Eds.), Theory of Randomized Search Heuristics, World Scientific", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Rotational invariance and monotonic step-size convergence on convex quadratic functions.",
                        "openFrontier": "Rigorous proof of linear convergence rate on general ill-conditioned non-convex quadratic funnels."
                    },
                    {
                        "id": "BIO-5",
                        "title": "DNA Computing & Winfree Tile Self-Assembly",
                        "era": "1994 / 1998",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Leonard M. Adleman, Erik Winfree, Paul W. K. Rothemund",
                        "mechanics": "Adleman solves Hamiltonian Path via massive parallel DNA hybridization and ligation. Winfree's abstract Tile Assembly Model (aTAM) proves that 2D crystal growth governed by local glue affinities is strictly Turing complete at temperature 2.",
                        "whyLearn": "Extends algorithmic theory into the physical synthesis of matter; demonstrates that molecular self-assembly computes geometry.",
                        "industry": "DNA origami nanorobots for targeted cancer drug delivery, molecular logic circuits, biosensors.",
                        "rarity": "Top 0.001% of programmers; ~250 molecular computing researchers globally.",
                        "doi": "10.1126/science.7973651",
                        "citation": "L. M. Adleman, 'Molecular computation of solutions to combinatorial problems', Science 266:1021-1024, 1994; E. Winfree, Ph.D. Thesis, Caltech, 1998.",
                        "books": [
                            {"title": "Rothemund & Winfree, The Programmed Assembly of DNA, Nature", "tier": "tier-reference", "label": "FRONTIER ADVANCED REFERENCE"}
                        ],
                        "proven": "The 2D abstract Tile Assembly Model is strictly Turing complete at temperature 2.",
                        "openFrontier": "Minimum tile complexity K_tile(S) to assemble arbitrary n x n shapes with error resilience under physical kinetics."
                    }
                ]
            },
            {
                "id": "quantum",
                "name": "Physics & Quantum Computation",
                "color": "#a855f7",
                "glow": "rgba(168, 85, 247, 0.5)",
                "icon": "[QTM]",
                "divergenceAngle": "45° Upward",
                "distance": "Orthogonal Hardware Paradigm (BQP)",
                "rootNodeId": "ST-1",
                "monographPath": "03-beyond-tda/branches/03-physics-and-quantum-computation.md",
                "description": "Refutes the Extended Church-Turing Thesis by exploiting complex Hilbert spaces, quantum superposition, entanglement, and unitary interference transformations.",
                "milestones": [
                    {
                        "id": "QTM-1",
                        "title": "Quantum Fourier Transform & Phase Estimation",
                        "era": "1994 / 1995",
                        "level": "Level 1: Core Divergence",
                        "authors": "David Deutsch, Peter W. Shor, Alexei Kitaev",
                        "mechanics": "Applies unitary discrete Fourier transform to quantum state amplitudes: |j> -> (1/sqrt(N)) sum omega^{jk} |k>. Implemented with O(n^2) Hadamard and controlled-phase gates R_k. Quantum Phase Estimation extracts eigenvalues of unitary operators.",
                        "whyLearn": "The core algorithmic subroutine behind all exponential quantum speedups for abelian hidden subgroup problems.",
                        "industry": "Quantum chemistry Hamiltonian simulation, quantum sensor calibration.",
                        "rarity": "Top 0.05% of developers; ~1,500 quantum theorists globally.",
                        "doi": "10.48550/arXiv.quant-ph/9511026",
                        "citation": "A. Y. Kitaev, 'Quantum measurements and the Abelian Stabilizer Problem', arXiv:quant-ph/9511026, 1995.",
                        "books": [
                            {"title": "Nielsen & Chuang, Quantum Computation and Quantum Information, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Exact n-qubit QFT requires exactly n(n+1)/2 elementary quantum gates.",
                        "openFrontier": "Minimal-depth circuit architectures for fault-tolerant QFT under topological surface code constraints."
                    },
                    {
                        "id": "QTM-2",
                        "title": "Shor's Polynomial-Time Factoring Algorithm",
                        "era": "1994",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Peter W. Shor",
                        "mechanics": "Reduces integer factoring N = p*q to period-finding of f(x) = a^x mod N. Uses modular exponentiation in superposition and QFT to extract period r in O((log N)^3) operations, placing Factoring in BQP.",
                        "whyLearn": "Proves that quantum computers can break all standard public-key cryptography (RSA, Diffie-Hellman, ECC), forcing a worldwide post-quantum cryptography transition.",
                        "industry": "National cybersecurity standards (NIST), post-quantum migration, quantum hardware benchmarks.",
                        "rarity": "Top 0.01% of software engineers; ~500 quantum algorithmists.",
                        "doi": "10.1109/SFCS.1994.365700",
                        "citation": "P. W. Shor, 'Algorithms for quantum computation: discrete logarithms and factoring', FOCS 1994, pp. 124-134.",
                        "books": [
                            {"title": "Aaronson, Quantum Computing Since Democritus, Cambridge", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Integer factoring and discrete log are in BQP with polynomial circuit depth.",
                        "openFrontier": "Is Factoring in classical polynomial time P? (Unresolved classical complexity question)."
                    },
                    {
                        "id": "QTM-3",
                        "title": "Grover's O(sqrt(N)) Unstructured Quantum Search",
                        "era": "1996",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Lov K. Grover, Gilles Brassard, Peter Høyer",
                        "mechanics": "Iterates amplitude amplification: oracle phase flip R_w followed by diffusion operator D = 2|psi><psi| - I. Rotates state vector toward marked item in O(sqrt(N)) queries. Bennett-Bernstein-Brassard-Vazirani (BBBV 1997) prove Omega(sqrt(N)) is strictly optimal.",
                        "whyLearn": "Provides a quadratic speedup for all NP search problems and establishes the fundamental query complexity lower-bound limits of quantum acceleration.",
                        "industry": "Cryptanalytic preimage search on symmetric ciphers (AES-128 reduced to 64-bit security), quantum database search.",
                        "rarity": "Top 0.05% of programmers; ~1,000 quantum algorithmists.",
                        "doi": "10.1145/237814.237866",
                        "citation": "L. K. Grover, 'A fast mechanical search algorithm for quantum computers', STOC 1996, pp. 212-219; C. H. Bennett et al., SIAM J. Comput. 26(5):1510-1523, 1997.",
                        "books": [
                            {"title": "Kaye, Laflamme, Mosca, An Introduction to Quantum Computing, Oxford", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Theta(sqrt(N)) is the exact query complexity for unstructured black-box quantum search.",
                        "openFrontier": "Optimal quantum speedups for general non-uniform distributed quantum walk searches on dynamic graphs."
                    },
                    {
                        "id": "QTM-4",
                        "title": "HHL Algorithm for Quantum Linear Systems",
                        "era": "2009",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Aram W. Harrow, Avinatan Hassidim, Seth Lloyd",
                        "mechanics": "Solves Hermitian linear system A|x> = |b> in time O(kappa^2 s^2 log(N) / epsilon) producing a quantum state |x>, achieving exponential speedup in dimension N over classical Gaussian elimination O(N^3).",
                        "whyLearn": "The gateway algorithm to quantum machine learning, differential equation solvers, and quantum fluid dynamics.",
                        "industry": "Quantum finance portfolio optimization, aerospace computational fluid dynamics simulations.",
                        "rarity": "Top 0.005% of computer scientists; ~400 researchers globally.",
                        "doi": "10.1103/PhysRevLett.103.150502",
                        "citation": "A. W. Harrow, A. Hassidim, S. Lloyd, 'Quantum Algorithm for Linear Systems of Equations', Phys. Rev. Lett. 103:150502, 2009.",
                        "books": [
                            {"title": "Wittek, Quantum Machine Learning, Academic Press", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "HHL scales logarithmically in matrix dimension N for sparse well-conditioned systems.",
                        "openFrontier": "Which quantum machine learning algorithms survive Ewin Tang's classical randomized dequantization techniques?"
                    },
                    {
                        "id": "QTM-5",
                        "title": "QSVT: Quantum Singular Value Transformation",
                        "era": "2019",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "András Gilyén, Yuan Su, Guang Hao Low, Nathan Wiebe",
                        "mechanics": "The Grand Unified Framework of quantum algorithms. Block-encodes matrix A into a unitary U and applies arbitrary polynomial transformations P(A) to singular values via interleaved phase angles. Subsumes QFT, Grover, HHL, and Hamiltonian simulation as special cases.",
                        "whyLearn": "The modern language of quantum theoretical research; synthesizes previously fragmented quantum techniques into pure polynomial algebra.",
                        "industry": "Google Quantum AI, IBM Quantum, Microsoft Azure Quantum research labs.",
                        "rarity": "Top 0.001% of software engineers; ~200 theorists worldwide.",
                        "doi": "10.1145/3313276.3316366",
                        "citation": "A. Gilyén, Y. Su, G. H. Low, N. Wiebe, 'Quantum singular value transformation and beyond: exponential separations for quantum algorithms', STOC 2019, pp. 193-204.",
                        "books": [
                            {"title": "Lin, Lecture Notes on Quantum Algorithms for Scientific Computation, Cambridge", "tier": "tier-reference", "label": "FRONTIER ADVANCED REFERENCE"}
                        ],
                        "proven": "Optimal polynomial singular-value transformation with logarithmic error scaling in 1/epsilon.",
                        "openFrontier": "Can QSVT or any quantum method solve non-abelian Hidden Subgroup Problems (e.g., Shortest Vector Problem in lattices) in polynomial time?"
                    }
                ]
            },
            {
                "id": "cogsci",
                "name": "Cognitive Science & Reinforcement Learning",
                "color": "#f43f5e",
                "glow": "rgba(244, 63, 94, 0.45)",
                "icon": "[COG]",
                "divergenceAngle": "35° Downward",
                "distance": "Near-Core (DP / Bellman Operators)",
                "rootNodeId": "ST-3",
                "monographPath": "03-beyond-tda/branches/04-cognitive-science-and-reinforcement-learning.md",
                "description": "Studies adaptive autonomous decision-making in unknown stochastic environments through trial-and-error, Bellman contraction mappings, and energy landscapes.",
                "milestones": [
                    {
                        "id": "COG-1",
                        "title": "Hopfield Networks & Associative Energy Landscapes",
                        "era": "1982",
                        "level": "Level 1: Core Divergence",
                        "authors": "John J. Hopfield (Nobel Prize in Physics 2024)",
                        "mechanics": "Recurrent network of binary spins s_i in {-1, +1} with symmetric weights W. Introduces Lyapunov energy function E = -1/2 sum w_ij s_i s_j. Asynchronous state updates monotonically decrease E, guaranteeing convergence to local energy attractors (memories).",
                        "whyLearn": "Founded physics-based neural computation and content-addressable memory; paved the way for Boltzmann machines and modern foundation models.",
                        "industry": "Neuromorphic hardware (Intel Loihi), associative memory chips, combinatorial optimization accelerators.",
                        "rarity": "Top 0.5% of programmers; ~2,000 cognitive scientists.",
                        "doi": "10.1073/pnas.79.8.2554",
                        "citation": "J. J. Hopfield, 'Neural networks and physical systems with emergent collective computational abilities', PNAS 79(8):2554-2558, 1982.",
                        "books": [
                            {"title": "Hertz, Krogh, Palmer, Introduction to the Theory of Neural Computation, Westview", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Asynchronous updates strictly converge to a fixed point. Storage capacity limit is C approx 0.138 N patterns before crosstalk errors.",
                        "openFrontier": "Exact basin of attraction volume geometry for dense associative memories with continuous state spaces."
                    },
                    {
                        "id": "COG-2",
                        "title": "Multi-Armed Bandits & Upper Confidence Bound (UCB1)",
                        "era": "1985 / 2002",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Tze Leung Lai, Herbert Robbins, Peter Auer, Nicolò Cesa-Bianchi, Paul Fischer",
                        "mechanics": "Formalizes exploration vs exploitation. UCB1 chooses arm maximizing mu_i + sqrt(2 ln t / T_i(t)), optimism in the face of uncertainty. Proves optimal logarithmic cumulative regret R_T = O(sum ln T / Delta_i).",
                        "whyLearn": "The fundamental mathematical model for real-time sequential optimization under uncertainty with partial feedback.",
                        "industry": "A/B testing experimentation platforms (Netflix, Optimizely), digital ad click-through optimization, clinical drug trials.",
                        "rarity": "Top 0.1% of engineers; ~1,000 statistical learning theorists.",
                        "doi": "10.1023/A:1013689704352",
                        "citation": "P. Auer, N. Cesa-Bianchi, P. Fischer, 'Finite-time Analysis of the Multiarmed Bandit Problem', Mach. Learn. 47:235-256, 2002.",
                        "books": [
                            {"title": "Lattimore & Szepesvári, Bandit Algorithms, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Slivkins, Introduction to Multi-Armed Bandits, NOW Publishers", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Theta(sqrt(KT)) minimax regret lower bound on horizon T for K arms.",
                        "openFrontier": "Minimax optimal algorithms for restless non-stationary bandits with unknown adversarial transition rates."
                    },
                    {
                        "id": "COG-3",
                        "title": "Markov Decision Processes & Bellman Optimality",
                        "era": "1957 / 1998",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Richard E. Bellman, Richard S. Sutton, Andrew G. Barto",
                        "mechanics": "MDP (S, A, P, R, gamma). Bellman optimality operator T* V(s) = max_a [R(s,a) + gamma sum P(s'|s,a) V(s')]. Banach fixed-point contraction mapping in l_infty norm guarantees unique optimal value function V* and policy convergence.",
                        "whyLearn": "The core mathematical framework underlying all modern reinforcement learning and sequential autonomous decision-making.",
                        "industry": "AlphaGo, DeepMind robotics locomotion, automated data center cooling (Google DeepMind).",
                        "rarity": "Top 0.5% know applied RL; formal contraction analysis and PAC-MDP sample bounds known by < 0.05%.",
                        "doi": "10.1007/BF00992698",
                        "citation": "C. J. C. H. Watkins & P. Dayan, 'Q-learning', Mach. Learn. 8:279-292, 1992.",
                        "books": [
                            {"title": "Sutton & Barto, Reinforcement Learning: An Introduction, MIT Press", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Bertsekas, Dynamic Programming and Optimal Control, Athena Scientific", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Bellman operator is a gamma-contraction in l_infty, guaranteeing geometric convergence of Value Iteration.",
                        "openFrontier": "Sample complexity bounds for non-linear function approximation in partially observable MDPs (POMDPs)."
                    },
                    {
                        "id": "COG-4",
                        "title": "Adversarial Bandits & Regret Minimization (EXP3)",
                        "era": "1997 / 2002",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Yoav Freund, Robert E. Schapire, Peter Auer, Nicolò Cesa-Bianchi",
                        "mechanics": "EXP3 (Exponential weights for Exploration and Exploitation) achieves expected regret O(sqrt(K T ln K)) against an arbitrary, non-stochastic, adversarial environment using importance-weighted estimators.",
                        "whyLearn": "Guarantees robust learning performance without requiring any distributional or i.i.d. assumptions on observed data.",
                        "industry": "High-frequency algorithmic trading against adversarial order books, cybersecurity intrusion defense.",
                        "rarity": "Top 0.02% of engineers; ~500 online learning theorists.",
                        "doi": "10.1137/S0097539701398375",
                        "citation": "P. Auer et al., 'The Nonstochastic Multiarmed Bandit Problem', SIAM J. Comput. 32(1):48-77, 2002.",
                        "books": [
                            {"title": "Cesa-Bianchi & Lugosi, Prediction, Learning, and Games, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "EXP3 achieves sublinear O(sqrt(K T ln K)) regret against any oblivious adversary.",
                        "openFrontier": "High-probability regret bounds matching the expected bound without extraneous ln(1/delta) factors for contextual bandits."
                    },
                    {
                        "id": "COG-5",
                        "title": "Modern Dense Hopfield Networks & Transformer Attention",
                        "era": "2016 / 2020",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Dmitry Krotov, John J. Hopfield, Sepp Hochreiter",
                        "mechanics": "Replaces quadratic energy with exponential interaction E = -sum exp(beta <x, x^mu>). Proves the continuous update rule is mathematically isomorphic to the Transformer self-attention mechanism: softmax(Q K^T / sqrt(d)) V! Expands memory capacity from O(N) to O(2^{N/2}).",
                        "whyLearn": "Connects 1980s associative memory physics directly to Large Language Models (ChatGPT, Gemini), providing an energy-based foundation for transformer architectures.",
                        "industry": "Foundation models (OpenAI, Anthropic, Google), molecular biology sequence retrieval, protein folding prediction.",
                        "rarity": "Top 0.005% of developers; ~250 theorists globally.",
                        "doi": "10.48550/arXiv.2008.02217",
                        "citation": "H. Ramsauer et al., 'Hopfield Networks is All You Need', ICLR 2021 (arXiv:2008.02217); D. Krotov & J. J. Hopfield, NeurIPS 2016.",
                        "books": [
                            {"title": "MacKay, Information Theory, Inference, and Learning Algorithms, Cambridge", "tier": "tier-reference", "label": "FRONTIER ADVANCED REFERENCE"}
                        ],
                        "proven": "Exponential interaction functions yield exponential pattern storage capacity C propto exp(c N).",
                        "openFrontier": "Phase transition boundaries between associative retrieval, spin-glass metastable states, and hallucination in deep recurrent modern Hopfield networks."
                    }
                ]
            },
            {
                "id": "algebra",
                "name": "Algebra, Number Theory & Cryptography",
                "color": "#6366f1",
                "glow": "rgba(99, 102, 241, 0.5)",
                "icon": "[ALG]",
                "divergenceAngle": "20° Upward",
                "distance": "Pure Theoretical Core Extension",
                "rootNodeId": "ST-1",
                "monographPath": "03-beyond-tda/branches/05-algebra-number-theory-and-cryptography.md",
                "description": "Harnesses algebraic geometry, group theory, finite fields, and Euclidean lattice basis reduction to achieve subexponential classification and post-quantum cryptographic hardness.",
                "milestones": [
                    {
                        "id": "ALG-1",
                        "title": "LLL Lattice Basis Reduction Algorithm",
                        "era": "1982",
                        "level": "Level 1: Core Divergence",
                        "authors": "Arjen K. Lenstra, Hendrik W. Lenstra Jr., László Lovász",
                        "mechanics": "Polynomial-time lattice basis reduction. Maintains Gram-Schmidt orthogonalization mu_ij and enforces the Lovász exchange condition (delta - mu_{i,i-1}^2)||b_{i-1}^*||^2 <= ||b_i^*||^2. Finds a basis whose shortest vector is within factor 2^{(n-1)/2} of the absolute shortest non-zero vector.",
                        "whyLearn": "Revolutionized polynomial factoring over Q, integer programming in fixed dimension, and broke knapsack cryptosystems.",
                        "industry": "Post-quantum cryptanalysis, integer programming solvers, RSA low-exponent attacks.",
                        "rarity": "Top 0.05% of software engineers; ~800 lattice theorists worldwide.",
                        "doi": "10.1007/BF01457454",
                        "citation": "A. K. Lenstra, H. W. Lenstra Jr., L. Lovász, 'Factoring polynomials with rational coefficients', Math. Ann. 261(4):515-534, 1982.",
                        "books": [
                            {"title": "Galbraith, Mathematics of Public Key Cryptography, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Nguyen & Vallée (Eds.), The LLL Algorithm, Springer", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "LLL terminates in at most O(n^2 log(B)) basis swap operations in polynomial time.",
                        "openFrontier": "Can an approximation factor better than 2^{Theta(n)} for Shortest Vector Problem (SVP) be achieved in polynomial time?"
                    },
                    {
                        "id": "ALG-2",
                        "title": "Babai's Nearest Plane Algorithm for CVP",
                        "era": "1986",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "László Babai",
                        "mechanics": "Solves Closest Vector Problem (CVP) given an LLL-reduced basis. Projects target vector t onto the subspace orthogonal to the first n-1 vectors, rounds to the nearest lattice hyperplane, and recurses in dimension n-1, achieving 2^{(n-1)/2} approximation.",
                        "whyLearn": "The canonical algorithm for bounded-distance lattice decoding and cryptanalysis of hidden linear forms.",
                        "industry": "Cryptanalysis of faulty ECDSA nonces, GPS integer carrier phase ambiguity resolution.",
                        "rarity": "Top 0.02% of engineers; ~500 researchers globally.",
                        "doi": "10.1007/BF02579403",
                        "citation": "L. Babai, 'On Lovász' lattice reduction and the nearest lattice point problem', Combinatorica 6(1):1-13, 1986.",
                        "books": [
                            {"title": "Micciancio & Goldwasser, Complexity of Lattice Problems, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Babai's Nearest Plane achieves approximation ratio 2^{(n-1)/2} for CVP in polynomial time.",
                        "openFrontier": "Determining the exact computational reduction boundary between SVP and CVP under deterministic polynomial reductions."
                    },
                    {
                        "id": "ALG-3",
                        "title": "Coppersmith's Method for Small Modular Roots",
                        "era": "1996",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Don Coppersmith",
                        "mechanics": "Transforms the non-linear modular polynomial equation f(x) = 0 mod N into a lattice problem whose short vectors correspond to polynomials that vanish over Z rather than Z_N, finding roots |x_0| < N^{1/d} in polynomial time via LLL.",
                        "whyLearn": "The ultimate cryptanalytic weapon against textbook RSA (small public exponent e=3, stereotyped messages, Boneh-Durfee private key vulnerability).",
                        "industry": "Cryptographic protocol vulnerability auditing, zero-knowledge constraint verification.",
                        "rarity": "Top 0.01% of software engineers; ~300 cryptanalysts worldwide.",
                        "doi": "10.1007/s001459900021",
                        "citation": "D. Coppersmith, 'Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities', J. Cryptology 10(4):233-260, 1997.",
                        "books": [
                            {"title": "Hoffstein, Pipher, Silverman, An Introduction to Mathematical Cryptography, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Finds all small modular roots |x_0| < N^{1/d} in polynomial time for degree-d polynomials.",
                        "openFrontier": "Extending Coppersmith's provable bounds to general multivariate polynomials with >= 3 variables without algebraic independence heuristics."
                    },
                    {
                        "id": "ALG-4",
                        "title": "AKS Deterministic Polynomial Primality Test",
                        "era": "2002",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Manindra Agrawal, Neeraj Kayal, Nitin Saxena",
                        "mechanics": "Proves that testing if n is prime is in deterministic polynomial time O~(log^6 n) unconditionally. Based on polynomial identity (X+a)^n = X^n + a mod (X^r - 1, n) for a suitable small prime r = O(log^5 n).",
                        "whyLearn": "Resolved a 2000-year-old open question in mathematics ('Primes is in P') without relying on the Generalized Riemann Hypothesis.",
                        "industry": "Computer algebra systems (Mathematica, SageMath), formal mathematics verification in Lean / Coq.",
                        "rarity": "Top 0.05% of developers; ~600 computational number theorists.",
                        "doi": "10.4007/annals.2004.160.781",
                        "citation": "M. Agrawal, N. Kayal, N. Saxena, 'PRIMES is in P', Ann. Math. 160(2):781-793, 2004.",
                        "books": [
                            {"title": "Crandall & Pomerance, Prime Numbers: A Computational Perspective, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "PRIMES is in P with deterministic worst-case runtime O~(log^6 n).",
                        "openFrontier": "Does there exist an unconditional deterministic primality test running in O~(log^3 n) matching Miller's GRH-conditional test?"
                    },
                    {
                        "id": "ALG-5",
                        "title": "Babai's Quasi-Polynomial Graph Isomorphism & LWE",
                        "era": "2016 / 2005",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "László Babai, Oded Regev",
                        "mechanics": "Babai proves Graph Isomorphism solves in quasi-polynomial time exp((log n)^{O(1)}) using CFSG, primitive permutation groups, and the Johnson scheme Split-or-Johnson routine. Regev establishes Learning With Errors (LWE), proving average-case lattice hardness based on worst-case quantum lattice problems.",
                        "whyLearn": "Forms the mathematical backbone of modern post-quantum cryptography (NIST FIPS 203 ML-KEM) and cracked a 50-year open complexity status.",
                        "industry": "NIST Post-Quantum Cryptography standards, homomorphic encryption (Zama, Duality), Zero-Knowledge Proofs.",
                        "rarity": "Top 0.001% of software engineers; ~250 top theorists globally.",
                        "doi": "10.1145/2884435.2884587",
                        "citation": "L. Babai, 'Graph Isomorphism in Quasipolynomial Time', STOC 2016, pp. 684-697; O. Regev, 'On lattices, learning with errors, random linear codes, and cryptography', STOC 2005, pp. 84-93.",
                        "books": [
                            {"title": "Peikert, A Decade of Lattice Cryptography, NOW Publishers", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Graph Isomorphism is in QP = DTIME(2^{(log n)^{O(1)}}). LWE is as hard as worst-case lattice problems.",
                        "openFrontier": "Is Graph Isomorphism in polynomial time P? Can LWE be broken by quantum subexponential algorithms in 2^{o(n)} time?"
                    }
                ]
            },
            {
                "id": "info",
                "name": "Information Theory, Coding & Compression",
                "color": "#14b8a6",
                "glow": "rgba(20, 184, 166, 0.45)",
                "icon": "[INF]",
                "divergenceAngle": "25° Downward",
                "distance": "Direct Upstream Predecessor",
                "rootNodeId": "ST-2",
                "monographPath": "03-beyond-tda/branches/06-information-theory-and-data-compression.md",
                "description": "Establishes unconditional lower bounds and optimal limits on data compression and reliable communication across noisy physical media.",
                "milestones": [
                    {
                        "id": "INF-1",
                        "title": "Shannon Channel Capacity & Source Coding",
                        "era": "1948",
                        "level": "Level 1: Core Divergence",
                        "authors": "Claude E. Shannon",
                        "mechanics": "Defines entropy H(X) = -sum p(x) log2 p(x) and channel capacity C = max I(X;Y). Proves that reliable communication is possible at any rate R < C with arbitrarily small error probability using random codebooks and typicality decoding.",
                        "whyLearn": "The foundation of digital communication and the source of unconditional lower bounds in sorting and streaming data structures.",
                        "industry": "4G/5G/6G cellular protocols, Wi-Fi 7, satellite telemetry, solid-state hard drive controllers.",
                        "rarity": "Top 0.5% know basic entropy; capacity proofs understood by < 0.05%.",
                        "doi": "10.1002/j.1538-7305.1948.tb01338.x",
                        "citation": "C. E. Shannon, 'A Mathematical Theory of Communication', Bell Syst. Tech. J. 27(3):379-423, 1948.",
                        "books": [
                            {"title": "Cover & Thomas, Elements of Information Theory, Wiley", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "MacKay, Information Theory, Inference, and Learning Algorithms, Cambridge", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Shannon Source and Channel Coding Theorems.",
                        "openFrontier": "Computable capacity region characterization for general multi-terminal interference channels."
                    },
                    {
                        "id": "INF-2",
                        "title": "Lempel-Ziv-Welch (LZW) & Universal Compression",
                        "era": "1978 / 1984",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Jacob Ziv, Abraham Lempel, Terry Welch",
                        "mechanics": "Dictionary-based universal compression. Parses input stream into unseen phrases and assigns variable-length codewords. Ziv & Lempel prove it asymptotically converges to the entropy rate of any stationary ergodic source without knowing its statistics.",
                        "whyLearn": "The universal compression engine powering GIF, TIFF, PDF, and the foundation of Deflate/Gzip and Zstandard.",
                        "industry": "Cloud datacenter storage compression, operating system memory compression, network packet transfer.",
                        "rarity": "Top 2% of software engineers; ~500 data compression theorists.",
                        "doi": "10.1109/TIT.1978.1055934",
                        "citation": "J. Ziv & A. Lempel, 'Compression of individual sequences via variable-rate coding', IEEE Trans. Inf. Theory 24(5):530-536, 1978.",
                        "books": [
                            {"title": "Sayood, Introduction to Data Compression, Morgan Kaufmann", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "LZ78 asymptotically achieves the Shannon entropy rate of any stationary ergodic source.",
                        "openFrontier": "Optimal trade-offs between memory footprint, compression ratio, and throughput in hardware-accelerated streaming dictionary compression."
                    },
                    {
                        "id": "INF-3",
                        "title": "Guruswami-Sudan List Decoding of Reed-Solomon",
                        "era": "1998",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Venkatesan Guruswami, Madhu Sudan",
                        "mechanics": "Algebraic list decoding. Uses bivariate polynomial interpolation Q(X, Y) with root multiplicity to decode Reed-Solomon codes beyond the classical unique decoding radius (1-R)/2 up to the Johnson bound 1 - sqrt(R) in polynomial time.",
                        "whyLearn": "Broke a 40-year barrier in coding theory and provided essential mathematical machinery for PCPs and hardness of approximation.",
                        "industry": "Deep space probe communications (NASA), distributed storage erasure coding, blockchain data availability sampling.",
                        "rarity": "Top 0.01% of software engineers; ~300 coding theorists worldwide.",
                        "doi": "10.1109/18.771149",
                        "citation": "V. Guruswami & M. Sudan, 'Improved decoding of Reed-Solomon and algebraic-geometry codes', IEEE Trans. Inf. Theory 45(6):1757-1767, 1999.",
                        "books": [
                            {"title": "Guruswami, Rudra, Sudan, Essential Coding Theory, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Corrects up to 1 - sqrt(R) fraction of errors in polynomial time.",
                        "openFrontier": "Constructing explicit rate-R algebraic codes with polynomial-time list decoding up to the optimal capacity bound 1 - R - epsilon."
                    },
                    {
                        "id": "INF-4",
                        "title": "LDPC Codes & Density Evolution Belief Propagation",
                        "era": "1962 / 2001",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Robert G. Gallager, Thomas Richardson, Rüdiger Urbanke",
                        "mechanics": "Sparse bipartite Tanner graph parity-check codes. Decoded via linear-time iterative belief propagation message passing. Density evolution tracks message probability distributions to compute thresholds within 0.0045 dB of Shannon capacity.",
                        "whyLearn": "Revolutionized telecommunications by practically achieving Shannon capacity with linear-time hardware decoders.",
                        "industry": "5G NR data channels, Wi-Fi 802.11ax/be, 10GBase-T Ethernet, DVB-S2 satellite broadcasting.",
                        "rarity": "Top 0.05% of engineers; ~700 coding theorists worldwide.",
                        "doi": "10.1109/18.910577",
                        "citation": "T. J. Richardson & R. L. Urbanke, 'The capacity of low-density parity-check codes under message-passing decoding', IEEE Trans. Inf. Theory 47(2):599-618, 2001.",
                        "books": [
                            {"title": "Richardson & Urbanke, Modern Coding Theory, Cambridge", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Density evolution proves LDPC codes achieve capacity on binary erasure and AWGN channels.",
                        "openFrontier": "Finite-blocklength optimal low-complexity error floors for irregular LDPC codes under hardware quantized message passing."
                    },
                    {
                        "id": "INF-5",
                        "title": "Arıkan's Polar Codes & Kolmogorov Complexity",
                        "era": "2009 / 1965",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Erdal Arıkan, Andrey Kolmogorov",
                        "mechanics": "Polar codes recursively synthesize bit-channels through 2x2 polarization matrices, polarizing channel capacities to strictly 0 or 1. Provably capacity-achieving with O(N log N) encoding and decoding. Kolmogorov complexity K(x) defines the absolute shortest program generating x.",
                        "whyLearn": "Polar codes are the first provably capacity-achieving codes with explicit low-complexity construction, standardized in 5G New Radio.",
                        "industry": "5G New Radio control channels (Huawei, Qualcomm, Ericsson), algorithmic probability, incompressibility proofs.",
                        "rarity": "Top 0.005% of software engineers; ~350 theorists globally.",
                        "doi": "10.1109/TIT.2009.2021379",
                        "citation": "E. Arıkan, 'Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels', IEEE Trans. Inf. Theory 55(7):3051-3073, 2009.",
                        "books": [
                            {"title": "Li & Vitányi, An Introduction to Kolmogorov Complexity and Its Applications, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Polar codes achieve symmetric capacity with error O(2^{-N^beta}).",
                        "openFrontier": "Universal linear-time polarization kernels for arbitrary non-binary alphabet asymmetric channels."
                    }
                ]
            },
            {
                "id": "distrib",
                "name": "Distributed Systems, Fault Tolerance & Consensus",
                "color": "#f97316",
                "glow": "rgba(249, 115, 22, 0.5)",
                "icon": "[DIST]",
                "divergenceAngle": "40° Downward",
                "distance": "Asynchronous / Fault-Tolerant Model",
                "rootNodeId": "ST-5",
                "monographPath": "03-beyond-tda/branches/07-distributed-systems-and-consensus.md",
                "description": "Explores coordination, synchronization, and state machine replication when independent nodes communicate over unreliable asynchronous networks prone to crashes and Byzantine subversion.",
                "milestones": [
                    {
                        "id": "DIS-1",
                        "title": "Lamport Logical Clocks & Vector Clocks",
                        "era": "1978 / 1988",
                        "level": "Level 1: Core Divergence",
                        "authors": "Leslie Lamport (Turing Award 2013), Friedemann Mattern",
                        "mechanics": "Happened-before causal partial order a -> b. Vector clocks track causal histories across n nodes: V(e) in N^n. Proves V(a) < V(b) iff a causally precedes b, resolving concurrency a || b.",
                        "whyLearn": "Solves the fundamental reality that distributed systems have no shared global physical clock.",
                        "industry": "Amazon Dynamo, Cassandra, Riak distributed databases, Git version control DAG causality.",
                        "rarity": "Top 1% of software engineers; ~2,000 distributed systems theorists.",
                        "doi": "10.1145/359545.359563",
                        "citation": "L. Lamport, 'Time, clocks, and the ordering of events in a distributed system', Commun. ACM 21(7):558-565, 1978.",
                        "books": [
                            {"title": "Lynch, Distributed Algorithms, Morgan Kaufmann", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Cachin, Guerraoui, Rodrigues, Reliable and Secure Distributed Programming, Springer", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Vector clocks provide a necessary and sufficient isomorphism to event causality.",
                        "openFrontier": "Constant-size vector clock compression protocols without loss of causal order under dynamic membership churn."
                    },
                    {
                        "id": "DIS-2",
                        "title": "Fischer-Lynch-Paterson (FLP) Impossibility",
                        "era": "1985",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Michael J. Fischer, Nancy A. Lynch, Michael S. Paterson",
                        "mechanics": "Proves that in an asynchronous network, no deterministic consensus protocol can guarantee both safety and liveness if even a single process can crash. Relies on bivalent initial configurations and infinite commutativity scheduling loops.",
                        "whyLearn": "The most influential impossibility theorem in distributed computing; proves that partial synchrony, failure detectors, or randomization is mandatory.",
                        "industry": "Foundational architectural theorem governing every cloud system (etcd, Zookeeper, Raft).",
                        "rarity": "Top 0.05% of software engineers; ~800 theorists globally.",
                        "doi": "10.1145/3149.214121",
                        "citation": "M. J. Fischer, N. A. Lynch, M. S. Paterson, 'Impossibility of Distributed Consensus with One Faulty Process', J. ACM 32(2):374-382, 1985.",
                        "books": [
                            {"title": "Lynch, Distributed Algorithms, Morgan Kaufmann", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Deterministic asynchronous consensus with 1 crash failure is impossible.",
                        "openFrontier": "Exact round complexity characterization of randomized asynchronous consensus with Byzantine adversaries under adaptive scheduling."
                    },
                    {
                        "id": "DIS-3",
                        "title": "Lamport's Paxos & Multi-Paxos Algorithm",
                        "era": "1998",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Leslie Lamport",
                        "mechanics": "Quorum-based consensus. Phase 1 (Prepare/Promise) and Phase 2 (Propose/Accept). Quorum intersection |Q1 intersect Q2| >= 1 guarantees safety across view changes under arbitrary network delays.",
                        "whyLearn": "The fundamental protocol powering the modern global internet cloud.",
                        "industry": "Google Chubby, Google Spanner, Apache ZooKeeper, Microsoft Azure storage.",
                        "rarity": "Top 0.1% of engineers; ~1,000 distributed systems theorists.",
                        "doi": "10.1145/279227.279229",
                        "citation": "L. Lamport, 'The part-time parliament', ACM TOCS 16(2):133-169, 1998.",
                        "books": [
                            {"title": "Cachin et al., Reliable and Secure Distributed Programming, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Paxos never violates linearizability safety under arbitrary network partitions.",
                        "openFrontier": "Minimizing cross-datacenter WAN message round-trips for multi-leader Byzantine Paxos variants."
                    },
                    {
                        "id": "DIS-4",
                        "title": "Practical Byzantine Fault Tolerance (PBFT)",
                        "era": "1999",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Miguel Castro, Barbara Liskov (Turing Award 2008)",
                        "mechanics": "Tolerates f arbitrary Byzantine malicious nodes using N = 3f + 1 replicas. Three-phase agreement: Pre-Prepare, Prepare, and Commit with cryptographic message certificates, guaranteeing safety under partial synchrony.",
                        "whyLearn": "Reduced Byzantine consensus from theoretical exponential message overhead to practical polynomial time.",
                        "industry": "Enterprise blockchain networks (Hyperledger Fabric), mission-critical avionics flight control computers.",
                        "rarity": "Top 0.02% of engineers; ~500 researchers globally.",
                        "doi": "10.1145/571637.571640",
                        "citation": "M. Castro & B. Liskov, 'Practical Byzantine Fault Tolerance and Proactive Recovery', ACM TOCS 20(4):398-461, 2002.",
                        "books": [
                            {"title": "Cachin et al., Reliable and Secure Distributed Programming, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "N >= 3f + 1 replicas are strictly necessary and sufficient for Byzantine agreement under partial synchrony.",
                        "openFrontier": "Sub-quadratic O(n log n) message-complexity Byzantine consensus protocols withstanding adaptive network corruptions."
                    },
                    {
                        "id": "DIS-5",
                        "title": "Nakamoto Proof-of-Work & Longest-Chain Rule",
                        "era": "2008",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Satoshi Nakamoto",
                        "mechanics": "Permissionless consensus combining Hashcash partial pre-image proof-of-work with the longest-chain rule. Overcomes Sybil attacks by tying voting power to thermodynamic computational hash power rather than IP addresses.",
                        "whyLearn": "Solved the 30-year open problem of permissionless distributed consensus among anonymous, untrusted participants without a central coordinator.",
                        "industry": "Global cryptocurrency networks (Bitcoin), decentralized finance, cryptographic timestamping.",
                        "rarity": "Top 0.05% of developers; ~600 cryptographic protocol theorists.",
                        "doi": "10.2139/ssrn.3440802",
                        "citation": "S. Nakamoto, 'Bitcoin: A Peer-to-Peer Electronic Cash System', 2008.",
                        "books": [
                            {"title": "Narayanan et al., Bitcoin and Cryptocurrency Technologies, Princeton University Press", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Common Prefix, Chain Quality, and Chain Growth properties under honest majority hash power.",
                        "openFrontier": "Incentive-compatibility proofs of Proof-of-Stake protocols under rational cartel collusion and selfish mining with zero-cost re-org attacks."
                    }
                ]
            },
            {
                "id": "geom",
                "name": "Computational Geometry & Topological Data Analysis",
                "color": "#84cc16",
                "glow": "rgba(132, 204, 22, 0.45)",
                "icon": "[DIST]",
                "divergenceAngle": "30° Upward",
                "distance": "Continuous-Discrete Interface",
                "rootNodeId": "ST-1",
                "monographPath": "03-beyond-tda/branches/08-computational-geometry-and-topological-data-analysis.md",
                "description": "Studies shape, curvature, spatial indexing, metric embeddings, and topological hole invariants across multi-scale point clouds and continuous manifolds.",
                "milestones": [
                    {
                        "id": "GEO-1",
                        "title": "Johnson-Lindenstrauss Lemma & Random Projections",
                        "era": "1984",
                        "level": "Level 1: Core Divergence",
                        "authors": "William B. Johnson, Joram Lindenstrauss",
                        "mechanics": "Projects n points from R^d into R^k with k = O(epsilon^{-2} log n) using random Gaussian matrices, preserving all pairwise Euclidean distances within factor (1 +- epsilon).",
                        "whyLearn": "Breaks the curse of dimensionality for high-dimensional nearest neighbor search, streaming, and sketching algorithms.",
                        "industry": "Vector databases (Pinecone, Milvus), large language model embedding search, image retrieval.",
                        "rarity": "Top 0.1% of engineers; ~1,200 metric geometry theorists.",
                        "doi": "10.1090/conm/026/737400",
                        "citation": "W. B. Johnson & J. Lindenstrauss, 'Extensions of Lipschitz mappings into a Hilbert space', Contemp. Math. 26:189-206, 1984.",
                        "books": [
                            {"title": "Har-Peled, Geometric Approximation Algorithms, AMS", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Target dimension k = Omega(epsilon^{-2} log n) is strictly optimal (Larsen & Nelson FOCS 2016).",
                        "openFrontier": "Derandomized deterministic construction of Johnson-Lindenstrauss matrices in sub-quadratic time."
                    },
                    {
                        "id": "GEO-2",
                        "title": "Bourgain's Metric Embedding Theorem",
                        "era": "1985",
                        "level": "Level 2: Graduate Foundation",
                        "authors": "Jean Bourgain (Fields Medal 1994)",
                        "mechanics": "Embeds any arbitrary n-point finite metric space (X, d) into Euclidean space l_2 with distortion at most O(log n) using randomized Fréchet distance coordinates to random subsets of geometrically varying densities 2^{-j}.",
                        "whyLearn": "Bridges discrete combinatorial graphs and continuous Banach space geometry; led directly to the O(log n) approximation algorithm for Sparsest Cut.",
                        "industry": "Network bandwidth layout optimization, clustering on non-Euclidean graphs.",
                        "rarity": "Top 0.02% of software engineers; ~500 metric geometry researchers worldwide.",
                        "doi": "10.1007/BF02776078",
                        "citation": "J. Bourgain, 'On Lipschitz embedding of finite metric spaces in Hilbert space', Isr. J. Math. 52(1-2):46-52, 1985.",
                        "books": [
                            {"title": "Matoušek, Lectures on Discrete Geometry, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Bourgain's O(log n) distortion is tight on expander graphs (Linial, London, Rabinovich 1995).",
                        "openFrontier": "Deciding whether an arbitrary given metric space embeds isometrically into l_1 in polynomial time."
                    },
                    {
                        "id": "GEO-3",
                        "title": "Fortune's Sweep-Line Algorithm for Voronoi Diagrams",
                        "era": "1987",
                        "level": "Level 3: Deep Theoretical Framework",
                        "authors": "Steven Fortune",
                        "mechanics": "Sweeps a continuous line across the plane while tracking parabolic wavefront beach-lines. Computes the complete Voronoi diagram and Delaunay triangulation of n points in optimal O(n log n) time and O(n) space.",
                        "whyLearn": "The benchmark geometric sweep-line algorithm that overcame the non-monotonic topological updates of classical sweep algorithms.",
                        "industry": "Computer-aided design (CAD), GIS geographic mapping systems, finite element mesh generation.",
                        "rarity": "Top 0.1% of programmers; ~1,000 computational geometers.",
                        "doi": "10.1007/BF01840357",
                        "citation": "S. Fortune, 'A sweepline algorithm for Voronoi diagrams', Algorithmica 2(1):153-174, 1987.",
                        "books": [
                            {"title": "de Berg et al., Computational Geometry: Algorithms and Applications, Springer", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Computes the 2D Voronoi diagram in optimal Theta(n log n) time.",
                        "openFrontier": "Practical and robust output-sensitive construction of Delaunay triangulations in dimensions d >= 4 avoiding precision degeneration."
                    },
                    {
                        "id": "GEO-4",
                        "title": "Persistent Homology & Topological Data Analysis (TDA)",
                        "era": "2002 / 2009",
                        "level": "Level 4: Frontier Paradigm",
                        "authors": "Herbert Edelsbrunner, David Letscher, Afra Zomorodian, Gunnar Carlsson",
                        "mechanics": "Builds a filtration of simplicial complexes (Vietoris-Rips / Čech) over spatial scales epsilon. Reduces the filtered boundary matrix partial_k via Gaussian elimination over F_2 to compute birth and death times of k-dimensional topological holes, plotting persistence diagrams.",
                        "whyLearn": "Extracts shape, connectivity, and coordinate-free topological loops from noisy, high-dimensional unorganized point clouds.",
                        "industry": "Cancer genomics classification, neuroscience brain connectivity analysis, LiDAR point cloud segmentation in autonomous driving.",
                        "rarity": "Top 0.005% of software engineers; ~400 topological data analysts globally.",
                        "doi": "10.1007/s00454-002-2885-2",
                        "citation": "H. Edelsbrunner, D. Letscher, A. Zomorodian, 'Topological Persistence and Simplification', Discrete Comput. Geom. 28(4):511-533, 2002.",
                        "books": [
                            {"title": "Edelsbrunner & Harer, Computational Topology: An Introduction, AMS", "tier": "tier-bible", "label": "MUST-READ BIBLE"},
                            {"title": "Oudot, Persistence Theory: From Quiver Representations to Data Analysis, AMS", "tier": "tier-monograph", "label": "HIGH-VALUE MONOGRAPH"}
                        ],
                        "proven": "Bottleneck Stability Theorem: d_B(Dgm(f), Dgm(g)) <= ||f - g||_infty (Cohen-Steiner, Edelsbrunner, Harer 2007).",
                        "openFrontier": "Stable, computable invariants for multi-parameter persistent homology (multi-filtration across size and density simultaneously)."
                    },
                    {
                        "id": "GEO-5",
                        "title": "Entropic Optimal Transport & Sinkhorn's Algorithm",
                        "era": "2013",
                        "level": "Level 5: Doctoral Frontier & Research Preparation",
                        "authors": "Marco Cuturi",
                        "mechanics": "Computes the Earth Mover's Distance (Wasserstein metric) between probability distributions by regularizing the linear program with an entropic penalty -gamma H(P). Solves the resulting strictly convex problem in near-linear time via iterative Sinkhorn matrix scaling updates u <- a / (K v), v <- b / (K^T u).",
                        "whyLearn": "Replaced the slow O(n^3) Hungarian/flow algorithms for Wasserstein distance with GPU-accelerated matrix-vector products, sparking an explosion in geometric machine learning.",
                        "industry": "Single-cell RNA sequencing trajectory inference, generative diffusion models, image color transfer and domain adaptation.",
                        "rarity": "Top 0.01% of software engineers; ~500 researchers globally.",
                        "doi": "10.5555/2999611.2999768",
                        "citation": "M. Cuturi, 'Sinkhorn Distances: Lightspeed Computation of Optimal Transport', NeurIPS 2013, pp. 2292-2300.",
                        "books": [
                            {"title": "Peyré & Cuturi, Computational Optimal Transport, NOW Publishers", "tier": "tier-bible", "label": "MUST-READ BIBLE"}
                        ],
                        "proven": "Sinkhorn algorithm converges linearly to the regularized optimal transport plan with rate O(log(1/epsilon) / gamma).",
                        "openFrontier": "Near-linear time algorithms for exact unregularized Wasserstein distance in dimensions d >= 3."
                    }
                ]
            }
        ]
    }

def build_javascript_engine(data):
    data_json = json.dumps(data)
    return f"""
    /* ==========================================================================
       MULTIVERSE UNIVERSE JAVASCRIPT CONTROLLER
       ========================================================================== */
    const MULTIVERSE_DATA = {data_json};

    let activeMultiverseBranch = 'all';
    let activeMultiverseNodeId = 'ECON-3';
    let highlightedTrunkNodeId = null;

    function initMultiverse() {{
      renderMultiverseSVG();
      selectMultiverseNode(activeMultiverseNodeId);
    }}

    function switchView(viewName) {{
      document.getElementById('view-multiverse').classList.toggle('active', viewName === 'multiverse');
      document.getElementById('view-roadmap').classList.toggle('active', viewName === 'roadmap');
      document.getElementById('view-timeline').classList.toggle('active', viewName === 'timeline');

      const btnMulti = document.getElementById('tab-multiverse');
      const btnRoad = document.getElementById('tab-roadmap');
      const btnTime = document.getElementById('tab-timeline');

      if (btnMulti) {{
        btnMulti.classList.toggle('active', viewName === 'multiverse');
        btnMulti.setAttribute('aria-selected', viewName === 'multiverse');
      }}
      if (btnRoad) {{
        btnRoad.classList.toggle('active', viewName === 'roadmap');
        btnRoad.setAttribute('aria-selected', viewName === 'roadmap');
      }}
      if (btnTime) {{
        btnTime.classList.toggle('active', viewName === 'timeline');
        btnTime.setAttribute('aria-selected', viewName === 'timeline');
      }}
    }}

    function filterMultiverseBranch(branchId) {{
      activeMultiverseBranch = branchId;
      document.querySelectorAll('#multiverse-branch-filters .branch-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-branch') === branchId);
      }});

      if (branchId !== 'all') {{
        const br = MULTIVERSE_DATA.branches.find(b => b.id === branchId);
        if (br && br.milestones.length > 0) {{
          selectMultiverseNode(br.milestones[br.milestones.length - 1].id);
        }}
      }}
      renderMultiverseSVG();
    }}

    function resetMultiverseHighlight() {{
      activeMultiverseBranch = 'all';
      highlightedTrunkNodeId = null;
      document.getElementById('multiverse-search').value = '';
      filterMultiverseBranch('all');
    }}

    function handleMultiverseSearch() {{
      const query = document.getElementById('multiverse-search').value.trim().toLowerCase();
      if (!query) {{
        renderMultiverseSVG();
        return;
      }}
      // Find first match and select
      for (const br of MULTIVERSE_DATA.branches) {{
        for (const ms of br.milestones) {{
          const hay = [ms.id, ms.title, ms.authors, ms.mechanics, ms.whyLearn, ms.industry].join(' ').toLowerCase();
          if (hay.includes(query)) {{
            selectMultiverseNode(ms.id);
            break;
          }}
        }}
      }}
      renderMultiverseSVG();
    }}

    function selectMultiverseNode(nodeId) {{
      activeMultiverseNodeId = nodeId;
      renderMultiverseDossier(nodeId);
      renderMultiverseSVG();
    }}

    function selectTrunkNode(trunkId) {{
      highlightedTrunkNodeId = trunkId;
      renderTrunkDossier(trunkId);
      renderMultiverseSVG();
    }}

    function renderMultiverseSVG() {{
      const svgGrid = document.getElementById('svg-grid-backdrop');
      const svgBranches = document.getElementById('svg-branch-paths');
      const svgTrunk = document.getElementById('svg-trunk-path');
      const svgNodes = document.getElementById('svg-nodes');
      if (!svgGrid || !svgBranches || !svgTrunk || !svgNodes) return;

      svgGrid.innerHTML = '';
      svgBranches.innerHTML = '';
      svgTrunk.innerHTML = '';
      svgNodes.innerHTML = '';

      const query = (document.getElementById('multiverse-search') ? document.getElementById('multiverse-search').value.trim().toLowerCase() : '');

      // 1. Grid backdrop
      for (let y = 100; y < 860; y += 120) {{
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', '80');
        line.setAttribute('y1', String(y));
        line.setAttribute('x2', '1520');
        line.setAttribute('y2', String(y));
        line.setAttribute('stroke', 'rgba(255, 255, 255, 0.03)');
        line.setAttribute('stroke-dasharray', '4 8');
        svgGrid.appendChild(line);
      }}

      // 2. Trunk Path
      const trunkPoints = MULTIVERSE_DATA.trunk;
      const trunkD = `M ${{trunkPoints[0].x}} ${{trunkPoints[0].y}} L ${{trunkPoints[trunkPoints.length - 1].x}} ${{trunkPoints[trunkPoints.length - 1].y}}`;
      const trunkPathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      trunkPathEl.setAttribute('d', trunkD);
      trunkPathEl.setAttribute('class', 'trunk-line');
      svgTrunk.appendChild(trunkPathEl);

      // 3. Branches: Compute trajectories and positions
      const branchGeometry = {{
        econ:   {{ startX: 790, startY: 430, endX: 1160, endY: 130,  cp1X: 840, cp1Y: 260, cp2X: 1000, cp2Y: 160 }},
        bio:    {{ startX: 470, startY: 430, endX: 740,  endY: 750,  cp1X: 520, cp1Y: 590, cp2X: 630,  cp2Y: 710 }},
        quantum:{{ startX: 310, startY: 430, endX: 540,  endY: 90,   cp1X: 350, cp1Y: 240, cp2X: 430,  cp2Y: 120 }},
        cogsci: {{ startX: 630, startY: 430, endX: 970,  endY: 740,  cp1X: 700, cp1Y: 580, cp2X: 830,  cp2Y: 710 }},
        algebra:{{ startX: 310, startY: 430, endX: 860,  endY: 110,  cp1X: 460, cp1Y: 210, cp2X: 670,  cp2Y: 130 }},
        info:   {{ startX: 470, startY: 430, endX: 420,  endY: 750,  cp1X: 470, cp1Y: 560, cp2X: 430,  cp2Y: 670 }},
        distrib:{{ startX: 950, startY: 430, endX: 1260, endY: 740,  cp1X: 1020,cp1Y: 580, cp2X: 1150, cp2Y: 700 }},
        geom:   {{ startX: 310, startY: 430, endX: 1420, endY: 120,  cp1X: 620, cp1Y: 180, cp2X: 1080, cp2Y: 130 }}
      }};

      MULTIVERSE_DATA.branches.forEach(branch => {{
        const geom = branchGeometry[branch.id];
        if (!geom) return;

        const isDimmed = activeMultiverseBranch !== 'all' && activeMultiverseBranch !== branch.id;
        const isHighlighted = activeMultiverseBranch === branch.id || (highlightedTrunkNodeId && branch.rootNodeId === highlightedTrunkNodeId);

        const curveD = `M ${{geom.startX}} ${{geom.startY}} C ${{geom.cp1X}} ${{geom.cp1Y}}, ${{geom.cp2X}} ${{geom.cp2Y}}, ${{geom.endX}} ${{geom.endY}}`;
        const pathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        pathEl.setAttribute('d', curveD);
        pathEl.setAttribute('class', `nexus-branch-path ${{isDimmed ? 'dimmed' : ''}} ${{isHighlighted ? 'highlighted' : ''}}`);
        pathEl.setAttribute('stroke', branch.color);
        pathEl.style.color = branch.color;
        pathEl.onclick = () => filterMultiverseBranch(branch.id);
        svgBranches.appendChild(pathEl);

        // Calculate 5 milestone positions along Bézier curve (t = 0.2, 0.4, 0.6, 0.8, 1.0)
        branch.milestones.forEach((ms, idx) => {{
          const t = 0.22 + idx * 0.195;
          const u = 1 - t;
          // Cubic Bezier formula: B(t) = (1-t)^3 P0 + 3(1-t)^2 t P1 + 3(1-t) t^2 P2 + t^3 P3
          const nodeX = u*u*u*geom.startX + 3*u*u*t*geom.cp1X + 3*u*t*t*geom.cp2X + t*t*t*geom.endX;
          const nodeY = u*u*u*geom.startY + 3*u*u*t*geom.cp1Y + 3*u*t*t*geom.cp2Y + t*t*t*geom.endY;

          const isNodeActive = activeMultiverseNodeId === ms.id;
          const matchesQuery = query ? [ms.id, ms.title, ms.authors].join(' ').toLowerCase().includes(query) : true;

          const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
          g.setAttribute('class', 'branch-node-group');

          const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
          circle.setAttribute('cx', String(nodeX));
          circle.setAttribute('cy', String(nodeY));
          circle.setAttribute('r', isNodeActive ? '9' : (matchesQuery && query ? '8' : '6.5'));
          circle.setAttribute('class', `branch-node-circle ${{isNodeActive ? 'active' : ''}}`);
          circle.setAttribute('fill', isNodeActive ? '#fff' : '#0c1222');
          circle.setAttribute('stroke', branch.color);
          circle.style.color = branch.color;
          if (isNodeActive) circle.setAttribute('filter', 'url(#glow-branch)');
          circle.onclick = (e) => {{
            e.stopPropagation();
            selectMultiverseNode(ms.id);
          }};
          g.appendChild(circle);

          // Node Text label
          const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
          text.setAttribute('x', String(nodeX + 11));
          text.setAttribute('y', String(nodeY + 4));
          text.setAttribute('class', 'node-text-label');
          text.textContent = ms.id.split('-')[1] ? `${{ms.id}}: ${{ms.title.substring(0, 24)}}...` : ms.title;
          if (geom.endY > 430) {{
            // adjust downward text offset
            text.setAttribute('y', String(nodeY + 14));
          }}
          if (isDimmed) text.setAttribute('fill-opacity', '0.25');
          g.appendChild(text);

          svgNodes.appendChild(g);
        }});
      }});

      // 4. Trunk Nodes
      MULTIVERSE_DATA.trunk.forEach(tNode => {{
        const isTrunkActive = highlightedTrunkNodeId === tNode.id;
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');

        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', String(tNode.x));
        circle.setAttribute('cy', String(tNode.y));
        circle.setAttribute('r', isTrunkActive ? '11' : '8.5');
        circle.setAttribute('class', `trunk-node-circle ${{isTrunkActive ? 'active' : ''}}`);
        if (isTrunkActive) circle.setAttribute('filter', 'url(#glow-gold)');
        circle.onclick = (e) => {{
          e.stopPropagation();
          selectTrunkNode(tNode.id);
        }};
        g.appendChild(circle);

        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', String(tNode.x));
        text.setAttribute('y', String(tNode.y - 14));
        text.setAttribute('text-anchor', 'middle');
        text.setAttribute('class', 'node-text-label');
        text.setAttribute('fill', '#fbbf24');
        text.textContent = tNode.code;
        g.appendChild(text);

        const sub = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        sub.setAttribute('x', String(tNode.x));
        sub.setAttribute('y', String(tNode.y + 22));
        sub.setAttribute('text-anchor', 'middle');
        sub.setAttribute('class', 'node-sub-label');
        sub.textContent = tNode.title.split(',')[0].substring(0, 20);
        g.appendChild(sub);

        svgNodes.appendChild(g);
      }});
    }}

    function renderMultiverseDossier(nodeId) {{
      const panel = document.getElementById('multiverse-dossier');
      if (!panel) return;

      let foundBranch = null;
      let foundMilestone = null;

      for (const br of MULTIVERSE_DATA.branches) {{
        for (const ms of br.milestones) {{
          if (ms.id === nodeId) {{
            foundBranch = br;
            foundMilestone = ms;
            break;
          }}
        }}
        if (foundMilestone) break;
      }}

      if (!foundMilestone) return;

      const booksHtml = (foundMilestone.books || []).map(b => `
        <div class="book-item">
          <span class="book-tier ${{b.tier}}">${{b.label}}</span>
          <span>${{b.title}}</span>
        </div>
      `).join('');

      panel.innerHTML = `
        <div class="dossier-kicker">
          <span class="dossier-branch-badge" style="background:${{foundBranch.color}};color:${{foundBranch.color === '#f59e0b' || foundBranch.color === '#10b981' || foundBranch.color === '#14b8a6' || foundBranch.color === '#84cc16' ? '#000' : '#fff'}}">
            ${{foundBranch.icon}} ${{foundBranch.name}}
          </span>
          <span class="dossier-distance-badge">Divergence: ${{foundBranch.divergenceAngle}} · ${{foundBranch.distance}}</span>
        </div>

        <div class="dossier-title">${{foundMilestone.title}} (${{foundMilestone.era}})</div>
        <div class="dossier-authors">Key Researchers: ${{foundMilestone.authors}}</div>

        <div style="margin-bottom:0.75rem;">
          <span class="tag-chip" style="border-color:${{foundBranch.color}};">${{foundMilestone.level}}</span>
          <span class="rarity-pill">[RARITY]: ${{foundMilestone.rarity}}</span>
        </div>

        <div class="dossier-section">
          <h4>Formal Algorithmic Mechanics</h4>
          <p>${{foundMilestone.mechanics}}</p>
        </div>

        <div class="dossier-section">
          <h4>Why You Must Learn This (Grounding)</h4>
          <p>${{foundMilestone.whyLearn}}</p>
        </div>

        <div class="dossier-section">
          <h4>Where It Is Used Today in Industry &amp; Tech</h4>
          <p>${{foundMilestone.industry}}</p>
        </div>

        <div class="dossier-section">
          <h4>Solid Proven Ground vs. The Open Research Frontier</h4>
          <div class="proven-box">
            <strong>Solid Proven Ground:</strong> ${{foundMilestone.proven}}
          </div>
          <div class="open-box">
            <strong>The Open Frontier:</strong> ${{foundMilestone.openFrontier}}
            <div style="font-size:0.75rem;margin-top:0.35rem;opacity:0.85;">
              <em>Notice to Student: If you prove or beat this bound, you have made a genuine worldwide theoretical discovery.</em>
            </div>
          </div>
        </div>

        <div class="dossier-section">
          <h4>Foundational Reading &amp; Canon</h4>
          ${{booksHtml}}
        </div>

        <div class="dossier-section">
          <h4>Primary Publication &amp; DOI</h4>
          <p style="margin-bottom:0.4rem;">${{foundMilestone.citation}}</p>
          <a class="resource-link-btn" href="https://doi.org/${{foundMilestone.doi}}" target="_blank" rel="noopener noreferrer">
            [DOI] Open Primary Paper (DOI: ${{foundMilestone.doi}})
          </a>
        </div>

        <div class="dossier-section">
          <h4>Full Branch Monograph in Repository</h4>
          <a class="resource-link-btn" href="${{foundBranch.monographPath}}" target="_blank">
            [MONO] Open Complete Branch Monograph (${{foundBranch.name}})
          </a>
        </div>
      `;
    }}

    function renderTrunkDossier(trunkId) {{
      const panel = document.getElementById('multiverse-dossier');
      if (!panel) return;

      const tNode = MULTIVERSE_DATA.trunk.find(t => t.id === trunkId);
      if (!tNode) return;

      const branchingList = (tNode.branchesOriginated || []).map(bId => {{
        const br = MULTIVERSE_DATA.branches.find(b => b.id === bId);
        return br ? `<span class="dossier-branch-badge" style="background:${{br.color}};color:#000;cursor:pointer;margin:0.2rem;" onclick="filterMultiverseBranch('${{br.id}}')">${{br.icon}} ${{br.name}}</span>` : '';
      }}).join('');

      panel.innerHTML = `
        <div class="dossier-kicker">
          <span class="dossier-branch-badge" style="background:#fbbf24;color:#000;">THE SACRED TIMELINE (CORE TDA SPINDLE)</span>
          <span class="dossier-distance-badge">Spine Coordinate: X=${{tNode.x}}, Y=${{tNode.y}}</span>
        </div>

        <div class="dossier-title">${{tNode.code}}: ${{tNode.title}}</div>
        <div class="dossier-authors">Paradigm: ${{tNode.paradigm}}</div>

        <div class="dossier-section">
          <h4>Theoretical Canon &amp; Invariants</h4>
          <p>${{tNode.summary}}</p>
        </div>

        <div class="dossier-section">
          <h4>Nexus Branches Originating Here</h4>
          <p style="margin-bottom:0.5rem;">The following specialized disciplines fracture and branch out from this core milestone:</p>
          <div>${{branchingList || '<span class="tag-chip">Foundational baseline node</span>'}}</div>
        </div>

        <div class="dossier-section">
          <h4>How to Study This Milestone</h4>
          <p>Master this stage on the Sacred Timeline before adventuring into its diverging nexus branches. You must have rock-solid algorithmic foundations before attempting research-grade frontier theories.</p>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-top:0.6rem;">
            <a class="resource-link-btn" href="javascript:void(0)" onclick="switchView('roadmap')">[MAP] View in Study Roadmap</a>
            <a class="resource-link-btn" href="slides/README.md">[SLI] Launch Lecture Slides</a>
          </div>
        </div>
      `;
    }}
    """

def main():
    path = "index.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    data = get_multiverse_data()
    js_code = build_javascript_engine(data)

    # Replace old switchView function and add Multiverse logic
    if "MULTIVERSE UNIVERSE JAVASCRIPT CONTROLLER" not in html:
        # replace switchView
        old_switch_pattern = r"function switchView\(viewName\) \{[\s\S]*?renderRoadmapInspector\(activeNode\);"
        # Instead of regex over switchView, let's insert the JS right before `/* Initialize theme and render both views */`
        target_init = "/* Initialize theme and render both views */"
        if target_init in html:
            html = html.replace(target_init, js_code + "\n\n    " + target_init)

        # In the init function, add initMultiverse();
        html = html.replace("renderRoadmap();", "initMultiverse();\n      renderRoadmap();")

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("JavaScript Multiverse engine injected into index.html successfully.")

if __name__ == "__main__":
    main()
