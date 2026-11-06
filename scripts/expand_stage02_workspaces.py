#!/usr/bin/env python3
"""
Populate workspace/my-solutions/02-advanced-tda/*.md with exact 15-exercise
pedagogical distribution:
  Level 0: 1 Problem (Exercise 1)
  Level 1: 1 Problem (Exercise 2)
  Level 2: 5 Problems (Exercises 3, 4, 5, 6, 7)
  Level 4: 5 Problems (Exercises 8, 9, 10, 11, 12)
  Level 5: 3 Problems (Exercises 13, 14, 15)
Total = 15 exercises per module.
"""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET_DIR = ROOT / "workspace" / "my-solutions" / "02-advanced-tda"

MODULE_METADATA = [
    {
        "filename": "02.01-matroid-and-submodular.md",
        "title": "Matroid & Submodular Optimization",
        "primary_doc": "02-advanced-tda/matroid-and-submodular-optimization/README.md",
        "code_link": "02-advanced-tda/matroid-and-submodular-optimization/submodular_and_matroids.py",
        "problems": [
            ("Exercise 1", "Level 0", "Matroid Axioms & Rank Function Verification", "Verify the submodular rank function r(X) and augmentation axiom on a 4-element graphic matroid.", "Base cases verified and rank inequalities r(A cup B) + r(A cap B) <= r(A) + r(B) checked."),
            ("Exercise 2", "Level 1", "Baseline Greedy Base Selection on Graphic Matroids", "Implement greedy maximum-weight independent set using cycle detection or disjoint-set union.", "O(m log m) sort + O(m alpha(n)) union-find operations verified."),
            ("Exercise 3", "Level 2", "Matroid Intersection: Exchange Graph & Augmenting Path", "Construct the bipartite exchange graph D_M(I) and trace an augmenting path for graphic cap transversal matroids.", "Strong exchange property and path alternating cycle cancellations verified."),
            ("Exercise 4", "Level 2", "Lovasz Extension Convexity & Submodular Minimization", "Formally prove that a set function f is submodular if and only if its Lovasz extension f^hat is convex.", "Convexity proof via subgradient inequality or Jensen's inequality verified."),
            ("Exercise 5", "Level 2", "Continuous Greedy Algorithm on the Multilinear Relaxation", "Integrate dx_e/dt = E[f(R(x) cup {e}) - f(R(x))] along the matroid base polytope and prove (1 - 1/e) approximation.", "Derivation of dF/dt >= f(OPT) - F(x) and Euler discretization error bounded."),
            ("Exercise 6", "Level 2", "Matroid Union & Edmonds Packing Theorem", "Formulate the rank function of the union of k graphic matroids and derive the Nash-Williams arboricity condition.", "Graph decomposed into k forests iff |E(U)| <= k(|U| - 1) for all subgraphs U."),
            ("Exercise 7", "Level 2", "Dual Matroid Rank Function & Cycle-Cocycle Duality", r"Prove that r*(X) = |X| - r(E) + r(E \ X) satisfies the matroid rank axioms.", "Verify non-negativity, monotonicity, and submodularity of r*."),
            ("Exercise 8", "Level 4", "Feige Inapproximability of Max k-Coverage", "Prove that approximating Max k-Coverage within (1 - 1/e + epsilon) is NP-hard under P != NP via gap-preserving reduction.", "Reduction from 3-SAT to Label Cover to Max k-Coverage verified."),
            ("Exercise 9", "Level 4", "Non-Monotone Submodular Maximization: Double Greedy", "Analyze the deterministic 1/3 and randomized 1/2 approximation double greedy algorithm (Buchbinder et al. 2012).", "Potential change Delta_i bounded against OPT additions and deletions."),
            ("Exercise 10", "Level 4", "Linear Matroid Parity via Lovasz Algebraic Pfaffians", "Formulate the linear matroid parity problem as rank determination of a skew-symmetric matrix symbolic determinant.", "Schwartz-Zippel lemma probability of false singularity analyzed."),
            ("Exercise 11", "Level 4", "Schrijver's Strongly Polynomial SFM Convergence", "Trace Schrijver's algorithm using shortest augmenting paths in the exchange graph and establish O(n^8) bound.", "Strict distance progress in the exchange graph proved."),
            ("Exercise 12", "Level 4", "Submodular Secretary Problem with Matroid Constraints", "Analyze the 1/e or constant-factor competitive ratio for online matroid secretary with random order arrivals.", "Dynkin's threshold stopping rule and matroid contraction analyzed."),
            ("Exercise 13", "Level 5", "Rado's Selection Principle & Compactness in Infinite Matroids", "Investigate the formal axiomatic extension of matroids to infinite ground sets (Bruhn et al. 2013).", "Topological closure of cycle matroids and thin sums verified."),
            ("Exercise 14", "Level 5", "Heron-Rota-Welsh Log-Concavity via Hodge Theory", "Analyze the Adiprasito-Huh-Katz (2018) proof of log-concavity for matroid characteristic polynomials.", "Hard Lefschetz and Hodge-Riemann bilinear relations on the Chow ring of matroids audited."),
            ("Exercise 15", "Level 5", "Submodular Curvature & Distribution-Free Learning Limits", "Derive tight approximation and learning barriers as a function of total curvature c = 1 - min_e (f_S(e)/f_empty(e)).", "Information-theoretic lower bound under value query oracle verified.")
        ]
    },
    {
        "filename": "02.02-parameterized-algorithms.md",
        "title": "Parameterized Algorithms & Treewidth",
        "primary_doc": "02-advanced-tda/parameterized-algorithms-and-treewidth/README.md",
        "code_link": "02-advanced-tda/parameterized-algorithms-and-treewidth/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Nice Tree Decomposition Conversion & Bag Trace", "Transform a general tree decomposition into a nice tree decomposition (leaf, introduce, forget, join).", "Verify maximum bag size tw + 1 and correct node expansion."),
            ("Exercise 2", "Level 1", "Bounded Search Tree for k-Vertex Cover", "Implement pure recursive search tree achieving O(2^k * n) time for Vertex Cover.", "Base cases and edge branching correctness verified."),
            ("Exercise 3", "Level 2", "Tree Decomposition DP: Maximum Independent Set", "Write out the 4 DP transition recurrences across nice tree decomposition nodes.", "Forget and join table merging complexities verified."),
            ("Exercise 4", "Level 2", "Crown Decomposition for Vertex Cover Kernelization", "Prove that finding a crown (C, H, R) yields a reduction to (G', k') with |V(G')| <= 3k.", "Matching expansion via Hall's Marriage Theorem verified."),
            ("Exercise 5", "Level 2", "Color-Coding for Length-k Simple Path", "Design a randomized color-coding algorithm finding a k-path in O((2e)^k * poly(n)) time.", "Probability of colorful path (k!/k^k >= e^{-k}) and derandomization via splitters."),
            ("Exercise 6", "Level 2", "Iterative Compression for Feedback Vertex Set", "Formulate the compression subproblem: given a solution of size k+1, find one of size k in O(c^k n) time.", "Disjoint cycles branching and 2-way cuts verified."),
            ("Exercise 7", "Level 2", "Fast Subset Convolution on Treewidth DP Tables", "Apply Yates' algorithm and Mobius inversion to optimize join bags from O(3^{tw}) to O(2^{tw} * poly(tw)).", "Fourier transform over boolean hypercube verified."),
            ("Exercise 8", "Level 4", "Courcelle's Theorem: MSO_2 Formula Construction", "Formulate Hamiltonian Path and 3-Coloring in Monadic Second-Order Logic with edge quantification.", "Tree-automaton translation and running time f(phi, tw) * n established."),
            ("Exercise 9", "Level 4", "W[1]-Hardness Reduction: Independent Set to Clique", "Prove that k-Independent Set is W[1]-complete via parameterized reduction from k-Multicolor Clique.", "Parameter-preserving reduction and gadget gadgetry verified."),
            ("Exercise 10", "Level 4", "Cross-Composition & Polynomial Kernel Impossibility", "Prove that OR-cross-composition from an NP-complete problem to (Q, k) rules out polynomial kernels unless NP subseteq coNP/poly.", "Polynomial equivalence relation and OR-composition gadget verified."),
            ("Exercise 11", "Level 4", "Cut & Count Method for Connected Vertex Cover", "Solve Connected Vertex Cover in O(4^{tw} * poly(n)) time using the Cut & Count algebraic framework.", "Modulo 2 counting and cancellation of disconnected states via isolated vertices."),
            ("Exercise 12", "Level 4", "Bidimensionality Theory on Planar Graphs", "Prove that minor-bidimensional problems admit subexponential parameterized algorithms in 2^{O(sqrt{k})} * n time.", "Grid minor size Omega(sqrt{k}) and branchwidth bounds audited."),
            ("Exercise 13", "Level 5", "Robertson-Seymour Graph Minors Algorithmic Engine", "Audit the cubic-time algorithm O(f(H) * n^3) for testing if H is a minor of G.", "Kuratowski-Wagner topological barriers and Robertson-Seymour 20-paper structure."),
            ("Exercise 14", "Level 5", "Parameterized Inapproximability Hypothesis (PIH)", "Examine the status of PIH: is parameterized Max E3-SAT hard to approximate within constant factor?", "PCP theorems in parameterized complexity analyzed."),
            ("Exercise 15", "Level 5", "Constant-Factor Approximation for Treewidth in Polynomial Time", "Evaluate the open problem: does there exist an O(1)-approximation for treewidth running in poly(n) time?", "Robertson-Seymour 4x approximation vs. Feige et al. O(sqrt{log(tw)}) analyzed.")
        ]
    },
    {
        "filename": "02.03-convex-hierarchies.md",
        "title": "Convex Hierarchies: SDP & Sum-of-Squares (SoS)",
        "primary_doc": "02-advanced-tda/convex-hierarchies-sdp-and-sos/README.md",
        "code_link": "02-advanced-tda/convex-hierarchies-sdp-and-sos/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Positive Semidefinite Matrix Verification & Gram Factorization", "Verify PSD property for a 3x3 matrix via eigenvalues, Cholesky factorization, and principal minors.", "Trace, determinant, and Cholesky matrix L verified."),
            ("Exercise 2", "Level 1", "Goemans-Williamson 0.87856 Hyperplane Rounding", "Implement the randomized hyperplane rounding algorithm for Max-Cut on small graphs.", "Sign vector extraction and expected edge cut probability (arccos(u.v)/pi) verified."),
            ("Exercise 3", "Level 2", "Max-Cut SDP Relaxation & Dual Formulation", "Formulate the Max-Cut primal SDP and derive its dual SDP via Lagrangian multipliers.", "Slater's condition and strong duality gap zero verified."),
            ("Exercise 4", "Level 2", "Grothendieck's Inequality & Matrix Bipartitioning", "Prove Grothendieck's constant K_G bound connecting bilinear forms over {-1, 1} and unit sphere vectors.", "Krivine's rounding function and K_G <= pi/(2 ln(1 + sqrt(2))) analyzed."),
            ("Exercise 5", "Level 2", "Lovasz Theta Function on Pentagram C_5", "Compute vartheta(C_5) analytically using the orthonormal representation and show vartheta(C_5) = sqrt(5).", "Sandwich theorem alpha(G) <= vartheta(G) <= chi(G_bar) verified."),
            ("Exercise 6", "Level 2", "Level-2 Lasserre / SoS Moment Matrix Construction", "Construct the pseudodistribution moment matrix M_d(y) for d=2 on 3 boolean variables.", "Moment matrix positive semidefiniteness M_d >= 0 verified."),
            ("Exercise 7", "Level 2", "Karger-Motwani-Sudan Coloring via SDP Rounding", "Analyze the KMS vector coloring algorithm achieving O(n^{1 - 3/(k+1)}) colors for 3-colorable graphs.", "Random vector slicing and spherical distance bounds verified."),
            ("Exercise 8", "Level 4", "Unique Games Conjecture & Khot's SDP Integrality Gap", "Prove that Khot-Vishnoi (2005) construction produces an integrality gap of 0.87856 for Max-Cut.", "Gaussian noise operator and hypercontractivity verified."),
            ("Exercise 9", "Level 4", "Sum-of-Squares Degree Lower Bound for 3-XOR", "Prove that degree-Omega(n) SoS cannot distinguish satisfiable 3-XOR from random instances (Schoenebeck 2008).", "Pseudocalibration framework and Kikuchi matrices analyzed."),
            ("Exercise 10", "Level 4", "Sherali-Adams vs. Lasserre Hierarchy Separation", "Construct a problem where Sherali-Adams requires n rounds but Lasserre level 2 solves exactly.", "Max-Cut on odd cycles or Knapsack relaxations analyzed."),
            ("Exercise 11", "Level 4", "SoS Proofs for Tensor PCA & High-Dimensional Robust Statistics", "Design an SoS algorithm for certified robust mean estimation under epsilon adversarial corruptions.", "Fourth-moment tensor certifiability and spectral norm bounds verified."),
            ("Exercise 12", "Level 4", "Positivstellensatz & Putinar's Strict Positivity Nullstellensatz", "Formally state Putinar's Positivstellensatz and explain why compactness implies exact SoS representations.", "Archimedean quadratic module condition verified."),
            ("Exercise 13", "Level 5", "Khot's Unique Games Conjecture: Status & Modern Progress", "Audit the 2-to-2 Games Theorem (Khot, Minzer, Safra 2018) and its implications for UGC.", "Grassmann graph testing and invariance principles analyzed."),
            ("Exercise 14", "Level 5", "Pseudocalibration Barrier for Average-Case Complexity", "Analyze Barak et al. (2016) pseudocalibration recipe for establishing unconditional SoS lower bounds.", "Truncated Gram-Schmidt and low-degree Fourier expansion evaluated."),
            ("Exercise 15", "Level 5", "Constant-Degree SoS for Planted Clique & Statistical Physics", "Investigate whether degree-4 SoS beats the O(sqrt{n}) clique barrier or if statistical-query hardness holds.", "Low-Degree Polynomial Conjecture connections established.")
        ]
    },
    {
        "filename": "02.04-cutting-planes.md",
        "title": "Cutting Planes & Lift-and-Project Hierarchies",
        "primary_doc": "02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/README.md",
        "code_link": "02-advanced-tda/cutting-planes-and-lift-and-project-hierarchies/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Chvatal-Gomory Cut Manual Derivation", "Derive a Gomory fractional cut from a 2-variable LP tableau row with non-integer basic variable.", "Verify fractional part floor subtraction and cut validity."),
            ("Exercise 2", "Level 1", "Pure Gomory Cutting Plane Solver on Small IP", "Implement cutting plane loop: solve LP relaxation, find violating cut, re-optimize via Dual Simplex.", "Lexicographical dual simplex and finite termination verified."),
            ("Exercise 3", "Level 2", "Chvatal Rank & Chvatal Closure Polytope", "Prove that the Chvatal closure P' of a rational polyhedron P is a rational polyhedron.", "Finite generation via Hilbert basis verified."),
            ("Exercise 4", "Level 2", "Balas Disjunctive Programming & Lift-and-Project", "Formulate the convex hull of the union of two polyhedra and project back to original space.", "Homogenized cone formulation and projection lemma verified."),
            ("Exercise 5", "Level 2", "Lovasz-Schrijver N and N_+ Operator Geometric Action", "Trace the action of the N operator on the hypercube [0, 1]^n and show N(P) subseteq P'.", "Quadratic lifting variables y_{ij} = x_i x_j verified."),
            ("Exercise 6", "Level 2", "Sherali-Adams Reformulation-Linearization Technique (RLT)", "Construct the level-r Sherali-Adams relaxation by multiplying constraints by prod x_i * prod (1 - x_j).", "Linearization substitution w_{I, J} verified."),
            ("Exercise 7", "Level 2", "Branch-and-Cut Integration & Separation Oracles", "Formulate the separation problem for subtour elimination constraints in TSP and show it reduces to Min-Cut.", "Dijkstra / Stoer-Wagner min-cut separation polynomiality verified."),
            ("Exercise 8", "Level 4", "Chvatal Rank Lower Bound for the Pigeonhole Principle", "Prove that any Chvatal-Gomory cutting planes proof of the Pigeonhole Principle PHP_n^{n+1} requires Omega(n^2) rank.", "Differential game adversary or hypercube dilation analyzed."),
            ("Exercise 9", "Level 4", "Sherali-Adams Integrality Gap for Vertex Cover", "Prove that Omega(n) rounds of Sherali-Adams fail to improve the 2 - epsilon approximation for Vertex Cover.", "Local distributions and consistent patch construction analyzed."),
            ("Exercise 10", "Level 4", "Split Cuts, MIR Inequalities & Generalized Chvatal-Gomory", "Prove that Mixed-Integer Rounding (MIR) inequalities are equivalent to split cuts.", "Geometry of split disjunctions pi^T x <= pi_0 vee pi^T x >= pi_0 + 1 verified."),
            ("Exercise 11", "Level 4", "Total Dual Integrality (TDI) & Edmonds Polytopes", "Prove that a linear system A x <= b is TDI if and only if the dual LP has an integral optimum whenever integral.", "Hilbert basis of active constraint cones analyzed."),
            ("Exercise 12", "Level 4", "Extended Formulations: Yannakakis Factorization Theorem", "Prove that the extension complexity of a polytope P equals the non-negative rank of its slack matrix S(P).", "Bipartite communication complexity reduction verified."),
            ("Exercise 13", "Level 5", "Exponential Extension Complexity of the TSP Polytope", "Audit Fiorini et al. (STOC 2012 / JACM 2015) proof that the TSP polytope requires 2^{Omega(n^c)} facets in ANY linear extension.", "Slack matrix factorization and Razborov rectangle bounds analyzed."),
            ("Exercise 14", "Level 5", "Rothvoss's Exponential Lower Bound for the Matching Polytope", "Audit Rothvoss (STOC 2014) proof that Edmonds' perfect matching polytope has extension complexity 2^{Omega(n)}.", "Hyperplane arrangements and volume estimation bounds analyzed."),
            ("Exercise 15", "Level 5", "Automated Cut Generation via Neural Divergence Oracles", "Investigate machine-learning guided Gomory and MIR cut selection and proof of non-divergence.", "Reinforcement learning RL agent cut rank convergence analyzed.")
        ]
    },
    {
        "filename": "02.05-dynamic-flows.md",
        "title": "Dynamic & Nearly-Linear Flows",
        "primary_doc": "02-advanced-tda/dynamic-and-nearly-linear-flows/README.md",
        "code_link": "02-advanced-tda/dynamic-and-nearly-linear-flows/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Time-Expanded Network Formulation for Quickest Flow", "Construct a T-step time-expanded network for a 4-node directed graph and identify flow over time paths.", "Time-horizon expansion and vertex capacity constraints verified."),
            ("Exercise 2", "Level 1", "Push-Relabel Algorithm with FIFO Queue", "Implement Push-Relabel with height function h(u) and excess e(u), verifying O(n^3) bound.", "Steepest descent pushes and height upper bound h(u) <= 2n - 1 verified."),
            ("Exercise 3", "Level 2", "Electrical Flows & Laplacian Linear Systems", "Prove that electrical flow minimizes total energy sum r_e f_e^2 subject to flow conservation.", "Dirichlet principle, Thomson principle, and Ohm's law duality verified."),
            ("Exercise 4", "Level 2", "Spielman-Teng SDD Solvers & Spectral Sparsification", "Trace the O(m log^c n) symmetric diagonally dominant (SDD) solver via low-stretch spanning trees.", "Effective resistance sampling and Chebyshev acceleration verified."),
            ("Exercise 5", "Level 2", "Multiplicative Weights Update (MWU) for (1+epsilon)-Min-Cost Flow", "Formulate Christiano et al. (2011) m^{4/3} flow algorithm using electrical flow routing and MWU weight updates.", "Resistance update r_e <- r_e (1 + epsilon |f_e| / c_e) analyzed."),
            ("Exercise 6", "Level 2", "Dynamic Trees (Link-Cut Trees) for Sleator-Tarjan O(m log n) Flow", "Trace link, cut, path-min, and add-path operations on splay trees representing heavy paths.", "Amortized O(log n) cost per flow operation verified."),
            ("Exercise 7", "Level 2", "Gale-Shapley Stable Flow & Flow with Demands", "Prove the circulation theorem of Hoffman: a circulation exists iff d_{in}(S) - c(delta^-(S)) <= c(delta^+(S)).", "Max-Flow Min-Cut reduction for lower and upper capacities verified."),
            ("Exercise 8", "Level 4", "Chen et al. (FOCS 2022) m^{1+o(1)} Min-Cost Flow Architecture", "Dissect the dynamic l_1-IPM interior point method using dynamic low-diameter graph decompositions.", "Recursive expander decomposition and maintenance under edge deletions analyzed."),
            ("Exercise 9", "Level 4", "Dynamic Decremental Shortest Paths & Flow via ES-Trees", "Analyze Even-Shiloach trees maintaining single-source shortest paths under edge deletions in O(m n) total time.", "Level decrease invariants and amortized O(n) per edge deletion verified."),
            ("Exercise 10", "Level 4", "Directed Expander Decompositions & High-Congestion Routings", "Prove that any directed graph can be partitioned into expanders with few crossing edges.", "Cheeger inequality on directed Eulerian graphs analyzed."),
            ("Exercise 11", "Level 4", "Unit-Capacity Maximum Flow in m^{4/3+o(1)} via Madry's IPM", "Trace Madry's (FOCS 2013 / STOC 2016) non-Euclidean interior point method using l_p-norm barriers.", "Dual Dikin ellipsoid containment and Hessian geometry analyzed."),
            ("Exercise 12", "Level 4", "Conjugate Gradient & Preconditioned Lanczos for Flow Systems", "Prove that preconditioning with a (1+epsilon)-spectral sparsifier reduces CG iterations to O(log(1/epsilon)).", "Condition number kappa(B^{-1} A) <= 1 + 2 epsilon bound verified."),
            ("Exercise 13", "Level 5", "Deterministic Almost-Linear Time Maximum Flow", "Evaluate the open problem: does there exist a DETERMINISTIC m^{1+o(1)} max-flow algorithm?", "Randomized expander maintenance vs. deterministic derandomization analyzed."),
            ("Exercise 14", "Level 5", "Dynamic All-Pairs Shortest Paths in Subquadratic Time", "Analyze the fine-grained hardness barrier: can decremental APSP achieve O(n^{2 - epsilon}) total update time?", "SETH and Boolean Matrix Multiplication hardness connections verified."),
            ("Exercise 15", "Level 5", "Quantum Speedups for Maximum Flow & Interior Point Methods", "Examine quantum algorithms for LP solving (Brandao et al.) and their limits on sparse graph flows.", "Grover search lower bounds for st-connectivity analyzed.")
        ]
    },
    {
        "filename": "02.06-online-algorithms.md",
        "title": "Online & Learning-Augmented Algorithms",
        "primary_doc": "02-advanced-tda/online-and-learning-augmented-algorithms/README.md",
        "code_link": "02-advanced-tda/online-and-learning-augmented-algorithms/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Ski Rental Problem Manual Break-Even Trace", "Trace the deterministic break-even strategy (rent until cost equals buy price B) on sequence of ski days.", "Prove strictly 2 - 1/B competitive ratio."),
            ("Exercise 2", "Level 1", "Randomized Ski Rental Algorithm (Karlin et al.)", "Implement the randomized ski rental threshold distribution and prove e/(e-1) approx 1.58 competitive ratio.", "Integration of probability density p(t) = (e-1)^{-1} (1 - 1/B)^{B-t} verified."),
            ("Exercise 3", "Level 2", "Paging & Sleator-Tarjan Competitive Invariant", "Prove that FIFO and LRU are exactly k-competitive for paging with cache size k.", "Potential function counting clean/stale pages under adversary moves verified."),
            ("Exercise 4", "Level 2", "The k-Server Problem on the Real Line", "Prove that the Double-Coverage algorithm is exactly k-competitive for k servers on a line metric.", "Distance potential Phi = k * d(s_i, s_{i+1}) + sum d(s_i, r) analyzed."),
            ("Exercise 5", "Level 2", "Online Bipartite Matching: The Karp-Vazirani-Vazirani RANKING Engine", "Analyze the (1 - 1/e) competitive ratio of RANKING under random permutation of offline vertices.", "Dominance lemma and active/passive node probability integration verified."),
            ("Exercise 6", "Level 2", "Online Primal-Dual Framework (Buchbinder & Naor)", "Solve online fractional set cover in O(log n) competitive ratio using primal-dual updates.", "Exponential primal cost and dual update derivative relations verified."),
            ("Exercise 7", "Level 2", "Learning-Augmented Ski Rental with Untrusted Predictors", "Design a learning-augmented algorithm achieving consistency gamma and robustness mu under prediction error eta.", "Interpolation between following prediction and break-even verified."),
            ("Exercise 8", "Level 4", "The Randomized k-Server Conjecture & Bansal et al. Polylog Bound", "Trace the Bansal-Buchbinder-Madry-Naor (FOCS 2011) O(log^2 k log^3 n) competitive algorithm via metric embeddings.", "Continuous flow on 2-HST metric trees analyzed."),
            ("Exercise 9", "Level 4", "Adversary Models: Oblivious, Adaptive-Online, Adaptive-Offline", "Prove that randomized online algorithms against an adaptive offline adversary have no advantage over deterministic.", "Ben-David et al. (1994) simulation theorem verified."),
            ("Exercise 10", "Level 4", "Online Convex Optimization & Follow-the-Regularized-Leader (FTRL)", "Derive the O(sqrt{T}) regret bound of FTRL with strongly convex regularizer R(x).", "Bregman divergence and Fenchel conjugate duality analyzed."),
            ("Exercise 11", "Level 4", "Learning-Augmented Paging: Blind Oracle vs. Frequency Hints", "Analyze the Lykouris-Vassilvitskii (2018) model achieving O(1 + min(sqrt{eta/OPT}, log k)) competitiveness.", "Marker algorithm adaptation with prediction tags verified."),
            ("Exercise 12", "Level 4", "Metrical Task Systems & Borodin-Linial-Saks Lower Bound", "Prove the 2k - 1 deterministic competitive lower bound for MTS on k states.", "Adversary chasing the most expensive state analyzed."),
            ("Exercise 13", "Level 5", "The k-Server Conjecture (Deterministic k-Competitive Barrier)", "Evaluate the open conjecture: does there exist a deterministic k-competitive algorithm for k-server on ANY metric?", "Work function algorithm WFA current best bound 2k - 1 analyzed."),
            ("Exercise 14", "Level 5", "Online Metric Matching on Bounded Metrics", "Analyze the deterministic O(log n) competitive bound for metric matching on lines and trees.", "Nayyar-Raghvendra continuous tree dynamic flow evaluated."),
            ("Exercise 15", "Level 5", "Multi-Agent Learning-Augmented Mechanism Design", "Investigate strategic manipulation of machine learning advice in online auctions and price discrimination.", "Bayesian incentive compatibility with noisy advice analyzed.")
        ]
    },
    {
        "filename": "02.07-dynamic-graphs.md",
        "title": "Dynamic Graph Algorithms & Cell-Probe Lower Bounds",
        "primary_doc": "02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/README.md",
        "code_link": "02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Euler Tour Tree (ETT) Rerooting & Splitting Trace", "Trace sequence of insert_edge and delete_edge operations on an Euler Tour Tree.", "Parent pointers, splay tree split/merge, and tour concatenation verified."),
            ("Exercise 2", "Level 1", "Holm-de Lichtenberg-Thorup (HDT) Level Maintenance", "Implement edge insertion and deletion logic across levels 0 to log n.", "Tree edges vs. non-tree edges upgrade and amortized O(log^2 n) verified."),
            ("Exercise 3", "Level 2", "Dynamic Connectivity: Frederickson 2-Pass Topology Trees", "Construct topology trees using cluster contractions of degree <= 3 vertices.", "O(sqrt{m}) update time per edge insertion/deletion verified."),
            ("Exercise 4", "Level 2", "Cell-Probe Model & Fredman-Saks Chronogram Method", "Prove an Omega(log n / log(w)) cell-probe lower bound for dynamic prefix sums using geometric epoch time stamps.", "Epoch information transfer and memory write cell tracking verified."),
            ("Exercise 5", "Level 2", "Patrascu's Lopsided Set Disjointness (LSD) Reduction", "Reduce two-party communication complexity of LSD to dynamic data structure query/update operations.", "Space-time trade-off t_u * t_q >= Omega(log n) established."),
            ("Exercise 6", "Level 2", "Dynamic Minimum Spanning Forest via HDT Levels", "Maintain MSF under edge insertions and deletions with amortized O(log^4 n) update time.", "Replacement edge search restricted to level <= l verified."),
            ("Exercise 7", "Level 2", "Dynamic Transitive Closure & Matrix Multiplication Updates", "Maintain directed reachability using Sankowski's randomized dynamic matrix inverse in O(n^{1.407}) time.", "Sherman-Morrison rank-1 update formula verified."),
            ("Exercise 8", "Level 4", "Patrascu's Omega(log n) Unconditional Lower Bound for Dynamic Connectivity", "Dissect Patrascu-Demaine (STOC 2004 / SODA 2006) proof that max(t_u, t_q) = Omega(log n).", "Geometric epoch argument and communication matrix information depth analyzed."),
            ("Exercise 9", "Level 4", "Chuzhoy-Khanna Decremental Reachability Barrier", "Analyze the decremental reachability barrier: why maintaining directed reachability under deletions is hard.", "DAG reachability vs. cycle contraction lower bounds verified."),
            ("Exercise 10", "Level 4", "Larsen's Information Transfer Tree for Dynamic Predecessor Search", "Prove the Omega(log n / log(w)) lower bound using Larsen's cell-sampling technique.", "Entropy encoding of cell probes across query distributions verified."),
            ("Exercise 11", "Level 4", "Dynamic Subgraph Connectivity & Distance Oracles", "Design a dynamic data structure answering distance queries under vertex failures in O(d^2) time.", "Randomized hitting sets and distance preservers analyzed."),
            ("Exercise 12", "Level 4", "Online Matrix-Vector Multiplication (OMv) Hardness", "Prove that dynamic bipartite matching requires amortized Omega(n^{1 - epsilon}) update time under OMv.", "Fine-grained reduction from OMv to dynamic triangle counting verified."),
            ("Exercise 13", "Level 5", "Closing the Dynamic Connectivity Gap: O(log n) vs O(log^2 n)", "Investigate whether dynamic connectivity can be solved in WORST-CASE O(log n) or amortized O(log n).", "Nanongkai et al. randomized polylog vs. deterministic bounds analyzed."),
            ("Exercise 14", "Level 5", "The Patrascu Omega(log^2 n) Cell-Probe Barrier", "Examine why current cell-probe techniques cannot prove Omega(log^2 n) lower bounds for ANY data structure.", "Higher-order communication complexity and tensor barriers evaluated."),
            ("Exercise 15", "Level 5", "Adversarially Robust Dynamic Graph Algorithms", "Audit the Chuzhoy et al. (STOC 2020) framework defending against adaptive adversaries who choose graph updates based on past query answers.", "Differential privacy and deterministic derandomization analyzed.")
        ]
    },
    {
        "filename": "02.08-streaming-algorithms.md",
        "title": "Streaming Algorithms & Linear Sketches",
        "primary_doc": "02-advanced-tda/streaming-algorithms-and-linear-sketches/README.md",
        "code_link": "02-advanced-tda/streaming-algorithms-and-linear-sketches/streaming_sketches.py",
        "problems": [
            ("Exercise 1", "Level 0", "Morris Counter & Flajolet-Martin Distinct Elements Trace", "Trace Morris's probabilistic counter (increment with probability 2^{-X}) on stream of 16 events.", "Unbiased expectation E[2^X - 1] = n and variance bound verified."),
            ("Exercise 2", "Level 1", "Alon-Matias-Szegedy (AMS) F_2 Sketch Implementation", "Implement AMS sketch with 4-wise independent Rademacher variables and median-of-means array.", "Expectation E[Z] = F_2 and variance Var(Z) <= 2 F_2^2 verified."),
            ("Exercise 3", "Level 2", "Cormode-Muthukrishnan Count-Min Sketch Analysis", "Prove the point query bound: hat{x}_i <= x_i + epsilon ||x||_1 with probability 1 - delta.", "Markov inequality application on collision indicator variables verified."),
            ("Exercise 4", "Level 2", "Misra-Gries Heavy Hitters Deterministic Bound", "Prove that Misra-Gries with k counters returns all elements with frequency > m/(k+1).", "Invariant: sum of all counters <= m - (k+1) * total_decrements verified."),
            ("Exercise 5", "Level 2", "HyperLogLog Cardinality Estimation via Harmonic Mean", "Analyze Flajolet et al. (2007) HyperLogLog estimator and bias correction factor alpha_m.", "Leading zeros distribution P(R(x) = k) = 2^{-k} and variance 1.04/sqrt{m} verified."),
            ("Exercise 6", "Level 2", "Linear Sketching Equivalence in the Turnstile Model", "Prove the Li-Nguyen-Woodruff (STOC 2014) theorem: any turnstile streaming algorithm is equivalent to a linear sketch y = Ax.", "Homomorphic merge A(x1 + x2) = Ax1 + Ax2 analyzed."),
            ("Exercise 7", "Level 2", "Count-Sketch: F_2-Error Point Queries (Charikar et al.)", "Analyze the Count-Sketch algorithm and prove the tighter error bound hat{x}_i = x_i +/- epsilon ||x||_2.", "2-wise independent hash h(x) and Rademacher s(x) variance cancellation verified."),
            ("Exercise 8", "Level 4", "Communication Complexity Lower Bound: Set Disjointness to F_0", "Prove an Omega(n) space lower bound for exact distinct elements via one-way reduction from DISJ_n.", "Alice sends sketch state, Bob evaluates F_0(A cup B) = |A| + |B| - |A cap B| verified."),
            ("Exercise 9", "Level 4", "The F_k Moment Phase Transition: Omega(n^{1 - 2/k}) Space", "Prove the Bar-Yossef et al. (BJKS 2004) lower bound for F_k (k >= 3) via multiparty set disjointness.", "Information statistics and Hellinger distance divergence bounds analyzed."),
            ("Exercise 10", "Level 4", "Hardt-Woodruff Nullspace Attack on Adaptive Linear Sketches", "Prove that an adaptive adversary learns the row space of sketch matrix A in O(m) queries and produces attack vector z in ker(A).", "Gram matrix reconstruction via polarization identity verified."),
            ("Exercise 11", "Level 4", "Differentially Private Defense for Robust Streaming (Hassidim et al. 2020)", "Analyze how DP Exponential Mechanism over K internal sketches resists adaptive query attacks.", "Advanced adaptive composition theorem and flip-number scaling K = O(sqrt{lambda}) verified."),
            ("Exercise 12", "Level 4", "Semi-Streaming Graph Algorithms: Spanners & Maximum Matching", "Design a single-pass semi-streaming algorithm (O(n log n) space) computing a (2k-1)-spanner with O(n^{1 + 1/k}) edges.", "Baswana-Sen randomized spanner construction adapted to streams."),
            ("Exercise 13", "Level 5", "Optimal Distinct Elements Space Complexity: Kane-Nelson-Woodruff", "Audit the KNW (PODS 2010) proof achieving optimal O(epsilon^{-2} + log n) bits for distinct elements.", "Variable-length bucket hashing and derandomization with expanders analyzed."),
            ("Exercise 14", "Level 5", "L_p Testing and Moment Estimation for p in (0, 2)", "Analyze p-stable random projections (Cauchy distributions) and non-constructive sketching barriers.", "Indyk's p-stable sketches and median estimation bounds audited."),
            ("Exercise 15", "Level 5", "Streaming Sliding Window Model & Continual Observation Lower Bounds", "Investigate space complexity barriers under sliding windows of size W with exponential histograms.", "Datar-Gionis-Indyk-Motwani (SICOMP 2002) framework analyzed.")
        ]
    },
    {
        "filename": "02.09-sublinear-algorithms.md",
        "title": "Sublinear Algorithms & Property Testing",
        "primary_doc": "02-advanced-tda/sublinear-algorithms-and-property-testing/README.md",
        "code_link": "02-advanced-tda/sublinear-algorithms-and-property-testing/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Property Testing Definition & Epsilon-Far Distance", "Verify Hamming distance d_H(f, g) and epsilon-distance to monotonicity on a boolean sequence of length 8.", "Identify violation pairs and compute minimum flips to satisfy property."),
            ("Exercise 2", "Level 1", "Sublinear Monotonicity Tester on Arrays", "Implement the randomized O(epsilon^{-1} log n) query monotonicity tester for sorted arrays.", "Binary search consistency checks and error probability <= 1/3 verified."),
            ("Exercise 3", "Level 2", "Testing Bipartiteness in Dense Graphs (Goldreich-Goldwasser-Ron)", "Prove that sampling O(epsilon^{-2} log(1/delta)) vertices tests bipartiteness in dense adjacency matrix model.", "Witness odd cycle detection in sample induced subgraph analyzed."),
            ("Exercise 4", "Level 2", "Testing Connectedness in Bounded-Degree Graphs", "Design an O(epsilon^{-1} d) query algorithm testing whether a graph with maximum degree d is connected.", "BFS exploration up to radius 2/(epsilon d) detecting small components verified."),
            ("Exercise 5", "Level 2", "Sublinear Time Approximation for Minimum Spanning Tree Weight", "Trace the Chazelle-Rubinfeld-Trevisan (2005) O(d epsilon^{-2} log(W/epsilon)) MST weight estimator.", "Decomposition into connected components of threshold subgraphs G_w verified."),
            ("Exercise 6", "Level 2", "Testing Uniformity of Discrete Distributions (Paninski 2008)", "Prove that testing whether distribution P on [n] is uniform requires Theta(sqrt{n} / epsilon^2) samples.", "Collision counting statistic and Poissonization trick verified."),
            ("Exercise 7", "Level 2", "Testing Identity Between Two Unknown Distributions (Valiant 2011)", "Analyze the two-sample tester testing P = Q vs ||P - Q||_1 >= epsilon using Theta(n^{2/3} / epsilon^{4/3}) samples.", "Heavy-light element separation and sublinear sample complexity analyzed."),
            ("Exercise 8", "Level 4", "Szemeredi Regularity Lemma & Graph Property Testing", "Prove that every first-order hereditary graph property is testable with query complexity depending only on epsilon.", "Regularity partitions, triangle removal lemma, and tower-type bounds analyzed."),
            ("Exercise 9", "Level 4", "Tolerant Property Testing & Distance Approximation", "Prove that distinguishing d(G, P) <= epsilon_1 from d(G, P) >= epsilon_2 requires more queries than standard testing.", "Parnas-Ron-Rubinfeld lower bounds via communication complexity analyzed."),
            ("Exercise 10", "Level 4", "Batu et al. Monotonicity Lower Bound via Communication", "Prove the Omega(log n) query lower bound for array monotonicity testing using Yao's minimax principle.", "Distribution on alternating sequences and adversary query strategy analyzed."),
            ("Exercise 11", "Level 4", "Local Computation Algorithms (LCA) for Maximal Independent Set", "Trace the Rubinfeld et al. (2011) LCA computing whether v in MIS using local queries of depth O(log n).", "Parallel PRAM simulation and local query tree bounds verified."),
            ("Exercise 12", "Level 4", "Linearity Testing: The Blum-Luby-Rubinfeld (BLR) Theorem", "Prove that BLR test accepts f: {0, 1}^n -> {0, 1} with probability 1 - delta implies f is (1 - delta)-close to a character.", "Fourier analysis on the boolean hypercube hat{f}(S) and Parseval's identity analyzed."),
            ("Exercise 13", "Level 5", "The Testability Hierarchy & Characterization of Graph Properties", "Audit Alon et al. (FOCS 2006) full characterization: which graph properties are testable in constant time?", "Semi-regularity lemmas and model-theoretic limits analyzed."),
            ("Exercise 14", "Level 5", "Sublinear-Time Graph Algorithms in Sparse High-Diameter Regimes", "Examine sublinear MST and matching estimation when maximum degree is unbounded.", "Random walk and pagerank query models evaluated."),
            ("Exercise 15", "Level 5", "Quantum Property Testing Speedups (Buhrman et al.)", "Investigate quantum property testing: can quantum queries test bipartiteness or cycle-freeness faster?", "Quantum walk search on Johnson graphs and collision bounds analyzed.")
        ]
    },
    {
        "filename": "02.10-metric-embeddings.md",
        "title": "Metric Embeddings, Bourgain & FRT Tree Metrics",
        "primary_doc": "02-advanced-tda/metric-embeddings-bourgain-and-frt/README.md",
        "code_link": "02-advanced-tda/metric-embeddings-bourgain-and-frt/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "Metric Space Verification & Bi-Lipschitz Distortion Trace", "Verify metric axioms (non-negativity, identity, symmetry, triangle inequality) and compute expansion/contraction.", "Distortion D = alpha / beta evaluated on a 4-point cycle graph metric."),
            ("Exercise 2", "Level 1", "Gaussian Random Projection Engine (Johnson-Lindenstrauss)", "Implement random projection matrix G / sqrt{k} in pure Python and verify distance preservation within 1 +/- epsilon.", "Empirical scaling epsilon * sqrt{k} constant verified across dimensions."),
            ("Exercise 3", "Level 2", "Bourgain's Embedding: Multiscale Dyadic Subsets", "Prove that Fréchet distance coordinate mapping d(x, S) is unconditionally 1-Lipschitz non-expanding.", "Triangle inequality |d(x, S) - d(y, S)| <= d(x, y) proved."),
            ("Exercise 4", "Level 2", "Linial-London-Rabinovich (LLR) Tightness on Expanders", "Prove that constant-degree expanders require Omega(log n) distortion to embed into l_2 or l_1.", "Poincaré inequality and spectral gap lambda_2 bound on edge stretch verified."),
            ("Exercise 5", "Level 2", "Deterministic Cycle Obstruction for Tree Embeddings", "Prove that an unweighted n-cycle C_n requires Omega(n) distortion to embed into ANY single tree metric.", "Rabinovich-Raz (1998) topological edge-cut obstruction analyzed."),
            ("Exercise 6", "Level 2", "Fakcharoenphol-Rao-Talwar (FRT 2004) Probabilistic Tree Embedding", "Trace the FRT algorithm: random permutation pi + uniformly shifted ball radius beta in [1, 2].", "Expected stretch E[d_T(u, v)] <= O(log n) d(u, v) proved via harmonic series."),
            ("Exercise 7", "Level 2", "Ailon-Chazelle Fast JL Transform (FJLT): A = P * H * D", "Trace the 3-matrix decomposition: sign flip D, normalized Hadamard H, and sparse projection P.", "Discrete uncertainty principle and coordinate flattening analyzed."),
            ("Exercise 8", "Level 4", "Larsen-Nelson Optimality Breakthrough (FOCS 2017)", "Dissect the proof that ANY embedding preserving distances within 1 +/- epsilon requires k = Omega(epsilon^{-2} log n).", "Equilateral simplex codewords and spherical cap packing bounds audited."),
            ("Exercise 9", "Level 4", "Metrical Lifting: Buy-at-Bulk Network Design via FRT Trees", "Prove that embedding G into a distribution over 2-HSTs yields an O(log n) approximation for Buy-at-Bulk.", "Unique tree paths, exact tree DP, and linearity of expectation analyzed."),
            ("Exercise 10", "Level 4", "Leighton-Rao Sparsest Cut Dual via Bourgain's l_1 Embedding", "Formulate Sparsest Cut as metric labeling LP relaxation and prove the O(log n) integrality gap.", "C-metric decomposition into l_1 cuts and Linial-London-Rabinovich duality verified."),
            ("Exercise 11", "Level 4", "Terminal Dimension Reduction (Mahabadi et al. STOC 2018)", "Analyze preserving distances from ANY point in R^d to a designated set of n terminals in dimension O(epsilon^{-2} log n).", "Outer net construction and chaining argument analyzed."),
            ("Exercise 12", "Level 4", "Brinkman-Charikar l_1 Dimension Reduction Impossibility", "Prove that l_1 does not admit dimension reduction: embedding n points from l_1 into l_1^k with O(1) distortion requires k = n^{Omega(1)}.", "Hypercube edge-disjoint path cuts analyzed."),
            ("Exercise 13", "Level 5", "The GNRS Conjecture (Gupta-Newman-Rabinovich-Sinclair 2004)", "Examine the conjecture: do planar graphs (and minor-free families) embed into l_1 with O(1) distortion?", "Progress via 0-extensions and l_2-spectral embeddings evaluated."),
            ("Exercise 14", "Level 5", "Deterministic Johnson-Lindenstrauss in Polynomial Time", "Evaluate the open problem: can one deterministically construct a JL mapping in time poly(n, d)?", "Derandomization with small-bias spaces and algebraic geometry codes analyzed."),
            ("Exercise 15", "Level 5", "Metric Dimension Reduction on Riemannian Manifolds", "Investigate bi-Lipschitz embeddings of Riemannian manifolds with bounded Ricci curvature into low-dimensional Euclidean space.", "Nash embedding theorem vs. bi-Lipschitz finite-dimensional bounds analyzed.")
        ]
    },
    {
        "filename": "02.11-fine-grained-complexity.md",
        "title": "Fine-Grained Complexity (SETH, 3SUM, APSP)",
        "primary_doc": "02-advanced-tda/fine-grained-complexity/README.md",
        "code_link": "02-advanced-tda/fine-grained-complexity/algorithm.py",
        "problems": [
            ("Exercise 1", "Level 0", "3SUM Brute-Force vs. Hash-Table vs. 2-Pointer Trace", "Trace O(n^3) naive, O(n^2) hash-table, and O(n^2) sorted 2-pointer algorithm on an array of 8 integers.", "Verify duplicate avoidance and zero-sum triplets."),
            ("Exercise 2", "Level 1", "Williams' O(2^n) to O(2^{n(1 - delta)}) Circuit SAT Framework", "Implement baseline algorithmic speedup bypassing 2^n on small instances.", "Bisection and partial truth assignment caching verified."),
            ("Exercise 3", "Level 2", "Strong Exponential Time Hypothesis (SETH) Formal Statement", "State SETH and prove that SETH implies no algorithm solves k-SAT in O(2^{n(1 - epsilon)}) time for all k.", "Sparsification Lemma of Impagliazzo-Paturi-Zane (2001) verified."),
            ("Exercise 4", "Level 2", "Orthogonal Vectors (OV) Reduction from SETH", "Prove that SETH implies Orthogonal Vectors on n vectors of dimension d = O(log n) requires n^{2 - o(1)} time.", "Split n variables into two sets of n/2, construct 2^{n/2} vectors verified."),
            ("Exercise 5", "Level 2", "APSP vs. Min-Plus Matrix Multiplication Equivalence", "Prove that All-Pairs Shortest Paths is subcubic-equivalent to (min, +) matrix multiplication in O(n^3) time.", "Block matrix multiplication and transitive closure reductions verified."),
            ("Exercise 6", "Level 2", "3SUM-Hardness: 3-Points on a Line & Convolution 3SUM", "Reduce 3SUM to testing whether 3 points from a set of n points in the plane lie on a common line.", "Parabolic lifting (x, x^2) and slope equality verified."),
            ("Exercise 7", "Level 2", "Freivalds' Technique for Min-Plus Verification", "Analyze randomized verification of matrix multiplication C = A * B in O(n^2) time vs. Min-Plus verification hardness.", "Random vector test r in {0, 1}^n and error probability <= 1/2 analyzed."),
            ("Exercise 8", "Level 4", "Backurs-Indyk (STOC 2015) Edit Distance SETH Hardness", "Prove that Edit Distance (Levenshtein) cannot be solved in O(n^{2 - epsilon}) time unless SETH fails.", "Gadget design: coordinate vectors, pattern matching, and alignment penalties analyzed."),
            ("Exercise 9", "Level 4", "Longest Common Subsequence (LCS) Subquadratic Hardness", "Prove that LCS on two strings of length n requires n^{2 - o(1)} time under SETH (Abboud et al. 2015).", "Orthogonal vectors gadget encoding into binary alphabets verified."),
            ("Exercise 10", "Level 4", "Dynamic Graph Connectivity Fine-Grained Lower Bounds", "Prove that decremental reachability or dynamic shortest paths requires Omega(n^{1 - o(1)}) amortized update time under OV.", "Bipartite graph reduction from online vector-matrix multiplication analyzed."),
            ("Exercise 11", "Level 4", "3SUM Subquadratic Algorithms in Bounded Word RAM (Gronlund-Pettie)", "Analyze Gronlund & Pettie (FOCS 2014) O(n^2 (log log n / log n)^{1/2}) algorithm for 3SUM.", "Sorting small blocks and 4-point decision trees analyzed."),
            ("Exercise 12", "Level 4", "SETH to Fréchet Distance Hardness (Bringmann 2014)", "Prove that computing the continuous Fréchet distance between two polygonal curves in 2D requires n^{2 - o(1)} time under SETH.", "Traversing labyrinth gadgets and leash constraints audited."),
            ("Exercise 13", "Level 5", "The Non-Equivalence of SETH, 3SUM, and APSP", "Investigate whether any of the three core hypotheses (SETH, 3SUM, APSP) implies another or if they are structurally orthogonal.", "Barrier theorems and conditional lower bound landscapes analyzed."),
            ("Exercise 14", "Level 5", "Subcubic APSP via Williams' Circuit Complexity Speedup", "Analyze Ryan Williams' (STOC 2014) deterministic O(n^3 / 2^{Omega(sqrt{log n})}) algorithm for APSP.", "Reduction to polynomial evaluation on low-depth circuit gates audited."),
            ("Exercise 15", "Level 5", "Quantum Fine-Grained Complexity: Quantum OV & Quantum 3SUM", "Examine quantum lower bounds: can Grover search solve OV in O(n) or 3SUM in O(n^{1.5})?", "Ambainis polynomial method and quantum query adversary bounds analyzed.")
        ]
    }
]

def build_workspace_content(meta):
    lines = []
    lines.append(f"# My Solutions: {meta['title']}")
    lines.append("")
    lines.append(f"**Primary Monograph**: [`README.md`](../../../{meta['primary_doc']})  ")
    lines.append(f"**Companion Code**: [`{meta['code_link'].split('/')[-1]}`](../../../{meta['code_link']})  ")
    lines.append("**Author**: [Your Name / Student ID]  ")
    lines.append("**Status**: In Progress  ")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Instructions")
    lines.append("1. Write down your mathematical proofs, recurrences, invariants, and step-by-step traces here.")
    lines.append(f"2. For implementation exercises, code and test your solution in [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py).")
    lines.append(f"3. Once completed, compare your derivation against the proofs in [`{meta['primary_doc'].split('/')[-1]}`](../../../{meta['primary_doc']}) and record any new inquiries in [`workspace/notes-and-questions/`](../../notes-and-questions/).")
    lines.append("")
    lines.append("---")
    lines.append("")

    current_level = None
    level_counts = {
        "Level 0": "Level 0 — Foundational Mechanics & Traces (1 Problem)",
        "Level 1": "Level 1 — Standard Implementation (1 Problem)",
        "Level 2": "Level 2 — Structural Variants & Core Analysis (5 Problems)",
        "Level 4": "Level 4 — Advanced Hardness, Dualities & Lower Bounds (5 Problems)",
        "Level 5": "Level 5 — Doctoral Frontier & Research Preparation (3 Problems)"
    }

    for ex_id, lvl, title, prompt, audit in meta["problems"]:
        if lvl != current_level:
            current_level = lvl
            lines.append(f"## {level_counts[lvl]}")
            lines.append("")

        lines.append(f"### {ex_id}: {title}")
        lines.append(f"- **Difficulty**: `{lvl}`")
        lines.append(f"- **Problem Focus**: {prompt}")
        lines.append("- **My Solution & Mathematical Derivation**:")
        lines.append("```text")
        lines.append("[Write your derivation, proof steps, or code design here]")
        lines.append("```")
        lines.append("- **Self-Audit Checklist**:")
        lines.append(f"  - [ ] {audit}")
        lines.append("  - [ ] Asymptotic runtime & memory bounds formally stated")
        lines.append("  - [ ] Tightness / potential counterexamples considered")
        lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("## Key Invariants & Theoretical Summary")
    lines.append("- **Core Primal / Dual Invariants**:")
    lines.append("- **Complexity Trade-offs & Phase Transitions**:")
    lines.append("- **Open Conjectures Connected to this Module**:")
    lines.append("")
    return "\n".join(lines)

def main():
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    for meta in MODULE_METADATA:
        filepath = TARGET_DIR / meta["filename"]
        content = build_workspace_content(meta)
        filepath.write_text(content, encoding="utf-8")
        print(f"Generated {filepath.name} ({len(meta['problems'])} exercises)")

if __name__ == "__main__":
    main()
