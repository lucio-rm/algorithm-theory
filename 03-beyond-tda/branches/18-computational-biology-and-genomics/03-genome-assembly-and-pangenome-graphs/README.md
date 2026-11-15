# Sub-Branch 18.3: Genome Assembly and Pangenome Graphs

> **Parent Treatise**: [Branch 18 Monograph](../../18-computational-biology-and-genomics.md) | [Branch Folder](../README.md)  
> **Companion Modules**: [`computational_genomics.py`](../computational_genomics.py) (`DeBruijnAssembler`, `VariationGraph`)  
> **Exercise Suite**: [`problems.md`](../exercises/problems.md) (Exercises 6, 7) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition: Escaping Reference Bias

Since the completion of the Human Genome Project in 2003, genomics relied on a single **linear reference genome** (e.g. GRCh38). When analyzing DNA from an individual patient, sequencing reads are mapped against this single flat template. However, if a patient carries a structural variation (such as a 10,000-base-pair insertion or a chromosome inversion absent in the reference), the aligner treats the read as non-matching junk and discards it. This phenomenon is known as **reference bias**.

To eliminate reference bias, the genomic frontier shifted to **Pangenome Graphs** (Garrison et al. 2018). Instead of a single 1D string, a pangenome is modeled as a **Bidirected Variation Graph**:
- Nodes contain shared DNA sequence segments.
- Edges connect adjacent segments.
- Alternative alleles, single nucleotide polymorphisms (SNPs), and structural variants appear naturally as **bubbles** or alternative parallel paths.
- Each individual genome corresponds to an end-to-end walk through the graph.

On the de novo assembly side, assembling reads without any reference genome was historically modeled as finding a Hamiltonian path through an overlap graph—an NP-hard problem. **De Bruijn Graphs** (Pevzner et al. 2001) bypass this hardness by splitting reads into $k$-mers: vertices become $(k-1)$-mers and edges become $k$-mers, transforming assembly into a linear-time **Eulerian Path** traversal.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{M} \subset \Sigma^k$ | Multiset of all $k$-mers extracted from sequencing reads. |
| $G_k = (V, E)$ | De Bruijn graph: $V = \Sigma^{k-1}$ (prefixes/suffixes) and $E = \mathcal{M}$. |
| $\text{in}(v), \text{out}(v)$ | In-degree and out-degree of vertex $v$ in $G_k$. |
| $\Delta(v) = \text{out}(v) - \text{in}(v)$ | Degree imbalance of vertex $v$. |
| $G = (V, E, \mathcal{P})$ | Bidirected Variation Graph: nodes $V$ labeled with sequences, edges $E$, and haplotype paths $\mathcal{P}$. |
| $v^+, v^-$ | Sides (orientations) of bidirected node $v \in V$, modeling double-stranded DNA reverse complementation. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### Theorem 1 (Linear-Time Eulerian Assembly Theorem; Pevzner et al. 2001)
Let $G_k = (V, E)$ be the De Bruijn multigraph constructed from a set of error-free reads with full coverage of sequence $S$. If $S$ does not contain unresolvable repeats, an Eulerian path exists and can be extracted in strictly linear time $O(|V| + |E|)$ via Hierholzer's algorithm.

**Step-by-Step Proof**:
1. *Degree Balance Invariant*: In sequence $S$, every internal $(k-1)$-mer has an immediate predecessor and successor character, so its indegree equals its outdegree in $G_k$. The start $(k-1)$-mer has $\text{out} - \text{in} = 1$, and the terminal $(k-1)$-mer has $\text{in} - \text{out} = 1$.
2. *Hierholzer's Stack Simulation*: Start at vertex $s$ with $\Delta(s) = 1$. Follow unused edges greedily until reaching vertex $t$ with $\Delta(t) = -1$ where no outgoing edges remain. This forms a primary trail.
3. *Cycle Splicing*: For any vertex $u$ on the primary trail that still has unused outgoing edges, following unused edges must eventually return to $u$ because all internal vertices are degree-balanced.
4. *Backtracking via Stack*: By pushing vertices to a stack and popping to the output path only when no outgoing edges remain, all detached cycles are spliced into the trail in $O(1)$ amortized time per edge. Total execution time is $\Theta(|V| + |E|)$. $\blacksquare$

### Theorem 2 (Reference-Bias Invariance of Variation Graphs)
Aligning a query read $P$ against a variation graph $G$ evaluates compatibility against *all* indexed haplotypes $\mathcal{P}$ simultaneously without penalizing non-reference alleles.

---

## 4. Worked Numerical Trace: Assembling a Sequence with a Loop

Let 3-mer spectrum be:
$$\mathcal{M} = \{\text{"TAC"}, \text{"ACT"}, \text{"CTA"}, \text{"ACT"}, \text{"CTG"}\}.$$
Window $k = 3 \implies (k-1) = 2$.

### Step 1: Edges in De Bruijn Graph
- $e_1 = \text{"TAC"} \implies \text{"TA"} \to \text{"AC"}$
- $e_2 = \text{"ACT"} \implies \text{"AC"} \to \text{"CT"}$
- $e_3 = \text{"CTA"} \implies \text{"CT"} \to \text{"TA"}$
- $e_4 = \text{"ACT"} \implies \text{"AC"} \to \text{"CT"}$
- $e_5 = \text{"CTG"} \implies \text{"CT"} \to \text{"TG"}$

### Step 2: In/Out Degree Imbalance
- $\text{"TA"}$: $\text{in}=1, \text{out}=1 \implies \Delta = 0$
- $\text{"AC"}$: $\text{in}=1, \text{out}=2 \implies \Delta = +1$ (Start node!)
- $\text{"CT"}$: $\text{in}=2, \text{out}=2 \implies \Delta = 0$
- $\text{"TG"}$: $\text{in}=1, \text{out}=0 \implies \Delta = -1$ (End node!)

### Step 3: Hierholzer Traversal
Start at $\text{"AC"}$:
1. Follow trail: $\text{"AC"} \to \text{"CT"} \to \text{"TA"} \to \text{"AC"}$ (Cycle detected!).
2. From $\text{"AC"}$, take remaining unused edge: $\text{"AC"} \to \text{"CT"} \to \text{"TG"}$.
3. Splice loop into path:
   $$\text{"AC"} \to \text{"CT"} \to \text{"TA"} \to \text{"AC"} \to \text{"CT"} \to \text{"TG"}.$$
4. Reconstructed Sequence:
   $$\text{"A"} + \text{"C"} + \text{"T"} + \text{"A"} + \text{"C"} + \text{"T"} + \text{"G"} = \text{"ACTACTG"}.$$
   Notice that the tandem repeat $\text{"ACT"}$ was traversed twice without getting trapped!

---

## 5. Complexity Comparison Table

| Paradigm | Underlying Graph | Assembly Formulation | Computational Complexity | Sensitivity to Repeats |
| :--- | :--- | :--- | :--- | :--- |
| **Overlap-Layout-Consensus (OLC)** | Overlap Graph (read vertices) | Hamiltonian Path | NP-hard | High |
| **De Bruijn Graph (DBG)** | $k$-mer Graph (edge-centric) | Eulerian Path | $O(|V| + |E|)$ (Linear!) | Repeats longer than $k$ cause branching |
| **String Graph (Myers)** | Overlap Graph with transitive reduction | Bidirected traversal | $O(|E|)$ | Handles long reads efficiently |
| **Variation Graph (vg)** | Sequence-labeled DAG with bubbles | Path-finding & Indexing | $O(m \log |V|)$ mapping | Unbiased population representation |

---

## 6. Pseudocode with Invariant Assertions

```python
def assemble_debruijn(kmers: list[str]) -> str:
    """Reconstruct sequence from k-mers via Hierholzer's Eulerian algorithm.
    
    Invariant: Multigraph maintains exact in/out balance; cycle splicing
    ensures all edges in connected component are consumed without dead-ends.
    """
    adj = collections.defaultdict(list)
    in_deg = collections.defaultdict(int)
    out_deg = collections.defaultdict(int)
    
    for kmer in kmers:
        u, v = kmer[:-1], kmer[1:]
        adj[u].append(v)
        out_deg[u] += 1
        in_deg[v] += 1
        
    start_node = find_start_node(in_deg, out_deg)
    stack = [start_node]
    path = []
    
    while stack:
        curr = stack[-1]
        if adj[curr]:
            nxt = adj[curr].pop()
            stack.append(nxt)
        else:
            path.append(stack.pop())
            
    path.reverse()
    # Assemble sequence by concatenating start node and subsequent edge suffixes
    return path[0] + "".join(node[-1] for node in path[1:])
```

---

## 7. Edge Cases, Pathologies & Counterexamples

1. **Repeat Longer than $k$ (Contig Fragmentation)**: If a repeat sequence has length $L \ge k$, the De Bruijn graph contains an identical shared vertex for both instances. Without paired-end reads or long reads spanning the repeat, the assembler cannot resolve the correct exit path, forcing output of disjoint **contigs**.
2. **Sequencing Error Bubbles**: A single substitution error produces $k$ spurious $k$-mers, creating a false parallel path (bubble) in the graph. Assemblers collapse these bubbles by comparing read depth coverage.

---

## 8. Verified Primary Bibliography

1. **Pevzner, P. A., Tang, H., & Waterman, M. S.** (2001). *An Eulerian path approach to DNA fragment assembly*. Proceedings of the National Academy of Sciences, 98(17), 9748–9753. DOI: `10.1073/pnas.171285098`.
2. **Myers, E. W.** (2005). *The fragment assembly string graph*. Bioinformatics, 21(suppl_2), ii79–ii85. DOI: `10.1093/bioinformatics/bti1114`.
3. **Garrison, E. et al.** (2018). *Variation graph toolkit improves read mapping by heeding human pangenome variation*. Nature Biotechnology, 36(9), 875–879. DOI: `10.1038/nbt.4227`.
