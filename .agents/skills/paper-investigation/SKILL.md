---
name: paper-investigation
description: Protocol for verifying primary scientific literature, resolving active DOIs, auditing publication dates through November 2026, and updating research ledgers without hallucinations.
---

# Paper Investigation: Literature Verification & Research Ledger Protocol

## 1. Overview & Objective
This skill defines the rigorous protocol for investigating, verifying, and documenting scientific literature across all modules of the Theory of Algorithms repository. It guarantees that every citation, theorem attribution, complexity bound, and research frontier dossier is grounded in authentic, peer-reviewed primary literature or verified arXiv preprints through November 2026, completely eliminating bibliographic hallucinations.

## 2. Activation Triggers
Activate this skill whenever:
- Adding or verifying bibliographic references for any topic across Stages 00–04.
- Tracking recent STOC, FOCS, SODA, ICALP, ESA, ITCS, EC, or COLT conference proceedings.
- Auditing existing citations in `data/references.json` or `docs/bibliography.md`.
- Documenting open problem status, barrier results, or lower bound conjectures.

## 3. Literature Investigation Protocol

### Step 1: Query Formulation & Source Identification
- Formulate precise academic search queries targeting:
  - Canonical paper titles and primary authors.
  - Standard bibliographic databases: DBLP Computer Science Bibliography, ACM Digital Library, IEEE Xplore, SIAM Journals, and arXiv.org.
- Never rely on memory or unverified secondary blog summaries for paper citations.

### Step 2: Bibliographic Fact Verification
For every candidate paper, independently verify five mandatory metadata elements:
1. **Title**: Full official publication title (exact casing and subtitle).
2. **Authors**: Complete ordered list of authors (no omissions or invented co-authors).
3. **Publication Year & Month**: Original conference or journal publication year through November 2026.
4. **Venue**: Official conference proceedings (e.g., *Proc. 56th Annual ACM Symposium on Theory of Computing (STOC 2024)*) or journal name and volume.
5. **Persistent Identifier (DOI / arXiv ID)**:
   - Valid DOI format: `10.xxxx/yyyy` (resolvable via `https://doi.org/...`).
   - Valid arXiv format: `arXiv:YYMM.NNNNN` or `math.PR/xxxxxxx`.

### Step 3: Adversarial Hallucination Check
Apply strict heuristic verification rules before accepting any reference:
- **DOI Prefix Validation**: Verify the registration prefix matches the publisher:
  - ACM: `10.1145/...`
  - IEEE: `10.1109/...`
  - SIAM: `10.1137/...`
  - Springer: `10.1007/...`
  - Elsevier: `10.1016/...`
  - Wiley: `10.1002/...`
- **Claimed Result Validation**: Check whether the paper actually proves the claimed theorem, asymptotic bound, or reduction. Distinguish between:
  - Proven theorems inside the paper.
  - Conjectures formulated by the authors.
  - Prior work cited by the authors.

### Step 4: Research Ledger Tracking & Database Synchronization
When a paper is verified, update the repository memory structures:
1. **Record in Research Ledger (`research-ledger/`)**:
   - Append an entry recording: Citation ID, Verification Timestamp, Database consulted, Verified URL/DOI, Abstract summary, Core theorem/lemma relevant to TDA.
2. **Synchronize `data/references.json`**:
   - Add the verified JSON object:
     ```json
     {
       "id": "author-year-keyword",
       "title": "Exact Title of the Paper",
       "authors": ["Author One", "Author Two"],
       "year": 2024,
       "venue": "STOC 2024",
       "doi": "10.1145/xxxxxxx.xxxxxxx",
       "url": "https://doi.org/10.1145/xxxxxxx.xxxxxxx",
       "topics": ["core-topic", "advanced-topic"],
       "verified": true
     }
     ```
3. **Synchronize `docs/bibliography.md`**:
   - Ensure the markdown reference list renders the complete citation with hyperlinked DOI.

### Step 5: Handling Unverified or Open Problem Claims
- If a claimed result cannot be found in peer-reviewed literature or established preprints, mark it explicitly as **Unverified** or remove it.
- Never present a conjecture (e.g., Unique Games Conjecture, P $\ne$ NP, Hadwiger's Conjecture) as a proven theorem.
- Clearly annotate paper status: [Peer-Reviewed], [Conference Proceedings], [Journal Archive], or [Preprint (arXiv)].

## 4. Quality Checklist & Verification
- [ ] Every reference has verified authors, year, and venue.
- [ ] Every DOI or arXiv ID has been confirmed resolvable.
- [ ] No invented citations or hallucinated co-authors.
- [ ] Research claim matches what the paper actually proves.
- [ ] `data/references.json` and `docs/bibliography.md` are in sync.
- [ ] `python3 scripts/validate_structure.py` passes with zero link errors.
