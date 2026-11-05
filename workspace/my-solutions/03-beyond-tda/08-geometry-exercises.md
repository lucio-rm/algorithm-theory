# Student Exercise Workspace: Computational Geometry & Topological Data Analysis

**Branch**: Multiverse Branch 08 (`GEO`)  
**Primary Monograph**: [`08-computational-geometry-and-topological-data-analysis.md`](../../../03-beyond-tda/branches/08-computational-geometry-and-topological-data-analysis.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 01 (Divide and Conquer) & Topic 07 (Approximation Algorithms)  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below covering persistent homology boundary matrix reduction, the Johnson-Lindenstrauss lemma, Sinkhorn optimal transport scaling, Vietoris-Rips vs. Čech topological interleaving, parabolic lifting for Voronoi polyhedra, and bottleneck stability of persistence diagrams. Full reference solutions are given in Section 6 of [`08-computational-geometry-and-topological-data-analysis.md`](../../../03-beyond-tda/branches/08-computational-geometry-and-topological-data-analysis.md).

---

## Exercise 1 (Level 0 — Warmup: Boundary Matrix Reduction Execution)
*Topic: Persistent Homology & Gaussian Elimination over $\mathbb{Z}_2$*

### Problem Statement
Given a filtered simplicial complex $K$ consisting of 3 vertices $\{v_0, v_1, v_2\}$ and 3 edges $\{e_{01}, e_{12}, e_{02}\}$ added in order:
$$\sigma_0 = v_0, \sigma_1 = v_1, \sigma_2 = v_2, \sigma_3 = e_{01}, \sigma_4 = e_{12}, \sigma_5 = e_{02}$$
1. Construct the $6 \times 6$ boundary matrix $D$ over $\mathbb{Z}_2$, where $D_{i, j} = 1$ iff $\sigma_i$ is a codimension-1 face of $\sigma_j$.
2. Execute the column reduction algorithm: for $j = 0, \dots, 5$, while there exists $k < j$ with $\operatorname{low}(k) = \operatorname{low}(j)$, set $\operatorname{col}(j) \leftarrow \operatorname{col}(j) \oplus \operatorname{col}(k)$.
3. From the reduced matrix $R$, identify all persistence intervals $[\operatorname{birth}, \operatorname{death})$ for $H_0$ and $H_1$.

### My Derivation & Proof Scratchpad
```markdown
[Construct matrix D, perform column additions, and extract persistence pairs]
```

### Self-Check Rubric
- [ ] $\partial(e_{01}) = v_0 + v_1 \implies \operatorname{col}(3) = [1, 1, 0, 0, 0, 0]^T, \operatorname{low}(3) = 1$.
- [ ] $\partial(e_{12}) = v_1 + v_2 \implies \operatorname{col}(4) = [0, 1, 1, 0, 0, 0]^T, \operatorname{low}(4) = 2$.
- [ ] $\partial(e_{02}) = v_0 + v_2 \implies \operatorname{col}(5) = [1, 0, 1, 0, 0, 0]^T, \operatorname{low}(5) = 2$.
- [ ] Collision at $\operatorname{low}(5) = \operatorname{low}(4) = 2$: add $\operatorname{col}(4)$ to $\operatorname{col}(5) \implies [1, 1, 0, 0, 0, 0]^T$.
- [ ] Collision at $\operatorname{low}(5) = \operatorname{low}(3) = 1$: add $\operatorname{col}(3)$ to $\operatorname{col}(5) \implies [0, 0, 0, 0, 0, 0]^T$.
- [ ] Zero column $\operatorname{col}(5)$ signifies birth of 1-cycle $H_1$ with persistence $[5, \infty)$.

---

## Exercise 2 (Level 1 — Foundational: Johnson–Lindenstrauss Dimension Calculation)
*Topic: Metric Embeddings & Random Projections*

### Problem Statement
The Johnson-Lindenstrauss Lemma guarantees that any set of $n$ points in Euclidean space can be embedded into $\mathbb{R}^k$ with distortion at most $1 \pm \epsilon$, provided:
$$k \ge \frac{8 \ln(n)}{\epsilon^2}$$
1. For an empirical dataset of $n = 10^6$ points and distortion tolerance $\epsilon = 0.1$, calculate the minimum dimension $k$.
2. Prove that if $A \in \mathbb{R}^{k \times d}$ has i.i.d. Gaussian entries $A_{i, j} \sim \mathcal{N}(0, 1/k)$, then $\mathbb{E}[\|A x\|^2] = \|x\|^2$ for any vector $x \in \mathbb{R}^d$.

### My Derivation & Proof Scratchpad
```markdown
[Compute numerical dimension k and verify Gaussian expectation]
```

### Self-Check Rubric
- [ ] $\ln(10^6) = 6 \ln(10) \approx 6 \times 2.302585 = 13.8155$.
- [ ] $k \ge \frac{8 \times 13.8155}{(0.1)^2} = \frac{110.524}{0.01} \approx 11053$.
- [ ] Expectation: $\mathbb{E}[\|Ax\|^2] = \sum_{i=1}^k \mathbb{E}\left[\left(\sum_j A_{ij} x_j\right)^2\right] = \sum_{i=1}^k \sum_j \frac{1}{k} x_j^2 = \|x\|^2$.

---

## Exercise 3 (Level 2 — Application: Sinkhorn Kernel Scaling Step)
*Topic: Entropic Optimal Transport & Matrix Scaling*

### Problem Statement
Given probability vectors $r = (0.5, 0.5)^T$, $c = (0.6, 0.4)^T$, and cost matrix $M = \begin{pmatrix} 0 & 2 \\ 1 & 0 \end{pmatrix}$ with entropic regularization $\epsilon = 1$:
1. Compute the Gibbs kernel matrix $K = \exp(-M / \epsilon)$.
2. Perform two full iterations of the Sinkhorn-Knopp diagonal scaling:
$$u \leftarrow \frac{r}{K v}, \quad v \leftarrow \frac{c}{K^T u}$$
starting from initial vector $v^{(0)} = (1, 1)^T$.
3. Compute the approximate transport plan $P = \operatorname{diag}(u) K \operatorname{diag}(v)$ and verify marginal constraints.

### My Derivation & Proof Scratchpad
```markdown
[Compute Gibbs kernel K and trace alternating scaling updates]
```

### Self-Check Rubric
- [ ] $K = \begin{pmatrix} e^0 & e^{-2} \\ e^{-1} & e^0 \end{pmatrix} \approx \begin{pmatrix} 1 & 0.1353 \\ 0.3679 & 1 \end{pmatrix}$.
- [ ] Update $u^{(1)} = \frac{(0.5, 0.5)^T}{K (1, 1)^T} = \frac{(0.5, 0.5)^T}{(1.1353, 1.3679)^T} \approx (0.4404, 0.3655)^T$.
- [ ] Update $v^{(1)} = \frac{(0.6, 0.4)^T}{K^T u^{(1)}}$.
- [ ] Show geometric convergence to doubly-stochastic scaled matrix.

---

## Exercise 4 (Level 3 — Analysis: Vietoris–Rips vs. Čech Interleaving)
*Topic: Simplicial Complexes & Nerve Theorem*

### Problem Statement
Let $X \subset \mathbb{R}^d$ be a finite point cloud in Euclidean space.
1. State the precise definitions of the Čech complex $\operatorname{Cech}_\epsilon(X)$ and the Vietoris-Rips complex $\operatorname{VR}_{2\epsilon}(X)$.
2. Prove the canonical topological interleaving:
$$\operatorname{Cech}_\epsilon(X) \subseteq \operatorname{VR}_{2\epsilon}(X) \subseteq \operatorname{Cech}_{2\epsilon}(X)$$
3. Explain why the Vietoris-Rips complex is preferred in computational practice despite Čech having the homotopy equivalence guarantee from the Nerve Theorem.

### My Derivation & Proof Scratchpad
```markdown
[Formulate geometric containment and clique expansion property]
```

### Self-Check Rubric
- [ ] $\sigma \in \operatorname{Cech}_\epsilon(X) \iff \bigcap_{x \in \sigma} B(x, \epsilon) \ne \emptyset \implies \operatorname{dist}(x, x') \le 2\epsilon$ for all $x, x' \in \sigma$.
- [ ] Thus every simplex in $\operatorname{Cech}_\epsilon(X)$ has pairwise distances $\le 2\epsilon \implies \sigma \in \operatorname{VR}_{2\epsilon}(X)$.
- [ ] Preferred in practice because $\operatorname{VR}$ is a flag (clique) complex: determined entirely by 1-skeleton (graph), avoiding multi-ball intersection checks.

---

## Exercise 5 (Level 4 — Synthesis: Parabolic Lifting and Voronoi Polyhedra)
*Topic: Discrete Convex Geometry & Duality*

### Problem Statement
Consider the parabolic lifting map $\pi : \mathbb{R}^d \to \mathbb{R}^{d+1}$ defined by $\pi(x) = (x, \|x\|^2)$.
Let $P = \{p_1, \dots, p_n\} \subset \mathbb{R}^d$.
1. Derive the equation of the tangent hyperplane to the paraboloid $z = \|x\|^2$ at the lifted point $\pi(p_i)$.
2. Show that the vertical distance from $\pi(x)$ to the tangent plane at $\pi(p_i)$ is equal to $\|x - p_i\|^2$.
3. Prove that the Voronoi diagram of $P$ in $\mathbb{R}^d$ is the vertical projection of the lower envelope of the $n$ tangent hyperplanes in $\mathbb{R}^{d+1}$.
4. Conclude that Delaunay Triangulation is the projection of the lower convex hull of $\pi(P)$.

### My Derivation & Proof Scratchpad
```markdown
[Derive tangent plane equation, distance identity, and convex hull projection]
```

### Self-Check Rubric
- [ ] Paraboloid function: $f(x) = \|x\|^2$. Gradient $\nabla f(p) = 2p$.
- [ ] Tangent plane at $\pi(p_i)$: $z = \|p_i\|^2 + 2 p_i^T (x - p_i) = 2 p_i^T x - \|p_i\|^2$.
- [ ] Vertical distance: $\|x\|^2 - (2 p_i^T x - \|p_i\|^2) = \|x - p_i\|^2$.
- [ ] Lower envelope minimizes distance $\implies$ maps to closest point in $P$ (Voronoi cell).

---

## Exercise 6 (Level 5 — Research Frontier: Bottleneck Stability of Persistence Diagrams)
*Topic: Algebraic Topology & Metric Geometry*

### Problem Statement
State and prove the Cohen-Steiner, Edelsbrunner, and Harer (2007) Stability Theorem for persistence diagrams:
Let $f, g : X \to \mathbb{R}$ be two tame functions on a triangulable space $X$.
1. Define the bottleneck distance $d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g))$ using bijections matching off-diagonal points and diagonal projections.
2. Prove that:
$$d_B(\operatorname{Dgm}(f), \operatorname{Dgm}(g)) \le \|f - g\|_\infty$$
3. Detail how the Box Lemma / Interpolation argument guarantees that as a filtration is perturbed by at most $\epsilon$, each birth-death point $(b, d)$ moves by at most $\epsilon$ in the $L_\infty$ metric.

### My Derivation & Proof Scratchpad
```markdown
[State bottleneck distance matching definition and summarize the Box Lemma]
```

### Self-Check Rubric
- [ ] Define $\gamma : \operatorname{Dgm}(f) \to \operatorname{Dgm}(g)$ allowing diagonal matches $(p, \Delta(p))$.
- [ ] Define $d_B = \inf_\gamma \sup_p \|p - \gamma(p)\|_\infty$.
- [ ] Box Lemma: The number of points in a rectangle $R$ in the persistence diagram equals the rank difference of persistent homology images.
- [ ] Straight-line homotopy $f_t = (1-t)f + tg$ decomposes perturbation into elementary switch events.
