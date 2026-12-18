# Mission 16 — Specialist Team Roster & Invocation Audit (`docs/audit/mission-16-specialist-roster.md`)

**Mission**: Mission 16 (Milestone M1 — Specialist Team Setup & Tool Verification)  
**Verification Date**: 2026-11-26  
**Baseline Git Snapshot**: Commit `c3f2eeb` on branch `agent/theory-of-algorithms` (`0` remotes)  
**Related Documents**: [`AGENTS.md`](../../AGENTS.md) · [`docs/README.md`](../README.md) · [`docs/audit/legacy-mathematics.md`](legacy-mathematics.md)

---

## 1. Executive Summary

Milestone M1 establishes complete **R2 Specialist Team** coverage for Mission 16 by authoring the three missing specialist definitions in `.agents/agents/` (`research-bibliographer.md`, `algorithm-implementation-testing-specialist.md`, and `independent-quality-auditor.md`) alongside the seven existing specifications. All **10 specialist definitions** now conform to the repository's 2-field YAML frontmatter and 5-section specification schema, register cleanly under `agy agent` (`Antigravity CLI v1.5.18`), and pass independent structural and schema verification.

We also empirically verified both specialist invocation mechanisms available in this environment: standalone `agy` CLI non-interactive execution (`agy --mode plan --agent <name> -p="..."`) and Teamwork multi-agent archetype dispatch (`invoke_subagent` with explicit `.agents/agents/<name>.md` and `.agents/skills/*/SKILL.md` role embodiment). Honest runtime limitations, flag-parsing quirks, tool-naming drift across older agent files, and stale baseline counts in `state.md`/`roadmap.md` (deferred to Milestone M7) are documented below.

---

## 2. Complete 10-Specialist Roster (R2 Compliance)

| # | Specialist Role (R2) | Agent ID (`name`) | Definition File | Supporting Skills | Assigned Mission 16 Milestones | M1 Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Research Scientist | `research-scientist` | [`.agents/agents/research-scientist.md`](../../.agents/agents/research-scientist.md) | [`paper-investigation`](../../.agents/skills/paper-investigation/SKILL.md), [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md) (Step P) | M2 (R3 taxonomy, missing-branch investigation, Stage 03 theory & frontier dossiers) | Existing; schema & `agy agent` verified |
| 2 | Mathematical Auditor | `mathematical-auditor` | [`.agents/agents/mathematical-auditor.md`](../../.agents/agents/mathematical-auditor.md) | [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md) (Steps F–L) | M2, M4 (proof, inequality, & recurrence derivation audits for new branches and 69+ HTML lectures) | Existing; schema & `agy agent` verified |
| 3 | Curriculum Architect | `curriculum-architect` | [`.agents/agents/curriculum-architect.md`](../../.agents/agents/curriculum-architect.md) | [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md) (Step O) | M2, M3, M5, M7 (Stage 00/03 checklists, `data/study-path.json` R4 schema, coverage validator, memory sync) | Existing; schema & `agy agent` verified |
| 4 | Pedagogy Specialist | `pedagogy-specialist` | [`.agents/agents/pedagogy-specialist.md`](../../.agents/agents/pedagogy-specialist.md) | [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md) (Steps A–E, N) | M2, M4, M5 (R3(F) scoping, R5 lecture pedagogy & exercises, R7 View B 8-week schedule & assessments) | Existing; schema & `agy agent` verified |
| 5 | HTML Lecture Designer | `html-lecture-designer` | [`.agents/agents/html-lecture-designer.md`](../../.agents/agents/html-lecture-designer.md) | [`html-lecture-review`](../../.agents/skills/html-lecture-review/SKILL.md) | M4 (R5 audit & systemic fixes across 69+ `slides/` decks, `slides.css`/`slides.js`, `validate_html.py`, lecture audit report) | Existing; schema & `agy agent` verified |
| 6 | Industry Researcher | `industry-researcher` | [`.agents/agents/industry-researcher.md`](../../.agents/agents/industry-researcher.md) | [`integrative-project-design`](../../.agents/skills/integrative-project-design/SKILL.md) (Step 5) | M2, M6 (documented industrial deployments for new branches & `workspace/projects/01..11` real-world relevance) | Existing; schema & `agy agent` verified |
| 7 | Visualization & UX Engineer | `visualization-ux-engineer` | [`.agents/agents/visualization-ux-engineer.md`](../../.agents/agents/visualization-ux-engineer.md) | [`html-lecture-review`](../../.agents/skills/html-lecture-review/SKILL.md) (Steps 3, 5, 6) | M5 (R6 View A Yggdrasil polish & R7 View B Two-Month Roadmap UI, 7 progress states, 5 metrics, multi-viewport CDP) | Existing; schema & `agy agent` verified |
| 8 | Research Bibliographer | `research-bibliographer` | [`.agents/agents/research-bibliographer.md`](../../.agents/agents/research-bibliographer.md) | [`paper-investigation`](../../.agents/skills/paper-investigation/SKILL.md) | M2, M6 (R3 `references.json` normalization, DOI/HTTPS fixes, `sync_bib_and_ledger.py`, View B readings, R8 verified academic contacts) | **Created in M1**; schema, `agy agent`, & live `agy --agent` smoke test verified |
| 9 | Algorithm Implementation & Testing Specialist | `algorithm-implementation-testing-specialist` | [`.agents/agents/algorithm-implementation-testing-specialist.md`](../../.agents/agents/algorithm-implementation-testing-specialist.md) | [`integrative-project-design`](../../.agents/skills/integrative-project-design/SKILL.md), [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md) (Steps L–M) | M2, M3, M5, M6 (pure stdlib Python modules, `unittest` suites, coverage/View A+B tests, `workspace/projects/` rubrics & 2-month subset) | **Created in M1**; schema & `agy agent` verified |
| 10 | Independent Quality Auditor | `independent-quality-auditor` | [`.agents/agents/independent-quality-auditor.md`](../../.agents/agents/independent-quality-auditor.md) | All 4 skills ([`paper-investigation`](../../.agents/skills/paper-investigation/SKILL.md), [`deep-topic-study`](../../.agents/skills/deep-topic-study/SKILL.md), [`html-lecture-review`](../../.agents/skills/html-lecture-review/SKILL.md), [`integrative-project-design`](../../.agents/skills/integrative-project-design/SKILL.md)) | M7 & milestone gates (adversarial end-to-end R1–R9 forensic verification across validators, tests, CDP, citations, contacts, memory, & `.git`) | **Created in M1**; schema & `agy agent` verified |

### Non-Overlapping Scope Separation for the 3 New Specialists

- **`research-bibliographer` vs. `research-scientist`**: The Research Scientist investigates theoretical results, open conjectures, barriers, and Stage 04 frontier dossiers. The Research Bibliographer owns exhaustive primary-source metadata normalization (`data/references.json`), DOI/arXiv/HTTPS resolution, `verification_date`/`access_date`/`classification`/`epistemicStatus` auditing, automated sync (`scripts/sync_bib_and_ledger.py`, `scripts/generate_bibliography.py`), View B reading traceability, and R8 source verification for `contacts/academic_contacts.md`.
- **`algorithm-implementation-testing-specialist` vs. `industry-researcher`**: The Industry Researcher produces documented real-world deployment dossiers and engineering trade-off analyses. The Algorithm Implementation & Testing Specialist owns pure Python 3.10+ standard-library code (`python/`), deterministic `unittest` and brute-force oracle suites (`tests/`), scaling benchmarks, `workspace/projects/` rubrics and Two-Month Roadmap subset integration, and curriculum validation scripts (`scripts/`).
- **`independent-quality-auditor` vs. `mathematical-auditor`**: The Mathematical Auditor referees individual theorem statements, proof steps, inequalities, complexity derivations, and hardness reductions. The Independent Quality Auditor serves as the cross-cutting forensic release gate (`AGENTS.md` Rules 4, 11, 13, 14) independently re-running all validators, unit tests, browser CDP audits, citation/contact spot-checks, and `state.md`/`roadmap.md`/`history/` reconciliation without silently editing source files under audit.

---

## 3. Agent Discovery & Invocation Mechanism Verification

### 3.1 `agy` CLI Capabilities & Workspace-Local Discovery

Direct inspection of the local Antigravity CLI (`/home/lucio_romero_m/.local/bin/agy`, version `1.5.18`) established the following discovery and CLI flag behavior:

- **Valid discovery commands**: `agy agent` and `agy agents` both list agents discovered from `<cwd>/.agents/agents/*.md`. Running `agy agent list` fails with `Error: unexpected arguments: [list]`.
- **Strict workspace-local scope**: Running `agy agent` at the repository root outputs all 10 specialist `name` identifiers in alphabetical order. Running `(cd /tmp && agy agent)` exits `0` with empty stdout, and `~/.agents/` does not exist on this host.
- **Session & non-interactive flags (`agy --help`)**: `agy` exposes `--agent` (`Agent for the current CLI session`), `-p` / `--print` (`Run a single prompt non-interactively and print the response`), `--print-timeout` (`Optional time limit for print mode; 0 waits until the turn completes`), `--mode` (`accept-edits`, `auto`, `plan`), and `--output-format` (`text`, `json`, `stream-json`).

### 3.2 Empirical Smoke Test of `agy -p --agent`

Two bounded read-only invocations were executed against the newly created `research-bibliographer` definition to test runtime behavior honestly:

1. **Flag-order sensitivity check**:
   - Command: `agy -p --mode plan --print-timeout 25s --agent research-bibliographer "Reply in one sentence stating your agent name from your specification without editing any files."`
   - Observed result: Exited immediately with **code `2`** and stderr/stdout:
     ```text
     Error: -p took "--mode" as its prompt, so the intended prompt was left as an argument and ignored.
     Attach the prompt to the flag (-p='your prompt') and move --mode elsewhere on the command line.
     ```
2. **Corrected inline `-p="..."` read-only execution check**:
   - Command: `agy --mode plan --print-timeout 25s --agent research-bibliographer -p="Reply in one sentence stating your agent name from your specification without editing any files."`
   - Observed result: Exited cleanly with **code `0`** and output:
     ```text
     My agent name from my specification is **Research Bibliographer**.
     ```
   - `git status --short --branch` immediately afterward confirmed zero workspace mutations from the `--mode plan` invocation.

This confirms that nested non-interactive `agy` specialist invocation works on this host when `-p='...'` (or `-p="..."`) attaches the prompt directly to the flag and `--mode` precedes it.

### 3.3 Teamwork `invoke_subagent` vs. Standalone `agy --agent`

| Mechanism | How Roles Are Loaded | Communication & State | Strengths & Limitations |
| :--- | :--- | :--- | :--- |
| **Teamwork Orchestration (`invoke_subagent`)** | Dispatches generic Teamwork archetypes (`teamwork_explorer`, `teamwork_worker`, `teamwork_reviewer`, `teamwork_tester`, `teamwork_sub_orchestrator`) whose prompts instruct them to read `.agents/agents/<name>.md` and `.agents/skills/*/SKILL.md` directly. | Coordinates via `send_message` and writes teamwork metadata exclusively under `<appDataDir>/scratch/teamwork/<run_id>/.agents/teamwork/`. | Supports structured multi-agent delegation, read-only exploration, exclusive write ownership, and verification gates. Archetype invocations do **not** pass `--agent <name>` automatically; role adherence relies on explicit file reading in the dispatch prompt. |
| **Antigravity CLI (`agy --agent <name> -p="..."`)** | Natively loads `<cwd>/.agents/agents/<name>.md` via YAML frontmatter `name`. | Single-prompt non-interactive stdout (`text`, `json`, `stream-json`) or interactive CLI session. | Directly binds `.agents/agents/<name>.md`; requires `-p='...'` syntax (not `-p --mode ...`), workspace-local working directory, and explicit `--mode` / `--print-timeout` bounds for safe non-interactive calls. |

**Platform Limitations & M2–M7 Attribution Rule**:
- In M1, only `research-bibliographer` was executed via live `agy --mode plan --agent ... -p="..."` as a bounded read-only smoke test; the remaining 9 specifications were verified via `agy agent` discovery and schema inspection (and Teamwork archetypes executed M1 exploration, implementation, and verification).
- Across Milestones **M2–M7**, every execution report and final audit (`docs/audit/mission-16-independent-quality-audit.md`) **must record per specialist** whether the work was executed via native `agy --agent <name>` or via Teamwork `invoke_subagent` reading `.agents/agents/<name>.md` + `.agents/skills/*/SKILL.md`, and **must never claim a specialist executed if it did not** (`AGENTS.md` Rules 4 and 11; Mission 16 R2).

---

## 4. Schema & `AGENTS.md` Compliance Across All 10 Specifications

Every file in `.agents/agents/*.md` was verified against the repository specification schema:
- **YAML Frontmatter (Lines 1–4)**: Exact `---` delimiters, two unquoted plain-scalar fields (`name` matching filename stem, single-line `description` ending in `.`), and zero `: ` (colon + space) parsing hazards inside `description`.
- **Heading Structure**: `# <Role> Agent Specification` followed by the exact five `## 1.`–`## 5.` sections (`1. Identity & Mission`, `2. Core Responsibilities & Deliverables`, `3. Permitted Tools & Operating Constraints`, `4. Strict Boundaries & Prohibited Behaviors`, `5. Standardized Handoff Protocol` with the 5-component report).

| Agent File | `name` Matches Stem | `: ` Hazard | 5 Exact Sections | Tool-Name Era | Explicit Skill Link | `AGENTS.md` Compliance Notes |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| `curriculum-architect.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 7 & 13 explicitly; no timers/git history edits. |
| `html-lecture-designer.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 3 & 6 explicitly; offline HTML/CSS/vanilla JS only. |
| `industry-researcher.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 4 & 10 explicitly; no invented salaries/rarity. |
| `mathematical-auditor.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 3, 4, 5, 11, 12 in substance (no hand-waving or fabricated bounds). |
| `pedagogy-specialist.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 4 & 8 explicitly; Levels 0–5 staircase & no rarity stats. |
| `research-scientist.md` | Yes | No | Yes | Legacy IDE (`view_file`, `write_to_file`, `replace_file_content`) | No | Enforces Rules 3, 4, 5, 8, 12 in substance; Nov 2026 horizon, Level 6 open problems. |
| `visualization-ux-engineer.md` | Yes | No | Yes | Active CLI (`read_file`, `write_file`, `edit_file`, `run_command`) | No | Enforces Rules 3, 6, 7 & §12 explicitly; pure offline HTML/CSS/JS. |
| `research-bibliographer.md` | Yes | No | Yes | Active CLI (`read_file`, `write_file`, `edit_file`, `run_command`, `search_web`) | Yes (`paper-investigation`) | Enforces Rules 2, 3, 4, 5, 8, 12, 13 explicitly; zero guessed emails/living status. |
| `algorithm-implementation-testing-specialist.md` | Yes | No | Yes | Active CLI (`read_file`, `write_file`, `edit_file`, `run_command`) | Yes (`integrative-project-design`, `deep-topic-study`) | Enforces Rules 2, 3, 4, 8, 10, 12 explicitly; Python 3.10+ stdlib only. |
| `independent-quality-auditor.md` | Yes | No | Yes | Active CLI (`read_file`, `write_file`, `edit_file`, `run_command`, `search_web`) | Yes (all 4 skills) | Enforces Rules 2, 4, 8, 10, 11, 12, 13, 14 explicitly; non-destructive gate. |

**Honest Baseline Observations**:
1. **Tool-name era split**: The 6 definitions authored on Nov 6, 2026 retain IDE-era tool names (`view_file`, `write_to_file`, `replace_file_content`), whereas `visualization-ux-engineer.md` (Nov 20, 2026) and the 3 M1 definitions use active CLI tool names (`read_file`, `write_file`, `edit_file`, `run_command`, `search_web`). The 6 older files were left untouched in M1 to respect minimal-change scope; any tool-name modernization can be evaluated separately if desired.
2. **Stale agent counts in baseline memory files**: `state.md` (lines `70`, `196`) and `roadmap.md` (lines `44`, `255`, `293`) still refer to `6 custom agents` from Milestone 1 (even before `visualization-ux-engineer.md` brought the count to 7 in Mission 15). Updating `state.md`, `roadmap.md`, and `docs/README.md` to reflect all 10 specialists is intentionally scheduled for **Milestone M7** memory synchronization.

---

## 5. Verification Evidence

### 5.1 `agy agent` Output (10/10 Specialists Registered)

```text
Available agents:
algorithm-implementation-testing-specialist
curriculum-architect
html-lecture-designer
independent-quality-auditor
industry-researcher
mathematical-auditor
pedagogy-specialist
research-bibliographer
research-scientist
visualization-ux-engineer
```

### 5.2 Structural Validator (`python3 -B scripts/validate_structure.py`)

Note: `scripts/validate_structure.py` explicitly skips `.agents/` (lines `50` and `74`), while checking all relative Markdown links and forbidden patterns across `docs/audit/mission-16-specialist-roster.md` and the rest of the repository.

```text
Running structural validation on: /home/lucio_romero_m/Documents/materias_fiuba/3_año3_Cuatri1/tda_premium/Teoria-Algoritmica
Validation finished. Total errors: 0
All structural and link checks passed cleanly!
```

### 5.3 Programmatic Frontmatter & 5-Section Parity Check

```text
Total agent files: 10
algorithm-implementation-testing-specialist.md: name_ok=True, desc_len=176, colon_hazard=False, sections_ok=True
curriculum-architect.md: name_ok=True, desc_len=171, colon_hazard=False, sections_ok=True
html-lecture-designer.md: name_ok=True, desc_len=171, colon_hazard=False, sections_ok=True
independent-quality-auditor.md: name_ok=True, desc_len=183, colon_hazard=False, sections_ok=True
industry-researcher.md: name_ok=True, desc_len=176, colon_hazard=False, sections_ok=True
mathematical-auditor.md: name_ok=True, desc_len=160, colon_hazard=False, sections_ok=True
pedagogy-specialist.md: name_ok=True, desc_len=177, colon_hazard=False, sections_ok=True
research-bibliographer.md: name_ok=True, desc_len=200, colon_hazard=False, sections_ok=True
research-scientist.md: name_ok=True, desc_len=200, colon_hazard=False, sections_ok=True
visualization-ux-engineer.md: name_ok=True, desc_len=225, colon_hazard=False, sections_ok=True
Schema check errors: 0
```

### 5.4 Git Status Baseline Check (`git status --short --branch`)

```text
## agent/theory-of-algorithms
?? .agents/agents/algorithm-implementation-testing-specialist.md
?? .agents/agents/independent-quality-auditor.md
?? .agents/agents/research-bibliographer.md
?? docs/audit/mission-16-specialist-roster.md
```

---

## 6. Caveats & Remaining Limitations

1. **Single-agent live smoke check**: Only `research-bibliographer` was invoked at runtime via `agy --mode plan --print-timeout 25s --agent research-bibliographer -p="..."` in M1; runtime invocation of the remaining 9 specialists is deferred to their assigned workstreams in M2–M7.
2. **Validator exclusion of `.agents/`**: Because `scripts/validate_structure.py` skips `.agents/`, `.agents/agents/*.md` files require direct `agy agent` discovery and Python frontmatter/section checks rather than relying solely on `validate_structure.py`.
3. **Unmodified baseline memory files**: `state.md`, `roadmap.md`, and `docs/README.md` still reflect pre-M1 counts/indexes (`6 custom agents` in `state.md`/`roadmap.md`) and will be synchronized in Milestone M7.
