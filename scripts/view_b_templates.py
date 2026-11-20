"""
view_b_templates.py
Builds View B (Master Study Journey: COMPLETE ALGORITHMIC UNIVERSE) for index.html.

Covers the complete 145-node Canonical Universe without denominator inflation:
- Shared Learning Spine (Pre-TDA -> Core TDA -> Advanced TDA) & 7 Divergence Gates
- Full 145-node Interactive Dependency DAG (searchable & filterable by Stage/Track/Progress State/Readiness)
- User-controlled 6-state progress tracker (Not started, In progress, Studied, Practiced, Mastered, Research completed)
- LocalStorage persistence + JSON Export / Import Backup + Live Unlock Feedback
- Parallel Study Tracks Matrix covering all 25 branches & 9 connected monographs
- 12 Cumulative Integration Milestones (Stage 00 Diagnostic + Capstones 01..11)
- 30 Branch Checkpoints (Stages 00..04 + Branches 01..25 + Connected Monographs)
- Complete Doctoral Pathway linking all 18 Level 5 Assignments & 18 Level 6 Frontier Dossiers
"""

VIEW_B_CSS = r"""
    /* ==========================================================================
       VIEW B: COMPLETE ALGORITHMIC UNIVERSE — MASTER STUDY JOURNEY
       ========================================================================== */
    .mj-shell {
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
      padding: 1.25rem 1.8rem 2.2rem 1.8rem;
      max-width: 100%;
    }

    .mj-master-header {
      background: linear-gradient(135deg, rgba(20, 30, 51, 0.96), rgba(14, 22, 38, 0.98));
      border: 1px solid var(--border-color);
      border-top: 3px solid var(--accent-primary);
      border-radius: 12px;
      padding: 1.2rem 1.5rem;
      display: flex;
      flex-direction: column;
      gap: 1rem;
      box-shadow: var(--shadow-lg);
    }
    [data-theme="light"] .mj-master-header {
      background: linear-gradient(135deg, #ffffff, #f1f5f9);
    }

    .mj-header-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .mj-title-area h2 {
      font-size: 1.35rem;
      font-weight: 800;
      letter-spacing: 0.02em;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.65rem;
    }
    .mj-audit-badge {
      font-size: 0.74rem;
      font-weight: 700;
      color: var(--accent-emerald);
      background: rgba(52, 211, 153, 0.14);
      border: 1px solid rgba(52, 211, 153, 0.45);
      padding: 0.22rem 0.6rem;
      border-radius: 99px;
      font-family: var(--font-mono);
    }
    .mj-subtitle {
      font-size: 0.85rem;
      color: var(--text-secondary);
      margin-top: 0.25rem;
      max-width: 1100px;
    }
    .mj-disclosure-note {
      font-size: 0.77rem;
      color: var(--text-muted);
      background: var(--bg-elevated);
      border-left: 3px solid var(--accent-secondary);
      padding: 0.5rem 0.75rem;
      border-radius: 6px;
      line-height: 1.45;
    }

    .mj-backup-bar {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.5rem;
    }

    .mj-progress-overview {
      display: grid;
      grid-template-columns: 2fr 3fr;
      gap: 1rem;
      align-items: center;
    }
    .mj-progress-main {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.85rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.45rem;
    }
    .mj-progress-stats-row {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .mj-pct-big {
      font-size: 1.35rem;
      font-weight: 800;
      color: var(--accent-emerald);
      font-family: var(--font-mono);
    }
    .mj-bar-track {
      width: 100%;
      height: 10px;
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      border-radius: 99px;
      overflow: hidden;
    }
    .mj-bar-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--accent-primary), var(--accent-emerald));
      transition: width 0.25s ease;
    }
    .mj-state-pills {
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      font-size: 0.72rem;
    }
    .mj-state-pill {
      padding: 0.18rem 0.5rem;
      border-radius: 99px;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-family: var(--font-mono);
    }

    .mj-stage-bars {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(135px, 1fr));
      gap: 0.55rem;
    }
    .mj-stage-mini {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.55rem 0.7rem;
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }
    .mj-stage-mini-top {
      display: flex;
      justify-content: space-between;
      font-size: 0.73rem;
      font-weight: 700;
      color: var(--text-secondary);
    }
    .mj-stage-mini-bar {
      height: 6px;
      border-radius: 99px;
      background: var(--bg-primary);
      overflow: hidden;
    }
    .mj-stage-mini-fill {
      height: 100%;
      background: var(--accent-primary);
    }

    .mj-unlock-banner {
      background: rgba(16, 185, 129, 0.10);
      border: 1px solid rgba(16, 185, 129, 0.38);
      border-radius: 10px;
      padding: 0.75rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .mj-unlock-banner-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.5rem;
      font-size: 0.83rem;
      font-weight: 700;
      color: var(--accent-emerald);
    }

    .mj-subnav {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.5rem;
    }
    .mj-subtab-btn {
      background: none;
      border: 1px solid transparent;
      color: var(--text-secondary);
      font-size: 0.8rem;
      font-weight: 700;
      padding: 0.45rem 0.9rem;
      border-radius: 7px;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .mj-subtab-btn:hover {
      background: var(--bg-elevated);
      color: var(--text-primary);
    }
    .mj-subtab-btn.active {
      background: var(--accent-primary);
      color: #080c16;
    }

    .mj-section-card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.15rem 1.35rem;
      display: flex;
      flex-direction: column;
      gap: 0.95rem;
    }
    .mj-section-card.hidden { display: none; }
    .mj-section-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      border-bottom: 1px solid var(--border-color);
      padding-bottom: 0.65rem;
    }
    .mj-section-header h3 {
      font-size: 1.08rem;
      font-weight: 800;
      color: var(--text-primary);
    }
    .mj-section-header span {
      font-size: 0.78rem;
      color: var(--text-muted);
    }

    .mj-trunk-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 0.9rem;
    }
    .mj-trunk-box {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.9rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.55rem;
    }
    .mj-trunk-box h4 {
      font-size: 0.88rem;
      font-weight: 800;
      color: var(--accent-primary);
    }

    .mj-cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
      gap: 0.95rem;
    }
    .mj-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.95rem 1.05rem;
      display: flex;
      flex-direction: column;
      gap: 0.55rem;
    }
    .mj-card.is-complete {
      border-left: 4px solid var(--accent-emerald);
    }
    .mj-card-title {
      font-size: 0.95rem;
      font-weight: 700;
      color: var(--text-primary);
      line-height: 1.35;
    }
    .mj-card-meta {
      font-size: 0.78rem;
      color: var(--text-secondary);
      line-height: 1.45;
    }

    .mj-node-state-select {
      width: 100%;
      margin-top: 0.55rem;
      background: var(--bg-elevated);
      color: var(--text-primary);
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 0.3rem 0.5rem;
      font-size: 0.75rem;
      font-weight: 700;
      cursor: pointer;
    }

    .mj-state-btn-row {
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin-top: 0.35rem;
    }
    .mj-state-btn {
      font-size: 0.74rem;
      font-weight: 700;
      padding: 0.3rem 0.62rem;
      border-radius: 6px;
      border: 1px solid var(--border-color);
      background: var(--bg-elevated);
      color: var(--text-secondary);
      cursor: pointer;
    }
    .mj-state-btn.active {
      color: #080c16;
      border-color: transparent;
    }

    .mj-toast {
      position: fixed;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%);
      background: var(--bg-card);
      border: 1.5px solid var(--accent-emerald);
      color: var(--text-primary);
      padding: 0.65rem 1.1rem;
      border-radius: 99px;
      font-size: 0.82rem;
      font-weight: 600;
      z-index: 2500;
      box-shadow: var(--shadow-lg);
      display: none;
    }
    .mj-toast.show { display: block; }

    .epistemic-banner {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-left: 3px solid var(--accent-primary);
      border-radius: 10px;
      padding: 0.85rem 1.15rem;
      margin: 1rem 1.8rem 0.5rem 1.8rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      font-size: 0.84rem;
      color: var(--text-secondary);
    }
    .filter-toolbar {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.85rem 1rem;
      margin: 0.75rem 0;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 0.85rem;
    }
    #view-timeline .filter-toolbar, #view-timeline .epoch-ribbon {
      margin-left: 1.8rem;
      margin-right: 1.8rem;
      width: auto;
    }
    .filter-group {
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }
    .filter-group label {
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
    }
    .filter-select, .filter-input {
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      border-radius: 6px;
      padding: 0.44rem 0.65rem;
      font-size: 0.81rem;
      outline: none;
      width: 100%;
    }
    .filter-select:focus, .filter-input:focus { border-color: var(--accent-primary); }
    .milestone-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.45rem;
    }

    @media (max-width: 1024px) {
      .mj-progress-overview { grid-template-columns: 1fr; }
    }
    @media (max-width: 768px) {
      .mj-shell { padding: 0.85rem 0.85rem 1.5rem 0.85rem; }
      .epistemic-banner, #view-timeline .filter-toolbar, #view-timeline .epoch-ribbon {
        margin-left: 0.85rem;
        margin-right: 0.85rem;
      }
      .mj-cards-grid { grid-template-columns: 1fr; }
      .stage-grid { grid-template-columns: 1fr !important; min-width: 0 !important; }
    }
"""

VIEW_B_HTML = r"""
    <!-- ==================== VIEW B: COMPLETE ALGORITHMIC UNIVERSE — MASTER STUDY JOURNEY ==================== -->
    <section id="view-roadmap" class="view-section" aria-label="View B: Master Study Journey">
      <div class="mj-shell">
        <!-- Master Header & Non-Inflated Denominator Disclosure -->
        <div class="mj-master-header" id="mj-master-header">
          <div class="mj-header-top">
            <div class="mj-title-area">
              <h2>
                <span>&sect; COMPLETE ALGORITHMIC UNIVERSE &mdash; Master Study Journey</span>
                <span class="mj-audit-badge" id="mj-audit-badge" title="Verified by scripts/validate_master_journey.py">&#10004; Audited 145/145 DAG &amp; L5/L6 Integrity</span>
              </h2>
              <p class="mj-subtitle">
                Complete dependency-aware curriculum map spanning Pre-TDA Roots &rarr; Core TDA Trunk &rarr; Advanced TDA &rarr; 25 Beyond-TDA Specializations &amp; 9 Connected Monographs &rarr; 12 Integration Milestones &rarr; 30 Checkpoints &rarr; 18 PhD Assignments &amp; 18 Frontier Dossiers.
              </p>
            </div>
            <div class="mj-backup-bar">
              <button id="btn-mj-export" class="nav-pill" onclick="exportMasterJourneyProgress()" title="Download local study progress as JSON">[&darr; Export Progress JSON]</button>
              <label for="mj-import-input" class="nav-pill" style="cursor:pointer;" title="Restore study progress from a JSON backup">[&uarr; Import JSON]</label>
              <input type="file" id="mj-import-input" accept=".json,application/json" style="display:none;" onchange="importMasterJourneyProgress(event)" />
              <button id="btn-mj-reset" class="nav-pill" style="border-color:var(--accent-rose);color:var(--accent-rose);" onclick="resetMasterJourneyProgress()">[&olarr; Reset Progress]</button>
              <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="openDrawer('roadmap-inspector')">[&sect; Topic Inspector]</button>
            </div>
          </div>

          <div class="mj-disclosure-note" id="mj-denominator-disclosure">
            <strong>Non-Inflated Denominator Policy:</strong> Completion metrics are computed strictly over the <strong>145 unique canonical DAG nodes</strong> (5 Stage 00 + 9 Stage 01 + 11 Stage 02 + 25 Stage 03 Hubs + 76 Sub-Branches + 9 Connected Monographs + 10 Stage 04 Frontier). Parallel track views, 12 integration milestones, 30 checkpoints, and 18+18 doctoral records cross-reference these 145 nodes without inflating node counts or completion percentages.
          </div>

          <div class="mj-progress-overview">
            <div class="mj-progress-main">
              <div class="mj-progress-stats-row">
                <span style="font-size:0.84rem;font-weight:700;color:var(--text-primary);">Mastery Progress Across 145 Unique Nodes</span>
                <span class="mj-pct-big" id="mj-progress-pct">0.0%</span>
              </div>
              <div class="mj-bar-track"><div class="mj-bar-fill" id="mj-progress-bar-fill"></div></div>
              <div class="mj-state-pills" id="mj-progress-counts"></div>
            </div>
            <div class="mj-stage-bars" id="mj-stage-bars"></div>
          </div>

          <div class="mj-unlock-banner" id="mj-unlock-banner">
            <div class="mj-unlock-banner-head">
              <span id="mj-unlock-banner-title">Ready to Study (Unlocked by Completed Prerequisites)</span>
              <span id="mj-unlock-banner-count" style="font-family:var(--font-mono);">0 ready</span>
            </div>
            <div class="chip-list" id="mj-unlock-chips"></div>
          </div>
        </div>

        <!-- Master Journey Sub-Navigation -->
        <div class="mj-subnav" id="mj-subview-tabs" role="tablist" aria-label="Master Journey Sections">
          <button class="mj-subtab-btn active" data-subtab="all" onclick="switchJourneySubtab('all')">[ALL] Unified Master Journey</button>
          <button class="mj-subtab-btn" data-subtab="dag" onclick="switchJourneySubtab('dag')">[145] Interactive Study DAG</button>
          <button class="mj-subtab-btn" data-subtab="trunk" onclick="switchJourneySubtab('trunk')">[SPINE] Common Trunk &amp; 7 Divergences</button>
          <button class="mj-subtab-btn" data-subtab="tracks" onclick="switchJourneySubtab('tracks')">[TRACKS] 25 Branches + 9 Monographs</button>
          <button class="mj-subtab-btn" data-subtab="milestones" onclick="switchJourneySubtab('milestones')">[GATES] 12 Milestones &amp; 30 Checkpoints</button>
          <button class="mj-subtab-btn" data-subtab="doctoral" onclick="switchJourneySubtab('doctoral')">[PHD/L6] 18 Theses &amp; 18 Dossiers</button>
        </div>

        <!-- Section 1: Common Trunk & 7 Divergence Points -->
        <section id="mj-section-trunk" class="mj-section-card" data-mj-group="trunk">
          <div class="mj-section-header">
            <div>
              <h3>Common Foundational Trunk &amp; 7 Genuine Divergence Gates</h3>
              <span>Master the shared Stages 00 &rarr; 01 &rarr; 02 spine before specializing outward</span>
            </div>
            <span id="mj-trunk-progress-label" class="mj-audit-badge">0 / 25 Trunk Nodes Completed</span>
          </div>
          <div id="mj-trunk-container" class="mj-trunk-grid"></div>
          <div class="mj-cards-grid" id="mj-divergence-grid"></div>
        </section>

        <!-- Section 2: Full 145-Node Interactive Dependency DAG -->
        <section id="mj-section-dag" class="mj-section-card" data-mj-group="dag">
          <div class="mj-section-header">
            <div>
              <h3>Full 145-Node Dependency-Aware Topological Study DAG</h3>
              <span>Select any node to trace prerequisite ancestors, mark study status, and check off mastery criteria</span>
            </div>
            <span id="mj-dag-visible-count" class="mj-audit-badge">Showing 145 Nodes</span>
          </div>

          <div class="filter-toolbar" style="margin-bottom:0;">
            <div class="filter-group">
              <label for="roadmap-track-select">Specialization Track</label>
              <select id="roadmap-track-select" class="filter-select" onchange="renderRoadmap()">
                <option value="all">Complete Master Universe (#1 &rarr; #145)</option>
                <option value="graphs-flows">Graph Algorithms &amp; Continuous/Combinatorial Optimization</option>
                <option value="complexity-lowerbounds">Computational, Fine-Grained &amp; Structural Complexity</option>
                <option value="approx-convex">Approximation, Polyhedral Hierarchies &amp; Submodularity</option>
                <option value="randomized-sublinear">Randomized, Streaming, Sketching &amp; Sublinear Algorithms</option>
                <option value="games-online">Algorithmic Game Theory, Online Learning &amp; Economics</option>
                <option value="systems-ir-compilers-net">Algorithmic Systems: Compilers, Vector IR, Networks &amp; Parallel I/O</option>
                <option value="scientific-strings-computing">Scientific Computing, PDE Solvers &amp; Full-Text Strings</option>
              </select>
            </div>
            <div class="filter-group">
              <label for="roadmap-stage-select">Filter by Stage</label>
              <select id="roadmap-stage-select" class="filter-select" onchange="renderRoadmap()">
                <option value="all">All 5 Curriculum Stages (145 Nodes)</option>
                <option value="00-prerequisites">Stage 00: Prerequisites &amp; Foundations (5)</option>
                <option value="01-core-tda">Stage 01: Core Theory of Algorithms (9)</option>
                <option value="02-advanced-tda">Stage 02: Advanced TDA &amp; Mastery (11)</option>
                <option value="03-beyond-tda">Stage 03: Beyond TDA &amp; Monographs (110)</option>
                <option value="04-research-frontier">Stage 04: Doctoral Research Frontier (10)</option>
              </select>
            </div>
            <div class="filter-group">
              <label for="roadmap-state-select">Filter by Progress / Readiness</label>
              <select id="roadmap-state-select" class="filter-select" onchange="renderRoadmap()">
                <option value="all">All Progress States</option>
                <option value="ready">Ready to Study (Prerequisites Met)</option>
                <option value="not-started">Not started</option>
                <option value="in-progress">In progress</option>
                <option value="studied">Studied</option>
                <option value="practiced">Practiced</option>
                <option value="mastered">Mastered</option>
                <option value="research-completed">Research completed</option>
              </select>
            </div>
            <div class="filter-group">
              <label for="roadmap-search-input">Search Concepts, Theorems, or IDs</label>
              <input id="roadmap-search-input" type="text" class="filter-input" placeholder="e.g., Dijkstra, SA-IS, HNSW, E-Graph, Farkas, FMM..." oninput="renderRoadmap()" />
            </div>
          </div>

          <div class="roadmap-canvas-wrapper">
            <div class="dag-legend">
              <div class="legend-item"><span class="legend-dot" style="background:var(--accent-primary);"></span> Selected Topic</div>
              <div class="legend-item"><span class="legend-dot" style="background:var(--accent-amber);"></span> Required Prerequisite (Learn First)</div>
              <div class="legend-item"><span class="legend-dot" style="background:var(--accent-emerald);"></span> Unlocked Downstream Topic</div>
            </div>
            <div class="roadmap-dag-container" style="position:relative;width:100%;min-height:560px;">
              <svg id="roadmap-dag-arrows-svg" style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:2;overflow:visible;">
                <defs>
                  <marker id="dag-arrow-default" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="rgba(148, 163, 184, 0.35)" />
                  </marker>
                  <marker id="dag-arrow-prereq" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
                    <path d="M 0 1 L 9 5 L 0 9 z" fill="#f59e0b" />
                  </marker>
                  <marker id="dag-arrow-unlock" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
                    <path d="M 0 1 L 9 5 L 0 9 z" fill="#10b981" />
                  </marker>
                </defs>
                <g id="dag-arrows-layer"></g>
              </svg>
              <div id="roadmap-stage-columns" class="stage-grid" style="position:relative;z-index:3;"></div>
            </div>
          </div>
        </section>

        <!-- Section 3: Parallel Study Tracks Matrix (All 25 Branches & 9 Monographs) -->
        <section id="mj-section-tracks" class="mj-section-card" data-mj-group="tracks">
          <div class="mj-section-header">
            <div>
              <h3>Parallel Study Tracks Matrix &mdash; 25 Disciplines &amp; 9 Connected Monographs</h3>
              <span>Cross-reference how Stage 02 advanced bridges route into all Stage 03 specialties and Stage 04 frontier research</span>
            </div>
            <span class="mj-audit-badge" id="mj-tracks-coverage-badge">25 Branches + 9 Monographs Covered</span>
          </div>
          <div id="mj-tracks-grid" class="mj-cards-grid"></div>
        </section>

        <!-- Section 4: 12 Integration Milestones & 30 Branch Checkpoints -->
        <section id="mj-section-milestones" class="mj-section-card" data-mj-group="milestones">
          <div class="mj-section-header">
            <div>
              <h3>12 Cumulative Integration Milestones (Stage 00 Diagnostic + Capstones 01&ndash;11)</h3>
              <span>Synthesize multiple paradigms in runnable pure-Python engines with complexity benchmarks and test suites</span>
            </div>
            <span class="mj-audit-badge" id="mj-milestones-badge">12 Milestones</span>
          </div>
          <div id="mj-milestones-grid" class="mj-cards-grid"></div>

          <div class="mj-section-header" style="margin-top:0.5rem;">
            <div>
              <h3>30 Verification Checkpoints (Stages 00&ndash;04, Branches 01&ndash;25 &amp; Monographs)</h3>
              <span>Milestone readiness gates derived live from required topic completion states</span>
            </div>
            <span class="mj-audit-badge" id="mj-checkpoints-badge">30 Checkpoints</span>
          </div>
          <div id="mj-checkpoints-grid" class="mj-cards-grid"></div>
        </section>

        <!-- Section 5: Doctoral Pathway (18 Level 5 Assignments & 18 Level 6 Frontier Dossiers) -->
        <section id="mj-section-doctoral" class="mj-section-card" data-mj-group="doctoral">
          <div class="mj-section-header">
            <div>
              <h3>Level 5 Doctoral Thesis Assignments (18) &amp; Level 6 Frontier Research Dossiers (18)</h3>
              <span>Verified thesis-scale replication tracks paired with open frontier research barriers (STOC/FOCS/SODA through Nov 2026)</span>
            </div>
            <span class="mj-audit-badge" id="mj-doctoral-badge">18 L5 + 18 L6 Linked</span>
          </div>
          <div id="mj-doctoral-grid" class="mj-cards-grid"></div>
        </section>
      </div>
    </section>
    <div id="mj-toast" class="mj-toast" role="status" aria-live="polite"></div>
"""

VIEW_B_JS = r"""
    /* ==========================================================================
       VIEW B ENGINE: COMPLETE ALGORITHMIC UNIVERSE MASTER STUDY JOURNEY
       ========================================================================== */
    const MJ_STORAGE_KEY = 'tda-master-journey-v1';
    let currentJourneySubtab = 'all';

    const PROGRESS_STATE_META = {
      'not-started':        { label: 'Not started',        weight: 0.00, color: '#64748b' },
      'in-progress':        { label: 'In progress',        weight: 0.25, color: '#38bdf8' },
      'studied':            { label: 'Studied',            weight: 0.50, color: '#818cf8' },
      'practiced':          { label: 'Practiced',          weight: 0.75, color: '#f59e0b' },
      'mastered':           { label: 'Mastered',           weight: 1.00, color: '#10b981' },
      'research-completed': { label: 'Research completed', weight: 1.00, color: '#f43f5e' }
    };

    function loadJourneyProgressMap() {
      try {
        const raw = localStorage.getItem(MJ_STORAGE_KEY);
        if (!raw) return {};
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed.nodeStates === 'object' && parsed.nodeStates !== null) {
          return parsed.nodeStates;
        }
        return (parsed && typeof parsed === 'object') ? parsed : {};
      } catch (e) {
        return {};
      }
    }

    function saveJourneyProgressMap(map) {
      try {
        localStorage.setItem(MJ_STORAGE_KEY, JSON.stringify({
          schemaVersion: '3.0.0',
          updatedAt: new Date().toISOString(),
          nodeStates: map
        }));
      } catch (e) {}
    }

    function getNodeProgressState(nodeId) {
      const map = loadJourneyProgressMap();
      const st = map[nodeId];
      return PROGRESS_STATE_META[st] ? st : 'not-started';
    }

    function isNodeStudiedOrHigher(nodeId, map) {
      const st = (map || loadJourneyProgressMap())[nodeId] || 'not-started';
      return (PROGRESS_STATE_META[st]?.weight || 0) >= 0.50;
    }

    function arePrerequisitesSatisfied(node, map) {
      const m = map || loadJourneyProgressMap();
      const prereqs = node.prerequisites || [];
      return prereqs.every(pid => isNodeStudiedOrHigher(pid, m));
    }

    function showJourneyToast(msg) {
      const el = document.getElementById('mj-toast');
      if (!el) return;
      el.textContent = msg;
      el.classList.add('show');
      clearTimeout(el._timer);
      el._timer = setTimeout(() => el.classList.remove('show'), 3600);
    }

    function setNodeProgressState(nodeId, nextState) {
      if (!PROGRESS_STATE_META[nextState]) return;
      const map = loadJourneyProgressMap();
      const beforeReady = new Set(
        STUDY_PATH_DATA.nodes.filter(n => getNodeProgressStateFromMap(n.id, map) === 'not-started' && arePrerequisitesSatisfied(n, map)).map(n => n.id)
      );

      if (nextState === 'not-started') delete map[nodeId];
      else map[nodeId] = nextState;
      saveJourneyProgressMap(map);

      const newlyUnlocked = STUDY_PATH_DATA.nodes.filter(n =>
        getNodeProgressStateFromMap(n.id, map) === 'not-started' &&
        arePrerequisitesSatisfied(n, map) &&
        !beforeReady.has(n.id)
      );

      const node = getNodeById(nodeId);
      if (newlyUnlocked.length > 0) {
        const names = newlyUnlocked.slice(0, 3).map(n => n.code).join(', ');
        const extra = newlyUnlocked.length > 3 ? ` +${newlyUnlocked.length - 3} more` : '';
        showJourneyToast(`${node ? node.code : nodeId} marked ${PROGRESS_STATE_META[nextState].label} — Unlocked ${names}${extra}!`);
      } else {
        showJourneyToast(`${node ? node.code : nodeId} set to ${PROGRESS_STATE_META[nextState].label}`);
      }

      if (currentMainView === 'roadmap') renderRoadmap();
      if (currentMainView === 'overview' && typeof renderRightInspector === 'function') renderRightInspector(selectedNodeId);
      const rmOpen = document.getElementById('roadmap-inspector')?.classList.contains('open');
      if (rmOpen && node && selectedNodeId === nodeId) renderRoadmapInspector(node);
    }

    function getNodeProgressStateFromMap(nodeId, map) {
      const st = map[nodeId];
      return PROGRESS_STATE_META[st] ? st : 'not-started';
    }

    function switchJourneySubtab(subtab) {
      currentJourneySubtab = subtab;
      document.querySelectorAll('#mj-subview-tabs .mj-subtab-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-subtab') === subtab);
      });
      const sections = {
        trunk: document.getElementById('mj-section-trunk'),
        dag: document.getElementById('mj-section-dag'),
        tracks: document.getElementById('mj-section-tracks'),
        milestones: document.getElementById('mj-section-milestones'),
        doctoral: document.getElementById('mj-section-doctoral')
      };
      Object.entries(sections).forEach(([k, el]) => {
        if (!el) return;
        const visible = (subtab === 'all' || subtab === k);
        el.classList.toggle('hidden', !visible);
      });
      if (subtab === 'all' || subtab === 'dag') {
        const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
        requestAnimationFrame(() => renderDagEdges(activeNode));
      }
    }

    function renderMasterJourneySummary() {
      const map = loadJourneyProgressMap();
      const nodes = STUDY_PATH_DATA.nodes;
      const totalUnique = nodes.length;
      const counts = {
        'not-started': 0, 'in-progress': 0, 'studied': 0,
        'practiced': 0, 'mastered': 0, 'research-completed': 0
      };
      let weightedSum = 0;

      nodes.forEach(n => {
        const st = getNodeProgressStateFromMap(n.id, map);
        counts[st] += 1;
        weightedSum += PROGRESS_STATE_META[st].weight;
      });

      const pct = totalUnique > 0 ? (100.0 * weightedSum / totalUnique) : 0;
      const pctEl = document.getElementById('mj-progress-pct');
      const fillEl = document.getElementById('mj-progress-bar-fill');
      const countsEl = document.getElementById('mj-progress-counts');
      if (pctEl) pctEl.textContent = `${pct.toFixed(1)}% (${weightedSum.toFixed(1)} / ${totalUnique})`;
      if (fillEl) fillEl.style.width = `${Math.min(100, pct)}%`;
      if (countsEl) {
        countsEl.innerHTML = Object.entries(PROGRESS_STATE_META).map(([k, meta]) =>
          `<span class="mj-state-pill" style="border-color:${meta.color};color:${k === 'not-started' ? 'var(--text-muted)' : meta.color};">${meta.label}: ${counts[k]}</span>`
        ).join('');
      }

      // Per-stage breakdown
      const groups = [
        { label: '00 Roots', list: nodes.filter(n => n.stage === '00-prerequisites') },
        { label: '01 Core TDA', list: nodes.filter(n => n.stage === '01-core-tda') },
        { label: '02 Adv TDA', list: nodes.filter(n => n.stage === '02-advanced-tda') },
        { label: '03 Hubs (25)', list: nodes.filter(n => n.stage === '03-beyond-tda' && n.subBranches) },
        { label: '03 Subs (76)', list: nodes.filter(n => n.stage === '03-beyond-tda' && n.parentBranchId) },
        { label: '03 Monos (9)', list: nodes.filter(n => n.isMonograph) },
        { label: '04 Frontier', list: nodes.filter(n => n.stage === '04-research-frontier') }
      ];
      const stageBarsEl = document.getElementById('mj-stage-bars');
      if (stageBarsEl) {
        stageBarsEl.innerHTML = groups.map(g => {
          const done = g.list.reduce((acc, n) => acc + PROGRESS_STATE_META[getNodeProgressStateFromMap(n.id, map)].weight, 0);
          const p = g.list.length ? (100 * done / g.list.length) : 0;
          return `
            <div class="mj-stage-mini">
              <div class="mj-stage-mini-top"><span>${g.label}</span><span>${p.toFixed(0)}%</span></div>
              <div class="mj-stage-mini-bar"><div class="mj-stage-mini-fill" style="width:${p.toFixed(1)}%;"></div></div>
            </div>
          `;
        }).join('');
      }

      // Unlocked ready nodes banner
      const readyNodes = nodes.filter(n =>
        getNodeProgressStateFromMap(n.id, map) === 'not-started' &&
        arePrerequisitesSatisfied(n, map)
      );
      const unlockCountEl = document.getElementById('mj-unlock-banner-count');
      const unlockChipsEl = document.getElementById('mj-unlock-chips');
      if (unlockCountEl) unlockCountEl.textContent = `${readyNodes.length} unlocked & ready`;
      if (unlockChipsEl) {
        if (readyNodes.length === 0) {
          unlockChipsEl.innerHTML = '<span style="font-size:0.78rem;color:var(--text-muted);">No remaining unstarted nodes with satisfied prerequisites — either complete remaining prerequisites or celebrate 100% completion!</span>';
        } else {
          unlockChipsEl.innerHTML = readyNodes.slice(0, 14).map(n =>
            `<span class="nav-chip" onclick="selectRoadmapNode('${n.id}')">${n.code} &middot; ${n.title}</span>`
          ).join('') + (readyNodes.length > 14 ? `<span class="tag-chip">+${readyNodes.length - 14} more unlocked</span>` : '');
        }
      }
    }

    function renderTrunkAndDivergence(mj, map) {
      const trunkEl = document.getElementById('mj-trunk-container');
      const divEl = document.getElementById('mj-divergence-grid');
      const badgeEl = document.getElementById('mj-trunk-progress-label');
      const trunk = mj.sharedTrunk || {};
      const allTrunk = [...(trunk.preTda || []), ...(trunk.coreTda || []), ...(trunk.advancedTda || [])];
      const completedTrunk = allTrunk.filter(id => isNodeStudiedOrHigher(id, map)).length;
      if (badgeEl) badgeEl.textContent = `${completedTrunk} / ${allTrunk.length} Trunk Nodes >= Studied`;

      if (trunkEl) {
        const blocks = [
          { title: 'Phase 1: Axiomatic Roots (Stage 00 · 5 Modules)', ids: trunk.preTda || [] },
          { title: 'Phase 2: Sacred Core TDA Spine (Stage 01 · 9 Pillars)', ids: trunk.coreTda || [] },
          { title: 'Phase 3: Advanced TDA Bridges (Stage 02 · 11 Pillars)', ids: trunk.advancedTda || [] }
        ];
        trunkEl.innerHTML = blocks.map(b => `
          <div class="mj-trunk-box">
            <h4>${b.title}</h4>
            <div class="chip-list">
              ${b.ids.map(id => {
                const n = getNodeById(id);
                const st = getNodeProgressStateFromMap(id, map);
                const col = PROGRESS_STATE_META[st].color;
                return n ? `<span class="nav-chip" style="border-color:${col};" onclick="selectRoadmapNode('${id}')">${n.code} ${n.title.split(':')[0]}</span>` : '';
              }).join('')}
            </div>
          </div>
        `).join('');
      }

      if (divEl) {
        divEl.innerHTML = (mj.divergencePoints || []).map(dp => {
          const anchor = getNodeById(dp.anchorNodeId);
          const unlocked = isNodeStudiedOrHigher(dp.anchorNodeId, map);
          return `
            <div class="mj-card ${unlocked ? 'is-complete' : ''}">
              <div class="node-top">
                <span class="node-code">Divergence Root: ${anchor ? anchor.code : dp.anchorNodeId}</span>
                <span class="tag-chip" style="color:${unlocked ? 'var(--accent-emerald)' : 'var(--text-muted)'};">${unlocked ? 'Gate Open' : 'Locked until >= Studied'}</span>
              </div>
              <div class="mj-card-title">${dp.title}</div>
              <div class="mj-card-meta">${dp.rationale}</div>
              <div class="chip-list">
                ${(dp.unlocksNodes || []).map(uid => {
                  const u = getNodeById(uid);
                  return u ? `<span class="nav-chip" onclick="selectRoadmapNode('${uid}')">&rarr; ${u.code} ${u.title.split(',')[0].slice(0, 28)}</span>` : '';
                }).join('')}
              </div>
            </div>
          `;
        }).join('');
      }
    }

    function renderParallelTracks(mj, map) {
      const el = document.getElementById('mj-tracks-grid');
      if (!el) return;
      el.innerHTML = (mj.parallelTracks || []).map(tr => {
        const refIds = [...new Set([...(tr.stage02Nodes || []), ...(tr.stage03Branches || []), ...(tr.otherFieldMonographs || []), ...(tr.stage04Nodes || [])])];
        const done = refIds.reduce((a, id) => a + PROGRESS_STATE_META[getNodeProgressStateFromMap(id, map)].weight, 0);
        const pct = refIds.length ? (100 * done / refIds.length).toFixed(0) : '0';
        return `
          <div class="mj-card">
            <div class="node-top">
              <span class="node-code">${tr.lane}</span>
              <span class="mj-audit-badge">${pct}% (${refIds.length} nodes)</span>
            </div>
            <div class="mj-card-title">${tr.name}</div>
            <div class="mj-card-meta"><strong>Stage 02 Bridges:</strong></div>
            <div class="chip-list">
              ${(tr.stage02Nodes || []).map(id => {
                const n = getNodeById(id);
                return n ? `<span class="nav-chip" onclick="selectRoadmapNode('${id}')">${n.code}</span>` : '';
              }).join('')}
            </div>
            <div class="mj-card-meta"><strong>Stage 03 Branches &amp; Monographs:</strong></div>
            <div class="chip-list">
              ${[...(tr.stage03Branches || []), ...(tr.otherFieldMonographs || [])].map(id => {
                const n = getNodeById(id);
                const col = PROGRESS_STATE_META[getNodeProgressStateFromMap(id, map)].color;
                return n ? `<span class="nav-chip" style="border-color:${col};" onclick="selectRoadmapNode('${id}')">${n.code} ${n.title.split(',')[0].slice(0, 24)}</span>` : '';
              }).join('')}
            </div>
          </div>
        `;
      }).join('');
    }

    function renderMilestonesAndCheckpoints(mj, map) {
      const mEl = document.getElementById('mj-milestones-grid');
      const cEl = document.getElementById('mj-checkpoints-grid');
      if (mEl) {
        mEl.innerHTML = (mj.integrationMilestones || []).map(m => {
          const ready = (m.afterNodes || []).every(id => isNodeStudiedOrHigher(id, map));
          return `
            <div class="mj-card ${ready ? 'is-complete' : ''}">
              <div class="node-top">
                <span class="node-code">${m.id}</span>
                <span class="tag-chip" style="color:${ready ? 'var(--accent-emerald)' : 'var(--accent-amber)'};">${ready ? 'Ready to Build' : 'Prerequisites Pending'}</span>
              </div>
              <div class="mj-card-title">${m.title}</div>
              <div class="chip-list">
                ${(m.paradigmsSynthesized || []).map(pid => {
                  const p = getNodeById(pid);
                  return p ? `<span class="nav-chip" onclick="selectRoadmapNode('${pid}')">${p.code}</span>` : '';
                }).join('')}
              </div>
              <div class="mj-card-meta">${(m.acceptanceCriteria || []).join(' ')}</div>
              <div class="card-quick-links">
                <a class="quick-link-pill" href="${m.projectPath}" target="_blank">[Project README]</a>
              </div>
            </div>
          `;
        }).join('');
      }
      if (cEl) {
        cEl.innerHTML = (mj.branchCheckpoints || []).map(chk => {
          const reqs = chk.requiredNodes || [];
          const doneCount = reqs.filter(id => isNodeStudiedOrHigher(id, map)).length;
          const allDone = reqs.length > 0 && doneCount === reqs.length;
          return `
            <div class="mj-card ${allDone ? 'is-complete' : ''}">
              <div class="node-top">
                <span class="node-code">${chk.nodeId}</span>
                <span class="mj-audit-badge">${doneCount} / ${reqs.length} Studied+</span>
              </div>
              <div class="mj-card-title">${chk.title}</div>
              <div class="chip-list">
                ${reqs.map(id => {
                  const n = getNodeById(id);
                  const st = getNodeProgressStateFromMap(id, map);
                  return n ? `<span class="nav-chip" style="border-color:${PROGRESS_STATE_META[st].color};" onclick="selectRoadmapNode('${id}')">${n.code}</span>` : '';
                }).join('')}
              </div>
              <div class="mj-card-meta">${(chk.acceptanceCriteria || [])[0] || ''}</div>
            </div>
          `;
        }).join('');
      }
    }

    function renderDoctoralPathway(mj, map) {
      const el = document.getElementById('mj-doctoral-grid');
      if (!el) return;
      const dp = mj.doctoralPathway || {};
      const l5 = dp.level5Assignments || [];
      const l6Map = {};
      (dp.level6Dossiers || []).forEach(d => { l6Map[d.id] = d; });

      el.innerHTML = l5.map(a => {
        const d = l6Map[a.linkedLevel6Id];
        const allPrimDone = (a.primaryNodes || []).every(id => isNodeStudiedOrHigher(id, map));
        return `
          <div class="mj-card ${allPrimDone ? 'is-complete' : ''}">
            <div class="node-top">
              <span class="node-code">L5 Thesis #${a.anchor.replace('assignment-', '')} &harr; L6 Frontier</span>
              <span class="tag-chip">${a.stage04Node}</span>
            </div>
            <div class="mj-card-title">${a.title}</div>
            ${d ? `<div class="mj-card-meta"><strong>Frontier Barrier:</strong> ${d.title}</div>` : ''}
            <div class="chip-list">
              ${(a.primaryNodes || []).map(pid => {
                const n = getNodeById(pid);
                return n ? `<span class="nav-chip" onclick="selectRoadmapNode('${pid}')">${n.code}</span>` : '';
              }).join('')}
            </div>
            <div class="card-quick-links">
              <a class="quick-link-pill" href="${a.resourcePath}" target="_blank">[L5 Assignment]</a>
              ${d ? `<a class="quick-link-pill pill-slides" href="${d.resourcePath}" target="_blank">[L6 Dossier]</a>` : ''}
            </div>
          </div>
        `;
      }).join('');
    }

    function exportMasterJourneyProgress() {
      const payload = {
        schemaVersion: '3.0.0',
        exportedAt: new Date().toISOString(),
        totalUniqueCurriculumNodes: STUDY_PATH_DATA.nodes.length,
        nodeStates: loadJourneyProgressMap()
      };
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'tda-master-journey-progress.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 500);
      showJourneyToast('Exported Master Study Journey progress JSON backup.');
    }

    function importMasterJourneyProgress(event) {
      const file = event.target?.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const parsed = JSON.parse(String(reader.result || '{}'));
          const rawStates = parsed.nodeStates || parsed;
          const validIds = new Set(STUDY_PATH_DATA.nodes.map(n => n.id));
          const sanitized = {};
          let importedCount = 0;
          Object.entries(rawStates || {}).forEach(([k, v]) => {
            if (validIds.has(k) && PROGRESS_STATE_META[v] && v !== 'not-started') {
              sanitized[k] = v;
              importedCount += 1;
            }
          });
          saveJourneyProgressMap(sanitized);
          renderRoadmap();
          showJourneyToast(`Imported ${importedCount} valid node progress states from JSON.`);
        } catch (err) {
          showJourneyToast('Invalid JSON backup file — no changes made.');
        } finally {
          event.target.value = '';
        }
      };
      reader.readAsText(file);
    }

    function resetMasterJourneyProgress() {
      saveJourneyProgressMap({});
      renderRoadmap();
      showJourneyToast('Reset Master Study Journey progress to initial state.');
    }

    function renderRoadmap() {
      const track = document.getElementById('roadmap-track-select')?.value || 'all';
      const stageFilter = document.getElementById('roadmap-stage-select')?.value || 'all';
      const stateFilter = document.getElementById('roadmap-state-select')?.value || 'all';
      const query = (document.getElementById('roadmap-search-input')?.value || '').trim().toLowerCase();

      const map = loadJourneyProgressMap();
      const mj = STUDY_PATH_DATA.masterJourney || {};

      renderMasterJourneySummary();
      renderTrunkAndDivergence(mj, map);
      renderParallelTracks(mj, map);
      renderMilestonesAndCheckpoints(mj, map);
      renderDoctoralPathway(mj, map);

      const stages = [
        { key: '00-prerequisites', title: 'Layer 0: Axiomatic Foundations', subtitle: 'Discrete Math, Proof Invariants & Graphs' },
        { key: '01-core-tda', title: 'Layer 1: Classical Paradigms (Core TDA)', subtitle: 'The 9 Classical Algorithmic Pillars' },
        { key: '02-advanced-tda', title: 'Layer 2: Advanced TDA & Hierarchies', subtitle: 'Graduate Extensions & Polyhedral Bounds' },
        { key: '03-beyond-tda', title: 'Layer 3: Multiverse (25 Branches + 9 Monographs)', subtitle: '110 Disciplinary Modules & Sub-Branches' },
        { key: '04-research-frontier', title: 'Layer 4: Doctoral Frontier & Open Barriers', subtitle: 'STOC/FOCS/SODA 2022–2026 & L5/L6 Pathways' }
      ];

      const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
      const prereqSet = new Set(activeNode.prerequisites || []);
      const unlockSet = new Set(activeNode.unlocks || []);

      const container = document.getElementById('roadmap-stage-columns');
      if (!container) return;
      container.innerHTML = '';
      container.classList.toggle('single-stage', stageFilter !== 'all');

      let totalVisibleMatches = 0;

      stages.forEach(st => {
        if (stageFilter !== 'all' && stageFilter !== st.key) return;

        const stageNodes = STUDY_PATH_DATA.nodes
          .filter(n => n.stage === st.key)
          .sort((a, b) => a.recommendedOrder - b.recommendedOrder);

        const col = document.createElement('div');
        col.className = 'stage-column';
        col.innerHTML = `
          <div class="stage-col-header" style="display:flex;justify-content:space-between;align-items:flex-start;gap:0.5rem;">
            <div>
              <h3>${st.title}</h3>
              <span>${st.subtitle}</span>
            </div>
            <span class="directory-counter-pill" style="font-size:0.7rem;padding:0.2rem 0.55rem;white-space:nowrap;">${stageNodes.length} Topics</span>
          </div>
        `;

        const colBody = document.createElement('div');
        colBody.className = 'stage-column-body';

        stageNodes.forEach(node => {
          const curState = getNodeProgressStateFromMap(node.id, map);
          const readyNow = curState === 'not-started' && arePrerequisitesSatisfied(node, map);
          const inTrack = track === 'all' || (node.tracks && node.tracks.includes(track));
          const matchesState = stateFilter === 'all' || (stateFilter === 'ready' ? readyNow : curState === stateFilter);
          const haystack = [
            node.id, node.code, node.title, node.whyLearnFirst,
            ...(node.mathRequired || []), ...(node.recommendedReadings || [])
          ].join(' ').toLowerCase();
          const matchesQuery = !query || haystack.includes(query);

          const isMatched = inTrack && matchesState && matchesQuery;
          if (isMatched) totalVisibleMatches += 1;

          const card = document.createElement('div');
          let classes = ['roadmap-node'];
          if (node.id === activeNode.id) classes.push('selected');
          else if (prereqSet.has(node.id)) classes.push('prereq-highlight');
          else if (unlockSet.has(node.id)) classes.push('unlock-highlight');
          if (!isMatched) classes.push('dimmed');

          card.className = classes.join(' ');
          card.setAttribute('data-node-id', node.id);
          card.onclick = () => selectRoadmapNode(node.id);

          const stMeta = PROGRESS_STATE_META[curState];
          const statusColor = readyNow ? '#34d399' : stMeta.color;
          const readinessTag = curState !== 'not-started' ? stMeta.label : (readyNow ? 'Ready / Unlocked' : `${(node.prerequisites || []).length} Prereqs`);

          const quickLinks = [];
          if (node.resources) {
            if (node.resources.theory) quickLinks.push(`<a href="${node.resources.theory}" class="quick-link-pill" target="_blank" onclick="event.stopPropagation()">[Theory]</a>`);
            if (node.resources.problems) quickLinks.push(`<a href="${node.resources.problems}" class="quick-link-pill" target="_blank" onclick="event.stopPropagation()">[Ex]</a>`);
            if (node.resources.solutions) quickLinks.push(`<a href="${node.resources.solutions}" class="quick-link-pill" target="_blank" onclick="event.stopPropagation()">[Sol]</a>`);
            if (node.resources.python) quickLinks.push(`<a href="${node.resources.python}" class="quick-link-pill" target="_blank" onclick="event.stopPropagation()">[Py]</a>`);
            if (node.resources.slides) quickLinks.push(`<a href="${node.resources.slides}" class="quick-link-pill pill-slides" target="_blank" onclick="event.stopPropagation()">[Slides]</a>`);
          }

          const stateOpts = Object.entries(PROGRESS_STATE_META).map(([k, m]) =>
            `<option value="${k}" ${k === curState ? 'selected' : ''}>Status: ${m.label}</option>`
          ).join('');

          card.innerHTML = `
            <div class="node-top">
              <span class="node-code">${node.code}</span>
              <span class="node-order" style="color:${statusColor};font-weight:700;">${readinessTag}</span>
            </div>
            <div class="node-title">${node.title}</div>
            <div style="font-size:0.74rem;color:var(--text-muted);margin-top:0.25rem;">
              Step #${node.recommendedOrder} / ${STUDY_PATH_DATA.nodes.length} &middot; ${node.prerequisites ? node.prerequisites.length : 0} prereqs &middot; ${node.unlocks ? node.unlocks.length : 0} unlocks
            </div>
            <select class="mj-node-state-select" aria-label="Progress state for ${node.title}"
              onclick="event.stopPropagation()"
              onchange="setNodeProgressState('${node.id}', this.value)">${stateOpts}</select>
            ${quickLinks.length > 0 ? `<div class="card-quick-links">${quickLinks.join('')}</div>` : ''}
          `;
          colBody.appendChild(card);
        });

        col.appendChild(colBody);
        container.appendChild(col);
      });

      const visEl = document.getElementById('mj-dag-visible-count');
      if (visEl) visEl.textContent = `${totalVisibleMatches} Matching / ${STUDY_PATH_DATA.nodes.length} Total Nodes`;

      renderRoadmapInspector(activeNode);

      requestAnimationFrame(() => {
        renderDagEdges(activeNode);
      });
    }

    function selectRoadmapNode(nodeId) {
      selectedNodeId = nodeId;
      const activeNode = getNodeById(nodeId);
      renderRoadmap();
      if (activeNode) {
        renderRoadmapInspector(activeNode);
        openDrawer('roadmap-inspector');
      }
    }

    function renderRoadmapInspector(node) {
      const panel = document.getElementById('roadmap-inspector-content');
      if (!panel || !node) return;

      const map = loadJourneyProgressMap();
      const curState = getNodeProgressStateFromMap(node.id, map);
      const readyNow = arePrerequisitesSatisfied(node, map);
      const nextNode = node.nextRecommended ? getNodeById(node.nextRecommended) : null;

      const stateBtns = Object.entries(PROGRESS_STATE_META).map(([k, m]) =>
        `<button class="mj-state-btn ${k === curState ? 'active' : ''}" style="${k === curState ? `background:${m.color};` : `border-color:${m.color};`}" onclick="setNodeProgressState('${node.id}', '${k}')">${m.label}</button>`
      ).join('');

      const prereqPills = (node.prerequisites || []).length
        ? node.prerequisites.map(pid => {
            const p = getNodeById(pid);
            const pDone = isNodeStudiedOrHigher(pid, map);
            return p ? `<span class="node-pill" style="${pDone ? 'border-color:var(--accent-emerald);color:var(--accent-emerald);' : ''}" onclick="selectRoadmapNode('${p.id}')">&larr; ${p.code} ${p.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Axiomatic Entry Point &mdash; No Prior Repository Module Required</span>';

      const unlockPills = (node.unlocks || []).length
        ? node.unlocks.map(uid => {
            const u = getNodeById(uid);
            return u ? `<span class="node-pill" onclick="selectRoadmapNode('${u.id}')">&rarr; ${u.code} ${u.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Capstone Research Horizon</span>';

      const parallelPills = (node.parallelWith || []).length
        ? node.parallelWith.map(pid => {
            const p = getNodeById(pid);
            return p ? `<span class="node-pill" onclick="selectRoadmapNode('${p.id}')">&#x2016; ${p.code} ${p.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Direct sequential progression</span>';

      const ancestors = computeTopologicalAncestors(node.id);
      const ancestorChainHtml = ancestors.length
        ? ancestors.map(aid => {
            const a = getNodeById(aid);
            return a ? `<span class="node-pill" onclick="selectRoadmapNode('${a.id}')">${a.code}</span>` : '';
          }).join(' <span style="color:var(--text-muted);font-size:0.75rem;">&rarr;</span> ')
        : '<span class="tag-chip">Foundational Root (Zero Ancestors)</span>';

      const checklistHtml = (node.practiceBeforeAdvancing || []).map((item, idx) => {
        const storageKey = `tda-check-${node.id}-${idx}`;
        let checked = false;
        try { checked = localStorage.getItem(storageKey) === '1'; } catch (e) {}
        return `
          <li>
            <input type="checkbox" id="${storageKey}" ${checked ? 'checked' : ''}
              onchange="try { localStorage.setItem('${storageKey}', this.checked ? '1' : '0'); } catch(e){}" />
            <label for="${storageKey}">${item}</label>
          </li>
        `;
      }).join('');

      const res = node.resources || {};
      const resourceLinks = [
        res.readme ? `<a class="resource-link-btn" href="${res.readme}" target="_blank">[DOC] Overview</a>` : '',
        res.theory ? `<a class="resource-link-btn" href="${res.theory}" target="_blank">[THM] Theory &amp; Proofs</a>` : '',
        res.problems ? `<a class="resource-link-btn" href="${res.problems}" target="_blank">[EX] Exercises</a>` : '',
        res.solutions ? `<a class="resource-link-btn" href="${res.solutions}" target="_blank">[SOL] Solutions</a>` : '',
        res.python ? `<a class="resource-link-btn" href="${res.python}" target="_blank">[PY] Python Code</a>` : '',
        res.slides ? `<a class="resource-link-btn" href="${res.slides}" target="_blank">[SLI] HTML Slides</a>` : ''
      ].join('');

      const stars = '&#9670;'.repeat(node.rarityScore || 3) + '&#9671;'.repeat(5 - (node.rarityScore || 3));

      panel.innerHTML = `
        <div class="milestone-header">
          <span class="year-badge">${node.code} &middot; ${node.stageLabel}</span>
          <span class="tag-chip">Step #${node.recommendedOrder} / ${STUDY_PATH_DATA.nodes.length}</span>
        </div>
        <h2 style="font-size:1.15rem;margin:0.35rem 0;">${node.title}</h2>

        <div style="background:var(--bg-secondary);border:1px solid var(--border-color);border-radius:8px;padding:0.75rem;margin:0.5rem 0;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem;">
            <strong style="color:var(--accent-primary);font-size:0.84rem;">Personal Mastery Status (${readyNow ? 'Prerequisites Satisfied' : 'Prerequisites Pending'})</strong>
            <span style="color:#f59e0b;letter-spacing:1px;font-size:0.85rem;">${stars}</span>
          </div>
          <div class="mj-state-btn-row">${stateBtns}</div>
        </div>

        <div style="margin:0.35rem 0;">
          <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="closeDrawer(); switchMainView('overview'); focusSubtree('${node.id}');">&#9738; Focus Subtree on Yggdrasil View A</button>
        </div>

        <div class="resource-grid">
          ${resourceLinks}
          ${(res.modularSlides || []).map((ms, i) => `
            <a class="resource-link-btn" href="${ms.path}" target="_blank" title="${ms.title}">[SLI-${String.fromCharCode(65 + i)}] Part ${String.fromCharCode(65 + i)}</a>
          `).join('')}
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Why Learn This Here?</h4>
          <p style="font-size:0.86rem;color:var(--text-secondary);">${node.whyLearnFirst}</p>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Topological Ancestor Trail (${ancestors.length} Ancestors)</h4>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.35rem;margin-top:0.35rem;">${ancestorChainHtml}</div>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Direct Upstream Prerequisites</h4>
          <div class="pill-list">${prereqPills}</div>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Downstream Concepts Unlocked</h4>
          <div class="pill-list">${unlockPills}</div>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Next Step &amp; Parallel Study</h4>
          <p style="margin-bottom:0.35rem;font-size:0.82rem;color:var(--text-secondary);">
            <strong>Immediate Next:</strong>
            ${nextNode ? `<a href="javascript:void(0)" onclick="selectRoadmapNode('${nextNode.id}')">${nextNode.code} &mdash; ${nextNode.title}</a>` : 'Frontier Research Exploration'}
          </p>
          <div class="pill-list">${parallelPills}</div>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Required Mathematical Machinery</h4>
          <div class="pill-list">${(node.mathRequired || []).map(m => `<span class="tag-chip">${m}</span>`).join('')}</div>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Mastery Acceptance Criteria &amp; Practice Checklist</h4>
          <ul class="checklist-ul">${checklistHtml}</ul>
        </div>

        <div class="inspector-section" style="margin-top:0.9rem;padding-top:0.8rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Primary Sources &amp; Canonical References</h4>
          <ul class="checklist-ul">${(node.recommendedReadings || []).map(r => `<li>&bull; <span>${r}</span></li>`).join('')}</ul>
        </div>
      `;
    }
"""
