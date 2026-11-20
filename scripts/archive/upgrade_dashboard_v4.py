#!/usr/bin/env python3
"""
upgrade_dashboard_v4.py
Comprehensive upgrade of index.html:
1. Purge all emojis, replacing with austere, dignified academic markers.
2. Expand Multiverse to all 12 branches (adding log, phys, opt, verif).
3. Embed updated 41-node study-path.json.
4. Overhaul View B into a Layered Topological DAG with SVG Bézier arrows,
   topological ordering, rarity badges, and dependency ancestor trails.
"""

import json
import re

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    with open('data/study-path.json', 'r', encoding='utf-8') as f:
        sp_data = json.load(f)
        sp_json_str = json.dumps(sp_data)

    # 1. Purge emojis across the entire index.html
    emoji_replacements = [
        ('<span>\U0001f30c Multiverse Universe (The Loki / Avengers Timeline)</span>',
         '<span>◈ Multiverse Universe: The Algorithmic Nexus</span>'),
        ('<span>\U0001f5fa️ View B: Study Roadmap</span>',
         '<span>§ View B: Topological Study Roadmap</span>'),
        ('<span>\u23f3 View A: Historical Timeline</span>',
         '<span>¶ View A: Historical Timeline</span>'),
        ('\U0001f393 Student Workspace', '[WORK] Student Workspace'),
        ('\U0001f4d6 Repository Guide', '[DOCS] Repository Guide'),
        ('\U0001f39e️ HTML Lecture Slides', '[SLIDES] HTML Lecture Slides'),
        ('\U0001f9ed Curriculum Map', '[MAP] Curriculum Map'),
        ('\U0001f4da Bibliography', '[BIB] Bibliography'),
        ('\U0001f50d Math Audit', '[AUDIT] Math Audit'),
        ('\u2600\ufe0f / \U0001f319 Theme', '◑ Theme'),
        ('\U0001f319 Dark', '◑ Dark'),
        ('\u2600\ufe0f Light', '◑ Light'),
        ('<h2>\U0001f30c The Multiverse of Algorithmic Theory: The Sacred Timeline &amp; 8 Nexus Branches</h2>',
         '<h2>◈ The Multiverse of Algorithmic Theory: Central Spine &amp; 12 Nexus Disciplines</h2>'),
        ('Classical Theory of Algorithms is the golden <strong>Sacred Timeline</strong> (Divide &amp; Conquer → Greedy → DP → LP → Flows → Reductions → Approx → Randomized).\n          At critical mathematical junction points, reality fractures into <strong>8 vibrant disciplinary universes</strong>.',
         'Classical Theory of Algorithms is the golden <strong>Central Spine</strong> (Divide &amp; Conquer → Greedy → DP → LP → Flows → Reductions → Approx → Randomized).\n          At critical mathematical junction points, theoretical computer science radiates into <strong>12 specialized disciplinary branches</strong>.'),
        ('\U0001f31f All 8 Nexus Disciplines', '[ALL] All 12 Nexus Disciplines'),
        ('\U0001f31f All Nexus Branches', '[ALL] All 12 Nexus Disciplines'),
        ('\U0001fa99 Economics &amp; Game Theory', '[ECON] Economics &amp; Game Theory'),
        ('\U0001fa99 Algorithmic Game Theory &amp; Economics', '[ECON] Economics &amp; Game Theory'),
        ('\U0001f9ec Biology &amp; Evolutionary', '[BIO] Biology &amp; Evolutionary'),
        ('\U0001f9ec Evolutionary Algorithms &amp; Biology', '[BIO] Biology &amp; Evolutionary'),
        ('\u269b\ufe0f Physics &amp; Quantum', '[QTM] Physics &amp; Quantum'),
        ('\u269b\ufe0f Quantum Algorithms &amp; Physics', '[QTM] Physics &amp; Quantum'),
        ('\U0001f9e0 Cognitive Science &amp; RL', '[COG] Cognitive Science &amp; RL'),
        ('\U0001f9e0 Reinforcement Learning &amp; Cognitive Science', '[COG] Cognitive Science &amp; RL'),
        ('\U0001f4d0 Algebra &amp; Lattice Crypto', '[ALG] Algebra &amp; Lattice Crypto'),
        ('\U0001f4d0 Algebra, Number Theory &amp; Cryptography', '[ALG] Algebra &amp; Lattice Crypto'),
        ('\U0001f4e1 Information Theory', '[INF] Information Theory'),
        ('\U0001f4e1 Information Theory &amp; Compression', '[INF] Information Theory'),
        ('\U0001f310 Distributed Consensus', '[DIST] Distributed Consensus'),
        ('\U0001f310 Distributed Systems &amp; Consensus', '[DIST] Distributed Consensus'),
        ('\U0001f310 Geometry &amp; TDA', '[GEOM] Geometry &amp; TDA'),
        ('\U0001f310 Computational Geometry &amp; TDA', '[GEOM] Geometry &amp; TDA'),
        ('\U0001f4d8 Module Overview', '[DOC] Overview'),
        ('\U0001f4d0 Theory & Proofs', '[THM] Theory &amp; Proofs'),
        ('\u270d\ufe0f Problems (Lv 0–5)', '[EX] Problems (Lv 0–5)'),
        ('\u2705 Full Solutions', '[SOL] Full Solutions'),
        ('\U0001f40d Python Code', '[PY] Python Code'),
        ('\U0001f39e️ HTML Slides', '[SLI] HTML Slides'),
        ('\U0001f39e️ Launch Lecture Slides', '[SLI] Launch Lecture Slides'),
        ('\U0001f5fa️ View in Study Roadmap', '[MAP] View in Study Roadmap'),
        ('\U0001f4d6 Open Complete Branch Monograph', '[MONO] Open Complete Branch Monograph'),
        ('\U0001f517 Open Primary Paper', '[DOI] Open Primary Paper'),
        ('\u26a1 Rarity:', '[RARITY]'),
        ('\u27a1\ufe0f', '→'),
        ('\u2b05\ufe0f', '←'),
        ('\u26a1', '‖'),
        ('\U0001f4c2', '[DIR]'),
    ]

    for target, repl in emoji_replacements:
        html = html.replace(target, repl)

    # Add the 4 new toolbar buttons to the multiverse filter group
    old_toolbar_end = '<button class="branch-btn" data-branch="geom" onclick="filterMultiverseBranch(\'geom\')">[GEOM] Geometry &amp; TDA</button>'
    new_toolbar_buttons = (
        '<button class="branch-btn" data-branch="geom" onclick="filterMultiverseBranch(\'geom\')">[GEOM] Geometry &amp; TDA</button>\n'
        '            <button class="branch-btn" data-branch="log" onclick="filterMultiverseBranch(\'log\')">[LOG] Proof Complexity &amp; PCP</button>\n'
        '            <button class="branch-btn" data-branch="phys" onclick="filterMultiverseBranch(\'phys\')">[PHYS] Statistical Physics &amp; Spin Glasses</button>\n'
        '            <button class="branch-btn" data-branch="opt" onclick="filterMultiverseBranch(\'opt\')">[OPT] Continuous Optimization &amp; Info Geometry</button>\n'
        '            <button class="branch-btn" data-branch="verif" onclick="filterMultiverseBranch(\'verif\')">[VERIF] Formal Verification &amp; SMT</button>'
    )
    if old_toolbar_end in html:
        html = html.replace(old_toolbar_end, new_toolbar_buttons)

    # 2. Embed updated study-path.json
    tag_start = '<script id="embedded-study-path-data" type="application/json">'
    p1 = html.find(tag_start)
    if p1 != -1:
        p2 = html.find('</script>', p1)
        html = html[:p1] + tag_start + sp_json_str + html[p2:]
        print('Updated embedded study-path.json in HTML')

    # 3. Update MULTIVERSE_DATA with the 4 new branches
    new_branches_data = [
        {
            'id': 'log',
            'name': 'Proof Complexity, Logic & Interactive Proof Systems',
            'code': 'LOG',
            'color': '#ec4899',
            'glow': 'rgba(236, 72, 153, 0.45)',
            'icon': '[LOG]',
            'divergenceAngle': '15°',
            'distance': 'Ultra-Deep Theoretical Core',
            'rootNodeId': 'ST-6',
            'monographPath': '03-beyond-tda/branches/09-proof-complexity-and-interactive-proofs.md',
            'description': 'Propositional proof systems, the Cook-Reckhow program (NP = coNP), Interactive Proofs (IP = PSPACE), Probabilistically Checkable Proofs (PCP Theorem), Dinur expander walks, and quantum MIP* = RE undecidability.',
            'milestones': [
                {
                    'id': 'LOG-1',
                    'title': 'Cook-Reckhow Propositional Proof Complexity',
                    'authors': 'Stephen Cook, Robert Reckhow (1979)',
                    'doi': '10.2307/2273446',
                    'summary': 'Establishes that NP = coNP iff there exists a propositional proof system admitting polynomial-size proofs for all tautologies, framing the propositional P vs NP program.',
                    'rarity': 'Level 4 · Specialized Theory',
                    'applications': 'Automated theorem proving, SAT solver proof certificates (DRAT/LRAT), proof search complexity.'
                },
                {
                    'id': 'LOG-2',
                    'title': 'Interactive Proofs & Shamir\'s IP = PSPACE',
                    'authors': 'Goldwasser, Micali, Rackoff (1985); Lund et al. (1990); Adi Shamir (1992)',
                    'doi': '10.1145/146585.146609',
                    'summary': 'Proves that dynamic interaction with randomized verification elevates proof verification from NP to PSPACE via polynomial arithmetization and the Sum-Check protocol.',
                    'rarity': 'Level 5 · Core Complexity Frontier',
                    'applications': 'Succinct non-interactive arguments (SNARKs), zero-knowledge rollup scalability, delegated cloud computation.'
                },
                {
                    'id': 'LOG-3',
                    'title': 'Combinatorial PCP Theorem via Expander Walks',
                    'authors': 'Irit Dinur (2007)',
                    'doi': '10.1145/1255443.1255453',
                    'summary': 'Provides a purely combinatorial proof of the PCP Theorem by amplifying constraint dissatisfaction along expander random walks without algebraic arithmetization.',
                    'rarity': 'Level 5 · Breakthrough Milestone',
                    'applications': 'Hardness of approximation thresholds, holographic proof systems, fast spot-checking verifiers.'
                },
                {
                    'id': 'LOG-4',
                    'title': 'Sum-of-Squares / Lasserre Hierarchy & Pseudo-Expectations',
                    'authors': 'Jean-Bernard Lasserre (2001); Monique Laurent (2009)',
                    'doi': '10.1137/S1052623400366802',
                    'summary': 'Defines the SDP hierarchy of pseudo-expectations over multivariate polynomials, establishing the strongest known semi-algebraic convex relaxations for NP-hard problems.',
                    'rarity': 'Level 5 · Advanced Polyhedral Theory',
                    'applications': 'Tensor decomposition, robust statistics, subexponential algorithms for Unique Games.'
                },
                {
                    'id': 'LOG-5',
                    'title': 'Quantum Interactive Proofs: MIP* = RE',
                    'authors': 'Zhengfeng Ji, Anand Natarajan, Thomas Vidick, John Wright, Henry Yuen (2020)',
                    'doi': '10.1145/3406325.3451000',
                    'summary': 'Proves that multi-prover interactive proofs with shared quantum entanglement can verify the Halting Problem, refuting Connes\' Embedding Conjecture and Tsirelson\'s Problem.',
                    'rarity': 'Level 5+ · Frontier Unsolved Resolved',
                    'applications': 'Quantum cryptography, non-local EPR testing, mathematical foundations of operator algebras.'
                }
            ]
        },
        {
            'id': 'phys',
            'name': 'Statistical Physics, Spin Glasses & Random Structures',
            'code': 'PHYS',
            'color': '#06b6d4',
            'glow': 'rgba(6, 182, 212, 0.45)',
            'icon': '[PHYS]',
            'divergenceAngle': '35°',
            'distance': 'Physical Isomorphism / Equilibrium Measure Duality',
            'rootNodeId': 'ST-8',
            'monographPath': '03-beyond-tda/branches/10-statistical-physics-and-random-structures.md',
            'description': 'Combinatorial optimization as spin glass ground states, Gibbs-Boltzmann measures, phase transitions (clustering, condensation, freezing), algorithmic Lovász Local Lemma, and the Overlap Gap Property.',
            'milestones': [
                {
                    'id': 'PHYS-1',
                    'title': 'Cavity Method & Survey Propagation for Random SAT',
                    'authors': 'Marc Mézard, Giorgio Parisi, Riccardo Zecchina (2002)',
                    'doi': '10.1126/science.1073287',
                    'summary': 'Introduces 1-RSB cavity equations and Survey Propagation, discovering that random constraint satisfaction problems undergo a geometric clustering phase transition before unsatisfiability.',
                    'rarity': 'Level 4 · Interdisciplinary Frontier',
                    'applications': 'Heuristic solving of huge random SAT instances, LDPC decoding, error-correcting codes.'
                },
                {
                    'id': 'PHYS-2',
                    'title': 'Algorithmic Lovász Local Lemma via Entropy Compression',
                    'authors': 'Robin A. Moser, Gábor Tardos (2010)',
                    'doi': '10.1145/1667053.1667060',
                    'summary': 'Transforms the non-constructive probabilistic Lovász Local Lemma into an efficient polynomial-time algorithm using witness tree entropy compression.',
                    'rarity': 'Level 4 · Algorithmic Masterpiece',
                    'applications': 'Graph coloring, hypergraph transversal, packet routing with guaranteed collision-free schedules.'
                },
                {
                    'id': 'PHYS-3',
                    'title': 'Spectral Independence & Optimal Glauber Mixing',
                    'authors': 'Nima Anari, Kuikui Liu, Shayan Oveis Gharan (2020)',
                    'doi': '10.1109/FOCS46739.2020.00038',
                    'summary': 'Establishes that spectral independence of influence matrices implies O(n log n) mixing of Glauber dynamics for sampling spin systems on high-dimensional expanders.',
                    'rarity': 'Level 5 · Modern Breakthrough',
                    'applications': 'Markov chain Monte Carlo sampling, partition function counting, molecular simulation.'
                },
                {
                    'id': 'PHYS-4',
                    'title': 'Proof of the Random k-SAT Satisfiability Threshold',
                    'authors': 'Jian Ding, Allan Sly, Nike Sun (2015)',
                    'doi': '10.4007/annals.2015.182.3.4',
                    'summary': 'Rigorously confirms the statistical physics prediction of the satisfiability threshold for random k-SAT at large k using second-moment interpolation and cavity calculations.',
                    'rarity': 'Level 5 · Advanced Mathematical Physics',
                    'applications': 'Phase transition mathematics, threshold phenomena in random graphs, average-case complexity.'
                },
                {
                    'id': 'PHYS-5',
                    'title': 'The Overlap Gap Property as an Algorithmic Barrier',
                    'authors': 'David Gamarnik (2021)',
                    'doi': '10.1073/pnas.2108492118',
                    'summary': 'Formalizes the Overlap Gap Property (OGP), proving that clustering of near-optimal solutions rigorously rules out local search, MCMC, and low-degree polynomial algorithms.',
                    'rarity': 'Level 5 · Meta-Complexity Barrier',
                    'applications': 'Average-case lower bounds, hardness of random optimization, limits of message-passing algorithms.'
                }
            ]
        },
        {
            'id': 'opt',
            'name': 'Continuous Optimization & Information Geometry',
            'code': 'OPT',
            'color': '#eab308',
            'glow': 'rgba(234, 179, 8, 0.45)',
            'icon': '[OPT]',
            'divergenceAngle': '15°',
            'distance': 'Differential Geometric Optimization',
            'rootNodeId': 'ST-4',
            'monographPath': '03-beyond-tda/branches/11-continuous-optimization-and-information-geometry.md',
            'description': 'Continuous and geometric optimization: self-concordant barrier dynamics for interior-point methods, Riemannian gradient descent on matrix manifolds, natural gradients, and Wasserstein gradient flows.',
            'milestones': [
                {
                    'id': 'OPT-1',
                    'title': 'Self-Concordant Barriers for Interior-Point Polynomial Methods',
                    'authors': 'Yurii Nesterov, Arkadii Nemirovski (1994)',
                    'doi': '10.1137/1.9781611970791',
                    'summary': 'Provides the foundational differential-geometric theory of self-concordant barriers, proving polynomial-time convergence of interior-point methods across general convex cones.',
                    'rarity': 'Level 4 · Optimization Bible',
                    'applications': 'Semidefinite programming, Second-Order Cone Programming (SOCP), financial portfolio optimization.'
                },
                {
                    'id': 'OPT-2',
                    'title': 'Optimization on Riemannian Matrix Manifolds',
                    'authors': 'P.-A. Absil, R. Mahony, R. Sepulchre (2008)',
                    'doi': '10.1515/9781400830244',
                    'summary': 'Develops intrinsic Riemannian gradient descent and Newton methods over Stiefel and Grassmannian manifolds using Levi-Civita connections and retraction maps.',
                    'rarity': 'Level 4 · Geometric Optimization',
                    'applications': 'Low-rank matrix completion, computer vision rotation tracking, orthogonal neural network training.'
                },
                {
                    'id': 'OPT-3',
                    'title': 'Natural Gradient Descent & Amari Information Geometry',
                    'authors': 'Shun-ichi Amari (1998)',
                    'doi': '10.1162/089976698300017746',
                    'summary': 'Defines optimization invariance under coordinate reparameterization using the Fisher Information Metric, creating the natural gradient descent framework.',
                    'rarity': 'Level 4 · Statistical Geometry',
                    'applications': 'Trust-region policy optimization (TRPO/PPO), variational Bayesian inference, foundation model pretraining.'
                },
                {
                    'id': 'OPT-4',
                    'title': 'Wasserstein Gradient Flows & Jordan-Kinderlehrer-Otto',
                    'authors': 'Richard Jordan, David Kinderlehrer, Felix Otto (1998)',
                    'doi': '10.1137/S0036141096310237',
                    'summary': 'Proves that the Fokker-Planck equation is the gradient flow of the free energy on the space of probability measures equipped with the 2-Wasserstein metric.',
                    'rarity': 'Level 5 · Advanced PDE / Optimal Transport',
                    'applications': 'Generative diffusion models, continuous-time MCMC, non-equilibrium statistical mechanics.'
                },
                {
                    'id': 'OPT-5',
                    'title': 'High-Dimensional Preconditioned Curvature: Shampoo, Sophia & Muon',
                    'authors': 'Vineet Gupta et al. (2018); Rohan Anil et al. (2020); Hong Liu et al. (2023); Keller Jordan (2024)',
                    'doi': '10.48550/arXiv.2002.09018',
                    'summary': 'Scales second-order optimization to trillion-parameter foundation models via Kronecker-factored preconditioning, clipped Hessians, and Newton-Schulz polar retractions.',
                    'rarity': 'Level 5 · Frontier ML Systems',
                    'applications': 'Trillion-parameter LLM pretraining, distributed optimizer memory reduction, fast convergence.'
                }
            ]
        },
        {
            'id': 'verif',
            'name': 'Formal Verification & Automated Reasoning',
            'code': 'VERIF',
            'color': '#3b82f6',
            'glow': 'rgba(59, 130, 246, 0.45)',
            'icon': '[VERIF]',
            'divergenceAngle': '15°',
            'distance': 'Logical & Meta-Algorithmic Core',
            'rootNodeId': 'ST-5',
            'monographPath': '03-beyond-tda/branches/12-formal-verification-and-automated-reasoning.md',
            'description': 'Proof assistants (Lean 4, Coq), SMT solving via DPLL(T) and Nelson-Oppen theory combination, Abstract Interpretation over complete lattices, Separation Logic, and Curry-Howard type theory.',
            'milestones': [
                {
                    'id': 'VERIF-1',
                    'title': 'Axiomatic Semantics & Dijkstra Weakest Preconditions',
                    'authors': 'C. A. R. Hoare (1969); Edsger W. Dijkstra (1976)',
                    'doi': '10.1145/363235.363259',
                    'summary': 'Introduces Hoare triples {P} C {Q} and predicate transformers wp(C, Q), establishing formal mathematical proof as the foundation of program correctness.',
                    'rarity': 'Level 3 · Foundational Pillar',
                    'applications': 'Deductive verification engines, loop invariant verification, automated correctness conditions.'
                },
                {
                    'id': 'VERIF-2',
                    'title': 'Abstract Interpretation & Galois Connections',
                    'authors': 'Patrick Cousot, Radhia Cousot (1977)',
                    'doi': '10.1145/512950.512973',
                    'summary': 'Formalizes semantic over-approximation using Galois connections (alpha, gamma) and widening/narrowing operators over complete lattices, guaranteeing termination of static analysis.',
                    'rarity': 'Level 4 · Static Analysis Core',
                    'applications': 'Airbus flight-control software certification (Astrée), compiler optimization, static bug detection.'
                },
                {
                    'id': 'VERIF-3',
                    'title': 'Nelson-Oppen Automated Theory Combination',
                    'authors': 'Greg Nelson, Derek C. Oppen (1979)',
                    'doi': '10.1145/357073.357079',
                    'summary': 'Designs the universal algorithm for combining decision procedures of disjoint stably infinite first-order theories via equality propagation, powering modern SMT solvers (Z3, CVC5).',
                    'rarity': 'Level 4 · Automated Deduction',
                    'applications': 'Hardware design equivalence checking, cryptographic protocol verification, SMT constraint solving.'
                },
                {
                    'id': 'VERIF-4',
                    'title': 'Separation Logic for Heap Mutation & Concurrency',
                    'authors': 'John C. Reynolds, Peter W. O\'Hearn (2001)',
                    'doi': '10.1109/LICS.2002.1029819',
                    'summary': 'Introduces the separating conjunction P * Q and the Frame Rule, enabling modular local reasoning about pointer manipulation and concurrent shared memory.',
                    'rarity': 'Level 5 · Advanced Logic',
                    'applications': 'Facebook Infer static analyzer, verified operating system kernels, smart contract reentrancy proofs.'
                },
                {
                    'id': 'VERIF-5',
                    'title': 'Interactive Theorem Provers & Certified Systems',
                    'authors': 'Gerwin Klein et al. (seL4 2009); Xavier Leroy (CompCert 2009); Leonardo de Moura (Lean 4 2021)',
                    'doi': '10.1145/1629575.1629596',
                    'summary': 'Proves total end-to-end mathematical correctness of microkernels (seL4) and C compilers (CompCert) down to binary assembly, enabling mechanized formalization of modern mathematics in Lean 4.',
                    'rarity': 'Level 5+ · Grand Software Challenge',
                    'applications': 'Mission-critical defense/aerospace kernels, verified cryptographic primitives, mechanized mathematical proofs.'
                }
            ]
        }
    ]

    # Parse and update MULTIVERSE_DATA
    m = re.search(r'const MULTIVERSE_DATA\s*=\s*(\{.*?\});\s*(?:/\*|let|const|function)', html, re.DOTALL)
    if m:
        mv_data = json.loads(m.group(1))
        existing_branch_ids = set(b['id'] for b in mv_data['branches'])
        for nb in new_branches_data:
            if nb['id'] not in existing_branch_ids:
                mv_data['branches'].append(nb)

        # Update trunk branchesOriginated
        trunk_map = {t['id']: t for t in mv_data['trunk']}
        if 'ST-4' in trunk_map and 'opt' not in trunk_map['ST-4']['branchesOriginated']:
            trunk_map['ST-4']['branchesOriginated'].append('opt')
        if 'ST-5' in trunk_map and 'verif' not in trunk_map['ST-5']['branchesOriginated']:
            trunk_map['ST-5']['branchesOriginated'].append('verif')
        if 'ST-6' in trunk_map and 'log' not in trunk_map['ST-6']['branchesOriginated']:
            trunk_map['ST-6']['branchesOriginated'].append('log')
        if 'ST-8' in trunk_map and 'phys' not in trunk_map['ST-8']['branchesOriginated']:
            trunk_map['ST-8']['branchesOriginated'].append('phys')

        mv_json_str = json.dumps(mv_data)
        html = html[:m.start()] + f'const MULTIVERSE_DATA = {mv_json_str};' + html[m.end()-len('function'):]
        print('Updated MULTIVERSE_DATA in HTML')

    # 4. Update branchGeometry in initMultiverse()
    old_geom_target = 'geom:   { startX: 310, startY: 430, endX: 1420, endY: 120,  cp1X: 620, cp1Y: 180, cp2X: 1080, cp2Y: 130 }'
    new_geom_replacement = (
        'geom:   { startX: 310, startY: 430, endX: 1420, endY: 120,  cp1X: 620, cp1Y: 180, cp2X: 1080, cp2Y: 130 },\n'
        '        log:    { startX: 1110, startY: 430, endX: 1340, endY: 80,   cp1X: 1160, cp1Y: 230, cp2X: 1260, cp2Y: 110 },\n'
        '        phys:   { startX: 1430, startY: 430, endX: 1520, endY: 760,  cp1X: 1440, cp1Y: 580, cp2X: 1490, cp2Y: 710 },\n'
        '        opt:    { startX: 790,  startY: 430, endX: 680,  endY: 80,   cp1X: 770,  cp1Y: 220, cp2X: 710,  cp2Y: 120 },\n'
        '        verif:  { startX: 950,  startY: 430, endX: 740,  endY: 750,  cp1X: 910,  cp1Y: 590, cp2X: 810,  cp2Y: 720 }'
    )
    if old_geom_target in html:
        html = html.replace(old_geom_target, new_geom_replacement)
        print('Updated branchGeometry with 4 new disciplines')

    # 5. Add Category selector and DAG SVG Canvas to View B in HTML
    old_roadmap_filter_target = '<div class="filter-group">\n          <label for="roadmap-track-select">Specialization Pathway</label>'
    new_roadmap_filter_addition = (
        '<div class="filter-group">\n'
        '          <label for="roadmap-category-select">Curriculum Line</label>\n'
        '          <select id="roadmap-category-select" class="filter-select" onchange="renderRoadmap()">\n'
        '            <option value="all">Unified (Central Spine + Multiverse Nexus)</option>\n'
        '            <option value="spine">Central Spine Only (FIUBA / Classical TDA Core)</option>\n'
        '            <option value="multiverse">Multiverse Radiations Only (Frontier Disciplines)</option>\n'
        '          </select>\n'
        '        </div>\n        ' + old_roadmap_filter_target
    )
    if old_roadmap_filter_target in html and 'roadmap-category-select' not in html:
        html = html.replace(old_roadmap_filter_target, new_roadmap_filter_addition)
        print('Added Category Selector to View B')

    # 6. Add SVG DAG Arrows layer into .roadmap-canvas-wrapper
    old_stage_grid_target = '<div id="roadmap-stage-columns" class="stage-grid"></div>'
    new_stage_grid_replacement = (
        '<div class="roadmap-dag-container" style="position:relative;width:100%;min-height:560px;">\n'
        '            <svg id="roadmap-dag-arrows-svg" style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:2;overflow:visible;">\n'
        '              <defs>\n'
        '                <marker id="dag-arrow-default" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">\n'
        '                  <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="rgba(148, 163, 184, 0.35)" />\n'
        '                </marker>\n'
        '                <marker id="dag-arrow-prereq" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">\n'
        '                  <path d="M 0 1 L 9 5 L 0 9 z" fill="#f59e0b" />\n'
        '                </marker>\n'
        '                <marker id="dag-arrow-unlock" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">\n'
        '                  <path d="M 0 1 L 9 5 L 0 9 z" fill="#10b981" />\n'
        '                </marker>\n'
        '              </defs>\n'
        '              <g id="dag-arrows-layer"></g>\n'
        '            </svg>\n'
        '            <div id="roadmap-stage-columns" class="stage-grid" style="position:relative;z-index:3;"></div>\n'
        '          </div>'
    )
    if old_stage_grid_target in html:
        html = html.replace(old_stage_grid_target, new_stage_grid_replacement)
        print('Added SVG DAG arrows container to View B')

    # Write output to index.html
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('Stage 1 of upgrade_dashboard_v4 complete.')

if __name__ == '__main__':
    main()
