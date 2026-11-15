# Sub-Branch 17.2: Sampling-Based Motion Planning (PRM, RRT, RRT*)

**Parent Branch**: [`../`](../README.md) (Algorithmic Robotics and Motion Planning)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation
In real-world robotic systems with high degrees of freedom (e.g. 7-DOF manipulator arms, humanoid robots, multi-joint industrial robots), exact cell decomposition suffers the curse of dimensionality ($O(n^k)$). Sampling-based algorithms bypass explicit representation of $\mathcal{C}_{\text{obs}}$, probing the continuous space exclusively through randomized collision checks.

---

## 2. Mathematical Formalization & Theorems
### 2.1 Probabilistic Roadmaps (PRM) & Rapidly-exploring Random Trees (RRT)
- **PRM (Kavraki et al. 1996)**: Samples random points in $\mathcal{C}_{\text{free}}$, connects local $k$-nearest neighbors, and evaluates multiple queries via shortest-path search on the roadmap.
- **RRT (LaValle 1998)**: Grows a tree from $q_{\text{start}}$ towards randomly sampled targets $q_{\text{rand}}$, naturally biasing exploration toward unexplored regions.

### 2.2 Asymptotic Optimality (Karaman & Frazzoli 2011)
Standard RRT and PRM yield suboptimal trajectories almost surely. RRT\* achieves asymptotic optimality almost surely by searching a ball of radius $r_n = \gamma (\frac{\log n}{n})^{1/d}$ and rewiring neighbor trees whenever a shorter connection path is discovered.

---

## 3. Algorithmic Applications
- **Manipulator Arm Trajectory Generation**: Fast planning in 6-DOF to 14-DOF for pick-and-place assembly.
- **Surgical Robotics**: Needle insertion and endoscopic tool navigation avoiding critical anatomical structures.
