#!/usr/bin/env python3
"""
Updates data/references.json and research-ledger/ledger.md with:
1. Agent B's DOI corrections:
   - khot2002power: 10.1145/509907.510017
   - panteleev2022asymptotically: 10.1145/3519935.3520017 and arXiv:2111.03654
   - aaronson2009algebrization: 10.1145/1490270.1490272
2. Agent A's verified references.
"""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

def update_references():
    ref_path = ROOT / "data" / "references.json"
    refs = json.loads(ref_path.read_text(encoding="utf-8"))
    print(f"Initial references: {len(refs)}")

    # 1. Corrections
    for r in refs:
        if r["id"] == "khot2002power":
            r["doi"] = "10.1145/509907.510017"
            r["url"] = "https://doi.org/10.1145/509907.510017"
        elif r["id"] == "panteleev2022asymptotically":
            r["doi"] = "10.1145/3519935.3520017"
            r["arxiv"] = "arXiv:2111.03654"
            r["url"] = "https://doi.org/10.1145/3519935.3520017"

    # 2. Load Agent A handoff
    handoff_path = pathlib.Path(
        "/home/lucio_romero_m/.gemini/antigravity-cli/scratch/teamwork/eac70e97-27ef-4be3-b061-40ddd2ef76c5/.agents/teamwork/explorer_agent_a/handoff.md"
    )
    handoff_text = handoff_path.read_text(encoding="utf-8")

    # Find the json block
    start_idx = handoff_text.find("```json\n[")
    end_idx = handoff_text.find("\n]\n```", start_idx)
    if start_idx != -1 and end_idx != -1:
        json_str = handoff_text[start_idx + len("```json\n") : end_idx + 2]
        new_refs = json.loads(json_str)
        print(f"Loaded {len(new_refs)} new references from Agent A handoff.")
    else:
        raise ValueError("Could not parse json block from Agent A handoff")

    aaronson = {
        "id": "aaronson2009algebrization",
        "title": "Algebrization: A New Barrier in Complexity Theory",
        "authors": ["Scott Aaronson", "Avi Wigderson"],
        "year": 2009,
        "venue": "ACM Transactions on Computation Theory, Vol. 1, No. 1, Article 2, pp. 1-37",
        "doi": "10.1145/1490270.1490272",
        "arxiv": "0803.3984",
        "url": "https://doi.org/10.1145/1490270.1490272",
        "stage": "04-research-frontier",
        "category": "Complexity Lower Bounds & Barriers",
        "type": "paper",
        "summary": "Proves that arithmetization techniques relativize with respect to algebraic oracles, establishing the algebrization barrier for separation of complexity classes.",
        "repo_link": "04-research-frontier/barriers/README.md"
    }

    existing_ids = {r["id"] for r in refs}
    added = 0
    for nr in new_refs:
        if nr["id"] not in existing_ids:
            refs.append(nr)
            existing_ids.add(nr["id"])
            added += 1

    if "aaronson2009algebrization" not in existing_ids:
        refs.append(aaronson)
        existing_ids.add("aaronson2009algebrization")
        added += 1

    print(f"Added {added} references. Total now: {len(refs)}")
    ref_path.write_text(json.dumps(refs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def update_ledger():
    ledger_path = ROOT / "research-ledger" / "ledger.md"
    content = ledger_path.read_text(encoding="utf-8")

    # Update khot2002power DOI
    content = content.replace("10.1145/509907.509989", "10.1145/509907.510017")

    # Update panteleev2022asymptotically DOI
    content = content.replace("10.1109/TIT.2022.3190140", "10.1145/3519935.3520017")

    # Append new records if not present
    new_entries = """
#### <a id="woodruff2014sketching"></a>`[woodruff2014sketching]` Sketching as a Tool for Numerical Linear Algebra

- **Full Authors**: David P. Woodruff
- **Year**: 2014
- **Archival Venue**: *Foundations and Trends in Theoretical Computer Science*, Vol. 10, No. 1–2, pp. 1–157
- **Digital Object Identifier (DOI)**: [`10.1561/0400000060`](https://doi.org/10.1561/0400000060)
- **arXiv Record**: [`arXiv:1411.4357`](https://arxiv.org/abs/1411.4357)
- **Canonical URL**: [https://doi.org/10.1561/0400000060](https://doi.org/10.1561/0400000060)
- **Publication Type**: `Survey / Monograph`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Randomized Numerical Linear Algebra & Sketching`
- **Curriculum Module Link**: [`03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md`](../03-beyond-tda/branches/15-randomized-numerical-linear-algebra/README.md)
- **Theoretical Contribution & Significance**: Foundational monograph unifying linear sketching, oblivious subspace embeddings, CountSketch, and relative-error low-rank approximations.
- **Verification Status**: Verified via CrossRef / DBLP / arXiv through November 2026.

#### <a id="atserias2013size"></a>`[atserias2013size]` Size Bounds and Query Plans for Relational Joins

- **Full Authors**: Albert Atserias, Martin Grohe, Dániel Marx
- **Year**: 2013 (Conference FOCS 2008)
- **Archival Venue**: *SIAM Journal on Computing*, Vol. 42, No. 4, pp. 1737–1767
- **Digital Object Identifier (DOI)**: [`10.1137/110859440`](https://doi.org/10.1137/110859440)
- **arXiv Record**: None
- **Canonical URL**: [https://doi.org/10.1137/110859440](https://doi.org/10.1137/110859440)
- **Publication Type**: `Peer-Reviewed`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Database Theory & Worst-Case Optimal Joins`
- **Curriculum Module Link**: [`03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md`](../03-beyond-tda/branches/16-database-theory-and-worst-case-optimal-joins/README.md)
- **Theoretical Contribution & Significance**: Proves the fundamental AGM inequality bounding the output size of conjunctive queries by the fractional edge cover number of the query hypergraph.
- **Verification Status**: Verified via CrossRef / DBLP / IEEE Xplore through November 2026.

#### <a id="karaman2011sampling"></a>`[karaman2011sampling]` Sampling-based Algorithms for Optimal Motion Planning

- **Full Authors**: Sertac Karaman, Emilio Frazzoli
- **Year**: 2011
- **Archival Venue**: *The International Journal of Robotics Research*, Vol. 30, No. 7, pp. 846–894
- **Digital Object Identifier (DOI)**: [`10.1177/0278364911406761`](https://doi.org/10.1177/0278364911406761)
- **arXiv Record**: [`arXiv:1105.1186`](https://arxiv.org/abs/1105.1186)
- **Canonical URL**: [https://doi.org/10.1177/0278364911406761](https://doi.org/10.1177/0278364911406761)
- **Publication Type**: `Peer-Reviewed`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Algorithmic Robotics & Motion Planning`
- **Curriculum Module Link**: [`03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md`](../03-beyond-tda/branches/17-algorithmic-robotics-and-motion-planning/README.md)
- **Theoretical Contribution & Significance**: Establishes that standard PRM and RRT converge to suboptimal solutions with probability 1, introduces RRT* and PRM*, and proves asymptotic optimality almost surely.
- **Verification Status**: Verified via CrossRef / DBLP / arXiv through November 2026.

#### <a id="pevzner2001eulerian"></a>`[pevzner2001eulerian]` An Eulerian Path Approach to DNA Fragment Assembly

- **Full Authors**: Pavel A. Pevzner, Haixu Tang, Michael S. Waterman
- **Year**: 2001
- **Archival Venue**: *Proceedings of the National Academy of Sciences (PNAS)*, Vol. 98, No. 17, pp. 9748–9753
- **Digital Object Identifier (DOI)**: [`10.1073/pnas.171285098`](https://doi.org/10.1073/pnas.171285098)
- **arXiv Record**: None
- **Canonical URL**: [https://doi.org/10.1073/pnas.171285098](https://doi.org/10.1073/pnas.171285098)
- **Publication Type**: `Peer-Reviewed`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Computational Biology & Genomics`
- **Curriculum Module Link**: [`03-beyond-tda/branches/18-computational-biology-and-genomics/README.md`](../03-beyond-tda/branches/18-computational-biology-and-genomics/README.md)
- **Theoretical Contribution & Significance**: Replaces the classical NP-hard Overlap-Layout-Consensus Hamiltonian path paradigm with an exact Eulerian path in de Bruijn graphs.
- **Verification Status**: Verified via CrossRef / PNAS through November 2026.

#### <a id="calinescu2011maximizing"></a>`[calinescu2011maximizing]` Maximizing a Monotone Submodular Function Subject to a Matroid Constraint

- **Full Authors**: Gruia Călinescu, Chandra Chekuri, Martin Pál, Jan Vondrák
- **Year**: 2011 (Conference FOCS 2007)
- **Archival Venue**: *SIAM Journal on Computing*, Vol. 40, No. 6, pp. 1740–1766
- **Digital Object Identifier (DOI)**: [`10.1137/080733991`](https://doi.org/10.1137/080733991)
- **arXiv Record**: None
- **Canonical URL**: [https://doi.org/10.1137/080733991](https://doi.org/10.1137/080733991)
- **Publication Type**: `Peer-Reviewed`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Algorithmic Operations Research & Continuous Combinatorics`
- **Curriculum Module Link**: [`03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md`](../03-beyond-tda/branches/19-operations-research-and-combinatorial-optimization/README.md)
- **Theoretical Contribution & Significance**: Discovers the Continuous Greedy algorithm on multilinear relaxation, achieving an optimal $(1 - 1/e)$-approximation under arbitrary matroid constraints.
- **Verification Status**: Verified via CrossRef / DBLP through November 2026.

#### <a id="aaronson2009algebrization"></a>`[aaronson2009algebrization]` Algebrization: A New Barrier in Complexity Theory

- **Full Authors**: Scott Aaronson, Avi Wigderson
- **Year**: 2009
- **Archival Venue**: *ACM Transactions on Computation Theory*, Vol. 1, No. 1, Article 2, pp. 1–37
- **Digital Object Identifier (DOI)**: [`10.1145/1490270.1490272`](https://doi.org/10.1145/1490270.1490272)
- **arXiv Record**: [`arXiv:0803.3984`](https://arxiv.org/abs/0803.3984)
- **Canonical URL**: [https://doi.org/10.1145/1490270.1490272](https://doi.org/10.1145/1490270.1490272)
- **Publication Type**: `Peer-Reviewed`
- **Theoretical Epistemology**: `Proven Theorem`
- **Subject Category**: `Complexity Lower Bounds & Structural Barriers`
- **Curriculum Module Link**: [`04-research-frontier/barriers/README.md`](../04-research-frontier/barriers/README.md)
- **Theoretical Contribution & Significance**: Proves that arithmetization techniques relativize with respect to algebraic oracles, establishing the algebrization barrier for separation of complexity classes.
- **Verification Status**: Verified via CrossRef / ACM Digital Library through November 2026.
"""

    if "[woodruff2014sketching]" not in content:
        content = content.rstrip() + "\n\n" + new_entries.strip() + "\n"

    ledger_path.write_text(content, encoding="utf-8")
    print("Updated research-ledger/ledger.md successfully.")

if __name__ == "__main__":
    update_references()
    update_ledger()
