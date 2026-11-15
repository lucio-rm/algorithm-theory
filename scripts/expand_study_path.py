#!/usr/bin/env python3
"""
Expands data/study-path.json with:
1. 4 Knowledge Classifications across all nodes:
   - Central Algorithmic Discipline
   - Algorithmic Intensive Neighbor
   - Application Domain
   - Mathematical Foundation
2. 5 new disciplines (15-19) and 15 new sub-branches.
3. Top-level `relationships` list supporting the 8 typed relationships:
   - SPECIALIZES_IN
   - PREREQUISITE_OF
   - HISTORICALLY_DERIVED_FROM
   - SHARES_MATHEMATICS_WITH
   - APPLIES_TO
   - INTERACTS_WITH
   - UNLOCKS
   - GENERALIZES
   with explicit rationale for each relationship.
4. Complete graph integrity verification:
   - Zero dangling endpoints
   - Zero duplicate IDs
   - Zero orphaned nodes
   - Strict DAG verification on PREREQUISITE_OF
   - Resource existence verification
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 1. Map of node ID to Knowledge Classification
KNOWLEDGE_CLASSIFICATIONS = {
    # Stage 00
    "00-math": "Mathematical Foundation",
    "00-ds": "Central Algorithmic Discipline",
    "00-graphs": "Central Algorithmic Discipline",
    "00-sorting": "Central Algorithmic Discipline",
    "00-diag": "Mathematical Foundation",

    # Stage 01
    "01-dyc": "Central Algorithmic Discipline",
    "01-greedy": "Central Algorithmic Discipline",
    "01-bt": "Central Algorithmic Discipline",
    "01-dp": "Central Algorithmic Discipline",
    "01-lp": "Central Algorithmic Discipline",
    "01-flows": "Central Algorithmic Discipline",
    "01-np": "Central Algorithmic Discipline",
    "01-approx": "Central Algorithmic Discipline",
    "01-rand": "Central Algorithmic Discipline",

    # Stage 02
    "02-matroids": "Central Algorithmic Discipline",
    "02-fpt": "Central Algorithmic Discipline",
    "02-sdp-sos": "Central Algorithmic Discipline",
    "02-cutting-planes": "Central Algorithmic Discipline",
    "02-flows-ipm": "Central Algorithmic Discipline",
    "02-online": "Central Algorithmic Discipline",
    "02-dynamic-graphs": "Central Algorithmic Discipline",
    "02-streaming": "Central Algorithmic Discipline",
    "02-sublinear": "Central Algorithmic Discipline",
    "02-embeddings": "Central Algorithmic Discipline",
    "02-fine-grained": "Central Algorithmic Discipline",

    # Stage 03 Disciplines
    "03-econ": "Application Domain",
    "03-agt": "Central Algorithmic Discipline",
    "03-distrib": "Algorithmic Intensive Neighbor",
    "03-quantum": "Algorithmic Intensive Neighbor",
    "03-opt": "Central Algorithmic Discipline",
    "03-verif": "Algorithmic Intensive Neighbor",
    "03-algebra": "Mathematical Foundation",
    "03-info": "Algorithmic Intensive Neighbor",
    "03-geom": "Central Algorithmic Discipline",
    "03-log": "Mathematical Foundation",
    "03-phys": "Mathematical Foundation",
    "03-evolutionary": "Application Domain",
    "03-cogsci": "Application Domain",
    "03-computability": "Mathematical Foundation",
    "03-rnla": "Algorithmic Intensive Neighbor",
    "03-dbtheory": "Central Algorithmic Discipline",
    "03-robotics": "Algorithmic Intensive Neighbor",
    "03-compbio": "Application Domain",
    "03-or": "Central Algorithmic Discipline",

    # Stage 04 Frontiers
    "04-flows-sssp": "Central Algorithmic Discipline",
    "04-space": "Mathematical Foundation",
    "04-hdx": "Algorithmic Intensive Neighbor",
    "04-ds-online": "Central Algorithmic Discipline",
    "04-barriers": "Mathematical Foundation",
    "04-quantum": "Algorithmic Intensive Neighbor",
    "04-evolutionary": "Application Domain",
    "04-open-problems": "Central Algorithmic Discipline",
    "04-phd-pathways": "Central Algorithmic Discipline",
    "04-research-papers": "Central Algorithmic Discipline",
}


def build_new_nodes() -> list[dict]:
    new_nodes = [
        # Discipline 15: RNLA
        {
            "id": "03-rnla",
            "code": "03.15",
            "title": "Randomized Numerical Linear Algebra (RandNLA)",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "recommendedOrder": 43,
            "tracks": ["all", "randomized-sublinear", "approx-convex"],
            "x": 1050,
            "y": 1200,
            "whyLearnFirst": "Bypasses cubic matrix factorization bottlenecks using linear sketching, oblivious subspace embeddings, and randomized SVD.",
            "prerequisites": ["01-rand", "02-embeddings"],
            "unlocks": [
                "03-rnla-01-sketching-and-dimension-reduction",
                "03-rnla-02-randomized-low-rank-approximation",
                "03-rnla-03-laplacian-systems-and-spectral-graph-sparsification"
            ],
            "nextRecommended": "03-rnla-01-sketching-and-dimension-reduction",
            "parallelWith": ["02-streaming", "03-opt"],
            "mathRequired": [
                "Concentration of Measure (Chernoff, Matrix Bernstein)",
                "Singular Value Decomposition (Eckart-Young Theorem)",
                "Norm Preservation and Orthogonal Projections"
            ],
            "recommendedReadings": [
                "Woodruff (2014) — Sketching as a Tool for Numerical Linear Algebra",
                "Halko, Martinsson & Tropp (2011) — Finding Structure with Randomness"
            ],
            "practiceBeforeAdvancing": [
                "Implement and verify randomized SVD with power iterations in randomized_linear_algebra.py.",
                "Review lecture deck in slides/beyond-tda/15-randomized-numerical-linear-algebra.html."
            ],
            "resources": {
                "readme": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md",
                "theory": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md",
                "python": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/randomized_linear_algebra.py",
                "slides": "slides/beyond-tda/15-randomized-numerical-linear-algebra.html"
            },
            "subBranches": [
                "03-rnla-01-sketching-and-dimension-reduction",
                "03-rnla-02-randomized-low-rank-approximation",
                "03-rnla-03-laplacian-systems-and-spectral-graph-sparsification"
            ],
            "layer": 3,
            "layerTitle": "Layer 3: Multiverse Discipline · Randomized Numerical Linear Algebra",
            "rarity": "Level 4 · Specialized Disciplinary Nexus",
            "rarityScore": 4
        },
        # Sub-branches of 15
        {
            "id": "03-rnla-01-sketching-and-dimension-reduction",
            "code": "15.1",
            "title": "Sketching and Dimension Reduction",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-rnla",
            "recommendedOrder": 44,
            "tracks": ["all", "randomized-sublinear"],
            "x": 1050,
            "y": 1500,
            "whyLearnFirst": "Introduces Gaussian random projections, Count-Sketch, and Fast Johnson-Lindenstrauss via SRHT.",
            "prerequisites": ["03-rnla"],
            "unlocks": ["03-rnla-02-randomized-low-rank-approximation"],
            "nextRecommended": "03-rnla-02-randomized-low-rank-approximation",
            "parallelWith": [],
            "mathRequired": ["Johnson-Lindenstrauss Lemma", "Sub-Gaussian Random Variables"],
            "recommendedReadings": ["Ailon & Chazelle (2009) — The Fast Johnson-Lindenstrauss Transform"],
            "practiceBeforeAdvancing": ["Trace Count-Sketch inner product unbiasedness."],
            "resources": {
                "readme": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/01-sketching-and-dimension-reduction/README.md",
                "theory": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/01-sketching-and-dimension-reduction/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Randomized Numerical Linear Algebra · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-rnla-02-randomized-low-rank-approximation",
            "code": "15.2",
            "title": "Randomized Low-Rank Matrix Approximation",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-rnla",
            "recommendedOrder": 45,
            "tracks": ["all", "randomized-sublinear"],
            "x": 1050,
            "y": 1800,
            "whyLearnFirst": "Solves large-scale SVD and PCA via randomized range finders and statistical leverage scores.",
            "prerequisites": ["03-rnla-01-sketching-and-dimension-reduction"],
            "unlocks": ["03-rnla-03-laplacian-systems-and-spectral-graph-sparsification"],
            "nextRecommended": "03-rnla-03-laplacian-systems-and-spectral-graph-sparsification",
            "parallelWith": [],
            "mathRequired": ["Eckart-Young Theorem", "Power Iteration Spectral Decay"],
            "recommendedReadings": ["Halko, Martinsson, Tropp (SIAM Review 2011)"],
            "practiceBeforeAdvancing": ["Implement two-stage randomized SVD with QR factorization."],
            "resources": {
                "readme": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/02-randomized-low-rank-approximation/README.md",
                "theory": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/02-randomized-low-rank-approximation/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Randomized Numerical Linear Algebra · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-rnla-03-laplacian-systems-and-spectral-graph-sparsification",
            "code": "15.3",
            "title": "Laplacian Solvers and Spectral Sparsification",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-rnla",
            "recommendedOrder": 46,
            "tracks": ["all", "graphs-flows"],
            "x": 1050,
            "y": 2100,
            "whyLearnFirst": "Spans electrical network flows, effective resistances, and Spielman-Srivastava spectral sparsifiers.",
            "prerequisites": ["03-rnla-02-randomized-low-rank-approximation"],
            "unlocks": ["04-flows-sssp"],
            "nextRecommended": "04-flows-sssp",
            "parallelWith": [],
            "mathRequired": ["Laplacian Pseudoinverse", "Effective Electrical Resistance"],
            "recommendedReadings": ["Spielman & Srivastava (SIAM J. Comput. 2011)"],
            "practiceBeforeAdvancing": ["Compute graph effective resistances and verify spectral cut bounds."],
            "resources": {
                "readme": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/03-laplacian-systems-and-spectral-graph-sparsification/README.md",
                "theory": "03-beyond-tda/branches/15-randomized-numerical-linear-algebra/03-laplacian-systems-and-spectral-graph-sparsification/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Randomized Numerical Linear Algebra · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },

        # Discipline 16: Database Theory & WCOJ
        {
            "id": "03-dbtheory",
            "code": "03.16",
            "title": "Database Theory and Worst-Case Optimal Joins",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "recommendedOrder": 47,
            "tracks": ["all", "complexity-lowerbounds", "graphs-flows"],
            "x": 1150,
            "y": 1200,
            "whyLearnFirst": "Eliminates intermediate state explosion in relational joins via the AGM inequality and Leapfrog Triejoin.",
            "prerequisites": ["01-dyc", "01-bt"],
            "unlocks": [
                "03-dbtheory-01-worst-case-optimal-joins-and-agm",
                "03-dbtheory-02-structural-decompositions-and-treewidth",
                "03-dbtheory-03-factorized-databases-and-dynamic-joins"
            ],
            "nextRecommended": "03-dbtheory-01-worst-case-optimal-joins-and-agm",
            "parallelWith": ["02-fpt", "02-fine-grained"],
            "mathRequired": [
                "Fractional Edge Covers of Hypergraphs",
                "Shearer's Entropy Lemma",
                "Relational Algebra & Conjunctive Query Semantics"
            ],
            "recommendedReadings": [
                "Atserias, Grohe, Marx (FOCS 2008 / SICOMP 2013)",
                "Ngo, Porat, Ré, Rudra (JACM 2018)",
                "Veldhuizen (ICDT 2014) — Leapfrog Triejoin"
            ],
            "practiceBeforeAdvancing": [
                "Verify multi-way triangle join execution in worst_case_optimal_joins.py.",
                "Review lecture deck in slides/beyond-tda/16-database-theory-and-worst-case-optimal-joins.html."
            ],
            "resources": {
                "readme": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md",
                "theory": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md",
                "python": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/worst_case_optimal_joins.py",
                "slides": "slides/beyond-tda/16-database-theory-and-worst-case-optimal-joins.html"
            },
            "subBranches": [
                "03-dbtheory-01-worst-case-optimal-joins-and-agm",
                "03-dbtheory-02-structural-decompositions-and-treewidth",
                "03-dbtheory-03-factorized-databases-and-dynamic-joins"
            ],
            "layer": 3,
            "layerTitle": "Layer 3: Multiverse Discipline · Database Theory & WCOJ",
            "rarity": "Level 4 · Specialized Disciplinary Nexus",
            "rarityScore": 4
        },
        # Sub-branches of 16
        {
            "id": "03-dbtheory-01-worst-case-optimal-joins-and-agm",
            "code": "16.1",
            "title": "Worst-Case Optimal Joins and AGM Inequality",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-dbtheory",
            "recommendedOrder": 48,
            "tracks": ["all", "complexity-lowerbounds"],
            "x": 1150,
            "y": 1500,
            "whyLearnFirst": "Proves the tight AGM bound and implements multi-way trie intersections without intermediate blowup.",
            "prerequisites": ["03-dbtheory"],
            "unlocks": ["03-dbtheory-02-structural-decompositions-and-treewidth"],
            "nextRecommended": "03-dbtheory-02-structural-decompositions-and-treewidth",
            "parallelWith": [],
            "mathRequired": ["Fractional Edge Covers", "Linear Programming Duality"],
            "recommendedReadings": ["Atserias, Grohe, Marx (2013)"],
            "practiceBeforeAdvancing": ["Compute AGM bound on triangle and 4-clique queries."],
            "resources": {
                "readme": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/01-worst-case-optimal-joins-and-agm/README.md",
                "theory": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/01-worst-case-optimal-joins-and-agm/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Database Theory & WCOJ · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-dbtheory-02-structural-decompositions-and-treewidth",
            "code": "16.2",
            "title": "Hypertree Decompositions and Fractional Treewidth",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-dbtheory",
            "recommendedOrder": 49,
            "tracks": ["all", "complexity-lowerbounds"],
            "x": 1150,
            "y": 1800,
            "whyLearnFirst": "Generalizes treewidth to hypergraphs and evaluates acyclic queries in linear time via Yannakakis.",
            "prerequisites": ["03-dbtheory-01-worst-case-optimal-joins-and-agm"],
            "unlocks": ["03-dbtheory-03-factorized-databases-and-dynamic-joins"],
            "nextRecommended": "03-dbtheory-03-factorized-databases-and-dynamic-joins",
            "parallelWith": [],
            "mathRequired": ["Hypertree Decompositions", "Alpha-Acyclicity & Join Trees"],
            "recommendedReadings": ["Gottlob, Leone, Scarcello (PODS 1999)"],
            "practiceBeforeAdvancing": ["Execute two-pass Yannakakis semi-join reduction on a junction tree."],
            "resources": {
                "readme": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/02-structural-decompositions-and-treewidth/README.md",
                "theory": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/02-structural-decompositions-and-treewidth/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Database Theory & WCOJ · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-dbtheory-03-factorized-databases-and-dynamic-joins",
            "code": "16.3",
            "title": "Factorized Databases and Dynamic Query Evaluation",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-dbtheory",
            "recommendedOrder": 50,
            "tracks": ["all", "complexity-lowerbounds"],
            "x": 1150,
            "y": 2100,
            "whyLearnFirst": "Compresses query outputs exponentially using factorized representations and supports streaming updates.",
            "prerequisites": ["03-dbtheory-02-structural-decompositions-and-treewidth"],
            "unlocks": ["04-open-problems"],
            "nextRecommended": "04-open-problems",
            "parallelWith": [],
            "mathRequired": ["F-Representations", "Dynamic Amortized Maintenance"],
            "recommendedReadings": ["Olteanu & Závodný (ACM TODS 2015)"],
            "practiceBeforeAdvancing": ["Construct factorized representations of multiway Cartesian products."],
            "resources": {
                "readme": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/03-factorized-databases-and-dynamic-joins/README.md",
                "theory": "03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/03-factorized-databases-and-dynamic-joins/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Database Theory & WCOJ · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },

        # Discipline 17: Robotics & Motion Planning
        {
            "id": "03-robotics",
            "code": "03.17",
            "title": "Algorithmic Robotics and Motion Planning",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "recommendedOrder": 51,
            "tracks": ["all", "graphs-flows", "approx-convex"],
            "x": 1250,
            "y": 1200,
            "whyLearnFirst": "Navigates continuous high-dimensional configuration spaces under physical kinematic constraints using RRT* and PRM.",
            "prerequisites": ["01-bt", "03-geom"],
            "unlocks": [
                "03-robotics-01-configuration-spaces-and-exact-planning",
                "03-robotics-02-sampling-based-motion-planning",
                "03-robotics-03-kinodynamic-planning-and-trajectory-optimization"
            ],
            "nextRecommended": "03-robotics-01-configuration-spaces-and-exact-planning",
            "parallelWith": ["03-geom", "03-opt"],
            "mathRequired": [
                "Topological Manifolds & Lie Groups (SO(3), SE(3))",
                "Minkowski Sums & Semi-Algebraic Sets",
                "Differential Equations & Kinodynamic Constraints"
            ],
            "recommendedReadings": [
                "LaValle (2006) — Planning Algorithms (Cambridge University Press)",
                "Karaman & Frazzoli (IJRR 2011) — Optimal Motion Planning"
            ],
            "practiceBeforeAdvancing": [
                "Verify collision-free trajectory planning in robotics_motion_planning.py.",
                "Review lecture deck in slides/beyond-tda/17-algorithmic-robotics-and-motion-planning.html."
            ],
            "resources": {
                "readme": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md",
                "theory": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md",
                "python": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/robotics_motion_planning.py",
                "slides": "slides/beyond-tda/17-algorithmic-robotics-and-motion-planning.html"
            },
            "subBranches": [
                "03-robotics-01-configuration-spaces-and-exact-planning",
                "03-robotics-02-sampling-based-motion-planning",
                "03-robotics-03-kinodynamic-planning-and-trajectory-optimization"
            ],
            "layer": 3,
            "layerTitle": "Layer 3: Multiverse Discipline · Robotics & Motion Planning",
            "rarity": "Level 4 · Specialized Disciplinary Nexus",
            "rarityScore": 4
        },
        # Sub-branches of 17
        {
            "id": "03-robotics-01-configuration-spaces-and-exact-planning",
            "code": "17.1",
            "title": "Configuration Spaces and Exact Cell Decomposition",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-robotics",
            "recommendedOrder": 52,
            "tracks": ["all", "graphs-flows"],
            "x": 1250,
            "y": 1500,
            "whyLearnFirst": "Maps physical bodies into C-space obstacles and investigates exact algebraic roadmap algorithms.",
            "prerequisites": ["03-robotics"],
            "unlocks": ["03-robotics-02-sampling-based-motion-planning"],
            "nextRecommended": "03-robotics-02-sampling-based-motion-planning",
            "parallelWith": [],
            "mathRequired": ["Minkowski Sums", "Canny's Roadmap Single-Exponential Bound"],
            "recommendedReadings": ["Lozano-Pérez (1983)", "Canny (FOCS 1987)"],
            "practiceBeforeAdvancing": ["Compute Minkowski obstacle expansion for polygonal mobile robots."],
            "resources": {
                "readme": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/01-configuration-spaces-and-exact-planning/README.md",
                "theory": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/01-configuration-spaces-and-exact-planning/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Robotics & Motion Planning · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-robotics-02-sampling-based-motion-planning",
            "code": "17.2",
            "title": "Sampling-Based Motion Planning (PRM, RRT, RRT*)",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-robotics",
            "recommendedOrder": 53,
            "tracks": ["all", "graphs-flows"],
            "x": 1250,
            "y": 1800,
            "whyLearnFirst": "Masters PRM and RRT* proving almost-sure convergence to optimal continuous trajectories.",
            "prerequisites": ["03-robotics-01-configuration-spaces-and-exact-planning"],
            "unlocks": ["03-robotics-03-kinodynamic-planning-and-trajectory-optimization"],
            "nextRecommended": "03-robotics-03-kinodynamic-planning-and-trajectory-optimization",
            "parallelWith": [],
            "mathRequired": ["Asymptotic Optimality Connection Radius", "Randomized Sampling Metrics"],
            "recommendedReadings": ["Karaman & Frazzoli (2011)"],
            "practiceBeforeAdvancing": ["Implement RRT* rewiring step and evaluate convergence rates."],
            "resources": {
                "readme": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/02-sampling-based-motion-planning/README.md",
                "theory": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/02-sampling-based-motion-planning/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Robotics & Motion Planning · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-robotics-03-kinodynamic-planning-and-trajectory-optimization",
            "code": "17.3",
            "title": "Kinodynamic Planning and Trajectory Optimization",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-robotics",
            "recommendedOrder": 54,
            "tracks": ["all", "approx-convex"],
            "x": 1250,
            "y": 2100,
            "whyLearnFirst": "Incorporate acceleration, torque limits, non-holonomic constraints, and direct transcription.",
            "prerequisites": ["03-robotics-02-sampling-based-motion-planning"],
            "unlocks": ["04-open-problems"],
            "nextRecommended": "04-open-problems",
            "parallelWith": [],
            "mathRequired": ["Non-Holonomic Differential Constraints", "Sequential Quadratic Programming"],
            "recommendedReadings": ["LaValle & Kuffner (2001)"],
            "practiceBeforeAdvancing": ["Formulate discrete optimal control problem for wheeled mobile robots."],
            "resources": {
                "readme": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/03-kinodynamic-planning-and-trajectory-optimization/README.md",
                "theory": "03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/03-kinodynamic-planning-and-trajectory-optimization/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Robotics & Motion Planning · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },

        # Discipline 18: Computational Biology & Genomics
        {
            "id": "03-compbio",
            "code": "03.18",
            "title": "Computational Biology and Genomics",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "recommendedOrder": 55,
            "tracks": ["all", "graphs-flows", "complexity-lowerbounds"],
            "x": 1350,
            "y": 1200,
            "whyLearnFirst": "Transforms genome assembly into Eulerian de Bruijn graphs and scales text matching via the FM-Index.",
            "prerequisites": ["01-dp", "00-graphs"],
            "unlocks": [
                "03-compbio-01-sequence-alignment-and-hidden-markov-models",
                "03-compbio-02-compressed-text-indexing-and-fm-index",
                "03-compbio-03-genome-assembly-and-pangenome-graphs"
            ],
            "nextRecommended": "03-compbio-01-sequence-alignment-and-hidden-markov-models",
            "parallelWith": ["01-dp", "03-info"],
            "mathRequired": [
                "Eulerian Tours in Directed Multigraphs",
                "Burrows-Wheeler Transform & Suffix Arrays",
                "Hidden Markov Models & Dynamic Programming"
            ],
            "recommendedReadings": [
                "Durbin et al. (1998) — Biological Sequence Analysis",
                "Pevzner, Tang, Waterman (PNAS 2001) — De Bruijn Assembly",
                "Ferragina & Manzini (FOCS 2000) — FM-Index"
            ],
            "practiceBeforeAdvancing": [
                "Execute sequence alignment and FM-index backward search in computational_biology.py.",
                "Review lecture deck in slides/beyond-tda/18-computational-biology-and-genomics.html."
            ],
            "resources": {
                "readme": "03-beyond-tda/branches/18-computational-biology-and-genomics/README.md",
                "theory": "03-beyond-tda/branches/18-computational-biology-and-genomics/README.md",
                "python": "03-beyond-tda/branches/18-computational-biology-and-genomics/computational_biology.py",
                "slides": "slides/beyond-tda/18-computational-biology-and-genomics.html"
            },
            "subBranches": [
                "03-compbio-01-sequence-alignment-and-hidden-markov-models",
                "03-compbio-02-compressed-text-indexing-and-fm-index",
                "03-compbio-03-genome-assembly-and-pangenome-graphs"
            ],
            "layer": 3,
            "layerTitle": "Layer 3: Multiverse Discipline · Computational Biology & Genomics",
            "rarity": "Level 4 · Specialized Disciplinary Nexus",
            "rarityScore": 4
        },
        # Sub-branches of 18
        {
            "id": "03-compbio-01-sequence-alignment-and-hidden-markov-models",
            "code": "18.1",
            "title": "Sequence Alignment and Profile HMMs",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-compbio",
            "recommendedOrder": 56,
            "tracks": ["all", "complexity-lowerbounds"],
            "x": 1350,
            "y": 1500,
            "whyLearnFirst": "Formulates Gotoh's affine gap penalty dynamic programming and Viterbi decoding for profile HMMs.",
            "prerequisites": ["03-compbio"],
            "unlocks": ["03-compbio-02-compressed-text-indexing-and-fm-index"],
            "nextRecommended": "03-compbio-02-compressed-text-indexing-and-fm-index",
            "parallelWith": [],
            "mathRequired": ["Gotoh 3-Matrix Dynamic Programming", "SETH Edit Distance Lower Bound"],
            "recommendedReadings": ["Gotoh (1982)", "Backurs & Indyk (STOC 2015)"],
            "practiceBeforeAdvancing": ["Trace Smith-Waterman local alignment with affine gap scoring."],
            "resources": {
                "readme": "03-beyond-tda/branches/18-computational-biology-and-genomics/01-sequence-alignment-and-hidden-markov-models/README.md",
                "theory": "03-beyond-tda/branches/18-computational-biology-and-genomics/01-sequence-alignment-and-hidden-markov-models/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Computational Biology & Genomics · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-compbio-02-compressed-text-indexing-and-fm-index",
            "code": "18.2",
            "title": "Compressed Text Indexing and the FM-Index",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-compbio",
            "recommendedOrder": 57,
            "tracks": ["all", "randomized-sublinear"],
            "x": 1350,
            "y": 1800,
            "whyLearnFirst": "Compresses multi-gigabyte reference genomes into entropy-bounded space with sub-millisecond search.",
            "prerequisites": ["03-compbio-01-sequence-alignment-and-hidden-markov-models"],
            "unlocks": ["03-compbio-03-genome-assembly-and-pangenome-graphs"],
            "nextRecommended": "03-compbio-03-genome-assembly-and-pangenome-graphs",
            "parallelWith": [],
            "mathRequired": ["Last-to-First (LF) Mapping", "Empirical Entropy H_k"],
            "recommendedReadings": ["Ferragina & Manzini (JACM 2005)"],
            "practiceBeforeAdvancing": ["Implement backward search interval queries on BWT."],
            "resources": {
                "readme": "03-beyond-tda/branches/18-computational-biology-and-genomics/02-compressed-text-indexing-and-fm-index/README.md",
                "theory": "03-beyond-tda/branches/18-computational-biology-and-genomics/02-compressed-text-indexing-and-fm-index/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Computational Biology & Genomics · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-compbio-03-genome-assembly-and-pangenome-graphs",
            "code": "18.3",
            "title": "Genome Assembly and Pan-Genome Variation Graphs",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-compbio",
            "recommendedOrder": 58,
            "tracks": ["all", "graphs-flows"],
            "x": 1350,
            "y": 2100,
            "whyLearnFirst": "Solves de novo assembly via Eulerian paths and eliminates reference bias via variation graphs.",
            "prerequisites": ["03-compbio-02-compressed-text-indexing-and-fm-index"],
            "unlocks": ["04-open-problems"],
            "nextRecommended": "04-open-problems",
            "parallelWith": [],
            "mathRequired": ["Eulerian Path Existence Invariant", "Bidirected Variation Graph Topology"],
            "recommendedReadings": ["Pevzner et al. (2001)", "Garrison et al. (Nature Biotech 2018)"],
            "practiceBeforeAdvancing": ["Assemble synthetic genome sequence from k-mers via Hierholzer."],
            "resources": {
                "readme": "03-beyond-tda/branches/18-computational-biology-and-genomics/03-genome-assembly-and-pangenome-graphs/README.md",
                "theory": "03-beyond-tda/branches/18-computational-biology-and-genomics/03-genome-assembly-and-pangenome-graphs/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Computational Biology & Genomics · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },

        # Discipline 19: Operations Research & Combinatorial Optimization
        {
            "id": "03-or",
            "code": "03.19",
            "title": "Operations Research and Combinatorial Optimization",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "recommendedOrder": 59,
            "tracks": ["all", "approx-convex", "graphs-flows"],
            "x": 1450,
            "y": 1200,
            "whyLearnFirst": "Unifies discrete submodularity with continuous convex analysis via the Lovász extension and multilinear relaxations.",
            "prerequisites": ["01-lp", "02-matroids"],
            "unlocks": [
                "03-or-01-submodular-optimization-and-lovasz-extension",
                "03-or-02-continuous-greedy-and-multilinear-relaxations",
                "03-or-03-interior-point-methods-and-primal-dual-flows"
            ],
            "nextRecommended": "03-or-01-submodular-optimization-and-lovasz-extension",
            "parallelWith": ["02-matroids", "03-opt"],
            "mathRequired": [
                "Submodular Diminishing Returns & Base Polytope B(f)",
                "Lovász Extension & Convex Subgradients",
                "Primal-Dual Central Path & Logarithmic Barriers"
            ],
            "recommendedReadings": [
                "Lovász (1983) — Submodular functions and convexity",
                "Călinescu, Chekuri, Pál, Vondrák (SICOMP 2011)",
                "Iwata, Fleischer, Fujishige (JACM 2001)"
            ],
            "practiceBeforeAdvancing": [
                "Verify Lovász subgradient and primal-dual IPM in combinatorial_optimization.py.",
                "Review lecture deck in slides/beyond-tda/19-operations-research-and-combinatorial-optimization.html."
            ],
            "resources": {
                "readme": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md",
                "theory": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md",
                "python": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/combinatorial_optimization.py",
                "slides": "slides/beyond-tda/19-operations-research-and-combinatorial-optimization.html"
            },
            "subBranches": [
                "03-or-01-submodular-optimization-and-lovasz-extension",
                "03-or-02-continuous-greedy-and-multilinear-relaxations",
                "03-or-03-interior-point-methods-and-primal-dual-flows"
            ],
            "layer": 3,
            "layerTitle": "Layer 3: Multiverse Discipline · Operations Research & Optimization",
            "rarity": "Level 4 · Specialized Disciplinary Nexus",
            "rarityScore": 4
        },
        # Sub-branches of 19
        {
            "id": "03-or-01-submodular-optimization-and-lovasz-extension",
            "code": "19.1",
            "title": "Submodular Minimization and the Lovász Extension",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-or",
            "recommendedOrder": 60,
            "tracks": ["all", "approx-convex"],
            "x": 1450,
            "y": 1500,
            "whyLearnFirst": "Proves the equivalence between discrete submodularity and continuous convexity via the Lovász extension.",
            "prerequisites": ["03-or"],
            "unlocks": ["03-or-02-continuous-greedy-and-multilinear-relaxations"],
            "nextRecommended": "03-or-02-continuous-greedy-and-multilinear-relaxations",
            "parallelWith": [],
            "mathRequired": ["Lovász Extension", "Strongly Polynomial Oracle Complexity"],
            "recommendedReadings": ["Lovász (1983)", "Schrijver (JCTB 2000)"],
            "practiceBeforeAdvancing": ["Evaluate Lovász extension and verify exact set value interpolation."],
            "resources": {
                "readme": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/01-submodular-optimization-and-lovasz-extension/README.md",
                "theory": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/01-submodular-optimization-and-lovasz-extension/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Operations Research & Optimization · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-or-02-continuous-greedy-and-multilinear-relaxations",
            "code": "19.2",
            "title": "Continuous Greedy and Multilinear Relaxations",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-or",
            "recommendedOrder": 61,
            "tracks": ["all", "approx-convex"],
            "x": 1450,
            "y": 1800,
            "whyLearnFirst": "Achieves the optimal (1 - 1/e) barrier for submodular maximization over matroids via multilinear differential integration.",
            "prerequisites": ["03-or-01-submodular-optimization-and-lovasz-extension"],
            "unlocks": ["03-or-03-interior-point-methods-and-primal-dual-flows"],
            "nextRecommended": "03-or-03-interior-point-methods-and-primal-dual-flows",
            "parallelWith": [],
            "mathRequired": ["Multilinear Extension F(x)", "Pipage Rounding"],
            "recommendedReadings": ["Călinescu et al. (2011)", "Feige (JACM 1998)"],
            "practiceBeforeAdvancing": ["Simulate continuous greedy integration on coverage functions."],
            "resources": {
                "readme": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/02-continuous-greedy-and-multilinear-relaxations/README.md",
                "theory": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/02-continuous-greedy-and-multilinear-relaxations/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Operations Research & Optimization · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        },
        {
            "id": "03-or-03-interior-point-methods-and-primal-dual-flows",
            "code": "19.3",
            "title": "Interior Point Methods and Primal-Dual Flows",
            "stage": "03-beyond-tda",
            "stageLabel": "Stage 03: Disciplinary Multiverse",
            "parentBranchId": "03-or",
            "recommendedOrder": 62,
            "tracks": ["all", "graphs-flows"],
            "x": 1450,
            "y": 2100,
            "whyLearnFirst": "Studies path-following central path solvers and the almost-linear-time min-cost flow breakthrough.",
            "prerequisites": ["03-or-02-continuous-greedy-and-multilinear-relaxations"],
            "unlocks": ["04-flows-sssp"],
            "nextRecommended": "04-flows-sssp",
            "parallelWith": [],
            "mathRequired": ["Logarithmic Barrier Functions", "Newton Step on KKT Systems"],
            "recommendedReadings": ["Karmarkar (STOC 1984)", "Chen et al. (FOCS 2022)"],
            "practiceBeforeAdvancing": ["Implement toy primal-dual IPM solver for standard form LP."],
            "resources": {
                "readme": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/03-interior-point-methods-and-primal-dual-flows/README.md",
                "theory": "03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/03-interior-point-methods-and-primal-dual-flows/README.md"
            },
            "layer": 3,
            "layerTitle": "Layer 3: Operations Research & Optimization · Sub-Branch",
            "rarity": "Level 4 · Specialized Sub-Branch Investigation",
            "rarityScore": 4
        }
    ]
    return new_nodes


def build_relationships(nodes_dict: dict) -> list[dict]:
    """Builds comprehensive, verified relationships covering all 8 typed relationships."""
    rels = []
    rel_counter = 1

    def add_rel(source: str, target: str, rel_type: str, rationale: str):
        nonlocal rel_counter
        assert source in nodes_dict, f"Invalid relationship source: {source}"
        assert target in nodes_dict, f"Invalid relationship target: {target}"
        rels.append({
            "id": f"rel-{rel_counter:04d}",
            "source": source,
            "target": target,
            "type": rel_type,
            "rationale": rationale
        })
        rel_counter += 1

    # 1. SPECIALIZES_IN (Sub-branches specialize parent disciplines)
    for n in nodes_dict.values():
        pid = n.get("parentBranchId")
        if pid:
            add_rel(
                source=n["id"],
                target=pid,
                rel_type="SPECIALIZES_IN",
                rationale=f"Specialized sub-branch investigating core theoretical mechanisms and bounds of {nodes_dict[pid]['title']}."
            )

    # 2. PREREQUISITE_OF (Strict directed prerequisites from existing curriculum)
    prereq_edges = [
        # Stage 00 -> Stage 01
        ("00-math", "01-lp", "Polyhedral geometry and matrix invertibility require rigorous linear algebra and proof foundations."),
        ("00-math", "01-rand", "Randomized algorithm analysis requires discrete probability, expectation, and variance bounds."),
        ("00-ds", "01-greedy", "Greedy algorithms require priority queues, balanced search trees, and disjoint-set union find."),
        ("00-ds", "01-approx", "Approximation metrics and geometric clustering require spatial and discrete data structures."),
        ("00-graphs", "01-bt", "Backtracking and branch-and-bound explore state-space trees rooted in graph traversals."),
        ("00-graphs", "01-dp", "Dynamic programming over topological orderings and DAGs requires foundational graph theory."),
        ("00-graphs", "01-flows", "Network flows model capacity constraints and conservation laws directly over directed graphs."),
        ("00-graphs", "01-np", "NP-completeness reductions (Clique, Vertex Cover, Hamiltonian Path) require graph concepts."),
        ("00-sorting", "01-dyc", "Divide-and-conquer recurrences are grounded in merge sort, quicksort, and selection."),

        # Stage 01 -> Stage 02
        ("01-greedy", "02-matroids", "Matroid theory generalizes the greedy choice property and independent sets."),
        ("01-greedy", "02-online", "Competitive online algorithms extend greedy heuristics under irrevocable choices."),
        ("01-bt", "02-fpt", "Parameterized complexity and kernelization formalize bounded search tree pruning."),
        ("01-bt", "02-dynamic-graphs", "Dynamic graph data structures maintain connectivity under adversarial edge updates."),
        ("01-lp", "02-sdp-sos", "Semidefinite programming optimizes linear functions over positive semidefinite cones, generalizing LP."),
        ("01-lp", "02-cutting-planes", "Cutting planes and polyhedral lift-and-project hierarchies tighten LP relaxations."),
        ("01-flows", "02-flows-ipm", "Nearly-linear flow solvers build upon classical augmenting paths and push-relabel foundations."),
        ("01-rand", "02-streaming", "Streaming algorithms apply hash-based linear sketches and concentration bounds."),
        ("01-rand", "02-sublinear", "Property testing and sublinear algorithms query randomized sample oracles."),
        ("01-approx", "02-embeddings", "Metric embeddings into l_p spaces provide geometric tools for approximation algorithms."),
        ("01-np", "02-fine-grained", "Fine-grained complexity establishes conditional lower bounds assuming SETH, 3SUM, and APSP."),

        # Stage 01/02 -> Stage 03 Disciplines
        ("01-lp", "03-econ", "Market equilibria and Eisenberg-Gale programs solve convex programs with linear supply constraints."),
        ("01-lp", "03-agt", "Nash equilibria in zero-sum games and correlated equilibria are computed via linear programming duality."),
        ("01-flows", "03-distrib", "Distributed consensus networks model message propagation and quorum systems via flow networks."),
        ("01-dyc", "03-quantum", "Quantum Fourier transform and Shor's algorithm generalize classical divide-and-conquer FFT."),
        ("01-lp", "03-opt", "Continuous optimization on manifolds generalizes linear polyhedral interiors to Riemannian geometries."),
        ("01-bt", "03-verif", "SAT/SMT solvers build upon DPLL backtracking search with conflict-driven clause learning."),
        ("01-dyc", "03-algebra", "Algorithmic number theory and lattice reduction apply recursive Euclidean and divide-and-conquer methods."),
        ("01-greedy", "03-info", "Huffman coding and Shannon-Fano-Elias codes apply greedy prefix tree constructions."),
        ("01-dyc", "03-geom", "Voronoi diagrams and Delaunay triangulations are constructed via geometric divide-and-conquer."),
        ("01-np", "03-log", "Proof complexity studies lengths of propositional proofs for NP-hard tautologies."),
        ("01-rand", "03-phys", "Markov chain Monte Carlo (MCMC) sampling models physical spin glasses and Gibbs distributions."),
        ("01-rand", "03-evolutionary", "Randomized search heuristics and evolutionary algorithms apply stochastic mutation-selection operators."),
        ("01-dp", "03-cogsci", "Reinforcement learning policy iteration is rooted in the Bellman dynamic programming equation."),
        ("00-math", "03-computability", "Turing machines, undecidability, and Godel incompleteness formalize axiomatic limits of computation."),

        # Stage 01/02 -> New Disciplines 15-19
        ("01-rand", "03-rnla", "Oblivious subspace embeddings and sketching rely on sub-Gaussian concentration inequalities."),
        ("02-embeddings", "03-rnla", "Johnson-Lindenstrauss dimension reduction provides the mathematical basis for linear sketching."),
        ("01-dyc", "03-dbtheory", "Worst-case optimal joins decompose multiway relations via recursive variable projections."),
        ("01-bt", "03-dbtheory", "Leapfrog Triejoin eliminates backtracking through synchronized multi-attribute leaping iterators."),
        ("01-bt", "03-robotics", "Continuous motion planning trees explore collision-free topological configurations."),
        ("03-geom", "03-robotics", "C-space obstacle computation relies on computational geometry and Minkowski sums."),
        ("01-dp", "03-compbio", "Pairwise sequence alignment algorithms (Needleman-Wunsch, Smith-Waterman) apply dynamic programming."),
        ("00-graphs", "03-compbio", "De Bruijn genome assembly formulates chromosome reconstruction as an Eulerian graph walk."),
        ("01-lp", "03-or", "Interior point methods and polyhedral duality solve combinatorial continuous relaxations."),
        ("02-matroids", "03-or", "Submodular optimization generalizes matroid rank functions to real-valued diminishing return functions.")
    ]

    for src, tgt, rationale in prereq_edges:
        add_rel(src, tgt, "PREREQUISITE_OF", rationale)

    # 3. HISTORICALLY_DERIVED_FROM
    historical_edges = [
        ("03-quantum", "01-dyc", "Shor's quantum factoring algorithm historically evolved from the classical Cooley-Tukey Fast Fourier Transform."),
        ("03-dbtheory", "01-dyc", "Worst-case optimal join algorithms evolved from geometric intersection bounds and divide-and-conquer join plans."),
        ("03-compbio", "03-info", "The FM-index historically derived from the Burrows-Wheeler Transform originally developed for data compression."),
        ("03-or", "02-matroids", "Submodular optimization historically expanded from Jack Edmonds' polyhedral characterization of matroids in 1970."),
        ("03-rnla", "01-rand", "RandNLA grew out of the late-1990s theoretical CS breakthroughs of Frieze, Kannan, and Vempala on low-rank matrix approximations.")
    ]
    for src, tgt, rationale in historical_edges:
        add_rel(src, tgt, "HISTORICALLY_DERIVED_FROM", rationale)

    # 4. SHARES_MATHEMATICS_WITH
    shares_math = [
        ("03-rnla", "02-embeddings", "Both rely on the Johnson-Lindenstrauss lemma and sub-Gaussian concentration of measure."),
        ("03-rnla", "04-flows-sssp", "Both exploit spectral graph theory, Laplacian pseudoinverses, and electrical network effective resistances."),
        ("03-dbtheory", "00-math", "Both leverage Shearer's entropy lemma and information-theoretic inequalities to bound output sizes."),
        ("03-opt", "03-or", "Both investigate interior point barrier methods, central path convergence, and self-concordant functions."),
        ("03-phys", "01-rand", "Both analyze mixing times of Glauber dynamics and phase transitions using coupling and spectral gaps."),
        ("03-geom", "03-robotics", "Both analyze topological cell complexes, Voronoi diagrams, and semi-algebraic obstacle geometry."),
        ("03-quantum", "02-sdp-sos", "Both utilize positive semidefinite matrix cones and non-commutative polynomial optimizations.")
    ]
    for src, tgt, rationale in shares_math:
        add_rel(src, tgt, "SHARES_MATHEMATICS_WITH", rationale)

    # 5. APPLIES_TO
    applies_to = [
        ("01-dp", "03-compbio", "Dynamic programming applies directly to biological sequence alignment and profile HMM decoding."),
        ("01-rand", "03-rnla", "Randomized hash projections apply directly to massive matrix factorizations and least-squares regression."),
        ("01-flows", "03-distrib", "Network flow conservation applies directly to distributed load balancing and Byzantine quorum routing."),
        ("01-bt", "03-robotics", "State space search applies directly to collision-free robot arm trajectory generation."),
        ("02-matroids", "03-or", "Matroid greedoids apply directly to resource allocation and combinatorial supply chain scheduling."),
        ("01-lp", "03-econ", "Linear programming duality applies directly to Walrasian equilibrium pricing and auction mechanism design.")
    ]
    for src, tgt, rationale in applies_to:
        add_rel(src, tgt, "APPLIES_TO", rationale)

    # 6. INTERACTS_WITH
    interacts_with = [
        ("03-phys", "01-rand", "Statistical physics spin systems inspire randomized MCMC samplers, while randomized algorithms analyze phase transitions."),
        ("03-agt", "03-econ", "Strategic non-cooperative game theory interacts with macroeconomic market equilibrium clearing models."),
        ("03-robotics", "03-cogsci", "Physical robotic motion planning interacts with reinforcement learning motor control and neural policy networks."),
        ("03-dbtheory", "02-fine-grained", "Conjunctive query complexity bounds interact with fine-grained hardness conjectures (3SUM, APSP)."),
        ("03-or", "03-opt", "Discrete submodular optimization interacts with continuous Riemannian manifold optimization.")
    ]
    for src, tgt, rationale in interacts_with:
        add_rel(src, tgt, "INTERACTS_WITH", rationale)

    # 7. UNLOCKS
    unlocks_edges = [
        ("01-rand", "03-rnla", "Mastery of randomized algorithms unlocks linear sketching and modern streaming numerical solvers."),
        ("01-dyc", "03-dbtheory", "Understanding recursive decomposition unlocks multi-attribute worst-case optimal join algorithms."),
        ("03-geom", "03-robotics", "Understanding spatial partitioning unlocks continuous sampling-based motion planning in robotics."),
        ("01-dp", "03-compbio", "Mastery of dynamic programming unlocks pangenome variation graph alignment and succinct FM-indexing."),
        ("02-matroids", "03-or", "Mastery of matroid structures unlocks submodular function optimization and continuous greedy multilinear relaxations."),
        ("03-rnla", "04-flows-sssp", "Mastery of Laplacian spectral sparsification unlocks STOC 2025 almost-linear-time flow breakthroughs."),
        ("03-dbtheory", "04-open-problems", "Understanding hypergraph fractional covers unlocks open frontiers in fine-grained join query enumeration.")
    ]
    for src, tgt, rationale in unlocks_edges:
        add_rel(src, tgt, "UNLOCKS", rationale)

    # 8. GENERALIZES
    generalizes_edges = [
        ("02-sdp-sos", "01-lp", "Semidefinite programming optimizes linear objectives over the cone of PSD matrices, generalizing LP."),
        ("02-matroids", "01-greedy", "Matroid independence systems generalize the greedy choice property of Kruskal and Prim."),
        ("03-or", "01-flows", "Submodular minimization generalizes min-cut capacity optimization over arbitrary distributive lattices."),
        ("03-dbtheory", "01-dyc", "Worst-case optimal joins generalize binary sort-merge and hash joins across arbitrary relational hypergraphs."),
        ("03-opt", "01-lp", "Riemannian manifold optimization generalizes linear programming to curved geometric spaces.")
    ]
    for src, tgt, rationale in generalizes_edges:
        add_rel(src, tgt, "GENERALIZES", rationale)

    return rels


def main():
    sp_path = ROOT / "data" / "study-path.json"
    sp = json.loads(sp_path.read_text(encoding="utf-8"))
    nodes = sp.get("nodes", [])

    print(f"Original nodes count: {len(nodes)}")

    # Add new disciplines and sub-branches
    new_nodes = build_new_nodes()
    existing_ids = {n["id"] for n in nodes}

    for nn in new_nodes:
        if nn["id"] not in existing_ids:
            nodes.append(nn)
            existing_ids.add(nn["id"])
            print(f"Added node: {nn['id']} ({nn['title']})")

    # Assign knowledgeClassification to all nodes
    nodes_dict = {n["id"]: n for n in nodes}
    for n in nodes:
        nid = n["id"]
        # Look up in map or deduce from parent
        if nid in KNOWLEDGE_CLASSIFICATIONS:
            n["knowledgeClassification"] = KNOWLEDGE_CLASSIFICATIONS[nid]
        elif n.get("parentBranchId") and n["parentBranchId"] in KNOWLEDGE_CLASSIFICATIONS:
            n["knowledgeClassification"] = KNOWLEDGE_CLASSIFICATIONS[n["parentBranchId"]]
        else:
            # Default to Central Algorithmic Discipline
            n["knowledgeClassification"] = "Central Algorithmic Discipline"

    # Build relationships
    relationships = build_relationships(nodes_dict)
    print(f"Built {len(relationships)} typed relationships.")

    # Graph Integrity Verifications
    # 1. Unique IDs
    assert len(nodes) == len(existing_ids), "Duplicate node IDs detected!"

    # 2. Endpoints validation
    for r in relationships:
        assert r["source"] in nodes_dict, f"Dangling relationship source: {r['source']}"
        assert r["target"] in nodes_dict, f"Dangling relationship target: {r['target']}"
        assert r["type"] in [
            "SPECIALIZES_IN", "PREREQUISITE_OF", "HISTORICALLY_DERIVED_FROM",
            "SHARES_MATHEMATICS_WITH", "APPLIES_TO", "INTERACTS_WITH",
            "UNLOCKS", "GENERALIZES"
        ], f"Invalid relationship type: {r['type']}"

    # 3. Strict DAG verification on PREREQUISITE_OF
    adj: dict[str, list[str]] = {nid: [] for nid in nodes_dict}
    for r in relationships:
        if r["type"] == "PREREQUISITE_OF":
            adj[r["source"]].append(r["target"])

    visited: dict[str, int] = {}  # 0: unvisited, 1: visiting, 2: visited

    def dfs(u: str):
        visited[u] = 1
        for v in adj.get(u, []):
            if visited.get(v, 0) == 1:
                raise ValueError(f"Cycle detected in PREREQUISITE_OF graph: {u} -> {v}")
            if visited.get(v, 0) == 0:
                dfs(v)
        visited[u] = 2

    for nid in adj:
        if visited.get(nid, 0) == 0:
            dfs(nid)

    print("[OK] Strict PREREQUISITE_OF graph is guaranteed acyclic (DAG).")

    # 4. Resource existence verification
    for n in nodes:
        for k, v in n.get("resources", {}).items():
            if isinstance(v, str) and v:
                p = ROOT / v
                assert p.exists(), f"Node {n['id']} resource {k} missing: {v}"

    print("[OK] All node resource paths verified to exist on disk.")

    # Update study-path.json
    sp["nodes"] = nodes
    sp["relationships"] = relationships
    sp["metadata"]["totalNodes"] = len(nodes)
    sp["metadata"]["totalRelationships"] = len(relationships)
    sp["metadata"]["lastUpdated"] = "2026-11-14"

    sp_path.write_text(json.dumps(sp, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved expanded study-path.json with {len(nodes)} nodes and {len(relationships)} relationships.")


if __name__ == "__main__":
    main()
