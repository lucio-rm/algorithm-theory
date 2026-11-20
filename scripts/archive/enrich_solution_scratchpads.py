"""
scripts/enrich_solution_scratchpads.py
Theory of Algorithms — Autonomous Curriculum Enrichment Script
Generates comprehensive student practice guides across all 9 Core TDA paradigms.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TARGET_DIR = BASE_DIR / "workspace" / "my-solutions" / "01-core-tda"

MODULES = {
    "01.01-divide-and-conquer.md": {
        "title": "Divide and Conquer",
        "module_id": "01.01",
        "folder": "divide-and-conquer",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Manual Trace of Inversion Counting and Master Theorem Classification",
                "synopsis": "Draw the complete binary recursion tree of count_inversions(A) for A = [6, 2, 8, 1, 5, 3, 7, 4]. Classify 4 recurrences (T1..T4) using the Master Theorem or explain why it does not apply.",
                "hints": "Track split inversions added when R[j] < L[i]. For T4(n) = 2T(n/2) + n/log(n), the ratio is sub-polynomial.",
                "rubric": ["Recursion tree drawn with all 8 leaves and 7 internal merge nodes", "Split inversions inv_split correctly enumerated at each merge step", "Total inversion count equals 12", "Master Theorem parameters a, b, log_b(a), and cases correctly identified for T1..T3", "Sub-polynomial ratio explained for T4 (Master Theorem inapplicable)"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Binary Search Invariants and Unimodal Array Peak Finding",
                "synopsis": "Formulate an O(log n) divide-and-conquer algorithm to find the peak index p in a unimodal array A[0..n-1]. Prove that the search window strictly contracts and p in [low, high].",
                "hints": "Compare A[mid] with A[mid + 1]. If A[mid] < A[mid+1], p must lie in mid+1..high.",
                "rubric": ["Search invariant p in [low, high] explicitly formulated", "Strict window contraction proved: high - low strictly decreases at every step", "Base case handling low == high verified", "Pure Python implementation tested in sandbox"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Maximum Contiguous Subarray Sum (O(n log n) vs. Strengthened O(n))",
                "synopsis": "Design a classic O(n log n) D&C algorithm by computing crossing subarrays. Then strengthen the recursive contract to a 4-tuple (total_sum, max_prefix, max_suffix, max_subarray) achieving O(n) time.",
                "hints": "For the O(1) combine: max_sub = max(left.max_sub, right.max_sub, left.max_suf + right.max_pref).",
                "rubric": ["Crossing subarray linear scan formulated and proved", "4-tuple components rigorously defined", "O(1) combine transitions algebraically verified", "Recurrence T(n) = 2T(n/2) + O(1) = O(n) formally solved"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Relative Inversions Between Two Arbitrary Permutations",
                "synopsis": "Compute the Kendall tau distance between two permutations P and Q of {1..n} in O(n log n) time via coordinate transformation.",
                "hints": "Set pos[P[i]] = i, then create transformed array B[j] = pos[Q[j]].",
                "rubric": ["Coordinate mapping pos[P[i]] = i explicitly defined", "Array B[j] = pos[Q[j]] transformation constructed", "Pairwise ordering equivalence proved (inv in B iff relative inv in (P, Q))", "O(n log n) overall time complexity justified"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Fast Exponentiation of Affine Transformations and Graph Walks",
                "synopsis": "Express the affine recurrence x_k = a x_{k-1} + b (mod M) as a 2x2 matrix and compute x_k in O(log k). Explain how binary matrix exponentiation counts walks of length k in graph G.",
                "hints": "Use the companion vector [x_k, 1]^T = [[a, b], [0, 1]] * [x_{k-1}, 1]^T.",
                "rubric": ["2x2 affine transition matrix correctly derived", "Logarithmic exponentiation depth O(log k) proved", "Adjacency matrix power (A^k)_{uv} walk interpretation proved by induction", "O(n^3 log k) overall complexity derived"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Majority Element via Pure Divide and Conquer",
                "synopsis": "Prove that a majority element (> n/2) of A must be the majority element of at least one half. Formulate an O(n log n) D&C algorithm, and extend to elements occurring > n/3 times.",
                "hints": "If m is not the majority in either half, it occurs <= (n/4) + (n/4) = n/2 times in total, contradiction.",
                "rubric": ["Pigeonhole majority inheritance across halves proved", "Linear verification step of candidate elements detailed", "Recurrence T(n) = 2T(n/2) + 2n = O(n log n) verified", "Extension to > n/3 (at most 2 candidates) correctly formulated"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "k-th Smallest Element in Two Sorted Arrays in O(log k) Time",
                "synopsis": "Find the k-th smallest element in the union of sorted arrays A and B in O(log k) time by comparing A[floor(k/2)-1] and B[floor(k/2)-1].",
                "hints": "If A[k/2 - 1] < B[k/2 - 1], at most k-2 elements in A union B precede A[k/2 - 1], so A's prefix cannot contain the k-th.",
                "rubric": ["Prune-and-search elimination criterion proved", "Safe discard of floor(k/2) elements from one array justified", "Index out-of-bounds boundary conditions handled", "Recurrence T(k) = T(k - floor(k/2)) + O(1) = O(log k) proved"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "2D Grid Local Peak Finding in Optimal O(n) Time",
                "synopsis": "Prove correctness of the central cross algorithm on an n x n matrix: find global max of middle row and middle column, step to larger neighbor, and recurse on an (n/2) x (n/2) quadrant.",
                "hints": "The chosen neighbor strictly exceeds the cross maximum, and thus strictly exceeds all quadrant boundary entries.",
                "rubric": ["Failure of naive alternating row/column binary search demonstrated", "Central cross global maximum algorithm specified", "Quadrant boundary dominance invariant proved by induction", "Recurrence T(n) = T(n/2) + O(n) = O(n) solved"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Skyline Reconstruction and 3D Closest Pair",
                "synopsis": "Formulate an O(n log n) D&C algorithm for the Skyline problem. For 3D Closest Pair, prove via box-packing that each point in the 2*delta slab compares with at most a constant C points.",
                "hints": "Partition the delta x 2delta x 2delta box into cubes of side delta/2. Each contains at most 1 point by delta-separation.",
                "rubric": ["Linear skyline merge invariant correctly maintained", "3D slab thickness 2*delta geometric configuration formulated", "Pigeonhole box-packing argument bounding C <= 64 rigorously proved", "Overall O(n log n) runtime established"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Akra-Bazzi Analysis and BFPRT Group-Size Sensitivity",
                "synopsis": "Formulate the BFPRT recurrence for general odd group size g. Prove that g=3 yields Theta(n log n) using Akra-Bazzi, while any odd g >= 5 guarantees worst-case Theta(n).",
                "hints": "For g=3, characteristic exponent p=1 and the Akra-Bazzi integral produces ln(n). For g=5, sum of fractions is 9/10 < 1, so p < 1.",
                "rubric": ["General group size recurrence T(n) <= T(ceil(n/g)) + T(n - ((g+1)/2g)n) + O(n) derived", "Characteristic equation (1/3)^p + (2/3)^p = 1 solved for p=1", "Akra-Bazzi integral evaluated yielding Theta(n log n) for g=3", "Contractive condition 1/g + (1 - (g+1)/2g) < 1 verified for all odd g >= 5"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Strassen's Bilinear Invariants and Non-Commutativity Proof",
                "synopsis": "Write out the 7 products M1..M7 in Strassen's algorithm. Algebraically prove that C12 = M3 + M5 and C21 = M2 + M4 hold over arbitrary non-commutative rings.",
                "hints": "Expand without swapping the order of factors: M3 = A11(B12 - B22) and M5 = (A11 + A12)B22.",
                "rubric": ["All 7 Strassen matrix products M1..M7 explicitly defined", "Algebraic expansions of C12 and C21 performed without factor swapping", "Ring non-commutativity strictly preserved throughout", "6-multiplication barrier and hypothetical exponent omega < 2.585 analyzed"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Decision-Tree Lower Bound for Inversions and 2D Peak Adversary",
                "synopsis": "Prove that comparison-based inversion verification requires Omega(n log n) worst-case comparisons. Prove that finding a local peak in an n x n grid requires Omega(n) probes via an adversary strategy.",
                "hints": "Decision tree has at least n! reachable leaves. For 2D peak, adversary conceals a peak in unprobed rows or columns.",
                "rubric": ["Decision tree leaf count >= n! established", "Information-theoretic height lower bound log2(n!) = Omega(n log n) derived", "Active adversary strategy for 2D grid peaks constructed", "Omega(n) probe lower bound rigorously concluded"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Fast Polynomial Convolution and Bounded-Universe 3SUM Counting via FFT",
                "synopsis": "Given S subset [-U, U], define indicator polynomial P(x) = sum_{s in S} x^{s+U}. Use FFT to compute P(x)^2 in O(U log U) time and count 3SUM triples in sub-quadratic time when U = O(n^1.5).",
                "hints": "Coefficient of x^k in P(x)^2 counts pairs (a, b) with a + b = k - 2U. Check -c = a + b by testing k = 2U - c.",
                "rubric": ["Shifted indicator polynomial P(x) formally defined", "FFT polynomial multiplication and coefficient extraction detailed", "Sub-quadratic running time O(U log U) proved", "Breakthrough regime U = O(n^1.5) contrasted against 3SUM conjecture"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Harvey-van der Hoeven O(n log n) Integer Multiplication Frontier",
                "synopsis": "Trace the progression of integer multiplication: Karatsuba, Toom-3, Schonhage-Strassen, and Harvey-van der Hoeven. Explain how multidimensional FFTs over C eliminate iterated logarithms.",
                "hints": "1D FFT over finite fields forces modular growth. Embedding into a d-dimensional lattice Z^d keeps coordinate lengths O(1).",
                "rubric": ["Historical progression and bit-complexity exponents chronologically mapped", "Finite field coefficient growth obstacle rigorously explained", "Multidimensional FFT lattice embedding over C analyzed", "Elimination of log* n / log log n overhead detailed"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "The Asymmetric Matrix Multiplication Frontier (omega < 2.371339)",
                "synopsis": "Prove omega >= 2 as an input/output lower bound. Summarize the Coppersmith-Winograd laser method and the 2024/2025 breakthrough by Alman, Duan, Williams, Xu, Xu, and Zhou.",
                "hints": "Multiplying n x n matrices reads 2n^2 numbers and writes n^2, requiring Omega(n^2). Laser method analyzes powers of tensor representations.",
                "rubric": ["I/O lower bound omega >= 2 formally proved", "Tensor rank formulation of bilinear algorithms explained", "Coppersmith-Winograd laser method mechanics summarized", "2024/2025 bound omega < 2.371339 and Strassen's foundational role analyzed"]
            }
        ]
    },
    "01.02-greedy.md": {
        "title": "Greedy Algorithms",
        "module_id": "01.02",
        "folder": "greedy",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Manual Trace of Interval Scheduling, Partitioning, and Huffman Tree",
                "synopsis": "Trace EFT on 8 given intervals to find maximum compatible subset. Trace Interval Partitioning with a min-heap to assign tracks. Construct the Huffman tree for 6 symbols and compute expected length.",
                "hints": "Sort by finish time for EFT. For Huffman, merge lowest frequencies first: F(0.05) and E(0.08) -> 0.13.",
                "rubric": ["EFT interval acceptance/rejection decisions fully traced", "Partitioning track allocation matches maximum overlap depth d", "Huffman tree binary structure and codewords listed", "Expected codeword length L(T) correctly computed"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Baseline Implementation: Minimizing Maximum Lateness (EDF)",
                "synopsis": "State Jackson's EDF rule. Trace it on 5 jobs (p_i, d_i). Implement minimize_max_lateness(jobs) in Python and prove its O(n log n) runtime.",
                "hints": "Sort jobs by deadline ascending: d_3=4, d_1=5, d_2=7, d_5=9, d_4=11.",
                "rubric": ["Jackson's EDF rule stated", "Completion times C_i and lateness L_i calculated for all 5 jobs", "Maximum lateness correctly identified", "Pure Python implementation tested in sandbox"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Highway Cellular Tower Placement (Greedy Stays Ahead)",
                "synopsis": "Given house positions x_1 < .. < x_n and radius R, design an O(n) greedy algorithm placing minimum base stations. Prove optimality via Greedy Stays Ahead.",
                "hints": "Place first tower at x_1 + R, covering up to x_1 + 2R. Next tower at next uncovered house x_j + R.",
                "rubric": ["O(n) greedy placement rule explicitly specified", "Greedy Stays Ahead induction hypothesis defined: station k covers >= any k stations", "Inductive step rigorously proved", "Linear time complexity justified"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Minimizing Total Weighted Completion Time (Smith's Rule)",
                "synopsis": "Formulate Smith's Rule sorting jobs by ratio w_i / p_i descending. Prove optimality via an adjacent inverted job exchange argument.",
                "hints": "Swapping adjacent jobs i and j changes total cost by w_j * p_i - w_i * p_j.",
                "rubric": ["Ratio sorting rule w_i / p_i descending formulated", "Adjacent inversion exchange setup detailed", "Delta objective change derived algebraically", "Strict non-negativity of Delta proved"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Refuting Greedy Heuristics for 0/1 Knapsack",
                "synopsis": "Construct minimal numerical counterexamples refuting: (1) Max Value First, (2) Min Weight First, (3) Max Value Density First.",
                "hints": "For density: W=100. Item 1: v=12, w=10 (1.2). Items 2, 3: v=50, w=50 (1.0).",
                "rubric": ["Max-value heuristic counterexample with weights and capacity provided", "Min-weight heuristic counterexample provided", "Value-density heuristic counterexample provided", "Suboptimality clearly calculated in all three cases"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Canonical vs. Non-Canonical Monetary Coin Systems",
                "synopsis": "Show that greedy fails on {1, 3, 4} for V=6 and {1, 4, 5} for V=8. Prove that super-increasing multiple coin systems are always canonical.",
                "hints": "For {1, 3, 4} and V=6, greedy takes 4+1+1 (3 coins) vs 3+3 (2 coins).",
                "rubric": ["Counterexample {1, 3, 4} on V=6 fully calculated", "Counterexample {1, 4, 5} on V=8 fully calculated", "Super-increasing divisibility condition stated", "Inductive optimality proof for multiple systems completed"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Highway Vehicle Refueling with Limited Tank",
                "synopsis": "A vehicle with tank range M travels distance D with gas stations at d_1 < .. < d_n. Minimize refueling stops via greedy and prove via Greedy Stays Ahead.",
                "hints": "Always drive to the furthest reachable station from the current stop.",
                "rubric": ["Furthest-reachable station rule formulated", "Inductive invariant stated: stop k reaches >= any k valid stops", "Base case and inductive step proved", "O(n) time complexity established"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Interval Partitioning Depth Certificate Theorem (d = OPT)",
                "synopsis": "Prove that interval partitioning requires at least depth d tracks, and that greedy start-time sorting never exceeds d tracks.",
                "hints": "If greedy opens track d+1 for interval I, then d intervals are active at start time s(I), creating d+1 overlaps.",
                "rubric": ["Dual lower bound (depth d <= OPT) proved", "Start-time greedy invariant verified", "Contradiction proof establishing at most d tracks allocated", "Strict equality d = OPT concluded"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Minimum Bottleneck Spanning Tree (MBST) vs MST Proof",
                "synopsis": "Prove that every MST is an MBST. Provide a concrete counterexample showing the converse is false. Explain Kruskal's MBST behavior.",
                "hints": "Removing the max edge of an MST creates a cut that any spanning tree must cross with weight >= max edge.",
                "rubric": ["Cut property invoked on heaviest MST edge", "Formal proof that MST is an MBST completed", "Concrete counterexample graph with MBST != MST provided", "Kruskal's algorithm optimality for MBST justified"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Minimum Dominating Set and Vertex Cover on Trees via Post-Order Greedy",
                "synopsis": "Design an O(n) post-order greedy algorithm for Vertex Cover on trees. Prove leaf-parent exchange optimality. Extend to Dominating Set on trees.",
                "hints": "A leaf covers 1 edge; its parent covers that edge plus incident edges to siblings and grandparent.",
                "rubric": ["Post-order traversal order specified", "Leaf-parent exchange argument for Vertex Cover proved", "Greedy Dominating Set parent selection formulated", "O(n) linear runtime on trees proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Belady's Farthest-in-Future Offline Caching Invariant Exchange Proof",
                "synopsis": "Define reduced schedules. Prove by induction on request step i that an optimal reduced schedule S* makes identical caching decisions to FF.",
                "hints": "Maintain the invariant that S' holds f while S holds e until first access to either e or f.",
                "rubric": ["Reduced schedule definition formalized", "Inductive hypothesis on first i steps formulated", "Exchange case analysis between evicted page e and optimal page f detailed", "Miss count non-increase proved"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Unit-Length Job Scheduling with Deadlines and Matroid Independence",
                "synopsis": "Prove that schedulable unit-job subsets form a Matroid. Formulate the O(n log n) greedy algorithm using Disjoint Set Union (Union-Find) for slot reservation.",
                "hints": "Subset A is independent iff for all t, |{j in A: d_j <= t}| <= t. DSU find(t) finds latest free slot <= t.",
                "rubric": ["Hereditary and Augmentation Matroid axioms formally verified", "DSU slot allocation structure detailed", "O(n alpha(n)) slot reservation runtime derived", "Overall O(n log n) sorting bottleneck proved"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Greedy Set Cover H_n = ln n + 1 Bound and Tight Harmonic Lower Bound",
                "synopsis": "Prove that if r elements remain, a set covers >= r / k* elements. Prove that greedy selects <= k* * H_n sets. Construct a tight worst-case instance.",
                "hints": "Pigeonhole on OPT's k* sets. Assign cost 1 / |S cap R| to each newly covered element.",
                "rubric": ["Pigeonhole coverage fraction r / k* proved", "Harmonic cost accounting c_e defined and bounded", "Telescoping sum yielding ALG <= k* * H_n proved", "Tight worst-case family achieving Theta(log n) vs OPT=2 constructed"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Proof of Edmonds' Matroid Greedy Theorem (Rado-Edmonds-Jolley)",
                "synopsis": "State the three Matroid axioms. Prove that greedy finds maximum-weight independent set for all non-negative weights iff the system is a Matroid.",
                "hints": "Express w(A) as sum (w(e_i) - w(e_{i+1})) |A cap E_i|. For converse, use epsilon-adversary weights.",
                "rubric": ["Three Matroid axioms formally stated", "Telescoping summation identity proved", "Matroid implies greedy optimality proved", "Converse proved via adversary weight perturbation"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Online Interval Scheduling with Preemption and Competitive Ratio Lower Bound of 4",
                "synopsis": "Show that deterministic online interval scheduling without preemption has competitive ratio infinity. Prove that with preemption, ratio >= 4 holds on weighted intervals.",
                "hints": "For (1), adversary drops N tiny intervals inside accepted big interval. For (2), geometric cascade of intervals forces ratio 4.",
                "rubric": ["Infinite competitive ratio adversary without preemption constructed", "Preemptive adversary model formalized", "Geometric interval cascade construction detailed", "Lower bound c >= 4 rigorously derived"]
            }
        ]
    },
    "01.03-backtracking.md": {
        "title": "Backtracking & Branch-and-Bound",
        "module_id": "01.03",
        "folder": "backtracking",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Complete State-Space Tree Trace of 4-Queens",
                "synopsis": "Draw the complete state-space tree explored by backtracking when searching for all solutions to 4-Queens. Indicate pruned nodes and list the 2 solutions.",
                "hints": "Column order 0, 1, 2, 3. Prune on column, main diagonal (r - c), or anti-diagonal (r + c).",
                "rubric": ["Complete tree drawn with all recursive calls", "Every node categorized as explored, solution, or pruned", "Pruning conflict reason recorded for each dead end", "Both solutions (1, 3, 0, 2) and (2, 0, 3, 1) identified"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Baseline Implementation: Subset Sum with Dual Pruning",
                "synopsis": "Given A = [14, 11, 8, 5, 2] and target T = 21, trace the search tree using overcapacity and suffix-sum sufficiency pruning. Implement in pure Python.",
                "hints": "Prune if curr_sum + A[i] > T. Prune if curr_sum + suffix[i] < T.",
                "rubric": ["Suffix sum table correctly precomputed", "Search tree trace with both pruning conditions documented", "Strict Choose-Explore-Unchoose state restoration demonstrated", "Python implementation tested in sandbox"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Graph 3-Coloring on Cycles and Planar Graphs",
                "synopsis": "Trace 3-coloring on a 5-cycle C_5 with symmetry breaking (color 0 = 1). Trace conflict pruning and discover the first valid coloring.",
                "hints": "Fixing vertex 0 = 1 eliminates 3-fold color permutation symmetry.",
                "rubric": ["Symmetry-breaking anchor color(0) = 1 applied", "Search tree branch decisions traced for vertices 1..4", "Neighbor conflict pruning events documented", "First valid 3-coloring correctly stated"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Knight's Tour and Warnsdorff's Heuristic (MRV for Grid Paths)",
                "synopsis": "Explain why Warnsdorff's heuristic for the Knight's Tour is an instance of Minimum Remaining Values (MRV). Implement backtrack search solving 8x8 in milliseconds.",
                "hints": "Moving to squares with minimum unvisited neighbors prevents leaving isolated dead-end squares.",
                "rubric": ["Warnsdorff heuristic fail-first connection proved", "Outgoing move degree tie-breaking analyzed", "Backtrack search implemented with visited bitboard/grid", "Execution on 8x8 board validated"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Boggle / 2D Word Search with Trie-Pruned Backtracking",
                "synopsis": "Formulate Choose-Explore-Unchoose for 2D grid word search. Explain how Trie prefix pruning eliminates dead branches and contrast asymptotic complexities.",
                "hints": "If current prefix is not in the Trie, prune all 8 neighbor branches immediately.",
                "rubric": ["Choose-Explore-Unchoose state restoration formulated", "Visited grid cell invariant proved (no cell reused in same word)", "Trie prefix pruning termination condition formalized", "Complexity contrast with/without Trie derived"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Sum of Subsets with Arbitrary Integers (Negative Numbers)",
                "synopsis": "Explain why standard overcapacity pruning fails with negative numbers. Derive sound bounding conditions using positive suffix sums P_k and negative suffix sums N_k.",
                "hints": "Maximum possible sum achievable from step k is curr_sum + P_k; minimum is curr_sum + N_k.",
                "rubric": ["Failure of monotonic overcapacity bound explained", "Positive suffix sum P_k and negative suffix sum N_k defined", "Sound bounding interval [curr_sum + N_k, curr_sum + P_k] derived", "Pruning conditions for target T verified"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Maximum Independent Set via Degree-Guided Binary Branching",
                "synopsis": "Formulate binary branching for MIS: Branch 1 excludes v (removes v), Branch 2 includes v (removes {v} union N(v)). Prove branching on max degree minimizes tree size.",
                "hints": "If deg(v) = d, Branch 2 removes 1 + d vertices in a single step.",
                "rubric": ["Binary branching recurrence formulated", "Vertex removal invariant for Branch 2 verified", "Search tree size comparison across degrees proved", "Maximum-degree branching speedup justified"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "0/1 Knapsack Branch-and-Bound with Continuous LP Relaxation Upper Bound",
                "synopsis": "Given 5 items and capacity C = 10, trace Branch-and-Bound computing fractional knapsack LP upper bounds at internal nodes. Identify the exact incumbent pruning step.",
                "hints": "Sort items by density descending: item 3 (50.5), item 1 (20), item 4 (19), item 2 (15.9), item 5 (10).",
                "rubric": ["Items sorted by density descending", "Fractional knapsack LP upper bound calculated at each node", "Incumbent updates tracked step-by-step", "Pruning condition UB <= incumbent demonstrated"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Symmetric TSP Branch-and-Bound with Held-Karp 1-Tree Lower Bound",
                "synopsis": "Define a 1-Tree relative to vertex v_1. Prove that every TSP tour is a 1-tree, proving admissibility of the Minimum 1-Tree lower bound. State computation runtime.",
                "hints": "Removing v_1 from a TSP tour leaves a spanning path (which is a tree) on V \\\\ {v_1}.",
                "rubric": ["1-Tree definition formally stated", "Proof that any tour is a 1-tree completed", "Admissibility of Minimum 1-Tree lower bound proved", "MST computation on V \\\\ {v_1} runtime O(m log n) verified"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Symmetry Breaking in N-Queens (Eliminating D_4 Isomorphisms)",
                "synopsis": "Prove that every N-queens solution has an orbit of size 1, 2, 4, or 8 under D_4. Show that restricting x_0 <= floor((N-1)/2) halves search space without losing equivalence classes.",
                "hints": "Vertical reflection maps column c to N - 1 - c. If x_0 < N - 1 - x_0, no reflection duplicate can appear.",
                "rubric": ["Dihedral group D_4 orbit size partition proved", "First queen column restriction x_0 <= floor((N-1)/2) justified", "Odd N center column reflection symmetry breaking detailed", "Completeness of symmetry-broken search proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Knuth's Algorithm X Trace for Exact Cover",
                "synopsis": "Formulate a 6x7 binary matrix for universe {1..7} and 6 subsets. Trace Algorithm X using MRV column selection and row covering/uncovering to find the unique exact cover.",
                "hints": "Column 1 is covered by A and B. Branch A eliminates conflicting rows B, C, E, F leading to dead end; branch B finds solution.",
                "rubric": ["6x7 binary exact cover matrix constructed", "MRV column selection choices documented", "Row/column cover and backtrack un-cover operations traced", "Unique exact cover identified"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Exact Cover Matrix Formulation for 9x9 Sudoku (729x324)",
                "synopsis": "Map 9x9 Sudoku into an Exact Cover matrix. Prove why there are 729 rows, 324 constraint columns in 4 categories of 81, and exactly four 1s per row.",
                "hints": "4 constraint categories: Cell, Row-Digit, Col-Digit, Box-Digit. Each has 9x9 = 81 columns.",
                "rubric": ["729 candidate rows (9x9x9) justified", "324 constraint columns partitioned into 4 categories of 81", "Exactly four 1s per row verified", "Equivalence between Sudoku solutions and exact covers proved"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Chromatic Number Lower Bound and Maximum Clique Pruning in Graph Coloring",
                "synopsis": "Prove chi(G) >= omega(G). Explain how finding a large clique in preprocessing fixes colors for omega vertices and prunes branch-and-bound search.",
                "hints": "All vertices in a clique of size k are mutually adjacent, requiring >= k distinct colors.",
                "rubric": ["Lower bound chi(G) >= omega(G) proved", "Symmetry-breaking color fixing on clique vertices detailed", "Intermediate node lower-bound pruning condition specified", "Integration into graph coloring branch-and-bound formalized"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Fixed-Parameter Tractable (FPT) Vertex Cover in O(2^k * n) via Bounded Search Trees",
                "synopsis": "Given (G, k), pick edge (u, v) and branch: (G \\\\ {u}, k-1) or (G \\\\ {v}, k-1). Prove correctness, recursion depth <= k, and total runtime O(2^k * (n+m)).",
                "hints": "Any vertex cover must include at least one endpoint of every edge. Depth is bounded by k.",
                "rubric": ["Edge endpoint branching correctness proved", "Binary recursion tree depth <= k verified", "Node count bounded by 2^{k+1} - 1", "Total FPT runtime O(2^k * (n+m)) proved"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Soundness and Completeness of Branch-and-Bound under General Lower Bounding Functions",
                "synopsis": "Let h be an admissible bounding function on subsets with singleton exactness. Prove that Branch-and-Bound terminates in finite steps, is sound, and is complete.",
                "hints": "If optimal solution x* were pruned, its ancestor set A had h(A) >= f_incumbent, contradicting h(A) <= f(x*) < f_incumbent.",
                "rubric": ["Admissibility and singleton exactness formally defined", "Finite termination on finite solution spaces proved", "Soundness proved by contradiction", "Completeness proved by contradiction"]
            }
        ]
    },
    "01.04-dynamic-programming.md": {
        "title": "Dynamic Programming",
        "module_id": "01.04",
        "folder": "dynamic-programming",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Manual Trace of 0/1 Knapsack Table and Item Reconstruction",
                "synopsis": "Given capacity W = 7 and 4 items, draw and fill the (4+1) x (7+1) table DP[i][w]. Trace back-pointers to reconstruct the selected items.",
                "hints": "DP[i][w] = max(DP[i-1][w], DP[i-1][w - w_i] + v_i) if w >= w_i.",
                "rubric": ["Complete 5x8 DP table filled without arithmetic errors", "Recurrence transition verified for each cell", "Back-pointer reconstruction path from DP[4][7] to DP[0][0] documented", "Total weight and value of reconstructed set validated"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Baseline Implementation: Levenshtein Edit Distance with 2-Row Memory Compression",
                "synopsis": "Compute edit distance between 'SATURDAY' and 'SUNDAY'. State the 2D recurrence and provide an implementation using only two rolling rows of size O(min(m, n)).",
                "hints": "Row i depends strictly on row i-1. Use prev and curr buffers.",
                "rubric": ["2D Levenshtein recurrence formally stated", "Edit cost table for 'SATURDAY' to 'SUNDAY' computed", "Two-row rolling buffer invariant proved", "Python implementation tested in sandbox"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Matrix Chain Multiplication (O(n^3) Interval DP)",
                "synopsis": "Given dimensions <10, 20, 5, 15, 30>, fill the 4x4 cost matrix M[i][j] and split matrix S[i][j] by chain length l = 2, 3, 4. Reconstruct optimal parenthesization.",
                "hints": "For l=2: M[1][2]=1000, M[2][3]=1500, M[3][4]=2250.",
                "rubric": ["Cost matrix M[i][j] correctly filled for all subchain lengths", "Split matrix S[i][j] recorded for all pairs", "Minimum scalar multiplications identified", "Optimal parenthesization reconstructed using S"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "The Coin Change Family: Minimum Coins vs. Total Ways",
                "synopsis": "Given coins {1, 2, 5} and target V = 11: formulate minimum coins recurrence M[v] and order-independent combinations recurrence W[v]. Explain outer loop order.",
                "hints": "Iterating over coins in the outer loop counts combinations; iterating over amounts counts permutations.",
                "rubric": ["Minimum coins recurrence M[v] formulated and traced", "Total ways recurrence W[v] formulated", "Combinations vs. permutations loop order distinction proved", "Boundary base cases M[0]=0, W[0]=1 verified"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Kadane's Algorithm as 1D Dynamic Programming",
                "synopsis": "Define state M[i] as maximum sum subarray ending strictly at index i. Write recurrence and show how to compute global max in O(n) time and O(1) space.",
                "hints": "M[i] = max(A[i], M[i-1] + A[i]).",
                "rubric": ["Strict ending-at-i state definition formulated", "Bellman recurrence M[i] justified", "Optimal substructure proved", "O(n) time and O(1) space optimization proved"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Weighted Interval Scheduling in O(n log n) via Binary Search",
                "synopsis": "Sort intervals by finish time. Define predecessor p(i). Formulate Bellman equation for OPT[i]. Explain how binary search computes p(i) in O(n log n) total time.",
                "hints": "OPT[i] = max(OPT[i-1], v_i + OPT[p(i)]). Binary search for latest finish time <= start time s_i.",
                "rubric": ["Finish time sorting and predecessor p(i) definition formulated", "Bellman recurrence for OPT[i] proved", "Binary search O(log n) predecessor lookup detailed", "Overall O(n log n) time complexity established"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "House Robber on Linear and Circular Topologies",
                "synopsis": "Formulate O(n) time O(1) space DP for House Robber on a path. Show how to solve the circular street variant using two calls to the linear solver.",
                "hints": "Circular: either house 0 is not robbed (path 1..n-1) or house 0 is robbed (path 2..n-2).",
                "rubric": ["Linear path recurrence and O(1) space optimization proved", "Circular street problem decomposition proved", "Mutual exclusivity and exhaustiveness of cases verified", "Edge cases n <= 3 handled"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Formal Proof of the Knapsack 1D Reverse Loop Invariant",
                "synopsis": "Prove by induction that iterating cap from W down to w_i in 1D knapsack preserves the 0/1 constraint. Prove that forward iteration solves Unbounded Knapsack.",
                "hints": "Moving backwards reads only values updated for item i-1. Moving forwards allows repeated item reuse.",
                "rubric": ["Inductive proof for reverse loop invariant completed", "Absence of item duplication under backwards traversal proved", "Unbounded knapsack equivalence under forward traversal proved", "Memory footprint reduction from O(nW) to O(W) justified"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Optimal String / Rod Cutting with Variable Fragment Costs",
                "synopsis": "A string of length L must be cut at given positions c_1 < .. < c_m with cost equal to fragment length. Formulate interval DP Cost[i][j] and analyze complexity.",
                "hints": "Cost[i][j] = (c_j - c_i) + min_{i < k < j} (Cost[i][k] + Cost[k][j]).",
                "rubric": ["Boundary sentinels c_0 = 0 and c_{m+1} = L defined", "Interval DP recurrence Cost[i][j] formally derived", "Optimal substructure proved", "Time O(m^3) and space O(m^2) derived"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Optimal Binary Search Trees (OBST) and Knuth's Monotonicity Optimization",
                "synopsis": "Formulate the O(n^3) interval DP for OBST. Prove Knuth's Monotonicity Optimization r[i, j-1] <= r[i, j] <= r[i+1, j] reducing total time to O(n^2).",
                "hints": "Root cost adds sum of probabilities of all keys and dummies in the subchain.",
                "rubric": ["OBST expected search cost formula derived", "Subproblem e[i, j] recurrence formulated", "Knuth's quadrangle inequality stated and proved", "Telescoping split search argument reducing runtime to O(n^2) proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Minimax Coin Game from Both Ends",
                "synopsis": "Given an even array of coins, players alternately pick either end. Formulate the minimax DP V[i][j]. Prove the first player can always collect >= second player.",
                "hints": "Opponent leaves you min(V[i+2][j], V[i+1][j-1]) or min(V[i+1][j-1], V[i][j-2]). Consider odd vs even indexed sums.",
                "rubric": ["Minimax recurrence V[i][j] formulated", "Minimization over opponent's responses justified", "Parity strategy (odd vs even indices sum) proved", "First-player >= second-player guarantee established"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Maximum Weight Independent Set on Trees (Tree DP in Theta(n))",
                "synopsis": "Define IN[u] and OUT[u] for weighted tree independent set. Write child transitions and prove that post-order evaluation solves the problem in Theta(|V|) time.",
                "hints": "IN[u] = w(u) + sum OUT[v]. OUT[u] = sum max(IN[v], OUT[v]).",
                "rubric": ["IN[u] and OUT[u] state definitions formalized", "Recurrence relations expressing parent through children derived", "Post-order bottom-up topological evaluation proved", "Theta(|V|) linear runtime established"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Bitmask DP: Minimum Weight Bipartite Matching vs. Held-Karp TSP",
                "synopsis": "Define state DP[mask] for bipartite assignment in O(n 2^n). Contrast with Held-Karp TSP: explain why TSP requires terminal vertex state DP[mask][v] in O(n^2 2^n).",
                "hints": "In matching, worker k's cost is independent of previous pairings. In TSP, edge cost depends on the current city.",
                "rubric": ["Bipartite matching bitmask DP transition formulated", "Held-Karp TSP state DP[mask][v] recurrence formulated", "Necessity of terminal vertex dimension in TSP proved", "Complexity comparison O(n 2^n) vs O(n^2 2^n) established"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Flagship Research Analysis: Lower Bounds and Pruning in Stratified Digraphs",
                "synopsis": "Reconstruct adversarial Omega(n^2) lower bound on an n-stratum triangular pyramid. Prove why negative weights collapse monotonicity and dominance pruning. Prove 2-phase sweep exactness.",
                "hints": "Adversary conceals a tiny weight in unqueried cells. Negative weights create negative cycles.",
                "rubric": ["Adversarial query lower bound Omega(n^2) reconstructed", "Negative-weight failure counterexample pyramids constructed", "Collapse of horizontal monotonicity proved", "Two-phase sweep cycle-free exactness proved"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Fine-Grained Complexity: Why O(n^{2-epsilon}) Edit Distance Refutes SETH",
                "synopsis": "State SETH. Explain the Backurs-Indyk reduction partitioning k-SAT into two sets of N/2 variables to form strings of length 2^{N/2}. Conclude conditional optimality of O(mn) DP.",
                "hints": "An O(n^{2-epsilon}) edit distance algorithm would solve k-SAT in (2^{N/2})^{2-epsilon} = (2-delta)^N time.",
                "rubric": ["Strong Exponential Time Hypothesis (SETH) stated", "Backurs-Indyk variable partitioning and gadget construction explained", "Conditional lower bound derivation completed", "Barrier against worst-case sub-quadratic algorithms proved"]
            }
        ]
    },
    "01.05-linear-programming.md": {
        "title": "Linear Programming",
        "module_id": "01.05",
        "folder": "linear-programming",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Graphical 2D Linear Program Solution, Polytope Geometry, and Vertices",
                "synopsis": "Graph the 2D feasible region for a given LP. List extreme point vertices, compute objective z at each, and draw normal gradient vector grad(z).",
                "hints": "Find intersection points of constraints: (0, 0), (0, 6), (7, 0), etc.",
                "rubric": ["All extreme point vertices correctly computed", "Objective value evaluated at each vertex", "Optimal vertex identified", "Feasible polygon and objective gradient contour drawn"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Baseline Implementation: Simplex Tableau Pivot and Canonical Form Conversion",
                "synopsis": "Convert general LP to equational slack form. Set up Simplex tableau, perform first pivot by hand (entering variable, theta ratio test), and implement pivot in Python.",
                "hints": "Split unrestricted variable x_3 = x_3^+ - x_3^-. Entering variable has most negative reduced cost.",
                "rubric": ["Equational slack form conversion verified", "Initial Simplex tableau constructed", "Pivot column (entering) and pivot row (ratio test) identified", "Python in-place pivot function tested in sandbox"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Dual Linear Program Formulation with Mixed Constraints",
                "synopsis": "Formulate the exact Dual LP for a primal maximization problem with <=, >=, and = constraints, and unrestricted variables.",
                "hints": "<= constraint yields dual y >= 0; >= yields y <= 0; = yields unrestricted y.",
                "rubric": ["Dual objective function correctly formulated", "Dual constraints correctly constructed from primal columns", "Dual variable sign restrictions verified", "Dimension correspondence verified"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Weak Duality Verification and Duality Gap Calculation",
                "synopsis": "Write the Dual LP. Verify primal feasibility of (1, 2) and dual feasibility of (1, 1). Verify Weak Duality c^T x <= b^T y and compute duality gap.",
                "hints": "Primal z(1, 2) = 2(1) + 3(2) = 8. Dual w(1, 1) = 8(1) + 7(1) = 15. Gap is 7.",
                "rubric": ["Dual LP correctly derived", "Primal feasibility verified", "Dual feasibility verified", "Weak Duality inequality checked and duality gap computed"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Complementary Slackness Optimality Verification",
                "synopsis": "Check if candidate x* = (0, 4/3, 0, 0) is optimal using Complementary Slackness. Formulate dual equation system and check dual feasibility.",
                "hints": "x_2* > 0 implies 2nd dual constraint is tight. Primal constraint 2 has slack, so y_2* = 0.",
                "rubric": ["Primal feasibility of x* checked", "Tight vs slack primal constraints identified", "Dual variables y* solved via complementary slackness", "Dual feasibility of y* verified and optimality concluded"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Stigler's 1945 Diet Problem and Shadow Prices",
                "synopsis": "Formulate primal diet LP and its Dual LP. Provide economic interpretation of dual variables y_i as nutrient shadow prices.",
                "hints": "Dual constraints state pill vendor cannot charge more for the nutrient bundle in food j than the cost of food j.",
                "rubric": ["Primal food cost minimization LP formulated", "Dual nutrient valuation LP formulated", "Economic shadow price interpretation explained", "Pill vendor price ceiling bound proved"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Multi-Period Production Planning with Inventory Dynamics",
                "synopsis": "Formulate multi-period production planning with regular/overtime production, inventory holding costs, and storage limits. Prove flow conservation.",
                "hints": "Inventory balance: I_t = I_{t-1} + x_t + y_t - d_t.",
                "rubric": ["Decision variables for production and inventory defined", "Inventory conservation balance constraints proved", "Capacity and warehouse limits formulated", "Linear objective function verified"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Phase 1 Simplex Execution on Infeasible and Non-Trivial LPs",
                "synopsis": "Formulate Phase 1 auxiliary problem with artificial variable a_1 for an LP where origin is infeasible. Trace Phase 1 to drive a_1 = 0. State general infeasibility certificate.",
                "hints": "Constraint x_1 + x_2 >= 4 becomes x_1 + x_2 - s_1 + a_1 = 4. Minimize a_1.",
                "rubric": ["Origin infeasibility demonstrated", "Phase 1 auxiliary problem formulated", "Phase 1 pivots driving a_1 to 0 traced", "Mathematical certificate of infeasibility (w* > 0) stated"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Beale's Degenerate Cycling Example and Bland's Anti-Cycling Rule",
                "synopsis": "Trace how degeneracy causes Simplex to cycle endlessly under Dantzig's rule on Beale's LP. Prove that Bland's Smallest-Index Rule guarantees finite termination.",
                "hints": "Bland's rule chooses candidate entering/leaving variables by minimum index, breaking ratio ties deterministically.",
                "rubric": ["Degeneracy at origin identified", "6-basis cycling loop under Dantzig rule explained", "Bland's Smallest-Index Rule applied", "Finite termination at optimal z*=1 proved"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Chebyshev Center of a Polyhedron",
                "synopsis": "Prove that Euclidean ball B(x_c, r) is contained in polyhedron P iff a_i^T x_c + r ||a_i||_2 <= b_i for all i. Formulate Chebyshev center optimization as an LP.",
                "hints": "The point in the ball maximizing a_i^T x is x_c + r * (a_i / ||a_i||_2).",
                "rubric": ["Support hyperplane inner product identity proved", "Chebyshev center LP in variables (x_c, r) formulated", "Linearity of constraints and objective verified", "Polyhedron boundedness requirement analyzed"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Max-Flow Min-Cut Theorem via Strong LP Duality",
                "synopsis": "Write Max-Flow as a primal LP. Derive Dual LP with node potentials p_v and edge potentials d_e. Prove extreme points have p_v, d_e in {0, 1} and deduce Max-Flow Min-Cut.",
                "hints": "Dual constraints: d_{uv} + p_u - p_v >= 0 with p_s = 1, p_t = 0. Minimize sum u_e d_e.",
                "rubric": ["Primal flow LP formulated", "Dual node/edge potential LP derived", "Integrality of dual extreme points proved", "Max-Flow Min-Cut Theorem concluded via Strong Duality"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Shortest Paths LP Duality and Bellman-Ford Node Potentials",
                "synopsis": "Formulate shortest path as a 1-unit min-cost flow LP. Derive dual LP with node potentials d_v. Show that Bellman-Ford relaxations eliminate dual constraint violations.",
                "hints": "Dual LP: max d_t - d_s s.t. d_v - d_u <= w_{uv}. Relaxation repairs d_v <= d_u + w_{uv}.",
                "rubric": ["Primal unit flow LP formulated", "Dual node distance potential LP derived", "Dual constraint triangle inequality interpretation proved", "Bellman-Ford relaxation as dual violation repair proved"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Total Unimodularity (TUM) of Bipartite Incidence Matrices",
                "synopsis": "Define TUM. Prove by induction on submatrix size that every square submatrix of a bipartite vertex-edge incidence matrix has determinant in {0, 1, -1}. Deduce integrality of polyhedra.",
                "hints": "Every column has at most two 1s (one in L, one in R). If all columns have two 1s, rows sum to equal vectors -> det = 0.",
                "rubric": ["Totally Unimodular matrix definition stated", "Base case and inductive determinant expansion completed", "Column sum linear dependence argument proved", "Hoffman-Kruskal integer extreme point theorem applied"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Complete Proof of Farkas' Lemma via the Separating Hyperplane Theorem",
                "synopsis": "Prove that either Ax = b, x >= 0 has a solution, OR A^T y >= 0, b^T y < 0 has a solution, but never both. Use the Strict Separating Hyperplane Theorem on convex cone K.",
                "hints": "If both held, 0 > b^T y = (Ax)^T y = x^T (A^T y) >= 0, contradiction.",
                "rubric": ["Mutual exclusivity proved via inner products", "Closedness and convexity of cone K = {Ax: x >= 0} proved", "Strict Separating Hyperplane Theorem applied for b not in K", "Construction of separating vector y completed"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "The Klee-Minty Cube: Proof of Exponential Theta(2^n) Pivots",
                "synopsis": "Analyze the Klee-Minty perturbed hypercube. Prove that Dantzig's Simplex rule visits all 2^n vertices along a Hamiltonian path. Discuss Spielman-Teng Smoothed Analysis.",
                "hints": "The transformation tilts hypercube faces so edges visit vertices in Gray code order with strictly increasing objective.",
                "rubric": ["Perturbed hypercube geometry and 2^n vertices analyzed", "Strict objective increase along Gray code vertex path proved", "Omega(2^n) lower bound for Dantzig pivot rule proved", "Spielman-Teng Smoothed Analysis polynomiality explained"]
            }
        ]
    },
    "01.06-network-flows.md": {
        "title": "Network Flows",
        "module_id": "01.06",
        "folder": "network-flows",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Residual Network Construction and Min-Cut Extraction",
                "synopsis": "Given a 6-vertex flow network with an initial flow, draw the residual network G_f. Find an augmenting path using BFS, augment flow, compute max flow, and extract min-cut.",
                "hints": "Forward residual cap is c(e) - f(e); backward residual cap is f(e). Min-cut S is reachable set from s in G_{f*}.",
                "rubric": ["Initial residual network G_f correctly drawn with forward and backward capacities", "BFS augmenting path and bottleneck capacity correctly identified", "Max flow value correctly computed", "Min-cut source set S extracted and capacity verified to match max flow"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Bounded-Degree Bipartite Allocation and Sensitivity Updates",
                "synopsis": "Formulate doctor-clinic matching as a max flow problem. Show how to update maximum flow in O(V + E) time when a single edge capacity increases or decreases by 1.",
                "hints": "If capacity increases, search for single augmenting path via BFS. If saturated edge capacity decreases, push 1 unit back.",
                "rubric": ["Flow network formulation with vertex capacities verified", "Integrality of flow schedule proved", "+1 sensitivity update in O(V + E) proved", "-1 sensitivity update in O(V + E) proved"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Edge-Disjoint Paths in Directed Graphs and Menger's Theorem",
                "synopsis": "Compute max edge-disjoint s-t paths using unit capacities. Prove Menger's Theorem (Edge Version) via max-flow min-cut. Give path extraction algorithm.",
                "hints": "Assign capacity 1 to every edge. Use flow decomposition to extract unit paths.",
                "rubric": ["Unit capacity flow network formulated", "Flow decomposition path extraction detailed", "Menger's Edge Theorem proved via Max-Flow Min-Cut", "Runtime complexity justified"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Vertex-Disjoint Paths via Vertex Splitting",
                "synopsis": "Describe vertex-splitting v -> (v_in, v_out) with capacity 1. Prove max flow equals max internally vertex-disjoint paths. Prove Menger's Theorem (Vertex Version).",
                "hints": "Setting c(v_in, v_out) = 1 enforces at most 1 unit passes through vertex v.",
                "rubric": ["Vertex-splitting transformation specified", "Capacities on internal and original arcs verified", "Equivalence between flow and vertex-disjoint paths proved", "Menger's Vertex Theorem proved via min-cut on split network"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Multi-Source Multi-Sink Supply-Demand Feasibility",
                "synopsis": "Construct single-source single-sink network with super-source and super-sink. Prove feasibility iff max flow equals total demand D. Prove generalized cut condition.",
                "hints": "Super-source connects to sources with cap s(u); sinks connect to super-sink with cap d(v).",
                "rubric": ["Super-source and super-sink network N* constructed", "Max flow = D feasibility equivalence proved", "Generalized cut condition c(A, V \\ A) >= net_demand(A) derived", "Necessity and sufficiency of cut condition proved"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Pathological Ford-Fulkerson: Exponential Augmentations and Irrational Divergence",
                "synopsis": "Trace Ford-Fulkerson taking 2M augmentations on a 4-vertex network. Describe Zwick's network with golden ratio capacities diverging to suboptimal flow. Explain Edmonds-Karp immunity.",
                "hints": "Alternating augmentations use backward arc (v, u) with capacity 1. BFS shortest path property prevents cycling.",
                "rubric": ["2M augmentation alternating trace on 4-vertex network documented", "Zwick golden ratio irrational network described", "Convergence to suboptimal value < 4 proved", "Edmonds-Karp and Dinic immunity rigorously explained"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Municipal Committee Selection with Demographic Quotas",
                "synopsis": "Model committee selection with party, district, and expertise quotas as a flow network with lower/upper bounds. Detail all vertex layers and capacity bounds.",
                "hints": "Layered network: Source -> Parties -> Applicants -> Districts -> Expertise -> Sink.",
                "rubric": ["Multi-layer network architecture detailed", "Applicant capacity 1 node-splitting verified", "Lower and upper capacity bounds on constraint layers defined", "Committee extraction from integral flow proved"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Circulations with Demands and Lower Bounds (Hoffman's Condition)",
                "synopsis": "Transform circulation with lower bounds l(e) <= f(e) <= c(e) into standard max flow using offset flow. Prove Hoffman's Circulation Theorem via min-cut.",
                "hints": "Define f'(e) = f(e) - l(e). Circulation feasible iff max flow saturates all source edges.",
                "rubric": ["Offset flow f_0(e) = l(e) and demand offset d'(v) derived", "Single-source single-sink transformed network N* constructed", "Hoffman's Circulation Theorem proved via min-cut", "Application to airline fleet scheduling outlined"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Constructive Proof of Konig's Theorem and Exact Bipartite Vertex Cover",
                "synopsis": "Let (S, T) be a min-cut in unit bipartite matching network. Prove c(S, T) = |L_T| + |R_S| and that L_T union R_S is a min vertex cover. Deduce Konig's Theorem.",
                "hints": "No edge can go from L_S to R_T with capacity infinity, so L_T union R_S covers all edges.",
                "rubric": ["Cut capacity formula c(S, T) = |L_T| + |R_S| proved", "Proof that L_T union R_S is a valid vertex cover completed", "Konig's Duality Theorem (|M*| = |VC*|) deduced", "Extension to weighted bipartite vertex cover detailed"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Project Selection (Maximum Weight Closure) via Min-Cut Duality",
                "synopsis": "Construct flow network for Project Selection with profit p_i and dependencies. Prove that A = S \\ {s} is a closure and c(S, T) = sum p^+ - sum_{i in A} p_i.",
                "hints": "Infinite capacity on dependency arcs prevents cuts from violating closure requirements.",
                "rubric": ["Project selection flow network constructed", "Proof that finite-capacity cut defines a valid closure completed", "Cut capacity algebraic identity derived", "Min-cut equivalence to maximum profit closure proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Baseball Elimination and Certificate of Elimination",
                "synopsis": "Construct max-flow network to test if team z is eliminated. Prove z is not eliminated iff max flow saturates game edges. Extract min-cut certificate of elimination R.",
                "hints": "If |f*| < sum g_ij, min-cut set R contains teams whose internal remaining games force one to exceed z's max possible wins.",
                "rubric": ["Baseball elimination network N_z constructed", "Elimination condition proved via max flow saturation", "Certificate of elimination R extracted from min-cut", "Pigeonhole average win contradiction proved for teams in R"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Minimum Path Cover in a DAG and Dilworth's Theorem",
                "synopsis": "Transform DAG path cover into bipartite matching on split vertices. Prove min path cover equals |V| - |M*|. Deduce Dilworth's Chain/Antichain Theorem.",
                "hints": "Each matched edge (u_out, v_in) concatenates two paths into one, reducing path count by 1.",
                "rubric": ["Split bipartite graph H constructed from DAG", "Bijection between matching of size k and path cover of size |V| - k proved", "Minimum path cover formula established", "Dilworth's Theorem proved via Konig's theorem on transitive closure"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Minimum-Cost Flow Duality, Johnson Potentials, and Negative-Cycle Canceling",
                "synopsis": "Prove Klein's Cycle Canceling Theorem. Define reduced costs c_p(e). Prove complementary slackness for min-cost flow. Detail Successive Shortest Path algorithm.",
                "hints": "Augmenting flow along a negative cycle in G_f preserves conservation while strictly decreasing cost.",
                "rubric": ["Klein's Cycle Canceling Theorem proved", "Cycle cost invariance under potential transformation proved", "Complementary slackness condition for min-cost flow proved", "Successive Shortest Path using Dijkstra with reduced costs analyzed"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Dynamic Flows Over Time: Time-Expanded Networks vs. Temporally Repeated Flows",
                "synopsis": "Construct Time-Expanded Network G_T of size O(nT). Explain why it is pseudo-polynomial. Prove Ford-Fulkerson's Temporally Repeated Flow Theorem via static min-cost flow.",
                "hints": "Static path P with transit time tau(P) <= T delivers (T - tau(P)) * f(P) total flow over horizon T.",
                "rubric": ["Time-expanded network G_T constructed with holdover arcs", "Pseudo-polynomial complexity of G_T explained", "Temporally Repeated Flow Theorem stated and proved", "Strongly polynomial time reduction to static min-cost flow proved"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Maximum Density Subgraph via Parametric Min-Cut",
                "synopsis": "Transform density condition d(S) >= alpha into a parametric flow network N(alpha). Prove min-cut capacity < mn iff subgraph density > alpha. State Goldberg's binary search precision.",
                "hints": "Density difference between two subgraphs is at least 1 / (n(n-1)). Binary search needs O(log n) max-flows.",
                "rubric": ["Density inequality algebraic transformation verified", "Parametric network N(alpha) constructed", "Min-cut < mn equivalence to density > alpha proved", "Binary search precision epsilon = 1 / (n(n-1)) and O(log n) runtime proved"]
            }
        ]
    },
    "01.07-reductions-and-complexity.md": {
        "title": "Reductions and Computational Complexity",
        "module_id": "01.07",
        "folder": "reductions-and-complexity",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "2-SAT Implication Graph and SCC Assignment Trace",
                "synopsis": "Construct the 8-vertex implication graph for a 6-clause 2-CNF formula. Identify SCCs, check satisfiability, and extract truth assignment via topological condensation order.",
                "hints": "Clause (a or b) yields ~a -> b and ~b -> a. If x_i and ~x_i are in the same SCC, formula is unsatisfiable.",
                "rubric": ["8-vertex directed implication graph constructed", "All Strongly Connected Components identified", "Satisfiability criterion verified (no variable in same SCC as negation)", "Valid truth assignment extracted from topological condensation order"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Polynomial-Time Certificate Verification across Diverse NP Domains",
                "synopsis": "Formally specify certificate string u, deterministic verifier V(x, u), and verification runtime for Subset Sum, Hamiltonian Cycle, and 3-Dimensional Matching.",
                "hints": "Certificate must have polynomial bit length. Verifier must run in deterministic polynomial time.",
                "rubric": ["Subset Sum certificate and O(n) verifier specified", "Hamiltonian Cycle certificate and O(n) cycle verifier specified", "3DM certificate and O(n^2) disjointness verifier specified", "Polynomial verification runtime bounds proved for all three"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "The Direction Fallacy and Trivial Reductions",
                "synopsis": "Prove that converting (u or v) to (u or v or v) is a valid reduction from 2-SAT to 3-SAT. Explain why this does not prove 3-SAT in P or 2-SAT NP-complete. Analyze 3-SAT <=_P 2-SAT.",
                "hints": "A <=_P B means B is at least as hard as A. Reducing an easy problem to a hard problem is trivial.",
                "rubric": ["Reduction 2-SAT <=_P 3-SAT correctness proved", "Direction fallacy (P <=_P NPC does not imply P=NP) explained", "Why 2-SAT is not NP-complete explained", "Consequences of hypothetical 3-SAT <=_P 2-SAT (P=NP) stated"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Exact-3-SAT from General SAT via Clause Splitting",
                "synopsis": "Show that general SAT reduces to Exact-3-SAT by transforming clauses of length 1, 2, and k >= 4 using fresh auxiliary variables.",
                "hints": "For (l_1), use 4 clauses with aux variables y_1, y_2. For (l_1 or .. or l_k), use a chain of k-3 aux variables.",
                "rubric": ["Length 1 clause transformation with 2 auxiliary variables specified", "Length 2 clause transformation with 1 auxiliary variable specified", "Length k >= 4 clause chain splitting specified", "Satisfiability equivalence proved in both directions"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Half-Clique from Clique via Vertex Padding",
                "synopsis": "Prove Half-Clique is NP-complete by reducing from Clique. Pad instance with isolated vertices if k < n/2, or universal vertices if k > n/2.",
                "hints": "Padding with 2(n/2 - k) isolated vertices increases |V| without creating larger cliques.",
                "rubric": ["Half-Clique membership in NP proved", "Padding transformation for k < n/2 specified", "Padding transformation for k > n/2 specified", "Equivalence G in Clique iff G' in Half-Clique proved"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Dominating Set from Vertex Cover via Edge-to-Vertex Gadgets",
                "synopsis": "Prove Dominating Set is NP-complete by reducing from Vertex Cover. For each edge (u, v), add auxiliary vertex w_e connected to u and v.",
                "hints": "If w_e is not in dominating set, one of its neighbors u or v must be in the dominating set.",
                "rubric": ["Dominating Set membership in NP proved", "Edge-to-vertex gadget construction detailed", "Equivalence G in VC iff G' in DS proved", "Parameter mapping k' = k verified"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Feedback Vertex Set from Vertex Cover via Triangle Gadgets",
                "synopsis": "Prove undirected Feedback Vertex Set (FVS) is NP-complete by reducing from Vertex Cover. Replace each edge with a 3-cycle or 2-cycle.",
                "hints": "Breaking the cycle forces picking at least one of the original edge endpoints.",
                "rubric": ["FVS membership in NP proved", "Triangle / cycle gadget construction detailed", "Cycle breaking equivalence to edge covering proved", "Correctness and polynomial time reduction verified"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Set Splitting (Hypergraph 2-Coloring) from 3-SAT",
                "synopsis": "Prove Set Splitting is NP-complete by reducing from 3-SAT. Use anchor element T, variable pairs {x_i, ~x_i}, and clause sets {l_1, l_2, l_3, T}.",
                "hints": "Partition A and B act as True and False. Variable pairs prevent x_i and ~x_i having the same color.",
                "rubric": ["Set Splitting membership in NP proved", "Ground set and subset collection construction specified", "Anchor element T role analyzed", "Equivalence between satisfying assignment and valid split proved"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Directed Hamiltonian Path to Undirected Hamiltonian Path via 3-Vertex Gadgets",
                "synopsis": "Reduce Directed Ham-Path to Undirected Ham-Path using 3-vertex node gadget v_in - v_mid - v_out. Prove directed traversal is strictly preserved.",
                "hints": "Any undirected path entering v_in must exit v_out via v_mid, preventing backwards traversal.",
                "rubric": ["3-vertex node gadget v_in - v_mid - v_out specified", "Directed edge translation into undirected arcs detailed", "Traversal direction preservation proved", "Bidirectional equivalence of Hamiltonian paths proved"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Longest Simple Path on Unweighted Graphs and Subproblem Optimality Collapse",
                "synopsis": "Prove Longest Simple Path is NP-complete by reducing from Hamiltonian Path. Explain why shortest path DP (Bellman-Ford) fails for longest simple path.",
                "hints": "Set L = n - 1. In longest simple paths, subpaths are not independent because simplicity forbids reusing vertices.",
                "rubric": ["Reduction from Hamiltonian Path with L = n-1 proved", "NP-completeness of Longest Simple Path established", "Failure of optimal substructure due to simple path constraint proved", "Contrast with shortest path DAG DP analyzed"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Weak vs. Strong NP-Hardness: Subset Sum vs. 3-Partition",
                "synopsis": "Explain why O(nW) DP does not prove P=NP for Subset Sum. Prove that if Subset Sum were strongly NP-complete, P=NP. Explain 3-Partition strong hardness.",
                "hints": "Input size of W is log2(W) bits. In unary encoding 1^W, O(nW) is genuinely polynomial.",
                "rubric": ["Pseudo-polynomial vs polynomial time distinction formalized", "Binary vs unary input encoding analyzed", "Strong NP-completeness implication (P=NP) proved", "3-Partition strong hardness and absence of pseudo-polynomial DP proved"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Tautology, Minimal Unsatisfiable Subformulas, and co-NP Completeness",
                "synopsis": "Prove TAUTOLOGY is in co-NP and is co-NP-complete. Analyze consequence of a polynomial Karp reduction from TAUTOLOGY to 3-SAT.",
                "hints": "Certificate for not-tautology is a falsifying truth assignment. If TAUTOLOGY <=_P 3-SAT, NP = co-NP.",
                "rubric": ["TAUTOLOGY membership in co-NP proved via falsifying certificates", "Reduction from UNSAT proving co-NP-completeness completed", "Consequence TAUTOLOGY <=_P 3-SAT implies NP = co-NP proved", "Collapse of Polynomial Hierarchy discussed"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Ladner's Theorem and the Existence of NP-Intermediate Problems",
                "synopsis": "State Ladner's Theorem. Outline delayed diagonalization constructing a sparse SAT language. Explain why Schaefer's CSP Dichotomy does not contradict Ladner.",
                "hints": "Ladner artificially pads SAT with super-polynomial sequences of zeros. Schaefer applies only to boolean CSPs.",
                "rubric": ["Ladner's Theorem formally stated", "Delayed diagonalization padding mechanism explained", "Proof that padded language is neither in P nor NP-complete outlined", "Resolution with Schaefer's CSP Dichotomy Theorem clarified"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "The Baker-Gill-Solovay Relativization Barrier",
                "synopsis": "Define Oracle Turing Machines. State the BGS Theorem. Prove existence of oracle A with P^A = NP^A (e.g., TQBF). Explain why relativizing techniques cannot resolve P vs NP.",
                "hints": "For P^A = NP^A, choose PSPACE-complete language TQBF. For P^B != NP^B, construct diagonalized test language.",
                "rubric": ["Oracle Turing Machine formal definition stated", "Baker-Gill-Solovay Theorem stated", "Proof that P^TQBF = NP^TQBF completed", "Relativization barrier and failure of diagonalization proved"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Fine-Grained Complexity: Conditional Lower Bounds from ETH",
                "synopsis": "State ETH for 3-SAT. Use the Sparsification Lemma and 3-SAT to Independent Set reduction to prove Independent Set cannot be solved in 2^{o(N)} on N vertices.",
                "hints": "Reduction produces N = 3m vertices. Sparsification Lemma ensures m = O(n), so N = O(n).",
                "rubric": ["Exponential Time Hypothesis (ETH) formally stated", "Impagliazzo-Paturi-Zane Sparsification Lemma invoked", "Reduction from 3-SAT to Independent Set analyzed with N = O(n)", "Conditional lower bound 2^{o(N)} derived under ETH"]
            }
        ]
    },
    "01.08-approximation-algorithms.md": {
        "title": "Approximation Algorithms",
        "module_id": "01.08",
        "folder": "approximation-algorithms",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Step-by-Step Trace of Christofides Metric TSP",
                "synopsis": "Trace Christofides on 5 Euclidean points: compute MST, identify odd-degree vertices, find min-weight perfect matching, form Eulerian multigraph, and shortcut to Hamiltonian tour.",
                "hints": "Central point (1, 1) has distance sqrt(2) to corners; corners have distance 2.",
                "rubric": ["MST edges and total cost correctly computed", "Odd-degree vertices O correctly identified", "Minimum-weight perfect matching M computed", "Eulerian circuit shortcutting verified and ratio <= 1.5 proved"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Graham's List Scheduling vs. LPT Trace",
                "synopsis": "Given 3 machines and 7 jobs, compute lower bounds L_max and L_avg. Trace List Scheduling and LPT rule. Compare makespans against (2 - 1/m) and (4/3 - 1/(3m)).",
                "hints": "Sum of times is 32; average load is 10.67; max job is 7.",
                "rubric": ["Lower bounds L_max and L_avg computed", "List scheduling machine assignments and makespan traced", "LPT scheduling machine assignments and makespan traced", "Theoretical approximation ratio bounds verified"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Tight Worst-Case Example for Maximal Matching Vertex Cover",
                "synopsis": "Show that maximal matching 2-approximation produces size 2n on K_{n, n} where OPT = n. Prove that ratio 2 is tight by constructing a family with ratio >= 2 - epsilon.",
                "hints": "Every edge in a maximal matching in K_{n, n} puts both endpoints in the cover, taking 2n vertices.",
                "rubric": ["K_{n, n} matching size n and cover size 2n proved", "OPT = n verified", "Tightness construction achieving 2 - epsilon detailed", "Approximation ratio tightness proved"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Metric k-Center with Known Radius (Threshold Greedy 2-Approximation)",
                "synopsis": "Design a 2-approximation for metric k-center when radius r is known: pick uncovered vertex and remove 2r neighborhood. Use binary search over distances to find OPT.",
                "hints": "If algorithm picks > k centers, triangle inequality proves no k centers could cover them with radius r.",
                "rubric": ["Threshold greedy algorithm specified", "2r neighborhood removal invariant verified", "Proof that > k centers implies OPT > r completed", "Binary search over binom(n, 2) pairwise distances detailed"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Primal-Dual for Weighted Vertex Cover on Paths and Trees",
                "synopsis": "Trace primal-dual 2-approximation on path P_4 with vertex weights. Record dual variable increases y_e, identify tight vertices, and verify w(C) <= 2 sum y_e.",
                "hints": "Process edges in order; increase y_e until one endpoint is tight; add tight vertex to C.",
                "rubric": ["Dual variable increments y_e recorded step-by-step", "Sequence of tight vertices documented", "Dual objective sum y_e calculated", "Primal-dual guarantee w(C) <= 2 sum y_e <= 2 OPT verified"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Set Cover via Dual Fitting & Harmonic Analysis",
                "synopsis": "Prove that for any set S of size k, sum_{e in S} c_e <= H_k <= H_n where c_e is the price paid by greedy. Prove y_e = c_e / H_n is dual feasible and deduce H_n ratio.",
                "hints": "Number elements of S in reverse order of coverage: e_k, e_{k-1}, .. e_1.",
                "rubric": ["Reverse order element indexing formulated", "Inequality sum_{e in S} c_e <= H_k proved", "Dual feasibility of y_e = c_e / H_n proved", "Weak Duality implication ALG <= H_n OPT concluded"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "2-Approximation for Metric Facility Location via Primal-Dual",
                "synopsis": "Formulate ILP relaxation and dual for Metric UFL. Explain interpretation of dual variables alpha_j (budget) and beta_ij. Sketch dual ascent approximation.",
                "hints": "Constraint sum x_ij >= 1 has dual alpha_j; x_ij <= y_i has dual beta_ij.",
                "rubric": ["Primal LP relaxation formulated", "Dual LP formulated with alpha_j and beta_ij", "Economic budget interpretation explained", "Primal-dual constant-factor rounding mechanism sketched"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Complete Error Budget and Runtime Derivation of Knapsack FPTAS",
                "synopsis": "Define scaling factor theta = eps * v_max / n and scaled values v'_i = floor(v_i / theta). Prove sum v_i >= (1 - eps) OPT and derive O(n^3 / eps) runtime.",
                "hints": "theta * v'_i <= v_i <= theta * v'_i + theta. Max value is bounded by n * floor(v_max / theta) = n^2 / eps.",
                "rubric": ["Scaling factor theta and scaled values v'_i defined", "Value loss bound sum_{i in S*} (v_i - theta v'_i) <= n theta proved", "Approximation guarantee (1 - eps) OPT proved", "Dynamic programming runtime O(n^3 / eps) proved"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "PTAS for Makespan Scheduling via Dual Approximation & Discretization",
                "synopsis": "For guessed makespan T, classify jobs as large (p_j >= eps * T) or small. Round large jobs to multiples of eps^2 * T. Prove DP schedules large jobs and greedy fits small jobs in (1 + eps)T.",
                "hints": "At most 1/eps large jobs fit on one machine. Small jobs can overshoot T by at most eps * T.",
                "rubric": ["Large vs small job threshold defined", "Constant bound on distinct rounded large job sizes proved", "Dynamic program for large job configuration schedules detailed", "Small job greedy packing makespan <= (1 + eps)T proved"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "2-Approximation for Connected Vertex Cover via Spanning Trees",
                "synopsis": "Show that the set of non-leaf vertices C of any spanning tree T is a valid connected vertex cover. Prove |C| <= 2 * OPT on any graph with OPT >= 2.",
                "hints": "Leaves of T are independent set in T; all tree edges are covered by non-leaves. Connect non-leaves through tree paths.",
                "rubric": ["Proof that non-leaf vertices form a valid vertex cover completed", "Proof that induced subgraph G[C] is connected completed", "Spanning tree leaf bound related to OPT proved", "Approximation ratio 2 rigorously proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "2-Approximation for Metric TSP via MST Doubling vs. Christofides",
                "synopsis": "Prove Tree-Doubling guarantees a 2-approximation for Metric TSP. Construct a family where Tree-Doubling achieves ratio 2 - eps, while Christofides achieves 3/2.",
                "hints": "c(2T) = 2 c(T) <= 2 OPT. Shortcutting only decreases cost by triangle inequality.",
                "rubric": ["Tree doubling multigraph Eulerian tour shortcutting proved", "2-approximation bound c(Tour) <= 2 OPT proved", "Tight worst-case family (star/wheel metric) constructed", "Christofides 3/2 contrast on identical family explained"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Inapproximability of General TSP without Triangle Inequality",
                "synopsis": "Prove that if there exists a poly-time f(n)-approximation for general TSP, then P=NP. Reduce from Hamiltonian Cycle using non-edge weight W = n * f(n) + 1.",
                "hints": "A Hamiltonian graph has tour cost n. A non-Hamiltonian graph forces any tour to cost >= W > n * f(n).",
                "rubric": ["Reduction from Hamiltonian Cycle formulated", "Non-edge penalty weight W = n * f(n) + 1 defined", "Gap creation between YES (cost n) and NO (cost > n f(n)) proved", "Inapproximability of general TSP to any polynomial factor concluded"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Local Search for Metric k-Median via Test Swaps",
                "synopsis": "Analyze 1-swap local search for metric k-median. Prove polynomial swap bound with eps improvement. Construct k test swaps between local optimum S and global optimum S* to prove ratio 5.",
                "hints": "Pair each optimal facility with a unique local facility to construct k independent test swap moves.",
                "rubric": ["1-swap local search neighborhood defined", "Polynomial bound on number of eps-improving swaps proved", "Construction of k test swaps between S and S* detailed", "Approximation ratio Cost(S) <= 5 OPT derived"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Gap-Preserving Reductions and Inapproximability of Vertex Cover from PCP",
                "synopsis": "Define gap-preserving reduction. Trace reduction from 3-SAT gap instance to Vertex Cover via Independent Set. Prove existence of constant rho > 1 such that rho-approximation is NP-hard.",
                "hints": "In YES instance, min VC is 2m. In NO instance, min VC is >= 2m + eps * m.",
                "rubric": ["Gap-preserving reduction formal definition stated", "PCP gap instance transfer to Independent Set analyzed", "Gap translation to Vertex Cover size derived", "APX-hardness and hardness ratio rho > 1 concluded"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Hastad's 7/8 Inapproximability for MAX-3SAT & The Unique Games Conjecture",
                "synopsis": "Show random assignment satisfies 7/8 of clauses. State Hastad's Theorem (2001). Define Unique Games Conjecture and state Khot-Regev Theorem (2 - eps hardness for Vertex Cover).",
                "hints": "Under uniform random bits, prob that all 3 literals are False is 1/8. UGC implies 2 - eps is hard for VC.",
                "rubric": ["Expected clause satisfaction fraction 7/8 proved", "Hastad's Theorem (7/8 is optimal unless P=NP) stated", "Unique Games Conjecture (UGC) formally defined", "Khot-Regev Theorem (2 - eps bound for Vertex Cover) analyzed"]
            }
        ]
    },
    "01.09-randomized-algorithms.md": {
        "title": "Randomized Algorithms",
        "module_id": "01.09",
        "folder": "randomized-algorithms",
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Step-by-Step Trace of Karger's Contraction on K_4",
                "synopsis": "Identify min-cut size and count in K_4. Trace contraction of edge (1, 2). Compute conditional probability of finding min-cut ({1, 2, 3}, {4}) and match with 2/(n(n-1)) = 1/6.",
                "hints": "Contracting (1, 2) removes self-loops and keeps multi-edges to 3 and 4.",
                "rubric": ["K_4 global min-cut size (3) and count (4) identified", "3-vertex multigraph after contracting (1, 2) correctly drawn", "Conditional probability of second contraction computed", "Total success probability matched with theoretical bound 1/6"]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Freivalds' Matrix Verification Step-by-Step Trace",
                "synopsis": "Given 2x2 matrices A, B, C, compute A*B and error matrix D = AB - C. Test all 4 vectors r in {0, 1}^2. Verify that non-zero error detection probability matches >= 1/2.",
                "hints": "Compute D * r. If D * r != 0, error is detected.",
                "rubric": ["Matrix product AB and error matrix D computed", "All four test vectors evaluated against D", "Fraction of detecting vectors calculated", "Freivalds' theoretical error bound prob <= 1/2 verified"]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "The Coupon Collector's Problem via Geometric Distributions",
                "synopsis": "Express coupon collector variable X as sum of geometric variables X_i. Prove E[X] = n H_n = n ln n + Theta(n). Prove Var(X) <= pi^2/6 * n^2 and evaluate Chebyshev bound.",
                "hints": "X_i has success probability p_i = (n - i + 1) / n. E[X_i] = 1 / p_i.",
                "rubric": ["Geometric random variable decomposition X = sum X_i formulated", "Linearly of Expectation E[X] = n H_n proved", "Variance bound Var(X) <= (pi^2 / 6) n^2 derived", "Chebyshev tail bound for X >= 2n ln n calculated"]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "The Secretary Problem (Optimal Stopping at 1/e)",
                "synopsis": "Analyze policy: reject first k candidates, hire first better than all first k. Express success probability P(k), approximate as continuous f(x), and prove optimum is 1/e.",
                "hints": "P(k) = (k/n) sum_{j=k+1}^n 1/(j-1) approx -x ln x where x = k/n.",
                "rubric": ["Exact probability formula P(k) derived", "Continuous approximation f(x) = -x ln x formulated", "First derivative optimization finding x* = 1/e completed", "Optimal success probability 1/e approx 0.368 proved"]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Randomized Quicksort Comparisons via Indicator Variables",
                "synopsis": "Let X_ij indicate if z_i and z_j are compared. Prove P(X_ij = 1) = 2 / (j - i + 1). Sum over all pairs to prove expected comparisons equal 2n ln n + Theta(n).",
                "hints": "z_i and z_j are compared iff the first pivot chosen from {z_i, .. z_j} is z_i or z_j.",
                "rubric": ["Pivot characterization condition for comparison proved", "Pairwise comparison probability 2 / (j - i + 1) derived", "Double summation over all pairs formulated", "Expected comparison bound 2n ln n + Theta(n) proved"]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Collision Analysis in 2-Universal Hash Families (Carter-Wegman)",
                "synopsis": "For 2-universal hash family H, prove expected collisions E[C] <= binom(n, 2)/m. Prove m = n^2 implies prob(collision) < 1/2. Prove expected bucket length <= 1 + (n-1)/m.",
                "hints": "By 2-universality, P(h(x) = h(y)) <= 1/m. Apply Markov's inequality for m = n^2.",
                "rubric": ["Expected collision formula E[C] derived", "Markov's inequality for m = n^2 collision-free table proved", "FKS perfect hashing first phase justified", "Expected chain length bound 1 + (n-1)/m proved"]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Randomized Rounding for Fractional Vertex Cover",
                "synopsis": "Given optimal LP solution x*, set Y_v = 1 with prob min(1, 2 x*_v). Prove expected weight <= 2 OPT, and prove every edge is covered with probability 1.",
                "hints": "Since x*_u + x*_v >= 1, at least one endpoint has x*_v >= 1/2, so min(1, 2 x*_v) = 1.",
                "rubric": ["Expected weight bound E[w(Y)] <= 2 OPT_LP <= 2 OPT proved", "Zero-infeasibility probability (prob(edge covered) = 1) proved", "Deterministic validity of rounded cover established", "2-approximation ratio concluded"]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Karger-Stein Fast Recursive Contraction Analysis",
                "synopsis": "Prove min-cut survival probability >= 1/2 when contracting to t = ceil(n/sqrt(2)) + 1. Formulate failure recurrence, prove P(n) = Omega(1/log n), and derive O(n^2 log n) time.",
                "hints": "Product of (r-2)/r from t+1 to n equals t(t-1)/(n(n-1)). Algorithm fails only if both branches fail.",
                "rubric": ["Survival probability t(t-1)/(n(n-1)) >= 1/2 proved", "Recursive failure probability recurrence formulated", "Inductive proof that P(n) = Omega(1/log n) completed", "Running time recurrence solved yielding O(n^2 log n)"]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Miller-Rabin and Non-Trivial Square Roots of Unity Modulo Composite",
                "synopsis": "Prove that if p is prime, x^2 = 1 (mod p) has only solutions x = +-1. Show n = 35 has non-trivial root x = 6. Explain how this extracts factors via gcd(x +- 1, n).",
                "hints": "x^2 - 1 = (x - 1)(x + 1) = 0 (mod p). By Euclid's Lemma, p must divide x-1 or x+1.",
                "rubric": ["Prime square root uniqueness x = +-1 (mod p) proved", "Non-trivial square root 6^2 = 36 = 1 (mod 35) verified", "Factor extraction via gcd(6-1, 35) and gcd(6+1, 35) detailed", "Integration into Miller-Rabin primality test explained"]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Derandomizing Max-3SAT via the Method of Conditional Expectations",
                "synopsis": "Show that conditional expectation of satisfied clauses can be evaluated in O(m). Prove max_b E[..|x_i = b] >= E[..]. Formulate complete deterministic 7/8-approximation in O(nm).",
                "hints": "For each clause, unsatisfied prob with k free literals is (1/2)^k. Pick bit maximizing sum of expectations.",
                "rubric": ["O(m) conditional expectation computation detailed", "Averaging inequality max_b E[..|x_i=b] >= E[..] proved", "Deterministic bit-fixing greedy algorithm specified", "Total runtime O(nm) and 7/8 approximation guarantee proved"]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Erdos' Lower Bound on Ramsey Numbers R(k, k) via the Probabilistic Method",
                "synopsis": "Color edges of K_n uniformly at random. Compute probability a k-clique is monochromatic. Prove binom(n, k) * 2^{1 - binom(k, 2)} < 1 implies R(k, k) > n, and deduce R(k, k) >= (1/(e sqrt(2))) k 2^{k/2}.",
                "hints": "Monochromatic prob is 2 * (1/2)^{binom(k, 2)}. If E[X] < 1, then P(X = 0) > 0.",
                "rubric": ["Monochromatic clique probability 2^{1 - binom(k, 2)} computed", "Expected monochromatic k-clique count E[X] formulated", "Probabilistic method strict positivity P(X=0) > 0 proved", "Lower bound R(k, k) >= (1/(e sqrt(2))) k 2^{k/2} deduced"]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Symmetric Lovasz Local Lemma for k-CNF SAT",
                "synopsis": "In k-CNF where each variable appears in <= L clauses, find clause violation prob p and dependency degree d. Apply e * p * (d + 1) <= 1 to find max L guaranteeing satisfiability.",
                "hints": "p = 2^{-k}. A clause shares variables with at most k(L-1) other clauses. Set e * 2^{-k} * (k(L-1) + 1) <= 1.",
                "rubric": ["Clause bad event probability p = 2^{-k} stated", "Dependency graph degree bound d <= k(L-1) derived", "Symmetric Lovasz Local Lemma condition applied", "Maximum clause sharing bound L = floor(2^k / (e*k)) derived"]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Moser-Tardos Resampling Analysis via Witness Trees",
                "synopsis": "Describe Moser-Tardos algorithm. Define witness tree tau for a resampling step. Prove prob(tau appears) <= p^{|tau|}. Conclude expected resampling steps is finite when e * p * (d + 1) <= 1.",
                "hints": "Witness tree records recursive history of resampled clauses. Distinct nodes in an independent set draw independent random bits.",
                "rubric": ["Moser-Tardos algorithm execution described", "Witness tree tau formal definition stated", "Witness tree appearance probability bound p^{|tau|} proved", "Galton-Watson branching process convergence bounding steps proved"]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Adleman's Theorem: BPP subseteq P/poly",
                "synopsis": "Amplify BPP error to <= 2^{-(n+1)}. Use union bound over all 2^n inputs to prove existence of a single deterministic random string r* correct for all inputs. Conclude BPP in P/poly.",
                "hints": "Prob(bad string for some x) <= 2^n * 2^{-(n+1)} = 1/2. Thus good strings have prob >= 1/2 > 0.",
                "rubric": ["Error amplification to 2^{-(n+1)} via majority vote proved", "Union bound over all 2^n inputs computed", "Probabilistic method existence of universal string r* proved", "Polynomial circuit advice construction and BPP in P/poly concluded"]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "The Sipser-Gacs-Lautemann Theorem: BPP subseteq Sigma_2^P cap Pi_2^P",
                "synopsis": "For BPP language L, analyze accepting string sets S_x. Prove that small number of XOR shifts t_1..t_k covers {0, 1}^m iff x in L. Express as Sigma_2^P formula and deduce P=NP implies BPP=P.",
                "hints": "If x not in L, |S_x| is tiny, so union of k copies cannot cover {0, 1}^m. If x in L, probabilistic method shows shifts cover.",
                "rubric": ["Accepting random string set sizes for x in L vs x not in L stated", "XOR shift union covering property proved", "Sigma_2^P existential-universal quantifier formula derived", "Containment in Sigma_2^P cap Pi_2^P and P=NP consequence proved"]
            }
        ]
    }
}

def generate_file(filename, data):
    title = data["title"]
    mod_id = data["module_id"]
    folder = data["folder"]
    exercises = data["exercises"]
    
    lines = []
    lines.append(f"# Student Solution Scratchpad: {title}")
    lines.append("")
    lines.append(f"**Module**: `{mod_id}` — {title}  ")
    lines.append(f"**Curriculum Scale**: 15 Scaffolded Exercises across 5 Pedagogical Tiers (`Level 0`, `Level 1`, `Level 2`, `Level 4`, `Level 5`).  ")
    lines.append(f"**Problem Suite**: [`problems.md`](../../../01-core-tda/{folder}/exercises/problems.md)  ")
    lines.append(f"**Reference Solutions**: [`solutions.md`](../../../01-core-tda/{folder}/exercises/solutions.md)  ")
    lines.append(f"**Foundational Theory**: [`theory/fundamentals.md`](../../../01-core-tda/{folder}/theory/fundamentals.md)  ")
    lines.append(f"**Sandbox Execution Harness**: [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py)  ")
    lines.append(f"**Author**: [Your Name / Student ID]  ")
    lines.append(f"**Status**: In Progress  ")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Pedagogical Instructions & Workflow")
    lines.append("1. **Attempt Before Consulting**: Work through each problem in your physical notebook or in the provided mathematical scratchpad before opening hints in `problems.md` or checking `solutions.md`.")
    lines.append("2. **State Invariants Explicitly**: For every algorithm, state its base cases, loop/recursion invariants, and termination condition before writing code.")
    lines.append("3. **Complete the Self-Audit Rubric**: Every problem contains an actionable self-audit checklist. Verify each checkbox honestly to calibrate your understanding.")
    lines.append("4. **Empirical Verification**: For implementation and tracing exercises, implement your solution in [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py) and execute edge-case unit tests.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Curriculum Roadmap")
    lines.append("| Tier | Exercise | Title | Core Focus | Status |")
    lines.append("| :--- | :--- | :--- | :--- | :--- |")
    for ex in exercises:
        lines.append(f"| `{ex['tier']}` | Exercise {ex['num']} | {ex['title']} | Invariant Derivation & Proof | `[ ] Incomplete` |")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    current_tier = None
    for ex in exercises:
        tier = ex["tier"]
        if tier != current_tier:
            current_tier = tier
            lines.append(f"## {current_tier} Exercises")
            lines.append("")
        
        lines.append(f"### Exercise {ex['num']}: {ex['title']}")
        lines.append(f"- **Difficulty Tier**: `{ex['tier']}`")
        lines.append(f"- **Prerequisite Theory**: [`theory/fundamentals.md`](../../../01-core-tda/{folder}/theory/fundamentals.md)")
        lines.append(f"- **Problem Specification**: [`exercises/problems.md#exercise-{ex['num']}`](../../../01-core-tda/{folder}/exercises/problems.md)")
        lines.append(f"- **Canonical Solution**: [`exercises/solutions.md#exercise-{ex['num']}`](../../../01-core-tda/{folder}/exercises/solutions.md)")
        lines.append("")
        lines.append("#### Problem Synopsis")
        lines.append(f"{ex['synopsis']}")
        lines.append("")
        lines.append("#### Guided Strategic Invariants & Prompts")
        lines.append(f"- *Thinking Pointer*: {ex['hints']}")
        lines.append("- *Critical Invariant*: What structural property is preserved at every intermediate step? Why does the inductive hypothesis or dual bound hold?")
        lines.append("")
        lines.append("#### Student Derivation & Trace Workspace")
        lines.append("```text")
        lines.append("[Step 1: Base Case / Input Setup]")
        lines.append("")
        lines.append("[Step 2: Recursive Step / Transition / Exchange Argument]")
        lines.append("")
        lines.append("[Step 3: Invariant Maintenance & Complexity Derivation]")
        lines.append("```")
        lines.append("")
        lines.append("#### Rigorous Self-Audit Rubric")
        for item in ex["rubric"]:
            lines.append(f"- [ ] {item}")
        lines.append("")
        lines.append("#### Sandbox & Verification Harness")
        lines.append(f"- Test your algorithm in [`workspace/sandbox/sandbox.py`](../../sandbox/sandbox.py).")
        lines.append(f"- Command: `python3 -m unittest workspace/sandbox/sandbox.py` (or execute your dedicated test script).")
        lines.append("")
        lines.append("---")
        lines.append("")
    
    lines.append("## Post-Study Synthesis & Meta-Reflection")
    lines.append("After completing the exercise suite and comparing your answers against [`solutions.md`](../../../01-core-tda/" + folder + "/exercises/solutions.md), document your key discoveries:")
    lines.append("")
    lines.append("| Exercise | Initial Conception | Canonical Insight | Discrepancy / Growth Area |")
    lines.append("| :--- | :--- | :--- | :--- |")
    for ex in exercises[:5]:
        lines.append(f"| Exercise {ex['num']} | [My initial approach] | [Key insight from solutions] | [Notes] |")
    lines.append("")
    lines.append("### Invariant Mastery Checklist")
    lines.append("- [ ] All 15 exercises attempted independently before consulting reference solutions.")
    lines.append("- [ ] All base cases and boundary constraints empirically verified.")
    lines.append("- [ ] Time, space, and preprocessing asymptotic complexities rigorously derived.")
    lines.append("- [ ] Every Self-Audit Rubric item checked and validated.")
    lines.append("")
    
    return "\n".join(lines)

def main():
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    report = []
    
    for filename, data in MODULES.items():
        content = generate_file(filename, data)
        file_path = TARGET_DIR / filename
        file_path.write_text(content, encoding="utf-8")
        line_count = len(content.splitlines())
        byte_count = len(content.encode("utf-8"))
        report.append({
            "file": str(file_path.relative_to(BASE_DIR)),
            "lines": line_count,
            "bytes": byte_count
        })
    
    print("SUCCESS: 9 Core TDA student solution scratchpads enriched.")
    for item in report:
        print(f"  - {item['file']}: {item['lines']} lines, {item['bytes']} bytes")

if __name__ == "__main__":
    main()
