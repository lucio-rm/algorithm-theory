# Sub-Branch 12.2: Swarm Intelligence and Ant Colony Optimization

**Parent Branch**: [`../`](../README.md) (Evolutionary and Nature-Inspired Search)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Swarm intelligence studies decentralized, self-organized systems where simple autonomous agents interact locally with one another and with their physical or digital environment. Global complex problem solving (finding optimal shortest paths, flocking, clustering) emerges without centralized supervision.

---

## 2. Mathematical Formalization

### 2.1 Ant Colony Optimization (ACO, Dorigo 1996)
Modeled on the stigmergic communication of foraging ants depositing pheromones:
- Transition probability: An ant at node $i$ chooses next node $j \in \mathcal{N}_i$ with probability:
  $$p_{ij} = \frac{(\tau_{ij})^\alpha (\eta_{ij})^\beta}{\sum_{k \in \mathcal{N}_i} (\tau_{ik})^\alpha (\eta_{ik})^\beta}$$
  where $\tau_{ij}$ is the accumulated pheromone intensity, $\eta_{ij} = 1 / d_{ij}$ is the heuristic visibility, and $\alpha, \beta \ge 0$ control relative importance.
- **Pheromone Evaporation & Update**:
  $$\tau_{ij} \leftarrow (1 - \rho) \tau_{ij} + \sum_{k=1}^m \Delta \tau_{ij}^k$$
  Evaporation rate $\rho \in (0, 1]$ prevents the colony from getting permanently locked into suboptimal early paths.

### 2.2 Particle Swarm Optimization (PSO, Kennedy & Eberhart 1995)
Each particle $i$ in continuous space $\mathbb{R}^d$ updates its velocity $v_i$ and position $x_i$:
$$v_i^{(t+1)} = w v_i^{(t)} + c_1 r_1 (p_i^{\text{best}} - x_i^{(t)}) + c_2 r_2 (g^{\text{best}} - x_i^{(t)})$$
$$x_i^{(t+1)} = x_i^{(t)} + v_i^{(t+1)}$$
where $w$ is the inertia weight, $p_i^{\text{best}}$ is the personal best position, and $g^{\text{best}}$ is the global swarm best position.
- **Clerc's Constriction Factor**: Guarantees dynamical stability and prevents divergence without arbitrary velocity clipping.

---

## 3. Enterprise Applications

- **Telecommunications Packet Routing (AntNet)**: Adaptive packet routing in dynamic mesh networks using mobile software agents depositing routing pheromones.
- **Fleet Vehicle Routing & Last-Mile Delivery**: Solving complex vehicle routing with time windows (VRPTW) for courier logistics.
