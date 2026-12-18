# Iteration 0009 — Request (`history/0009-deepening-and-standardization/request.md`)

## Scope of Phase 9: Exercise Standardization, Student Workspace & Frontier Expansion

1. **Subagent Orchestration**:
   - Deploy and leverage subagents without killing any existing agents (`USE THE AGENTS`, `must not kill the agents`).
2. **Standardization of 15 Exercises per Theme**:
   - Audit and standardize problem sets across every foundational and core module to **EXACTLY 15 exercises** under the strict difficulty distribution:
     - Level 0: exactly 1 exercise
     - Level 1: exactly 1 exercise
     - Level 2: exactly 5 exercises
     - Level 4: exactly 5 exercises
     - Level 5: exactly 3 exercises
     - *(Total: 1 + 1 + 5 + 5 + 3 = 15; zero Level 3, zero Level 6).*
   - Provide 1-to-1 matching proofs and derivations in `solutions.md`.
3. **Dedicated Student Workspace (`workspace/`)**:
   - Provide a user-friendly student workspace where the user can solve exercises, write proofs, log questions, and run Python code.
4. **Pedagogical Slide Presentations**:
   - Enrich slide decks with color-coded diagrams, inline SVGs (Nord/Catppuccin palettes), progressive reveals (`class="fragment"`), and multi-lecture sequences (`04a`/`04b` DP, `05a`/`05b` LP, `06a`/`06b` Flows).
5. **Advanced Theoretical Frontiers**:
   - Cover all algorithmic branches to the post-PhD theoretical frontier:
     - Evolutionary & Nature-Inspired Algorithms (Genetic Algorithms, Schema Theorem, Differential Evolution, CMA-ES, Simulated Annealing, Ant Colony Optimization, Particle Swarm Optimization).
     - Algorithmic Game Theory (CFR on Kuhn Poker, Myerson optimal auctions with ironed virtual valuations, Roughgarden's $(\lambda, \mu)$-smoothness).
     - Dynamic Programming Speedups (Monge quadrangle inequality, Knuth $O(n^2)$ OBST, Convex Hull Trick, Li Chao trees, Aliens trick / WQS binary search, Broken-profile grid tilings).
     - Quantum and Counting Frontiers (Hamiltonian simulation, QSP/QSVT, HHL, QAOA limitations).
     - Open Problems (2-to-2 games, matrix multiplication $\omega$ bounds up to SODA 2025).
6. **Historical Genesis**:
   - Detail the historical origin for all algorithms: creator, year, paper, and motivation in `fundamentals.md`.
7. **Execution Constraint**:
   - Check `date` before terminating; do not terminate before 20:30.
