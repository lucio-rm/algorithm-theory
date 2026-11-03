# Questions & Inquiries Log (`workspace/notes-and-questions/questions-log.md`)

Use this document to track questions, doubts, confusing proof steps, or open hypotheses that arise while studying.

---

## Template for Logging a Question

```markdown
### [Q-001] Topic / Paradigm Name
- **Date**: YYYY-MM-DD
- **Context / Source**: e.g., `01-core-tda/dynamic-programming/theory/fundamentals.md` §4.2
- **Question**: What was not immediately intuitive or where did the derivation feel non-obvious?
- **My Initial Hypothesis**: What do I think might be happening?
- **Resolution / Explanation**: Once resolved (via office hours, re-reading, literature, or experimentation), record the exact reason here.
- **Key Takeaway**: One sentence summarizing the core insight.
- **Status**: [OPEN / RESOLVED]
```

---

## Log Entries

### [Q-001] Example Entry: Dinic vs Edmonds-Karp Residual Graphs
- **Date**: 2026-11-03
- **Context**: `01-core-tda/network-flows/theory/fundamentals.md`
- **Question**: Why does Dinic's algorithm construct a layered graph (level graph) via BFS instead of augmenting paths directly like Edmonds-Karp?
- **Resolution**: Edmonds-Karp finds a single shortest path via BFS in $O(E)$ time per augmentation, yielding $O(V E^2)$. Dinic builds a BFS level graph once in $O(E)$ time and then pushes multiple blocking flows using DFS in $O(V E)$ time. Since the distance $d(s, t)$ strictly increases with each phase, there are at most $V-1$ phases, yielding $O(V^2 E)$ overall time.
- **Key Takeaway**: Dinic batches multiple augmenting paths within the same BFS distance layer, reducing total graph traversals.
- **Status**: RESOLVED

---

### [Q-002] Your Question Here
- **Date**: 
- **Context / Source**: 
- **Question**: 
- **My Initial Hypothesis**: 
- **Resolution / Explanation**: 
- **Key Takeaway**: 
- **Status**: OPEN
