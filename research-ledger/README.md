# Research Ledger: Theoretical Computer Science (`research-ledger/README.md`)

**Repository**: `theory-of-algorithms`  
**Current State**: 357 Verified Primary Scientific Works  
**Coverage**: Classical Antiquity (c. 300 BCE) through November 2026 Frontiers  
**Canonical Data Store**: [`data/references.json`](../data/references.json)  
**Human-Readable Bibliography**: [`docs/bibliography.md`](../docs/bibliography.md)  
**Ledger Index**: [`ledger.md`](ledger.md)  

---

## 1. Purpose and Mandate

The **Research Ledger** is the canonical verification archive of the `theory-of-algorithms` workspace, established pursuant to [`AGENTS.md`](../AGENTS.md) Rule 4 (*"Research integrity: Never invent scientific references, authors, results, theorems, DOIs, publication dates, complexity bounds, quotations, or open problems"*), Rule 5 (*"Research depth and persistence"*), and Rule 13 (*"Project memory and history"*).

Every scientific claim, algorithm correctness proof, lower bound, and complexity theorem in this curriculum must be traceable to primary, peer-reviewed computer science and mathematics literature or verified archival preprints.

---

## 2. Taxonomic Classification System

Each entry in the research ledger is classified according to formal academic and theoretical criteria:

1. **Peer-Reviewed**: Published in archival peer-reviewed journals (e.g., *Journal of the ACM*, *SIAM Journal on Computing*, *IEEE Transactions on Information Theory*) or selective peer-reviewed conference proceedings (e.g., ACM STOC, IEEE FOCS, ACM-SIAM SODA, ICALP, ITCS, NeurIPS, ICML).
2. **Preprint**: Archival scientific papers distributed via arXiv, Cryptology ePrint Archive, or institutional repositories (often prior to or concurrent with formal journal publication).
3. **Proven Theorem**: Papers whose primary theoretical payload is a fully resolved, mathematically verified theorem (e.g., Max-Flow Min-Cut duality, Cook-Levin NP-completeness, AKS primality test, Chen et al. almost-linear-time min-cost flow).
4. **Open Conjecture / Barrier**: Publications defining, analyzing, or bounding major open scientific conjectures or fundamental proof barriers (e.g., Cook's P vs NP, Impagliazzo-Paturi ETH/SETH, Khot's Unique Games Conjecture, Razborov-Rudich Natural Proofs, Aaronson-Wigderson Algebrization).
5. **Survey / Monograph**: Comprehensive pedagogical surveys, doctoral dissertations, and canonical advanced graduate textbooks (e.g., CLRS, Arora-Barak, Papadimitriou, Schrijver, Motwani-Raghavan).
6. **Historical Landmark**: Founding historical works that introduced fundamental mathematical paradigms before modern conference publishing standards (e.g., Euclid, Turing 1936, Shannon 1948, Von Neumann 1928, Dijkstra 1959, Kruskal 1956).

---

## 3. Verification Protocol Through November 2026

To guarantee 100% scientific authenticity and prevent bibliographic hallucinations, every entry in this ledger adheres to the following verification workflow:

1. **Identifier Resolution**:
   - Every modern paper must have a valid Digital Object Identifier (DOI) resolving via `https://doi.org/` or an official arXiv identifier resolving via `https://arxiv.org/abs/`.
   - Verified DOIs: **320 of 357 entries** (all applicable published works; remaining books/reports/preprints carry explicit `doi: null` with verified `https://` URLs).
   - Verified arXiv records: **115 entries** (32.2% of corpus).
   - Canonical URLs: **357 of 357 entries** (100% coverage).
2. **Venue and Author Cross-Checking**:
   - Cross-referenced against the DBLP Computer Science Bibliography (`https://dblp.org/`) and publisher portals (ACM Digital Library, IEEE Xplore, SpringerLink, ScienceDirect, SIAM).
   - Author names, co-author lists, and publication years verified against official conference proceedings tables of contents.
3. **Temporal Cutoff Audit (Through November 2026)**:
   - All references from 2020 through 2026 have been individually verified against genuine published proceedings or accepted preprints (e.g., FOCS 2022, STOC 2024, FOCS 2024, SODA 2025, STOC 2025).
   - Zero synthetic future citations or hallucinated DOIs.
4. **Bidirectional Curriculum Linking**:
   - Every entry is linked to its corresponding theoretical module (`00-prerequisites/` through `04-research-frontier/`), where its theorems, proof mechanics, and algorithms are taught.

---

## 4. Maintenance and Synchronization

- Automated synchronization across `data/references.json`, `docs/bibliography.md`, `research-ledger/ledger.md`, and `research-ledger/README.md` is maintained via `scripts/generate_bibliography.py` and `scripts/sync_bib_and_ledger.py` (`--check` supported).
- Whenever a new primary research paper is added, it must be validated by the `research-scientist` agent, checked by the `mathematical-auditor` agent, and recorded in both `data/references.json` and `research-ledger/ledger.md`.

---

## 5. Architectural & Universe Coverage Documents

- **Algorithmic Universe Coverage Matrix**: [`mission-14-coverage-matrix.md`](mission-14-coverage-matrix.md) — 36-domain taxonomy spanning core TCS, intensive neighbors (Branches 01–19), and detailed second-pass dossiers.
- **Yggdrasil 2.0 Architectural Specification**: [`../docs/yggdrasil-2-architecture.md`](../docs/yggdrasil-2-architecture.md) — Multi-viewport interactive curriculum tree engine, projection views, and dynamic telemetry layout.
