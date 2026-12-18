"""
scripts/enrich_prerequisites_scratchpads.py
Theory of Algorithms — Stage 00 Prerequisites Solution Scratchpads Enrichment
Generates comprehensive student practice guides across all 5 Stage 00 prerequisite modules.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TARGET_DIR = BASE_DIR / "workspace" / "my-solutions" / "00-prerequisites"

MODULES = {
    "00.1-mathematical-foundations.md": {
        "title": "Mathematical Foundations & Proof Techniques",
        "module_id": "00.1",
        "folder": "mathematical-foundations",
        "is_diagnostic": False,
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Quantifier Negation and Asymptotic Counterexamples",
                "synopsis": "State the formal negation of the limit definition of ratio convergence, and prove directly from epsilon-N quantifier definitions that n^2 is not in O(n log_2 n) without using limits.",
                "hints": "Negate universal quantifiers to existential and strict inequalities to non-strict. For n^2 not in O(n log n), show that for any c > 0 and n_0 in N, there exists n >= n_0 violating n^2 <= c * n log_2 n.",
                "rubric": [
                    "Formal negation of ratio convergence limit pushes negations fully inward to all quantifiers",
                    "Definition of f(n) not in O(g(n)) correctly formulated with existential quantifier on c and n_0",
                    "Explicit witness n = max(n_0, 2^{ceil(c)} + 16) constructed as a function of c and n_0",
                    "Inequality n^2 > c * n log_2 n verified at the chosen witness without limit hand-waving"
                ]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Master Theorem Classification Drill",
                "synopsis": "Determine Master Theorem applicability, critical exponent c_crit = log_b(a), and tight asymptotic Theta bound for four standard divide-and-conquer recurrences.",
                "hints": "Compare f(n) against n^{log_b(a)}. Case 1: polynomial smaller; Case 2: matching up to log powers; Case 3: polynomial larger with regularity condition.",
                "rubric": [
                    "T_A: a=9, b=3, c_crit=2, Case 2 (k=0) yielding Theta(n^2 log n)",
                    "T_B: a=8, b=2, c_crit=3, Case 1 (n^2 log^3 n = O(n^{3 - eps})) yielding Theta(n^3)",
                    "T_C: a=5, b=2, c_crit=log_2 5 approx 2.32, Case 3 with regularity condition 5(n/2)^3 <= c n^3 verified for c=5/8 < 1 yielding Theta(n^3)",
                    "T_D: a=4, b=2, c_crit=2, extended Case 2 (k=2) yielding Theta(n^2 log^3 n)"
                ]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Contraposition and Graph Degree Parity",
                "synopsis": "Prove by contraposition that if n^3 + 5 is odd then n is even, and prove by contradiction / Pigeonhole Principle that every simple graph with n >= 2 has two vertices of identical degree.",
                "hints": "Contraposition of P => Q is ~Q => ~P. If n is odd, n = 2k + 1. For degrees, possible degrees are in {0, ..., n-1}, but degree 0 and degree n-1 cannot coexist.",
                "rubric": [
                    "Contrapositive statement 'If n is odd, then n^3 + 5 is even' explicitly formulated",
                    "Algebraic expansion (2k+1)^3 + 5 = 2(4k^3 + 6k^2 + 3k + 3) proved even",
                    "Degree set {0..n-1} analyzed showing 0 and n-1 mutually exclusive",
                    "Pigeonhole Principle applied to n vertices into n-1 available degree values"
                ]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Beating Strassen's Matrix Multiplication",
                "synopsis": "Find the maximum integer A of subproblems of size n/4 with Theta(n^2) combine time such that T(n) = A T(n/4) + Theta(n^2) is strictly faster than Strassen's O(n^{log_2 7}).",
                "hints": "Critical exponent log_4 A = (1/2) log_2 A. Set log_4 A < log_2 7, which gives log_2 A < 2 log_2 7 = log_2 49.",
                "rubric": [
                    "Critical exponent log_4 A equated to (1/2) log_2 A",
                    "Strict inequality log_4 A < log_2 7 formulated",
                    "Algebraic equivalence A < 7^2 = 49 established",
                    "Maximum integer concluded as A = 48 with verification that Theta(n^2) combine is Case 1 of Master Theorem"
                ]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Inductive Strengthening in Substitution Proofs",
                "synopsis": "Demonstrate why proving T(n) <= c n^2 directly fails for T(n) = 4 T(floor(n/2)) + n, and fix the inductive hypothesis by subtracting a lower-order linear term: T(n) <= c n^2 - d n.",
                "hints": "Substitution of c(n/2)^2 yields c n^2 + n, which cannot be bounded by c n^2. Strengthening to c n^2 - d n leaves -2dn + n <= -dn.",
                "rubric": [
                    "Inductive failure of naive hypothesis c n^2 demonstrated with residual +n",
                    "Strengthened inductive hypothesis T(n) <= c n^2 - d n formulated",
                    "Inductive step algebra showing 4(c(n/2)^2 - d(n/2)) + n = c n^2 - (2d - 1)n <= c n^2 - dn for d >= 1",
                    "Base case T(1) = 1 matched with c - d >= 1 choosing explicit valid constants (e.g., d=1, c=2)"
                ]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Loop Invariant for Binary Exponentiation",
                "synopsis": "Formulate the loop invariant relating result, base, exp, x, and n in fast iterative exponentiation, and prove Initialization, Maintenance, and Termination in O(log n).",
                "hints": "Invariant: result * base^{exp} = x^n with exp >= 0. Distinguish exp odd (exp = 2k+1) and exp even (exp = 2k).",
                "rubric": [
                    "Loop invariant equation result * base^{exp} = x^n explicitly stated",
                    "Initialization: 1.0 * x^n = x^n verified before loop entry",
                    "Maintenance: odd case (result * base) * (base^2)^k = result * base^{2k+1} verified; even case verified",
                    "Termination: exp = 0 implies result * base^0 = result = x^n in floor(log_2 n) + 1 iterations"
                ]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Structural Induction on Binary Trees and Recurrence Height Bounds",
                "synopsis": "Prove by structural induction on full binary trees that the External Path Length E(T) equals the Internal Path Length I(T) plus 2 * i(T), where i(T) is the number of internal nodes.",
                "hints": "Base case: single leaf i=0, E=0, I=0. Inductive step: T formed by joining subtrees L and R. Depth of every node in L and R increases by 1.",
                "rubric": [
                    "Base case full tree T with 1 leaf and 0 internal nodes verified: E=0 = 0 + 2(0)",
                    "Depth shift relations E(T) = E(L) + l(L) + E(R) + l(R) and I(T) = I(L) + i(L) + I(R) + i(R) derived",
                    "Lemma l(T) = i(T) + 1 substituted into external path formula",
                    "Algebraic recombination completing the inductive step E(T) = I(T) + 2 i(T)"
                ]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Amortized Analysis of a Two-Stack Queue and Multi-Pop Stack",
                "synopsis": "Design potential functions Phi(D_i) to prove O(1) amortized costs for Multi-Pop Stack and the Two-Stack FIFO Queue under arbitrary worst-case operation sequences.",
                "hints": "For Multi-Pop: Phi = |S|. For Two-Stack Queue: Phi = 2 |S_in|. Transferring k elements costs 2k, but Delta Phi = -2k, yielding amortized cost O(1).",
                "rubric": [
                    "Multi-Pop potential function Phi = |S| >= 0 defined and amortized cost c_hat = 2 for push and 0 for multipop derived",
                    "Two-Stack Queue potential Phi(S_in, S_out) = 2 |S_in| formally defined with non-negativity verified",
                    "Enqueue amortized cost derived: c_actual + Delta Phi = 1 + 2 = 3 = O(1)",
                    "Dequeue without transfer derived: 1 + 0 = 1 = O(1); Dequeue with transfer derived: (2k + 1) + (-2k) = 1 = O(1)"
                ]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Logarithmic Gaps and Change-of-Variables Recurrences",
                "synopsis": "Solve non-standard recurrences falling into Master Theorem logarithmic gaps (T(n) = 2T(n/2) + n/log n and 2T(n/2) + n/log^2 n) and variable-power recurrence T(n) = 2T(sqrt(n)) + log n.",
                "hints": "For T_1 and T_2, expand the recursion tree: sum over levels yields n sum 1/(log n - j). Harmonic divergence gives Theta(n log log n), while Basel problem gives Theta(n).",
                "rubric": [
                    "Recursion tree level-by-level work summation n sum_{i=1}^{log n} (1/i) formulated for T_1",
                    "Harmonic sum evaluation yielding T_1(n) = Theta(n log log n) proved",
                    "Convergent p-series sum_{i=1}^infty (1/i^2) = pi^2/6 yielding T_2(n) = Theta(n) proved",
                    "Domain substitution m = log_2 n and S(m) = T_3(2^m) yielding S(m) = 2S(m/2) + m = Theta(m log m) = Theta(log n log log n) proved"
                ]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Indicator Random Variables — Hat-Check and Coupon Collector",
                "synopsis": "Compute expectation and variance of fixed points in a uniform random permutation using indicator variables, and derive E[T] = n H_n for the Coupon Collector problem.",
                "hints": "Let X_i = I{pi(i) = i}. E[X_i] = 1/n. For i != j, E[X_i X_j] = 1/(n(n-1)). Expand Var(X) = E[X^2] - (E[X])^2.",
                "rubric": [
                    "Indicator variables X_i defined and E[X] = sum E[X_i] = 1 proved",
                    "Pairwise joint probability P(pi(i)=i and pi(j)=j) = 1/(n(n-1)) derived",
                    "E[X^2] = 1 + n(n-1) * (1/(n(n-1))) = 2 computed, yielding Var(X) = 2 - 1^2 = 1",
                    "Coupon collector geometric phase decomposition T = sum T_k with E[T_k] = n/(n - k + 1) proving E[T] = n H_n"
                ]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Amortized Dynamic Table Expansion and Contraction without Thrashing",
                "synopsis": "Construct an explicit Omega(m^2) thrashing sequence for a naive table halving at n = C/2, and prove O(1) amortized cost for 1/4 contraction threshold using piecewise potential.",
                "hints": "Alternating insert and delete at threshold n = C/2 causes repeated reallocation of size Theta(n). Piecewise Phi = 2n - C (alpha >= 1/2) and C/2 - n (alpha < 1/2).",
                "rubric": [
                    "Thrashing sequence of alternating insert/delete at capacity boundary n = C/2 documented with Omega(m^2) work",
                    "Piecewise potential function Phi(n, C) defined and non-negativity verified across all alpha in [1/4, 1]",
                    "Expansion transition at n = C evaluated: c_actual = n + 1, Delta Phi = 2 - n, c_hat = 3 = O(1)",
                    "Contraction transition at n = C/4 evaluated: c_actual = n + 1, Delta Phi = -n/2, c_hat = O(1)"
                ]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Akra-Bazzi Method and Unbalanced Quicksort Partitions",
                "synopsis": "Apply the Akra-Bazzi integral formula to T(x) = 3T(x/3) + 4T(x/4) + x^2 log x, and solve the unbalanced Quicksort recurrence T(n) = T(alpha n) + T((1-alpha)n) + cn with entropy constant.",
                "hints": "For Akra-Bazzi: 3(1/3)^p + 4(1/4)^p = 1 has root p=1. Integral of u^2 log u / u^2 du = integral log u du = u log u - u.",
                "rubric": [
                    "Characteristic equation 3(1/3)^p + 4(1/4)^p = 1 solved for unique real root p=1",
                    "Akra-Bazzi integral evaluated: x(1 + integral_1^x (u^2 log u / u^2) du) = Theta(x^2 log x)",
                    "Unbalanced Quicksort characteristic equation alpha^p + (1-alpha)^p = 1 solved for p=1",
                    "Leading constant A = c / H_2(alpha) derived via binary entropy H_2(alpha) = -alpha log_2 alpha - (1-alpha) log_2(1-alpha)"
                ]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Probability Amplification via Multiplicative Chernoff Bounds",
                "synopsis": "Prove that running a Monte Carlo decision algorithm with advantage epsilon k = ceil(2 ln(1/delta) / epsilon^2) times and taking the majority vote achieves error probability at most delta.",
                "hints": "Let X_i = I{run i is correct}, p >= 1/2 + epsilon. Majority vote fails if X <= k/2, which implies X - mu <= -epsilon k. Apply Hoeffding's inequality exp(-2 t^2 / k).",
                "rubric": [
                    "Majority failure event formulated as sum of Bernoulli variables X = sum X_i <= k/2",
                    "Deviation t = mu - k/2 >= epsilon k algebraically derived from expectation mu >= k(1/2 + epsilon)",
                    "Hoeffding bound P(X - mu <= -t) <= exp(-2 t^2 / k) applied with t = epsilon k yielding exp(-2 epsilon^2 k)",
                    "Target bound exp(-2 epsilon^2 k) <= delta solved for k = ceil(ln(1/delta) / (2 epsilon^2)) and high probability 1 - n^{-c}"
                ]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Positive Semidefinite Matrices and the Graph Laplacian Quadratic Form",
                "synopsis": "Prove x^T L x = sum w_ij (x_i - x_j)^2 for Graph Laplacian L = D - A, deduce L is positive semidefinite with lambda_1 = 0, and prove dim ker(L) equals the number of connected components.",
                "hints": "Expand sum d_i x_i^2 - sum w_ij x_i x_j using d_i = sum_j w_ij to group (x_i - x_j)^2. L x = 0 iff x_i = x_j along every edge with w_ij > 0.",
                "rubric": [
                    "Algebraic identity x^T L x = (1/2) sum_{i, j} w_ij (x_i - x_j)^2 rigorously derived",
                    "Positive semidefiniteness L >= 0 proved from non-negativity of weights w_ij >= 0",
                    "Eigenpair (0, 1) verified: L 1 = (D - A) 1 = 0",
                    "Kernel characterization: L x = 0 <=> x constant on each connected component, proving dim ker(L) = c(G)"
                ]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Max-Load Balls-into-Bins Concentration Bound",
                "synopsis": "Prove P(L_i >= k) <= (e/k)^k for n balls in n bins, and apply union bound to prove maximum load M <= 3 ln n / ln ln n with probability at least 1 - 1/n.",
                "hints": "Binomial bound binom(n, k) (1/n)^k <= 1/k! <= (e/k)^k. Take ln of n * (e/k)^k: ln n - k(ln k - 1). Substitute k = 3 ln n / ln ln n.",
                "rubric": [
                    "Individual bin load bound P(L_i >= k) <= binom(n, k) (1/n)^k <= 1/k! proved",
                    "Stirling lower bound k! >= (k/e)^k applied yielding (e/k)^k",
                    "Union bound P(M >= k) <= n * P(L_1 >= k) formulated",
                    "Logarithmic asymptotic expansion proving n (e/k)^k <= 1/n for k = 3 ln n / ln ln n"
                ]
            }
        ]
    },
    "00.2-data-structures.md": {
        "title": "Core Data Structures",
        "module_id": "00.2",
        "folder": "data-structures",
        "is_diagnostic": False,
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Balanced Delimiters and multitop(n) Stack Primitive",
                "synopsis": "Implement the primitive multitop(n) on DynamicStack without modifying the stack or using auxiliary structures, and implement public client function is_balanced(text) using stack ADT operations.",
                "hints": "multitop has direct access to self._data and self._size, returning self._data[-1 : -n-1 : -1]. is_balanced pushes openers and verifies each closer matches stack.pop().",
                "rubric": [
                    "multitop(n) implemented as an internal primitive with O(min(n, size)) time and no auxiliary data structures",
                    "Stack immutability verified for multitop (size and internal buffer unchanged)",
                    "is_balanced client function uses strictly public ADT methods (push, pop, peek, is_empty)",
                    "Matching bracket dictionary correctly pairs '()', '[]', '{}' with empty-stack check on trailing closers"
                ]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "Separate Chaining vs. Open Addressing Collision & Tombstone Trace",
                "synopsis": "Trace insertions and deletions on Separate Chaining and Linear Probing hash tables using letter-index hashing, and explain why DELETED tombstones are required to prevent premature lookup termination.",
                "hints": "Zucchini (25) collides with Zebra (25) and wraps around to slot 0 (Ambulance), 1 (Apricot), landing at slot 2. If Zebra is set to EMPTY, get(Zucchini) halts at slot 25 and fails.",
                "rubric": [
                    "Separate Chaining linked lists at buckets 0, 6, 12, 25 correctly traced",
                    "Linear Probing cluster wrap-around modulo 26 accurately computed for Zucchini and Badger",
                    "Tombstone DELETED necessity proved: probe sequence continuity maintained",
                    "Worst-case lookup comparison: Separate Chaining O(1) for bucket 12 vs Linear Probing O(n) cluster scan"
                ]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Single-Pass k-th from End and Internal Iterator Reductions",
                "synopsis": "Implement kth_from_end on a SinglyLinkedList in a single pass using a two-pointer lead-lag window of size k, and implement sum_even_until_negative using the list's internal visitor callback iterator.",
                "hints": "Advance fast k steps. Then advance both fast and slow until fast reaches None. Slow will be at the k-th node from the end. For the internal iterator, return False on the first negative number.",
                "rubric": [
                    "Two-pointer lead-lag invariant formulated: fast is exactly k steps ahead of slow",
                    "Single-pass execution with O(1) auxiliary space and out-of-bounds k > n handling proved",
                    "Internal iterator callback closure sum_even_until_negative implemented without external loops",
                    "Early termination semantics verified: visitor returns False upon negative integer encounter"
                ]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Non-Destructive Stack Ordering Check and Deduplicated Stack Merge",
                "synopsis": "Implement is_ascending_stack restoring the input stack to its original state via a temporary stack, and implement merge_unique_stacks to merge two ordered stacks into a strictly increasing array in Theta(N + M).",
                "hints": "Popping from s onto aux reverses the order; popping back from aux restores s. In merge_unique_stacks, elements pop from largest to smallest, so reverse the resulting list or prepend.",
                "rubric": [
                    "Auxiliary stack reversal and complete state restoration of s proved",
                    "Strict ascending monotonicity invariant checked: top element strictly smaller than next",
                    "Theta(N + M) merge with duplicate suppression verified across stacks s1 and s2",
                    "Strictly increasing output array ordering verified (reversing descending merge stream)"
                ]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Dictionary Symmetric Difference and O(n) Two-Sum",
                "synopsis": "Implement dictionary symmetric difference in O(n_1 + n_2) expected time using chained hash tables, and solve Two-Sum in O(n) expected time by checking complement existence in a hash set.",
                "hints": "Symmetric difference: keys in D1 not in D2, and keys in D2 not in D1. Two-sum: check if target - x is in seen_set before inserting x to prevent self-pairing.",
                "rubric": [
                    "Symmetric difference algorithm traverses both tables with expected time O(n_1 + n_2)",
                    "Key collision handling and disjoint key extraction verified",
                    "Two-Sum hash set algorithm checks complement (target - x) before insertion",
                    "Self-addition bug (e.g., target = 2x with single x in array) cleanly prevented"
                ]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Sorting a Stack Using Only One Auxiliary Stack",
                "synopsis": "Sort a dynamic stack in ascending order using only one auxiliary stack by simulating Insertion Sort, and prove its loop invariant, correctness, and Theta(n^2) worst-case time.",
                "hints": "Invariant: auxiliary stack aux is maintained in descending order. Pop curr from s; while aux and aux.peek() > curr, pop from aux back to s; push curr to aux.",
                "rubric": [
                    "Auxiliary stack invariant explicitly formulated: aux contains elements in sorted order",
                    "Simulation of Insertion Sort verified: displaced larger elements temporarily transferred back to s",
                    "Total element count conservation invariant verified throughout execution",
                    "Worst-case time Theta(n^2) (reverse-sorted input) and best-case Theta(n) derived"
                ]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "MaxStack in Worst-Case O(1) and MinQueue in Amortized O(1)",
                "synopsis": "Design MaxStack with strict worst-case O(1) push, pop, and get_max using an auxiliary max-tracking stack, and design MinQueue supporting enqueue, dequeue, and get_min in O(1) amortized time.",
                "hints": "For MaxStack, only push to max_stack when x >= current_max. For MinQueue, use two MinStacks (S_in and S_out); global min is min(S_in.get_min(), S_out.get_min()).",
                "rubric": [
                    "MaxStack representation invariant proved: top of max_stack equals maximum of all elements in stack",
                    "Space optimization verified: auxiliary stack pushes only when x >= current_max",
                    "MinQueue composition of two MinStacks formulated with global min = min(S_in.min, S_out.min)",
                    "Amortized O(1) cost proved for MinQueue using potential Phi = 2 |S_in|"
                ]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Binary Tree Bends (Quiebres), Inorder Successor Property, and Bounded-Depth Range Search",
                "synopsis": "Prove that an inorder successor of a two-child node cannot have a left child, implement count_bends in Theta(n), and implement depth-bounded BST range search with optimal pruning.",
                "hints": "Inorder successor s of u is the leftmost node in u.right. If s had a left child x, key(u) < key(x) < key(s), contradicting s being the successor. Range search prunes subtrees outside [low, high] or depth > max_level.",
                "rubric": [
                    "Proof that inorder predecessor has no right child and successor has no left child completed",
                    "count_bends recursive traversal correctly identifies both left-right and right-left parent-child zig-zags",
                    "Bounded-depth BST range search prunes recursion based on low, high, and max_level simultaneously",
                    "Complexity bounded by O(min(2^{max_level}, n)) verified"
                ]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "AVL Rotations Trace and B-Tree Proactive Node Splitting",
                "synopsis": "Trace step-by-step insertions into an AVL tree identifying LL, RR, LR, RL imbalances and rotations, and trace 2-3-4 B-Tree insertions with proactive median splitting.",
                "hints": "AVL balance factor bf(v) = height(left) - height(right) in {-1, 0, 1}. Double rotations (LR, RL) occur when child and grandchild signs disagree. In 2-3-4 tree, split nodes with 3 keys upon visiting.",
                "rubric": [
                    "Initial AVL tree reconstructed from preorder traversal 15-6-4-7-50-23 with balance factors verified",
                    "Every insertion traced with lowest unbalanced node and rotation type (LL, RR, LR, RL) classified",
                    "2-3-4 B-Tree root split upon inserting 4 promoted median 10 to new root",
                    "Proactive top-down split invariant verified: no node traversed has 3 keys"
                ]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "O(n) Binary Tree Reconstruction from Traversals and Balanced BST Insertion Order",
                "synopsis": "Reconstruct a binary tree from preorder and inorder traversals in Theta(n) time using an index hash map, and compute a balanced BST insertion permutation of a sorted array.",
                "hints": "Preorder root is at preorder[pre_start]. Locate root in inorder using precomputed hash map in O(1). Left subtree size is mid - in_start. Balanced BST order: take middle element recursively (like binary search).",
                "rubric": [
                    "Manual tree reconstruction from E U R M A O N D V S Z T with postorder traversal produced",
                    "Theta(n) reconstruction algorithm uses hash map of inorder indices rather than linear scanning or array slicing",
                    "Index bounds (pre_start, pre_end, in_start, in_end) correctly propagated without copying",
                    "balanced_bst_insertion_order recursively outputs middle elements yielding height floor(log_2 n)"
                ]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Heap Comparators, FIFO/LIFO Simulation, and Top-K Subset Selection",
                "synopsis": "Simulate Queue and Stack with a priority queue and timestamp counter, implement in-place O(n) heapifier for new comparators, and compare O(n + k log n) vs O(n log k) Top-K selection.",
                "hints": "Queue: priority = -timestamp (Min-Heap). Stack: priority = timestamp (Max-Heap). Approach A: Floyd heapify + k extract-max is O(n + k log n). Approach B: min-heap of size k on streaming data is O(n log k).",
                "rubric": [
                    "Priority Queue FIFO/LIFO timestamp simulation formulas and O(log n) operation cost verified",
                    "In-place comparator rebuild applies Floyd's bottom-up sift-down in Theta(n) time",
                    "Approach A (Floyd + k pops: O(n + k log n)) and Approach B (size-k Min-Heap: O(n log k)) compared",
                    "Asymptotic crossover threshold (k = o(n / log n)) and streaming applicability detailed"
                ]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "K-Way Sorted Array Merge and Greedy Heap Element Combination",
                "synopsis": "Implement K-way merge using a size-K Min-Heap in O(n log k) time, and implement greedy threshold combination z = x + 2y using a Min-Heap until all elements exceed K.",
                "hints": "Min-Heap stores (val, array_idx, elem_idx). Each pop extracts global minimum and pushes next element from same array. For threshold combination, pop two smallest, push x + 2y.",
                "rubric": [
                    "K-way merge Min-Heap initialization stores heads of all k arrays in O(k) time",
                    "Heap maintenance invariant: exactly one element from each active array present in heap",
                    "Threshold combination z = x + 2y correctly handles termination when min > K or impossible state",
                    "Worst-case time complexity O(n log k) for merge and O(n log n) for combination derived"
                ]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Streaming Median ADT via Dual Heaps",
                "synopsis": "Design the StreamingMedian ADT supporting O(log n) insertion and O(1) median query using a Max-Heap for the lower half and a Min-Heap for the upper half, proving size-balance invariants.",
                "hints": "Order Invariant: max(H_low) <= min(H_high). Size Invariant: |H_low| - |H_high| in {0, 1}. If new element < max(H_low), push to H_low; rebalance heaps if size difference > 1.",
                "rubric": [
                    "Order Invariant max(H_low) <= min(H_high) explicitly defined and preserved",
                    "Size Balance Invariant |H_low| in {|H_high|, |H_high| + 1} maintained after every add",
                    "Rebalancing step swaps roots between heaps in O(log n) time when size disparity occurs",
                    "O(1) median query handles odd (root of H_low) and even (average of roots) cases"
                ]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Dictionary with O(1) Global add_all(m) Offset",
                "synopsis": "Design OffsetDictionary supporting put, get, remove, add, and global add_all in O(1) expected time by decoupling stored internal representations from lazy global offsets.",
                "hints": "Representation Invariant: logical_val(x) = stored_val[x] + global_offset. add_all(m) increments global_offset += m. put(x, y) stores stored_val[x] = y - global_offset.",
                "rubric": [
                    "Representation invariant logical_val(x) = stored_val[x] + global_offset formalized",
                    "O(1) expected time proved for all five operations (put, get, remove, add, add_all)",
                    "put(x, y) offset compensation stored_val[x] = y - global_offset verified",
                    "add(x, delta) and remove(x) correctly handle global offset without iterating through keys"
                ]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Union-Find Rank Invariants and Path Compression Analysis",
                "synopsis": "Prove strict rank increase along parent pointers, the 2^r subtree size lower bound, and the n / 2^r node count bound in Disjoint-Set forests with Union by Rank and Path Compression.",
                "hints": "Path compression only moves subtrees closer to the root, never increasing rank or decreasing root subtree size. When rank increments from r to r+1, two disjoint trees of rank r (each >= 2^r) merge.",
                "rubric": [
                    "Lemma 1: strict rank increase rank[x] < rank[parent[x]] proved by induction on operations",
                    "Lemma 2: root of rank r has >= 2^r descendants proved for Union by Rank and preserved by Path Compression",
                    "Lemma 3: maximum rank bounded by floor(log_2 n) deduced from 2^r <= n",
                    "Rank frequency bound: at most n / 2^r nodes of rank r in the forest proved"
                ]
            }
        ]
    },
    "00.3-graph-foundations.md": {
        "title": "Graph Foundations & Traversals",
        "module_id": "00.3",
        "folder": "graph-foundations",
        "is_diagnostic": False,
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Handshaking Parity & Representation Space",
                "synopsis": "Prove that every undirected graph has an even number of odd-degree vertices, and compare memory requirements of Adjacency Matrix vs. Adjacency List for 2 * 10^6 vertices with average degree 150.",
                "hints": "Sum of degrees equals 2|E| (even). Split into sum of even degrees and sum of odd degrees. Matrix: V^2 = 4 * 10^{12} bytes = 4 TB. List: 2 * 10^6 * 150 * 8 bytes approx 2.4 GB.",
                "rubric": [
                    "Handshaking Lemma sum deg(v) = 2|E| stated and parity split formulated",
                    "Sum of odd degrees proved even, implying even count of odd-degree vertices",
                    "Adjacency matrix memory calculated: 4 * 10^{12} bytes (4 TB)",
                    "Adjacency list memory calculated: ~2.4 GB, with sparse graph representation justified"
                ]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "BFS Level Traversal & Exact Distance Filtering",
                "synopsis": "Design an algorithm using BFS that returns all vertices at distance exactly N edges from source v, proving its O(V + E) time and O(V) space complexity with early stopping.",
                "hints": "BFS explores vertices in strictly non-decreasing distance order. Stop expanding queue once distance exceeds N; collect all vertices currently at distance N.",
                "rubric": [
                    "BFS queue distance monotonicity invariant formulated",
                    "Early termination condition when current level exceeds N verified",
                    "Completeness: every vertex with delta(v, u) = N identified without false positives",
                    "Time O(V + E) and space O(V) rigorously proved"
                ]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Two-Bus Student Assignment (Bipartite 2-Coloring)",
                "synopsis": "Model student animosities as an undirected graph and implement 2-coloring to partition students into two buses or certify impossibility by extracting an odd cycle.",
                "hints": "Run BFS/DFS 2-coloring across all connected components. If an edge connects two vertices of the same color, backtrack along parent pointers to output an odd cycle certificate.",
                "rubric": [
                    "Graph bipartite 2-coloring formulation specified across all connected components",
                    "Two-bus partition (B_1, B_2) correctly returned when graph is bipartite",
                    "Odd-cycle conflict certificate extracted and returned when bipartition fails",
                    "Linear time O(V + E) and space O(V) proved"
                ]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Deadlock Cycle Extraction in Microservices",
                "synopsis": "Implement deadlock cycle detection in a microservice dependency digraph in O(V + E) time using 3-color DFS to identify back edges and reconstruct the directed cycle.",
                "hints": "Colors: WHITE (unvisited), GRAY (currently in recursion stack), BLACK (finished). A directed edge to a GRAY vertex indicates a back edge and hence a directed cycle.",
                "rubric": [
                    "Three-color DFS state machine (WHITE, GRAY, BLACK) formally defined",
                    "Back-edge detection criterion (edge to GRAY node) proved equivalent to directed cycle",
                    "Cycle path reconstruction follows parent pointers from current node to gray ancestor",
                    "Strict O(V + E) time and O(V) space invariants verified"
                ]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Curriculum Semester Planning via Topological Generations",
                "synopsis": "Compute parallel semester cohorts in a curriculum prerequisite DAG using batch Kahn's algorithm (longest path in DAG) and detect circular prerequisite deadlocks.",
                "hints": "Initialize queue with all vertices having in-degree 0 (Semester 0). Process all current queue nodes as a batch, decrementing neighbors' in-degrees; new in-degree 0 nodes form Semester 1.",
                "rubric": [
                    "Batch Kahn's algorithm formulated to group courses into discrete semester generations",
                    "Cycle detection verified: unvisited vertices remaining after queue empties indicates circular dependency",
                    "Critical path length equivalence to minimum required semesters proved",
                    "Theta(V + E) time and Theta(V) space complexity established"
                ]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Alien Dictionary Alphabet Ordering",
                "synopsis": "Deduce character precedence rules from lexicographically sorted alien words, build a dependency digraph, and compute a valid alphabet ordering via topological sorting.",
                "hints": "Compare adjacent words w_i and w_{i+1} at the first differing character to add directed edge c_1 -> c_2. Watch out for invalid prefix cases: w_i is prefix of w_{i+1} is ok, but reverse is invalid.",
                "rubric": [
                    "Adjacent word character comparison logic correctly extracts directed edges",
                    "Invalid prefix edge case (e.g., 'apple' appearing before 'app') detected as invalid",
                    "Topological sort (Kahn's or DFS post-order) produces valid alien alphabet",
                    "Cycle detection in character dependency graph handled returning empty list"
                ]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Network Diameter & Six Degrees of Separation",
                "synopsis": "Compute the diameter of an unweighted connected graph by running all-pairs BFS, analyze its O(V(V + E)) complexity, and handle disconnected graphs.",
                "hints": "Diameter is max_{u, v} delta(u, v). Run BFS from every vertex u, finding max distance. If any vertex remains unvisited in BFS, graph is disconnected (diameter = infinity).",
                "rubric": [
                    "Formal definition of diameter diam(G) = max_{u, v} delta(u, v) stated",
                    "All-pairs BFS algorithm implemented taking O(V(V + E)) time and O(V) auxiliary space",
                    "Disconnected graph condition detected: returns infinity if any component is isolated",
                    "Tightness example on path graph P_n (diam = n-1) and cycle C_n (diam = floor(n/2)) traced"
                ]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Shortest Path with K=2 Quantum Leaps (Multi-Layer Graph)",
                "synopsis": "Find minimum plutonium fuel path from s to t allowing up to K=2 free edge traversals by constructing a 3-layer state graph G' and running Dijkstra.",
                "hints": "Layer vertices: (u, k) for u in V, k in {0, 1, 2}. Normal edges: (u, k) -> (v, k) with weight w. Quantum leap edges: (u, k) -> (v, k+1) with weight 0 for k < 2.",
                "rubric": [
                    "Layered state space V' = V x {0, 1, 2} formally constructed with |V'| = 3|V|",
                    "Edge transitions with cost w (same layer) and cost 0 (next layer) specified",
                    "Dijkstra execution from (s, 0) to min_{k} dist[(t, k)] proved optimal",
                    "Running time O((K |V| + K |E|) log(K |V|)) = O((V + E) log V) derived for K=2"
                ]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Minimum Spanning Tree with Mandatory Edges",
                "synopsis": "Compute a minimum-cost spanning tree containing a mandatory cycle-free edge subset F by initializing Kruskal's DSU with F and proving optimality via the Cut Property.",
                "hints": "Pre-union the endpoints of all edges in F in the Disjoint Set. Then sort remaining edges E \\ F and proceed with standard Kruskal greedy selection.",
                "rubric": [
                    "Pre-unification of mandatory edges F in Union-Find data structure specified",
                    "Cycle-free guarantee of F verified: |F| edges merge exactly |F| components",
                    "Optimality proved using Cut Property on contracted quotient graph G / F",
                    "Total runtime O(E log E) = O(E log V) justified"
                ]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Archipelago Shortest Waypoint Path",
                "synopsis": "Implement waypoint_shortest_path from I to F through mandatory waypoint K in a non-negative weighted graph, handling potential vertex and edge revisitations.",
                "hints": "Optimal path decomposes into shortest path I -> K plus shortest path K -> F. Running Dijkstra once from K finds shortest paths to both I and F in undirected graph.",
                "rubric": [
                    "Decomposition into delta(I, K) + delta(K, F) proved optimal by triangle inequality",
                    "Single Dijkstra execution from waypoint K optimization detailed for undirected graphs",
                    "Path concatenation correctly reverses I -> K path and handles vertex revisitation",
                    "Time complexity O((V + E) log V) and space O(V) derived"
                ]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Mother Vertex in Linear Time O(V + E)",
                "synopsis": "Find a mother vertex in a directed graph in O(V + E) time by tracking the last finishing vertex in DFS and verifying reachability via a single validation pass.",
                "hints": "In condensation DAG, the last finishing vertex v* in DFS must belong to a source SCC. If a mother vertex exists, v* must be one. Run a second BFS/DFS from v* to verify.",
                "rubric": [
                    "DFS finishing time property on DAGs applied to condensation graph G^SCC",
                    "Proof that if a mother vertex exists, the last finishing vertex v* must be a mother vertex",
                    "Second linear verification pass from v* to confirm all |V| vertices reached",
                    "Failure mode: if verification finds unvisited node, correctly concludes no mother vertex exists"
                ]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Arbitrage Detection in Foreign Exchange",
                "synopsis": "Transform multiplicative foreign currency exchange rates into an additive negative-cycle detection problem using w(u, v) = -ln(R[u][v]) and solve via Bellman-Ford.",
                "hints": "Product R_1 * ... * R_k > 1 <=> sum ln(R_i) > 0 <=> sum (-ln R_i) < 0. Run Bellman-Ford for |V| iterations; relaxation on |V|-th step identifies an arbitrage cycle.",
                "rubric": [
                    "Logarithmic weight transformation w(i, j) = -ln(R[i][j]) mathematically formulated",
                    "Equivalence between arbitrage product > 1 and negative weight cycle proved",
                    "Bellman-Ford relaxation on iteration |V| used to flag cycle existence",
                    "Parent pointer tracing backwards |V| steps to extract negative cycle sequence detailed"
                ]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Keystone Species in Ecosystem Food Webs",
                "synopsis": "Implement find_keystone_species detecting articulation points and bridges in O(V + E) time using Hopcroft-Tarjan low-link values, and contrast bridges with articulation endpoints.",
                "hints": "low[v] = min(disc[v], min back-edge disc[w], min tree-edge low[child]). Non-root u is articulation point iff low[child] >= disc[u]. Edge (u, v) is bridge iff low[v] > disc[u].",
                "rubric": [
                    "Hopcroft-Tarjan low-link recurrence low[u] rigorously defined",
                    "Articulation point condition low[v] >= disc[u] for non-root and child count >= 2 for root proved",
                    "Bridge condition low[v] > disc[u] proved",
                    "5-vertex counterexample provided where bridge incident vertex of degree 1 is not an articulation point"
                ]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Minimum Edge Reversals to Reach Destination",
                "synopsis": "Model minimum edge reversals to connect s to t as a 0-1 shortest path problem on an auxiliary graph and solve in O(V + E) time using 0-1 BFS with a deque.",
                "hints": "For every edge (u, v) in E, add u -> v with weight 0 and v -> u with weight 1. Push weight-0 relaxations to front of deque and weight-1 relaxations to back.",
                "rubric": [
                    "Auxiliary graph construction: original edges get weight 0, reverse edges get weight 1",
                    "0-1 BFS deque invariant proved: deque contains vertices with distances d and d+1 only",
                    "Time complexity O(V + E) proved without priority queue overhead",
                    "Optimality of extracted minimum reversals path proved"
                ]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Shortest Paths with Weights {1, 2} in O(V + E) Time",
                "synopsis": "Design an O(V + E) single-source shortest path algorithm when edge weights are in {1, 2} using graph reduction with dummy vertices and Dial's bucket queue.",
                "hints": "Approach 1: split each weight-2 edge u -> v into u -> x_{uv} -> v with weight 1; run standard BFS in O(V + E). Approach 2: Dial's algorithm with 3 circular buckets.",
                "rubric": [
                    "Dummy vertex graph transformation adding at most |E| vertices detailed",
                    "Standard BFS execution on transformed unweighted graph proved optimal in O(V + E)",
                    "Dial's algorithm circular bucket array mod 3 invariant specified",
                    "Space and time complexity compared: Dial saves dummy vertex allocation"
                ]
            }
        ]
    },
    "00.4-elementary-algorithms.md": {
        "title": "Elementary Algorithms & Sorting",
        "module_id": "00.4",
        "folder": "elementary-algorithms",
        "is_diagnostic": False,
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "The Magic Index Problem",
                "synopsis": "Design an O(log n) binary search algorithm to find index i such that A[i] = i in a strictly increasing array, and prove monotonicity of g(i) = A[i] - i.",
                "hints": "Since A is strictly increasing integers, A[i+1] >= A[i] + 1. Thus g(i+1) = A[i+1] - (i+1) >= A[i] - i = g(i). If duplicates exist, magic index can be in either half.",
                "rubric": [
                    "Monotonicity proof of g(i) = A[i] - i completed using integer strict increase",
                    "Binary search elimination conditions: A[mid] > mid discards right, A[mid] < mid discards left",
                    "O(log n) worst-case time complexity derived via Master Theorem",
                    "Pathological duplicate counterexample (e.g. [-10, -5, 2, 2, 2, 3, 4, 7, 9, 12, 13]) showing Omega(n) lower bound"
                ]
            },
            {
                "num": 2, "tier": "Level 1",
                "title": "First Zero in a Monotone Binary Array",
                "synopsis": "Implement an O(log n) binary search to find the first 0 in a prefix of 1s followed by 0s, state its recurrence T(n) = T(n/2) + O(1), and solve via Master Theorem.",
                "hints": "Monotone predicate P(i) = (A[i] == 0). If A[mid] == 0, search left (high = mid). If A[mid] == 1, search right (low = mid + 1).",
                "rubric": [
                    "Monotone predicate P(i) = (A[i] == 0) clearly specified",
                    "Search window invariant first_zero in [low, high] maintained",
                    "Recurrence T(n) = T(n/2) + Theta(1) stated and solved yielding Theta(log n)",
                    "Boundary edge cases (all 1s, all 0s, single element) handled"
                ]
            },
            {
                "num": 3, "tier": "Level 2",
                "title": "Integer Square Root via Bisection",
                "synopsis": "Compute floor(sqrt(n)) in O(log n) time using binary search on the monotone predicate k^2 <= n without floating-point operations.",
                "hints": "Search space [0, n]. Monotone predicate: k^2 <= n is True then False. Find the greatest k where True. Update low = mid when mid^2 <= n, high = mid - 1 otherwise.",
                "rubric": [
                    "Search space [0, n] and monotone predicate k^2 <= n formulated",
                    "Pure integer arithmetic used avoiding floating point precision errors",
                    "Loop invariant low^2 <= n and (high + 1)^2 > n proved",
                    "Exact termination and O(log n) bit-complexity proved"
                ]
            },
            {
                "num": 4, "tier": "Level 2",
                "title": "Element Out of Place in Almost-Sorted Array",
                "synopsis": "Locate a single displaced element in an otherwise strictly sorted array in O(log n) time using divide-and-conquer binary search.",
                "hints": "Check mid against neighbors. If A[mid] > A[mid+1] or A[mid] < A[mid-1], inversion found. Otherwise, compare A[mid] against A[low] and A[high] to determine which half violates sortedness.",
                "rubric": [
                    "Divide-and-conquer search invariant identifying disordered half formulated",
                    "Local inversion checks (A[mid] > A[mid+1]) tested at each step",
                    "Strict window contraction high - low guaranteed",
                    "Total runtime O(log n) proved"
                ]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Linear-Time Sorting of Calendar Dates",
                "synopsis": "Sort n dates formatted as YYYYMMDD in O(n) linear time using multi-pass LSD Radix Sort across Day, Month, and Year fields.",
                "hints": "LSD order: Pass 1 by Day (1-31), Pass 2 by Month (1-12), Pass 3 by Year (1900-2099). Each pass must use a stable sorting algorithm like Counting Sort.",
                "rubric": [
                    "LSD hierarchical pass sequence: Day -> Month -> Year specified",
                    "Stability requirement of sub-routine proved essential to preserve lower-order sorted fields",
                    "Counting sort implementation with bounded range K <= 200 per pass detailed",
                    "Total runtime O(3(n + K)) = O(n) derived"
                ]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Unimodal Array Peak Location",
                "synopsis": "Find the peak index p in a unimodal array in O(log n) time by inspecting the discrete derivative A[mid+1] - A[mid] and solving the recurrence.",
                "hints": "If A[mid] < A[mid+1], slope is positive, peak is to the right (low = mid + 1). If A[mid] > A[mid+1], slope is negative, peak is at mid or left (high = mid).",
                "rubric": [
                    "Discrete gradient inspection A[mid] vs A[mid+1] formulated",
                    "Invariant p in [low, high] proved maintained across both branching cases",
                    "Recurrence T(n) = T(n/2) + O(1) solved yielding O(log n)",
                    "Boundary conditions n=3 and peak at indices 1 or n-2 verified"
                ]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Scientific Notation Numbers Sorting",
                "synopsis": "Sort an array of scientific notation numbers a.b * 10^c in O(n) time using two-pass stable Radix Sort on mantissa and exponent.",
                "hints": "Key value is dominated by exponent c in [0, 9]. For identical c, mantissa (10a + b) in [10, 99] determines order. Pass 1 sorts by mantissa; Pass 2 stably sorts by exponent.",
                "rubric": [
                    "Dominance hierarchy: exponent c primary, mantissa 10a + b secondary identified",
                    "Two-pass LSD Radix Sort using Counting Sort with bucket sizes 100 and 10 formulated",
                    "Sample trace on [122, 369, 332, 180, 486, 349, 326, 101] accurately computed",
                    "Overall linear time O(n) justified"
                ]
            },
            {
                "num": 8, "tier": "Level 4",
                "title": "Categorizing Movies by Genre with Few Classes",
                "synopsis": "Sort n movies by genre in O(n) time when the number of distinct genres k <= 10 << n using Counting Sort, and analyze stability.",
                "hints": "Pass 1: collect distinct genres and assign IDs 0..k-1 in O(n). Pass 2: count frequencies. Pass 3: prefix sums and stable placement. Total time O(n + k) = O(n).",
                "rubric": [
                    "Alphabet mapping pass from arbitrary genre strings to integer IDs 0..k-1 detailed",
                    "Counting sort three-phase execution (tally, prefix sum, backward placement) specified",
                    "Stability proof: backward scan in placement phase preserves original movie release order",
                    "Total time O(n + k) = O(n) and auxiliary space O(n + k) derived"
                ]
            },
            {
                "num": 9, "tier": "Level 4",
                "title": "Majority Element via Divide and Conquer",
                "synopsis": "Design an O(n log n) divide-and-conquer algorithm to find the majority element (> n/2) without hash tables, solve its recurrence, and contrast with Boyer-Moore voting.",
                "hints": "A majority element of A must be the majority element of at least one half A_L or A_R. Recurse on both halves, count candidate occurrences in O(n), return majority.",
                "rubric": [
                    "Pigeonhole principle majority inheritance proof across halves completed",
                    "Combine step: linear verification of at most 2 candidates in O(n) time",
                    "Recurrence T(n) = 2T(n/2) + 2n solved yielding Theta(n log n)",
                    "Boyer-Moore linear voting algorithm O(n) time and O(1) space contrast detailed"
                ]
            },
            {
                "num": 10, "tier": "Level 4",
                "title": "Optimizing Divide-and-Conquer Recurrences",
                "synopsis": "Determine the maximum integer A of subproblems of size n/4 with Theta(n^2) combine time such that T(n) = A T(n/4) + Theta(n^2) is strictly faster than Strassen's O(n^{log_2 7}).",
                "hints": "Critical exponent is log_4 A = (1/2) log_2 A. Set log_4 A < log_2 7 <=> log_2 A < 2 log_2 7 = log_2 49 <=> A < 49.",
                "rubric": [
                    "Master Theorem parameters a=A, b=4, f(n)=Theta(n^2) classified",
                    "Critical exponent log_4 A = (1/2) log_2 A derived",
                    "Inequality (1/2) log_2 A < log_2 7 solved for A < 49",
                    "Maximum integer concluded as A = 48, with Master Theorem Case 1 verified"
                ]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Constant-Time Interval Frequency Queries",
                "synopsis": "Preprocess an array with values in [0, K] in O(n + K) time to answer range frequency queries Query(a, b) = |{i : a <= A[i] <= b}| in strictly O(1) time.",
                "hints": "Compute histogram C[x] of frequencies, then prefix sum array P[x] = sum_{j=0}^x C[j]. Query(a, b) = P[b] - P[a-1] in O(1) time.",
                "rubric": [
                    "Histogram tally C of size K+1 computed in O(n) time",
                    "Prefix sum array P[x] = P[x-1] + C[x] precomputed in O(K) time",
                    "O(1) range query formula Query(a, b) = P[min(b, K)] - P[max(0, a-1)] verified",
                    "Boundary checks for a=0, b > K, and a > b handled"
                ]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "The Nuts and Bolts Matching Problem",
                "synopsis": "Match n distinct nuts to n distinct bolts in O(n log n) expected time using randomized Quicksort-style dual partitioning without direct nut-nut or bolt-bolt comparisons.",
                "hints": "Pick random bolt B; partition nuts into < B, = B, > B. The matching nut N is identified. Now use N as pivot to partition bolts into < N, = N, > N. Recurse on subproblems.",
                "rubric": [
                    "Prohibition of same-class comparisons strictly respected",
                    "Dual-pivot cross-partitioning mechanism detailed",
                    "Recurrence T(n) = 2T(n/2) + Theta(n) in expectation formulated",
                    "Expected time O(n log n) derived via randomized Quicksort isomorphism"
                ]
            },
            {
                "num": 13, "tier": "Level 5",
                "title": "Sorting n Presorted Elements with f(n) Unsorted Appended",
                "synopsis": "Analyze optimal sorting strategies for an array of n sorted elements followed by f(n) unsorted elements for f(n) = O(1), O(log n), and O(sqrt(n)).",
                "hints": "Strategy A: sort f(n) elements in O(f log f) then merge in O(n + f). Strategy B: binary insert each of f(n) elements in O(f(n) * (log n + n)) = O(n f(n)).",
                "rubric": [
                    "Strategy comparison: Sort-and-Merge O(n + f log f) vs Successive-Insertion O(n f)",
                    "Case f(n) = O(1): both yield O(n) linear time",
                    "Case f(n) = O(log n): Sort-and-Merge yields O(n + log n log log n) = O(n) time",
                    "Case f(n) = O(sqrt(n)): Sort-and-Merge yields O(n + sqrt(n) log n) = O(n) time, beating insertion"
                ]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "In-Place Interleaving Array Permutation",
                "synopsis": "Transform [C_1..C_n, D_1..D_n] into [C_1, D_1..C_n, D_n] in-place with O(1) auxiliary space in O(n log n) time using divide-and-conquer block rotations.",
                "hints": "For n = 2^k, partition into C_L, C_R, D_L, D_R each of size n/2. Swap C_R with D_L using in-place array reversal rotation. Recurse on [C_L, D_L] and [C_R, D_R].",
                "rubric": [
                    "Divide-and-conquer block decomposition into 4 equal quarters of size n/2 formulated",
                    "In-place cyclic block swap of C_R and D_L using 3 array reversals in O(n) time and O(1) space",
                    "Recurrence T(2n) = 2T(n) + O(n) formulated",
                    "Total runtime T(2n) = O(n log n) proved via Master Theorem"
                ]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Optimal Group Testing & Information Lower Bound",
                "synopsis": "Prove that identifying 1 infected sample out of n requires at least ceil(log_2 n) tests, design an adaptive bisection protocol, and design a non-adaptive binary matrix testing protocol.",
                "hints": "Decision tree has n leaves; binary queries have height >= ceil(log_2 n). Non-adaptive protocol: assign each sample a log_2 n-bit binary ID; test j pools all samples whose j-th bit is 1.",
                "rubric": [
                    "Information-theoretic lower bound log_2(n) proved from decision tree height",
                    "Adaptive binary splitting protocol achieving ceil(log_2 n) tests specified",
                    "Non-adaptive parallel pooling matrix constructed from binary column encodings",
                    "Single-day parallel test decoding proof via bitwise reconstruction completed"
                ]
            }
        ]
    },
    "00.5-diagnostic-exercises.md": {
        "title": "Diagnostic Assessment",
        "module_id": "00.5",
        "folder": "diagnostic-exercises",
        "is_diagnostic": True,
        "exercises": [
            {
                "num": 1, "tier": "Level 0",
                "title": "Master Theorem and Asymptotic Growth Hierarchy",
                "synopsis": "Rank 7 functions in strictly non-decreasing asymptotic growth order, and solve recurrence T(n) = 8T(n/4) + n sqrt(n) with base case T(1) = 1 via Master Theorem.",
                "hints": "Simplify: g_2(n) = 2^{log_2 n} = n, g_4(n) = n^2. Growth order: sqrt(n) log n < n < n log^3 n < n^2 < n^{log_2 7} < 2^n < n!. T(n) has a=8, b=4, c_crit=1.5, f(n)=n^{1.5} (Case 2).",
                "rubric": [
                    "All 7 functions simplified and strictly ranked without ties",
                    "Strict asymptotic separation f_i = o(f_{i+1}) proved across all adjacent pairs",
                    "Master Theorem parameters a=8, b=4, c_crit=log_4 8 = 1.5 correctly identified",
                    "Case 2 (k=0) applied yielding tight bound Theta(n^{1.5} log n) = Theta(n sqrt(n) log n)"
                ]
            },
            {
                "num": 2, "tier": "Level 0",
                "title": "BFS Shortest Paths vs. DFS Traversal Invariants",
                "synopsis": "Prove that |d_BFS[u] - d_BFS[v]| <= 1 for all edges in an unweighted undirected graph, and prove that no cross edges can exist in an undirected DFS tree.",
                "hints": "BFS: when earlier endpoint u is dequeued, v is either already discovered (diff <= 1) or enqueued with d[v] = d[u] + 1. DFS: when first endpoint u is visited, edge (u, v) is explored before u finishes.",
                "rubric": [
                    "BFS queue distance monotonicity invariant stated",
                    "Proof that |d_BFS[u] - d_BFS[v]| in {0, 1} for all edges (u, v) completed",
                    "DFS exploration order analyzed: edge between subtrees must be traversed upon discovering first endpoint",
                    "Impossibility of cross edges in undirected DFS forests concluded"
                ]
            },
            {
                "num": 3, "tier": "Level 1",
                "title": "Monotone Predicate Binary Search on Continuous Domain",
                "synopsis": "Design a binary bisection algorithm to compute the cube root of C > 0 within absolute error epsilon without library functions, and calculate required iterations.",
                "hints": "Search interval [0, max(1.0, C)]. Predicate: m^3 <= C. Bisection halves interval width at each step. Number of steps k satisfies (R - L) / 2^k <= epsilon.",
                "rubric": [
                    "Initial bounding interval [0, max(1.0, C)] handling C < 1 and C >= 1 formulated",
                    "Monotone predicate m^3 <= C evaluated using pure multiplications",
                    "Exact iteration count formula k = ceil(log_2(max(1.0, C) / epsilon)) derived",
                    "Absolute error bound |x^* - C^{1/3}| <= epsilon guaranteed upon termination"
                ]
            },
            {
                "num": 4, "tier": "Level 1",
                "title": "Amortized Analysis of Dynamic Array with Asymmetric Thresholds",
                "synopsis": "Construct a potential function Phi for a dynamic array doubling at n = C and halving at n <= C/3, proving O(1) amortized costs and explaining thrashing.",
                "hints": "Balanced state is alpha = 1/2. Piecewise potential: Phi = 2n - C (n >= C/2), Phi = C/2 - n (scaled to cover halving at C/3). Halving at C/2 thrashes under alternating insert/delete.",
                "rubric": [
                    "Piecewise potential function Phi(n, C) defined with Phi >= 0 everywhere verified",
                    "Append amortized cost c_hat = c + Delta Phi <= 3 = O(1) proved",
                    "Pop amortized cost c_hat = O(1) proved for both non-resizing and halving transitions",
                    "Thrashing mechanism of naive C/2 halving threshold documented"
                ]
            },
            {
                "num": 5, "tier": "Level 2",
                "title": "Internal vs. External Iterator Semantics for Linked Lists",
                "synopsis": "Implement internal callback visitor and stateful external cursor iterators for SinglyLinkedList, and demonstrate internal iterator early termination.",
                "hints": "Internal iterator: passes each item to callback, breaks when callback returns False. External iterator: maintains current and prev pointers for O(1) insert/remove.",
                "rubric": [
                    "Internal iterator callback loop with early termination implemented",
                    "External iterator with has_next, current, next, insert, remove implemented",
                    "Predecessor pointer maintenance for O(1) removal in singly linked list verified",
                    "sum_even_until_negative client function successfully implemented via internal iterator"
                ]
            },
            {
                "num": 6, "tier": "Level 2",
                "title": "Topological Sort & Critical Path Task Scheduling",
                "synopsis": "Compute earliest task completion times and total pipeline duration (Critical Path) in a task prerequisite DAG in O(V + E) time via topological sorting.",
                "hints": "ECT[v] = d(v) + max_{(u, v) in E} ECT[u]. Since G is a DAG, evaluate ECT in topological order. Critical path length is max_{v} ECT[v].",
                "rubric": [
                    "Dynamic programming recurrence ECT[v] = d(v) + max_{(u, v) in E} ECT[u] formulated",
                    "Topological sorting order evaluation proved cycle-free and correct"
                    "Critical path length identified as maximum ECT across all sink nodes",
                    "Total runtime O(V + E) and space O(V) derived"
                ]
            },
            {
                "num": 7, "tier": "Level 2",
                "title": "Multi-Key Stable Sorting via Radix Sort",
                "synopsis": "Sort student records by GPA (descending), Exam1 (descending), and student_id (ascending) in strictly O(n) linear time using stable Counting Sort passes.",
                "hints": "Pass 1: student_id ascending (tie-breaker). Pass 2: exam1 descending (inverted key 100 - exam1). Pass 3: gpa descending (inverted key 10 - gpa). Each pass is stable Counting Sort.",
                "rubric": [
                    "Least Significant Key to Most Significant Key pass order established",
                    "Descending sort adaptation via key inversion (10 - gpa, 100 - exam1) detailed",
                    "Counting sort stability verified to preserve secondary and tertiary rankings",
                    "Overall linear running time O(n + K_1 + K_2 + K_3) = O(n) proved"
                ]
            },
            {
                "num": 8, "tier": "Level 3",
                "title": "AVL Tree Height-Balance Invariant & Rotation Trace",
                "synopsis": "State the AVL height-balance invariant, trace step-by-step insertions of [40, 20, 10, 25, 30, 22] identifying LL, RR, LR, RL rotations, and bound maximum height.",
                "hints": "Inserting 10 causes LL imbalance at 40 (rotate right). Inserting 30 causes LR imbalance at 20 (rotate left at child, right at root). Height is bounded by 1.44 log_2 n.",
                "rubric": [
                    "AVL height-balance invariant |bf(v)| <= 1 formally stated",
                    "LL rotation at node 40 after inserting 10 traced with new root 20",
                    "LR rotation at node 20 after inserting 30 traced",
                    "Maximum height bound h < 1.4404 log_2(n + 2) - 0.3277 derived via Fibonacci numbers"
                ]
            },
            {
                "num": 9, "tier": "Level 3",
                "title": "Condensation DAG & Reachability in Tarjan's SCC",
                "synopsis": "Prove the condensation graph G^SCC is always a DAG, prove that a unique source SCC contains mother vertices, and analyze multiple source components.",
                "hints": "A cycle in G^SCC would mean all SCCs in the cycle can mutually reach each other, contradicting maximality of SCCs. If multiple sources exist, no vertex can reach both.",
                "rubric": [
                    "Acyclicity proof of condensation graph G^SCC completed by contradiction",
                    "Proof that every vertex in a unique source component is a mother vertex completed",
                    "Proof that multiple source components prevent the existence of any mother vertex completed",
                    "Linear-time SCC algorithm connection (Tarjan / Kosaraju) detailed"
                ]
            },
            {
                "num": 10, "tier": "Level 3",
                "title": "Floyd's Linear-Time Heapify Proof",
                "synopsis": "Prove that Floyd's bottom-up heapify runs in O(n) time by evaluating the arithmetic-geometric series sum h / 2^h, and explain why n sifts-up takes Theta(n log n).",
                "hints": "There are <= ceil(n / 2^{h+1}) nodes at height h. Work is sum (n / 2^{h+1}) * O(h) = O(n sum h / 2^h). Sum h / 2^h = 2. Sifting up has n/2 leaves moving up log n steps.",
                "rubric": [
                    "Node count bound at height h (at most n / 2^{h+1}) stated",
                    "Arithmetic-geometric series S = sum_{h=0}^infty h / 2^h evaluated to exactly 2",
                    "Total comparison bound <= 2n * sum (h / 2^h) = O(n) proved",
                    "Failure of top-down insertion sift-up analyzed: leaf count n/2 * log n = Theta(n log n)"
                ]
            },
            {
                "num": 11, "tier": "Level 4",
                "title": "Exchange Argument for Minimum Spanning Trees",
                "synopsis": "Evaluate whether an edge not being the heaviest in SOME cycle guarantees inclusion in the MST, and construct a minimal counterexample graph.",
                "hints": "The condition is FALSE. An edge e can be non-heaviest in cycle C_1, but heaviest in another cycle C_2, excluding it from the MST. Minimal counterexample: diamond graph or K_4.",
                "rubric": [
                    "Cycle Property correctly applied: only being NOT the heaviest in ALL cycles matters",
                    "Claim refuted: non-heaviest in SOME cycle is insufficient",
                    "Concrete minimal counterexample graph with explicit edge weights constructed",
                    "MST computed showing the edge is excluded despite satisfying the condition"
                ]
            },
            {
                "num": 12, "tier": "Level 4",
                "title": "Bellman-Ford Negative Cycle Extraction",
                "synopsis": "Prove that relaxability on the |V|-th iteration of Bellman-Ford certifies a negative cycle, and design an algorithm to extract the exact vertex cycle in O(V) time.",
                "hints": "Trace parent pointers backwards from relaxed vertex for |V| steps. By Pigeonhole Principle, a cycle must be repeated. Traverse cycle to output vertex sequence.",
                "rubric": [
                    "Proof that relaxation on iteration |V| implies negative cycle reachable from source completed",
                    "Parent pointer tracing algorithm following |V| steps back formulated",
                    "Pigeonhole principle justification guaranteeing cycle detection in |V| steps stated",
                    "Cycle extraction in O(V) time and O(V) space proved"
                ]
            },
            {
                "num": 13, "tier": "Level 4",
                "title": "Hopcroft-Tarjan Articulation Point Criterion Proof",
                "synopsis": "Prove the non-root articulation point criterion lowlink[v] >= discovery[u] in DFS trees, and explain why the root node requires a distinct criterion.",
                "hints": "If lowlink[v] >= discovery[u], no node in subtree T_v has a back-edge to a proper ancestor of u. Removing u isolates T_v. Root requires >= 2 DFS tree children.",
                "rubric": [
                    "DFS tree edge classification (tree vs back edges) established",
                    "Subtree isolation proof under lowlink[v] >= discovery[u] completed",
                    "Root node exception: root is articulation point iff it has >= 2 children in DFS tree proved",
                    "Failure of non-root criterion on root node illustrated"
                ]
            },
            {
                "num": 14, "tier": "Level 5",
                "title": "Information-Theoretic Lower Bound for Ternary Search",
                "synopsis": "Construct the decision tree for ternary search, prove the worst-case comparison lower bound, and explain why binary search is practically faster despite ternary splitting.",
                "hints": "Ternary decision tree divides space into 3 parts with 2 comparisons per step. Total comparisons: 2 * log_3 n = (2 / log_2 3) log_2 n approx 1.26 log_2 n > 1.0 log_2 n.",
                "rubric": [
                    "Ternary search decision tree model with ternary branching constructed",
                    "Lower bound height log_3(n) proved from leaf count >= n",
                    "Comparison accounting: 2 comparisons per level yields (2 / log_2 3) log_2 n approx 1.262 log_2 n",
                    "Binary search comparison advantage (1.00 log_2 n) proved superior in operation count"
                ]
            },
            {
                "num": 15, "tier": "Level 5",
                "title": "Cumulative Synthesis: Dual-Heap Running Median & Graph Bottleneck Paths",
                "synopsis": "Integrate Dual-Heap Running Median (O(log n) insert, O(1) query) with Maximum Bottleneck Paths on networks via modified Dijkstra and Kruskal's Maximum Spanning Tree.",
                "hints": "Dual heap maintains max(H_low) <= min(H_high) and size balance. Bottleneck path max_{P} min_{e in P} c(e): Dijkstra relaxation dist[v] = max(dist[v], min(dist[u], c(u, v))).",
                "rubric": [
                    "Dual-heap running median state invariants and balance restoration detailed",
                    "Modified Dijkstra formulation with Max-Heap for bottleneck path derived",
                    "Kruskal's Maximum Spanning Tree equivalence for bottleneck paths proved",
                    "Complexity comparison: O((V + E) log V) Dijkstra vs O(E log V) Kruskal established"
                ]
            }
        ]
    }
}

def generate_file(filename, data):
    title = data["title"]
    mod_id = data["module_id"]
    folder = data["folder"]
    exercises = data["exercises"]
    is_diag = data.get("is_diagnostic", False)
    
    prob_link = f"../../../00-prerequisites/{folder}/problems.md" if is_diag else f"../../../00-prerequisites/{folder}/exercises/problems.md"
    sol_link = f"../../../00-prerequisites/{folder}/solutions.md" if is_diag else f"../../../00-prerequisites/{folder}/exercises/solutions.md"
    theory_link = f"../../../00-prerequisites/{folder}/theory/fundamentals.md"
    if is_diag:
        theory_link = "../../../00-prerequisites/mathematical-foundations/theory/fundamentals.md"
    
    lines = []
    lines.append(f"# Student Solution Scratchpad: {title}")
    lines.append("")
    lines.append(f"**Module**: `{mod_id}` — Stage 00: Prerequisites  ")
    lines.append(f"**Curriculum Scale**: 15 Scaffolded Exercises across Pedagogical Tiers (`Level 0` through `Level 5`).  ")
    lines.append(f"**Problem Suite**: [`problems.md`]({prob_link})  ")
    lines.append(f"**Reference Solutions**: [`solutions.md`]({sol_link})  ")
    lines.append(f"**Foundational Theory**: [`theory/fundamentals.md`]({theory_link})  ")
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
        lines.append(f"- **Prerequisite Theory**: [`theory/fundamentals.md`]({theory_link})")
        lines.append(f"- **Problem Specification**: [`problems.md#problem-{ex['num']}`]({prob_link}#problem-{ex['num']})")
        lines.append(f"- **Canonical Solution**: [`solutions.md#solution-{ex['num']}`]({sol_link}#solution-{ex['num']})")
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
        lines.append("[Step 1: Base Case / Input Setup / Quantifier Analysis]")
        lines.append("")
        lines.append("[Step 2: Recursive Step / Transition / Invariant Maintenance / Exchange Argument]")
        lines.append("")
        lines.append("[Step 3: Termination Condition, Asymptotic Bound & Complexity Derivation]")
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
    lines.append("After completing the exercise suite and comparing your answers against [`solutions.md`](" + sol_link + "), document your key discoveries:")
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
    
    print("SUCCESS: 5 Stage 00 Prerequisites student solution scratchpads enriched.")
    for item in report:
        print(f"  - {item['file']}: {item['lines']} lines, {item['bytes']} bytes")

if __name__ == "__main__":
    main()
