# Milestone 2 Request: Workspace Memory Reconciliation and Empirical Audit

**Date**: November 6, 2026  
**Milestone**: Milestone 2 — Workspace Memory Reconciliation and Empirical Audit  
**Authority**: Governed by [`AGENTS.md`](../../AGENTS.md) permanent workspace rules and Milestone 2 Dispatch  
**Working Directory**: `/home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica`  

---

## 1. Objectives

1. **Preserve Isolated Git Environment**:
   - Maintain strict repository isolation on branch `agent/theory-of-algorithms` without touching remotes, rebasing, or resetting.
2. **Author Top-Level Project Roadmap (`roadmap.md`)**:
   - Create canonical strategic roadmap at repository root detailing the 5 core workstreams:
     * Workstream 1: Agent Team & Reusable Skills Infrastructure
     * Workstream 2: Workspace Memory Reconciliation & Empirical Audit
     * Workstream 3: Multiverse Dashboard & Lecture Presentation Visual Overhaul
     * Workstream 4: Curriculum Deepening & Exercise Standardization
     * Workstream 5: Research Frontiers, Practical Projects & Automated Test Expansion
   - Document milestones M1 through M5, architectural dependencies, validation gates, and tracking ledgers.
3. **Establish Permanent Research Ledger (`research-ledger/`)**:
   - Author `research-ledger/README.md` and `research-ledger/ledger.md`.
   - Index all 174 verified scientific publications from `data/references.json` with complete bibliographic metadata (Title, Authors, Year, Venue, canonical DOI or URL).
   - Explicitly classify entries: Peer-Reviewed, Preprint, Proven Theorem, Open Conjecture, Survey, Historical Landmark.
   - Establish strict verification procedures through November 2026.
4. **Reconcile Execution State (`state.md`)**:
   - Synchronize `state.md` with current repository reality:
     * Correct slide count to 43 standalone HTML decks in `slides/`.
     * Correct scientific literature count to 174 verified works in `data/references.json`, `docs/bibliography.md`, and `research-ledger/ledger.md`.
     * Correct Multiverse monograph count to 12 comprehensive doctoral monographs in `03-beyond-tda/branches/`.
     * Synchronize with recent Git commits up to HEAD `f17a914` (documenting Phase 12 full 12-branch expansion and Phase 13 agent infrastructure).
     * Accurately state exercise distribution: Stages 00 and 01 conform to 15 problems per topic; Stage 02 has 8–10 embedded exercises per README (15-problem layout scheduled for Milestone 4).
     * Record Milestone 1 completion and Milestone 2 active status.
5. **Update Curriculum Architecture Map (`docs/curriculum-map.md`)**:
   - Expand the Multiverse table from 8 to 12 branches, adding Branch 09 (`proof-complexity`), Branch 10 (`statistical-physics`), Branch 11 (`continuous-opt`), and Branch 12 (`formal-verification`).
6. **Sanitize Demographic Rarity Statistics and Post-PhD Tier Labels (`data/study-path.json` & `index.html`)**:
   - Purge all invented professional rarity statistics and population estimates:
     Replace `~10,000,000 students`, `~500,000 graduates`, `~50,000 specialists`, `~2,000 scientists`, `<50 active researchers`, `~10 People Worldwide` with pedagogical difficulty descriptions:
     * Level 0: "Foundational Undergraduate Preparation"
     * Level 1: "Core Theory of Algorithms Standard"
     * Level 2: "Advanced Graduate & Master's Level"
     * Level 3: "Multiverse Nexus & Specialized Disciplinary Crossings"
     * Level 4: "Advanced Doctoral Algorithms & Complexity"
     * Level 5: "Doctoral Research Frontier & Unresolved Challenge Preparation"
   - Purge "Post-PhD" tier descriptions in `index.html` and `data/study-path.json`, replacing them with "Frontier Research Challenges" / "Doctoral Preparation" per `AGENTS.md` Rule 8.
7. **Empirical Quality Audit and Verification**:
   - Verify repository invariants with zero errors across `scripts/validate_structure.py`, `scripts/validate_html.py`, and `tests/test_all_algorithms.py`.
