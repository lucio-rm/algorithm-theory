#!/usr/bin/env python3
"""
expand_multiverse_doc.py
Updates 03-beyond-tda/multiverse-algorithmic-branches.md to include all 12 branches:
Adds LOG, PHYS, OPT, VERIF into the visual map, distance table, and deep-dive sections.
"""

def main():
    with open('03-beyond-tda/multiverse-algorithmic-branches.md', 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. Update Title and Introduction
    text = text.replace(
        '# The Algorithmic Multiverse: Sacred Timeline & Nexus Divergence Branches',
        '# The Algorithmic Multiverse: Central Spine & 12 Nexus Disciplinary Branches'
    )
    text = text.replace(
        'The classical study of algorithms has a canonical spine (the **"Sacred Timeline"**):',
        'The classical study of algorithms has a canonical spine (the **"Central Algorithmic Spine"**):'
    )
    text = text.replace(
        '## 1. Visual Multiverse Map: The Sacred Timeline & The 8 Nexus Branches',
        '## 1. Visual Multiverse Map: The Central Spine & The 12 Nexus Disciplines'
    )

    # 2. Add the 4 new branches to the Mermaid graph
    old_mermaid_conduits = r'''    %% Nexus Divergences
    ST4 -.->|"Junction: Duality, Minimax & Convexity"| B1["Branch 1: Economics & Game Theory (Amber/Gold)"]
    ST2 -.->|"Junction: Local Search & Combinatorial Fitness"| B2["Branch 2: Biology & Evolutionary Metaheuristics (Emerald)"]
    ST1 -.->|"Junction: FFT, Unitary Matrices & Phase"| B3["Branch 3: Physics & Quantum Computation (Ultraviolet)"]
    ST3 -.->|"Junction: Bellman Equations & MDPs"| B4["Branch 4: Cognitive Science & RL (Flame Rose)"]
    ST1 -.->|"Junction: Polynomial Roots, Rings & Lattices"| B5["Branch 5: Algebra, Number Theory & Crypto (Prismatic Indigo)"]
    ST2 -.->|"Junction: Huffman Coding & Information Bounds"| B6["Branch 6: Information Theory & Compression (Cyber Teal)"]
    ST5 -.->|"Junction: Asynchronous Networks & Cuts"| B7["Branch 7: Distributed Systems & Consensus (Solar Orange)"]
    ST1 -.->|"Junction: Closest Pair, KD-Trees & Metric Spaces"| B8["Branch 8: Geometry & Topological Data Analysis (Hyper Lime)"]'''

    new_mermaid_conduits = r'''    %% Nexus Divergences
    ST4 -.->|"Junction: Duality, Minimax & Convexity"| B1["Branch 1: Economics & Game Theory (Amber/Gold)"]
    ST2 -.->|"Junction: Local Search & Combinatorial Fitness"| B2["Branch 2: Biology & Evolutionary Metaheuristics (Emerald)"]
    ST1 -.->|"Junction: FFT, Unitary Matrices & Phase"| B3["Branch 3: Physics & Quantum Computation (Ultraviolet)"]
    ST3 -.->|"Junction: Bellman Equations & MDPs"| B4["Branch 4: Cognitive Science & RL (Flame Rose)"]
    ST1 -.->|"Junction: Polynomial Roots, Rings & Lattices"| B5["Branch 5: Algebra, Number Theory & Crypto (Prismatic Indigo)"]
    ST2 -.->|"Junction: Huffman Coding & Information Bounds"| B6["Branch 6: Information Theory & Compression (Cyber Teal)"]
    ST5 -.->|"Junction: Asynchronous Networks & Cuts"| B7["Branch 7: Distributed Systems & Consensus (Solar Orange)"]
    ST1 -.->|"Junction: Closest Pair, KD-Trees & Metric Spaces"| B8["Branch 8: Geometry & Topological Data Analysis (Hyper Lime)"]
    ST6 -.->|"Junction: Cook-Reckhow, Tautologies & PCP"| B9["Branch 9: Proof Complexity & Logic (Rose Pink)"]
    ST8 -.->|"Junction: Gibbs Measures, Spin Glasses & OGP"| B10["Branch 10: Statistical Physics & Random Structures (Electric Cyan)"]
    ST4 -.->|"Junction: Manifolds, Self-Concordance & Flows"| B11["Branch 11: Continuous Optimization & Info Geometry (Radiant Gold)"]
    ST5 -.->|"Junction: SMT, Abstract Interpretation & Types"| B12["Branch 12: Formal Verification & Automated Reasoning (Cobalt Blue)"]'''

    text = text.replace(old_mermaid_conduits, new_mermaid_conduits)

    old_mermaid_classes = r'''    class ST0,ST1,ST2,ST3,ST4,ST5,ST6,ST7,ST8 spine;
    class B1 b1;
    class B2 b2;
    class B3 b3;
    class B4 b4;
    class B5 b5;
    class B6 b6;
    class B7 b7;
    class B8 b8;'''

    new_mermaid_classes = r'''    classDef b9 fill:#831843,stroke:#ec4899,stroke-width:2.5px,color:#fce7f3;
    classDef b10 fill:#164e63,stroke:#06b6d4,stroke-width:2.5px,color:#cffafe;
    classDef b11 fill:#713f12,stroke:#eab308,stroke-width:2.5px,color:#fef9c3;
    classDef b12 fill:#1e3a8a,stroke:#3b82f6,stroke-width:2.5px,color:#dbeafe;

    class ST0,ST1,ST2,ST3,ST4,ST5,ST6,ST7,ST8 spine;
    class B1 b1;
    class B2 b2;
    class B3 b3;
    class B4 b4;
    class B5 b5;
    class B6 b6;
    class B7 b7;
    class B8 b8;
    class B9 b9;
    class B10 b10;
    class B11 b11;
    class B12 b12;'''

    text = text.replace(old_mermaid_classes, new_mermaid_classes)

    # 3. Add to Epistemological Distance table
    old_table_end = '| **Branch 8: Computational Geometry & TDA** | Hyper Lime (`#84CC16`) | $30^\\circ$ | **Continuous-Discrete Interface** | Metric Embeddings, Simplicial Complexes, Homology Groups, Matrix Reduction, Optimal Transport |'
    new_table_additions = (
        '| **Branch 8: Computational Geometry & TDA** | Hyper Lime (`#84CC16`) | $30^\\circ$ | **Continuous-Discrete Interface** | Metric Embeddings, Simplicial Complexes, Homology Groups, Matrix Reduction, Optimal Transport |\n'
        '| **Branch 9: Proof Complexity & Logic** | Rose Pink (`#EC4899`) | $15^\\circ$ | **Ultra-Deep Theoretical Core** | Cook-Reckhow Systems, Resolution Lower Bounds, Sum-Check, PCP Theorem, MIP* = RE |\n'
        '| **Branch 10: Statistical Physics & Random Structures** | Electric Cyan (`#06B6D4`) | $35^\\circ$ | **Physical Isomorphism / Equilibrium Duality** | Gibbs Measures, Cavity Method, 1-RSB Phase Transitions, Moser-Tardos LLL, Overlap Gap Property |\n'
        '| **Branch 11: Continuous Optimization & Info Geometry** | Radiant Gold (`#EAB308`) | $15^\\circ$ | **Differential Optimization Interface** | Self-Concordant Barriers, Riemannian Manifolds, Natural Gradients, Wasserstein Flows, Preconditioned Curvature |\n'
        '| **Branch 12: Formal Verification & Automated Reasoning** | Cobalt Blue (`#3B82F6`) | $15^\\circ$ | **Logical & Meta-Algorithmic Core** | Floyd-Hoare Logic, DPLL(T) SMT, Nelson-Oppen Theory Combination, Separation Logic, Certified Compilers |'
    )
    text = text.replace(old_table_end, new_table_additions)

    # 4. Add Section 3 deep-dives for Branches 9, 10, 11, and 12
    deep_dives_addition = r'''
### Branch 9: Proof Complexity, Logic & Interactive Proof Systems
- **Nexus Origin**: Diverges at **Reductions, Cook-Levin & NP-Completeness** (Topic 07).
- **Core Motivation**: What is the minimal computational resource cost to verify a mathematical truth? Transforms static Euclidean proofs into dynamic interactive dialogues ($\mathbf{IP}$) and spot-checkable holographic encodings ($\mathbf{PCP}$).
- **Why You Must Learn This**: Modern zero-knowledge proofs (zk-SNARKs/STARKs) powering Web3 and cloud verification are literal implementations of interactive proof systems and arithmetization.
- **Real-World Impact**: StarkWare, RISC Zero, SP1, Zcash cryptographic rollups; Intel/AMD microprocessor formal certification via DRAT/LRAT resolution proof traces.
- **Specialization Focus**: Specialized cross-disciplinary domain bridging mathematical logic, proof complexity, and verifiable cryptography.
- **Key Authors**: Stephen Cook, Robert Reckhow, Shafi Goldwasser, Silvio Micali, Charles Rackoff, László Babai, Adi Shamir, Irit Dinur, Thomas Vidick.
- **Reading Priority**:
  - `[MUST-READ BIBLE]`: Sanjeev Arora & Boaz Barak, *Computational Complexity: A Modern Approach*, Cambridge University Press, 2009 (Chapters 8, 11).
  - `[HIGH VALUE]`: Jan Krajíček, *Proof Complexity*, Cambridge University Press, 2019.
- **Frontier Unsolved Barriers**:
  - *Level 5 (Doctoral Seminars)*: Natural Proofs Barrier (Razborov-Rudich), Algebrization Barrier (Aaronson-Wigderson).
  - *Level 6 (Frontier Research Challenges)*: Super-polynomial lower bounds for Frege systems; Unique Games Conjecture; NP-completeness of MCSP.

### Branch 10: Statistical Physics, Spin Glasses & Random Structures
- **Nexus Origin**: Diverges at **Randomized Algorithms & Concentration Inequalities** (Topic 09).
- **Core Motivation**: Combinatorial optimization problems are microscopic spin systems, satisfiability is zero-temperature ground-state condensation, and computational intractability emerges from geometric phase transitions within high-dimensional probability measures.
- **Why You Must Learn This**: Explains why heuristic algorithms succeed or fail on typical (average-case) instances, identifying structural clustering, condensation, and freezing boundaries.
- **Real-World Impact**: Thermodynamic computing chips (Extropic, Normal Computing), D-Wave quantum annealing, quantitative finance volatility filtering, AlphaFold conformational sampling.
- **Specialization Focus**: Theoretical intersection of spin glass physics, probability theory, and discrete algorithms.
- **Key Authors**: Giorgio Parisi (Nobel Laureate 2021), Marc Mézard, Riccardo Zecchina, Robin Moser, Gábor Tardos, Allan Sly, David Gamarnik.
- **Reading Priority**:
  - `[MUST-READ BIBLE]`: Marc Mézard & Andrea Montanari, *Information, Physics, and Computation*, Oxford University Press, 2009.
  - `[HIGH VALUE]`: David Levin & Yuval Peres, *Markov Chains and Mixing Times*, AMS, 2017.
- **Frontier Unsolved Barriers**:
  - *Level 5 (Doctoral Seminars)*: Spatial vs. Temporal Mixing, Spectral Independence on High-Dimensional Expanders, Overlap Gap Property (OGP).
  - *Level 6 (Frontier Research Challenges)*: Exact 1-RSB satisfiability threshold for random 3-SAT; polynomial-time sampling up to uniqueness without degree bounds; ground-state energy of Random QAP.

### Branch 11: Continuous Optimization & Information Geometry
- **Nexus Origin**: Diverges at **Linear Programming, Polyhedral Geometry & Duality** (Topic 05).
- **Core Motivation**: Extends discrete polyhedral vertex-hopping to continuous curved manifolds, self-concordant barrier flows, entropic mirror descent, and optimal transport Wasserstein gradient flows.
- **Why You Must Learn This**: Modern trillion-parameter foundation models and high-dimensional routing are trained using continuous geometric optimizers (Muon, Sophia, Shampoo).
- **Real-World Impact**: DeepMind/OpenAI distributed pretraining geometry, Boston Dynamics $\mathrm{SE}(3)$ Lie-group quadruped motion planning, NASA JPL/SpaceX rocket landing trajectory convexification.
- **Specialization Focus**: Geometric optimization, manifold algorithms, and continuous algorithm design.
- **Key Authors**: Yurii Nesterov, Arkadii Nemirovski, Shun-ichi Amari, P.-A. Absil, Felix Otto, Cédric Villani (Fields Medalist).
- **Reading Priority**:
  - `[MUST-READ BIBLE]`: Yurii Nesterov, *Lectures on Convex Optimization*, Springer, 2018.
  - `[HIGH VALUE]`: P.-A. Absil, R. Mahony, R. Sepulchre, *Optimization Algorithms on Matrix Manifolds*, Princeton University Press, 2008.
- **Frontier Unsolved Barriers**:
  - *Level 5 (Doctoral Seminars)*: Strict saddle escaping via Perturbed Gradient Descent, benign non-convex landscape analysis, geodesic acceleration barriers.
  - *Level 6 (Frontier Research Challenges)*: Smale's 9th Problem (strongly polynomial LP); universal geodesic acceleration on general curved manifolds; near-linear time SDP solvers.

### Branch 12: Formal Verification & Automated Reasoning
- **Nexus Origin**: Diverges at **Backtracking, Branch & Bound, and State-Space Search** (Topic 03) and **2-SAT/3-SAT Reductions** (Topic 07).
- **Core Motivation**: Testing can demonstrate the presence of bugs, but never their absence. Formal verification replaces empirical testing with mechanically checked mathematical certificates.
- **Why You Must Learn This**: Eliminates catastrophic bugs in mission-critical hardware, aviation fly-by-wire firmware, cryptographic smart contracts, and operating system kernels.
- **Real-World Impact**: Airbus A380/A350 flight-control avionics verified RTE-free by Astrée; NASA JPL Curiosity/Perseverance Mars rovers; verified seL4 microkernel; AWS Automated Reasoning Zelkova cloud security.
- **Specialization Focus**: Rigorous automated reasoning, formal methods, and interactive theorem proving.
- **Key Authors**: C. A. R. Hoare, Edsger W. Dijkstra, Patrick Cousot, Greg Nelson, John C. Reynolds, Peter W. O'Hearn, Xavier Leroy, Leonardo de Moura.
- **Reading Priority**:
  - `[MUST-READ BIBLE]`: Daniel Kroening & Ofer Strichman, *Decision Procedures: An Algorithmic Point of View*, Springer, 2016.
  - `[HIGH VALUE]`: Benjamin C. Pierce et al., *Software Foundations*, University of Pennsylvania.
- **Frontier Unsolved Barriers**:
  - *Level 5 (Doctoral Seminars)*: Inductive invariant synthesis (ICE learning, IC3/PDR), shape analysis for unbounded heaps, undecidability horizons.
  - *Level 6 (Frontier Research Challenges)*: Decidability boundary of Non-Linear Integer Arithmetic with Uninterpreted Functions ($\text{NIA} + \text{EUF}$); complete invariant generation for polynomial hybrid automata; algorithmic proof search under Voevodsky's Univalence Axiom (Homotopy Type Theory).
'''

    text = text.replace('## 4. Student Roadmap: How to Use this Multiverse', deep_dives_addition + '\n## 4. Student Roadmap: How to Use this Multiverse')

    with open('03-beyond-tda/multiverse-algorithmic-branches.md', 'w', encoding='utf-8') as f:
        f.write(text)

    print('Successfully expanded 03-beyond-tda/multiverse-algorithmic-branches.md to all 12 branches!')

if __name__ == '__main__':
    main()
