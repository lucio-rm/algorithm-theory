"""
view_b_templates.py
Builds View B (Two-Month 8-Week Master Study Roadmap & 153-Node Master Study Journey) for index.html.

Covers the complete 153-node Canonical Universe without denominator inflation:
- Lead 8-Week (56-Day) Two-Month Master Study Roadmap with 4 workload scenarios (3h/4h/5h/6h),
  Catch-Up adaptive mode, 5 separated honest progress meters, daily links to lectures/theory/
  exercises/hints/solutions/Python/references, and 9-Dimension Final Assessment + Weeks 9-24 Plan
- Shared Learning Spine (Pre-TDA -> Core TDA -> Advanced TDA) & 7 Divergence Gates
- Full 153-node Interactive Dependency DAG (searchable & filterable by Stage/Track/7 Progress States)
- User-controlled 7-state progress tracker + unified LocalStorage persistence + JSON Export/Import
- Parallel Study Tracks Matrix covering all 27 branches & 9 connected monographs
- 12 Cumulative Integration Milestones (Stage 00 Diagnostic + Capstones 01..11)
- 32 Branch Checkpoints (Stages 00..04 + Branches 01..27 + Connected Monographs)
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

    /* Two-Month 8-Week Study Roadmap & 5 Honest Progress Meters */
    .tm-meters-grid {
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 0.55rem;
    }
    .tm-meter-card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.6rem 0.72rem;
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }
    .tm-meter-label {
      font-size: 0.71rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--text-muted);
      font-weight: 700;
    }
    .tm-meter-val {
      font-family: var(--font-mono);
      font-size: 0.92rem;
      font-weight: 800;
      color: var(--text-primary);
    }
    .tm-meter-sub {
      font-size: 0.71rem;
      color: var(--text-secondary);
    }
    .tm-controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 0.55rem;
      align-items: center;
      justify-content: space-between;
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 9px;
      padding: 0.75rem 0.9rem;
    }
    .tm-btn-group {
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
      align-items: center;
    }
    .tm-pill-btn {
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      border-radius: 6px;
      padding: 0.36rem 0.68rem;
      font-size: 0.76rem;
      font-weight: 700;
      cursor: pointer;
    }
    .tm-pill-btn:hover { border-color: var(--accent-primary); color: var(--text-primary); }
    .tm-pill-btn.active {
      background: var(--accent-primary);
      border-color: var(--accent-primary);
      color: #ffffff;
    }
    .tm-scenario-summary {
      background: rgba(56, 189, 248, 0.07);
      border: 1px solid rgba(56, 189, 248, 0.25);
      border-radius: 8px;
      padding: 0.72rem 0.9rem;
      font-size: 0.8rem;
      color: var(--text-secondary);
      line-height: 1.48;
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
    }
    .tm-week-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
    }
    .tm-days-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 0.85rem;
    }
    .tm-day-card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.9rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .tm-day-card.day-assessment { border-color: rgba(168, 85, 247, 0.5); }
    .tm-day-card.day-buffer { border-color: rgba(245, 158, 11, 0.45); }
    .tm-day-card.day-complete { border-color: rgba(16, 185, 129, 0.6); }
    .tm-day-meta-list {
      display: flex;
      flex-direction: column;
      gap: 0.28rem;
      font-size: 0.77rem;
      color: var(--text-secondary);
      line-height: 1.42;
    }
    .tm-day-meta-list strong { color: var(--text-primary); }
    .tm-cmd-code {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      border-radius: 5px;
      padding: 0.22rem 0.45rem;
      display: inline-block;
      color: var(--accent-primary);
      word-break: break-all;
    }
    .tm-check-row {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.32rem 0.6rem;
      padding-top: 0.45rem;
      border-top: 1px dashed var(--border-color);
      font-size: 0.75rem;
      color: var(--text-primary);
    }
    .tm-check-row label {
      display: flex;
      align-items: center;
      gap: 0.35rem;
      cursor: pointer;
    }
    .tm-tier-badge {
      font-size: 0.68rem;
      font-weight: 700;
      padding: 0.14rem 0.45rem;
      border-radius: 999px;
      border: 1px solid var(--border-color);
      text-transform: uppercase;
    }
    .tm-tier-mandatory-core { color: #10b981; border-color: rgba(16, 185, 129, 0.45); }
    .tm-tier-recommended-depth { color: #38bdf8; border-color: rgba(56, 189, 248, 0.45); }
    .tm-tier-optional-advanced { color: #f59e0b; border-color: rgba(245, 158, 11, 0.45); }
    .tm-capstone-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 0.8rem;
      margin-top: 0.4rem;
    }

    @media (max-width: 1024px) {
      .mj-progress-overview { grid-template-columns: 1fr; }
      .tm-meters-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 768px) {
      .mj-shell { padding: 0.85rem 0.85rem 1.5rem 0.85rem; }
      .epistemic-banner, #view-timeline .filter-toolbar, #view-timeline .epoch-ribbon {
        margin-left: 0.85rem;
        margin-right: 0.85rem;
      }
      .mj-cards-grid { grid-template-columns: 1fr; }
      .tm-days-grid { grid-template-columns: 1fr; }
      .tm-meters-grid { grid-template-columns: 1fr; }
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
                <span>&sect; TWO-MONTH MASTER STUDY ROADMAP &amp; 153-NODE UNIVERSE</span>
                <span class="mj-audit-badge" id="mj-audit-badge" title="Verified by scripts/validate_master_journey.py">&#10004; Audited 153/153 DAG &amp; 56-Day Roadmap</span>
              </h2>
              <p class="mj-subtitle">
                Actionable 8-week (56-day) study schedule + dependency-aware curriculum map spanning Pre-TDA Roots &rarr; Core TDA Trunk &rarr; Advanced TDA &rarr; 27 Beyond-TDA Specializations &amp; 9 Connected Monographs &rarr; 12 Integration Milestones &rarr; 32 Checkpoints &rarr; 18 PhD Assignments &amp; 18 Frontier Dossiers.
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
            <strong>Honest Progress &amp; Non-Inflated Denominator Policy:</strong> Completion is tracked across <strong>153 unique canonical DAG nodes</strong> (5 Stage 00 + 9 Stage 01 + 11 Stage 02 + 27 Stage 03 Hubs + 82 Sub-Branches + 9 Connected Monographs + 10 Stage 04 Frontier) and <strong>56 roadmap days</strong>. Opening a lecture never marks a topic as mastered &mdash; Exposure, Exercises, Assessments, Implementations, and Demonstrated Mastery are displayed separately. Two months delivers deep Core/Advanced mastery plus breadth across all 27 specializations, NOT doctoral mastery of every branch.
          </div>

          <!-- 5 Separated Honest Progress Meters -->
          <div class="tm-meters-grid" id="tm-honest-meters"></div>

          <div class="mj-progress-overview">
            <div class="mj-progress-main">
              <div class="mj-progress-stats-row">
                <span style="font-size:0.84rem;font-weight:700;color:var(--text-primary);">Weighted Study Index Across 153 Unique Nodes (7 States)</span>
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
          <button class="mj-subtab-btn active" data-subtab="twomonth" onclick="switchJourneySubtab('twomonth')">[8-WEEK PLAN] Two-Month Study Roadmap</button>
          <button class="mj-subtab-btn" data-subtab="all" onclick="switchJourneySubtab('all')">[ALL] Unified Master Journey</button>
          <button class="mj-subtab-btn" data-subtab="dag" onclick="switchJourneySubtab('dag')">[153] Interactive Study DAG</button>
          <button class="mj-subtab-btn" data-subtab="trunk" onclick="switchJourneySubtab('trunk')">[SPINE] Common Trunk &amp; 7 Divergences</button>
          <button class="mj-subtab-btn" data-subtab="tracks" onclick="switchJourneySubtab('tracks')">[TRACKS] 27 Branches + 9 Monographs</button>
          <button class="mj-subtab-btn" data-subtab="milestones" onclick="switchJourneySubtab('milestones')">[GATES] 12 Milestones &amp; 32 Checkpoints</button>
          <button class="mj-subtab-btn" data-subtab="doctoral" onclick="switchJourneySubtab('doctoral')">[PHD/L6] 18 Theses &amp; 18 Dossiers</button>
        </div>

        <!-- Section 0: Two-Month (8-Week, 56-Day) Master Study Roadmap -->
        <section id="mj-section-twomonth" class="mj-section-card" data-mj-group="twomonth">
          <div class="mj-section-header">
            <div>
              <h3>Two-Month (8-Week / 56-Day) Master Study Roadmap</h3>
              <span>Concrete daily assignments, realistic 3h&ndash;6h workload models, weekly readiness gates, Catch-Up mode, and Weeks 9&ndash;24 continuation</span>
            </div>
            <a class="nav-pill" href="docs/two-month-master-roadmap.md" target="_blank">[Printable Markdown Plan]</a>
          </div>

          <div class="tm-controls-row">
            <div class="tm-btn-group" id="tm-scenario-buttons" role="group" aria-label="Daily Workload Scenario">
              <span style="font-size:0.74rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;margin-right:0.2rem;">Workload:</span>
              <button type="button" class="tm-pill-btn" data-scenario="3h" onclick="setRoadmapScenario('3h')">3h/day (168h)</button>
              <button type="button" class="tm-pill-btn active" data-scenario="4h" onclick="setRoadmapScenario('4h')">4h/day &#9733; Default (224h)</button>
              <button type="button" class="tm-pill-btn" data-scenario="5h" onclick="setRoadmapScenario('5h')">5h/day (280h)</button>
              <button type="button" class="tm-pill-btn" data-scenario="6h" onclick="setRoadmapScenario('6h')">6h/day (336h)</button>
            </div>
            <div class="tm-btn-group" id="tm-catchup-buttons" role="group" aria-label="Adaptive Catch-Up Mode">
              <span style="font-size:0.74rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;margin-right:0.2rem;">Adaptation:</span>
              <button type="button" class="tm-pill-btn active" data-tier="all" onclick="setRoadmapCatchUp('all')">All 56 Days</button>
              <button type="button" class="tm-pill-btn" data-tier="core-recommended" onclick="setRoadmapCatchUp('core-recommended')">Core + Recommended</button>
              <button type="button" class="tm-pill-btn" data-tier="mandatory-core" onclick="setRoadmapCatchUp('mandatory-core')">Catch-Up: Mandatory Core Only</button>
            </div>
          </div>

          <div class="tm-scenario-summary" id="tm-scenario-summary"></div>
          <div class="tm-week-tabs" id="tm-week-tabs" role="tablist" aria-label="Study Weeks 1 to 8"></div>
          <div id="tm-week-banner" class="mj-disclosure-note" style="margin:0;"></div>
          <div class="tm-days-grid" id="tm-days-grid"></div>
          <div class="tm-capstone-grid" id="tm-final-and-continuation"></div>
        </section>

        <!-- Section 1: Common Trunk & 7 Divergence Points -->
        <section id="mj-section-trunk" class="mj-section-card hidden" data-mj-group="trunk">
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

        <!-- Section 2: Full 153-Node Interactive Dependency DAG -->
        <section id="mj-section-dag" class="mj-section-card hidden" data-mj-group="dag">
          <div class="mj-section-header">
            <div>
              <h3>Full 153-Node Dependency-Aware Topological Study DAG</h3>
              <span>Select any node to trace prerequisite ancestors, mark study status, and check off mastery criteria</span>
            </div>
            <span id="mj-dag-visible-count" class="mj-audit-badge">Showing 153 Nodes</span>
          </div>

          <div class="filter-toolbar" style="margin-bottom:0;">
            <div class="filter-group">
              <label for="roadmap-track-select">Specialization Track</label>
              <select id="roadmap-track-select" class="filter-select" onchange="renderRoadmap()">
                <option value="all">Complete Master Universe (#1 &rarr; #153)</option>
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
                <option value="all">All 5 Curriculum Stages (153 Nodes)</option>
                <option value="00-prerequisites">Stage 00: Prerequisites &amp; Foundations (5)</option>
                <option value="01-core-tda">Stage 01: Core Theory of Algorithms (9)</option>
                <option value="02-advanced-tda">Stage 02: Advanced TDA &amp; Mastery (11)</option>
                <option value="03-beyond-tda">Stage 03: Beyond TDA &amp; Monographs (118)</option>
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
                <option value="assessed">Assessed</option>
                <option value="mastered">Mastered</option>
                <option value="needs-review">Needs review</option>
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

        <!-- Section 3: Parallel Study Tracks Matrix (All 27 Branches & 9 Monographs) -->
        <section id="mj-section-tracks" class="mj-section-card hidden" data-mj-group="tracks">
          <div class="mj-section-header">
            <div>
              <h3>Parallel Study Tracks Matrix &mdash; 27 Disciplines &amp; 9 Connected Monographs</h3>
              <span>Cross-reference how Stage 02 advanced bridges route into all Stage 03 specialties and Stage 04 frontier research</span>
            </div>
            <span class="mj-audit-badge" id="mj-tracks-coverage-badge">27 Branches + 9 Monographs Covered</span>
          </div>
          <div id="mj-tracks-grid" class="mj-cards-grid"></div>
        </section>

        <!-- Section 4: 12 Integration Milestones & 32 Branch Checkpoints -->
        <section id="mj-section-milestones" class="mj-section-card hidden" data-mj-group="milestones">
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
              <h3>32 Verification Checkpoints (Stages 00&ndash;04, Branches 01&ndash;27 &amp; Monographs)</h3>
              <span>Milestone readiness gates derived live from required topic completion states</span>
            </div>
            <span class="mj-audit-badge" id="mj-checkpoints-badge">32 Checkpoints</span>
          </div>
          <div id="mj-checkpoints-grid" class="mj-cards-grid"></div>
        </section>

        <!-- Section 5: Doctoral Pathway (18 Level 5 Assignments & 18 Level 6 Frontier Dossiers) -->
        <section id="mj-section-doctoral" class="mj-section-card hidden" data-mj-group="doctoral">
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
    let currentJourneySubtab = 'twomonth';

    const PROGRESS_STATE_META = {
      'not-started':  { label: 'Not started',  weight: 0.00, color: '#64748b' },
      'in-progress':  { label: 'In progress',  weight: 0.20, color: '#38bdf8' },
      'studied':      { label: 'Studied',      weight: 0.45, color: '#818cf8' },
      'practiced':    { label: 'Practiced',    weight: 0.70, color: '#f59e0b' },
      'assessed':     { label: 'Assessed',     weight: 0.85, color: '#a855f7' },
      'mastered':     { label: 'Mastered',     weight: 1.00, color: '#10b981' },
      'needs-review': { label: 'Needs review', weight: 0.35, color: '#f43f5e' }
    };

    function normalizeProgressState(st) {
      if (st === 'research-completed') return 'mastered';
      return PROGRESS_STATE_META[st] ? st : 'not-started';
    }

    function loadJourneyStore() {
      const base = {
        schemaVersion: '4.0.0',
        nodeStates: {},
        practiceChecks: {},
        roadmapDayChecks: {},
        selectedScenario: '4h',
        catchUpFilter: 'all',
        selectedWeek: 1
      };
      try {
        const raw = localStorage.getItem(MJ_STORAGE_KEY);
        if (!raw) return base;
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === 'object') {
          const rawNodes = (parsed.nodeStates && typeof parsed.nodeStates === 'object') ? parsed.nodeStates : (!parsed.schemaVersion ? parsed : {});
          Object.entries(rawNodes).forEach(([k, v]) => {
            const norm = normalizeProgressState(v);
            if (norm !== 'not-started') base.nodeStates[k] = norm;
          });
          if (parsed.practiceChecks && typeof parsed.practiceChecks === 'object') {
            base.practiceChecks = parsed.practiceChecks;
          }
          if (parsed.roadmapDayChecks && typeof parsed.roadmapDayChecks === 'object') {
            base.roadmapDayChecks = parsed.roadmapDayChecks;
          }
          if (['3h', '4h', '5h', '6h'].includes(parsed.selectedScenario)) {
            base.selectedScenario = parsed.selectedScenario;
          }
          if (['all', 'core-recommended', 'mandatory-core'].includes(parsed.catchUpFilter)) {
            base.catchUpFilter = parsed.catchUpFilter;
          }
          if (parsed.selectedWeek === 'all' || (Number.isInteger(parsed.selectedWeek) && parsed.selectedWeek >= 1 && parsed.selectedWeek <= 8)) {
            base.selectedWeek = parsed.selectedWeek;
          }
        }
      } catch (e) {}
      return base;
    }

    function saveJourneyStore(store) {
      try {
        localStorage.setItem(MJ_STORAGE_KEY, JSON.stringify({
          schemaVersion: '4.0.0',
          updatedAt: new Date().toISOString(),
          nodeStates: store.nodeStates || {},
          practiceChecks: store.practiceChecks || {},
          roadmapDayChecks: store.roadmapDayChecks || {},
          selectedScenario: store.selectedScenario || '4h',
          catchUpFilter: store.catchUpFilter || 'all',
          selectedWeek: store.selectedWeek ?? 1
        }));
      } catch (e) {}
    }

    function loadJourneyProgressMap() {
      return loadJourneyStore().nodeStates;
    }

    function saveJourneyProgressMap(map) {
      const store = loadJourneyStore();
      store.nodeStates = map || {};
      saveJourneyStore(store);
    }

    function getNodeProgressState(nodeId) {
      const map = loadJourneyProgressMap();
      return normalizeProgressState(map[nodeId]);
    }

    function isNodeStudiedOrHigher(nodeId, map) {
      const st = normalizeProgressState((map || loadJourneyProgressMap())[nodeId]);
      return st === 'studied' || st === 'practiced' || st === 'assessed' || st === 'mastered';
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
      return normalizeProgressState(map[nodeId]);
    }

    function switchJourneySubtab(subtab) {
      currentJourneySubtab = subtab;
      document.querySelectorAll('#mj-subview-tabs .mj-subtab-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-subtab') === subtab);
      });
      const sections = {
        twomonth: document.getElementById('mj-section-twomonth'),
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

    function setRoadmapScenario(scenarioId) {
      const store = loadJourneyStore();
      store.selectedScenario = scenarioId;
      saveJourneyStore(store);
      renderTwoMonthRoadmap();
    }

    function setRoadmapCatchUp(tierFilter) {
      const store = loadJourneyStore();
      store.catchUpFilter = tierFilter;
      saveJourneyStore(store);
      renderTwoMonthRoadmap();
    }

    function setRoadmapWeek(weekNum) {
      const store = loadJourneyStore();
      store.selectedWeek = weekNum;
      saveJourneyStore(store);
      renderTwoMonthRoadmap();
    }

    function toggleRoadmapDayCheck(dayNum, field, checked) {
      const store = loadJourneyStore();
      const key = String(dayNum);
      if (!store.roadmapDayChecks[key]) store.roadmapDayChecks[key] = {};
      store.roadmapDayChecks[key][field] = Boolean(checked);
      saveJourneyStore(store);
      renderMasterJourneySummary();
      renderTwoMonthRoadmap();
    }

    function togglePracticeCheck(nodeId, idx, checked) {
      const store = loadJourneyStore();
      const key = `${nodeId}::${idx}`;
      if (checked) store.practiceChecks[key] = true;
      else delete store.practiceChecks[key];
      saveJourneyStore(store);
      renderMasterJourneySummary();
    }

    function renderTwoMonthRoadmap() {
      const rm = (typeof TWO_MONTH_ROADMAP_DATA === 'object' && TWO_MONTH_ROADMAP_DATA) ? TWO_MONTH_ROADMAP_DATA : null;
      const summaryEl = document.getElementById('tm-scenario-summary');
      const weekTabsEl = document.getElementById('tm-week-tabs');
      const weekBannerEl = document.getElementById('tm-week-banner');
      const daysGridEl = document.getElementById('tm-days-grid');
      const capstoneEl = document.getElementById('tm-final-and-continuation');
      if (!rm || !rm.days || !daysGridEl) return;

      const store = loadJourneyStore();
      const scenId = store.selectedScenario || '4h';
      const catchUp = store.catchUpFilter || 'all';
      const selWeek = store.selectedWeek ?? 1;
      const dayChecks = store.roadmapDayChecks || {};
      const nodeMap = store.nodeStates || {};

      document.querySelectorAll('#tm-scenario-buttons .tm-pill-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-scenario') === scenId);
      });
      document.querySelectorAll('#tm-catchup-buttons .tm-pill-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-tier') === catchUp);
      });

      const activeScenario = (rm.scenarios || []).find(s => s.id === scenId) || rm.scenarios[1];
      if (summaryEl && activeScenario) {
        const b = activeScenario.breakdownHours || {};
        summaryEl.innerHTML = `
          <div><strong>${activeScenario.label}</strong> &mdash; <strong>${activeScenario.totalHours}h</strong> total net focused study across 56 days (${rm.calendarSummary.activeStudyDays} study + ${rm.calendarSummary.reviewBufferDays} review/buffer + ${rm.calendarSummary.assessmentDays} assessment days). <em>${activeScenario.breakProtocol}</em></div>
          <div style="font-family:var(--font-mono);font-size:0.74rem;">Breakdown: Reading ${b.reading}h &middot; Lectures ${b.lecture}h &middot; Exercises ${b.exercises}h &middot; Python Impl ${b.implementation}h &middot; Review ${b.review}h &middot; Assessment ${b.assessment}h &middot; Buffer ${b.buffer}h</div>
          <div>${activeScenario.outcomeSummary}</div>
          ${catchUp !== 'all' ? `<div style="color:var(--accent-amber);"><strong>Catch-Up Adaptation Active (${catchUp}):</strong> ${catchUp === 'mandatory-core' ? rm.adaptationRules.mandatoryCore : rm.adaptationRules.compressible}</div>` : ''}
        `;
      }

      if (weekTabsEl) {
        const weekBtns = (rm.weeks || []).map(w => {
          const wDays = rm.days.filter(d => d.week === w.week);
          const doneDays = wDays.filter(d => {
            const c = dayChecks[String(d.day)] || {};
            return c.studied && (d.dayType === 'study' ? c.exercises : c.assessed);
          }).length;
          return `<button type="button" class="tm-pill-btn ${selWeek === w.week ? 'active' : ''}" data-week="${w.week}" onclick="setRoadmapWeek(${w.week})">Week ${w.week} (${doneDays}/${wDays.length})</button>`;
        });
        weekBtns.push(`<button type="button" class="tm-pill-btn ${selWeek === 'all' ? 'active' : ''}" data-week="all" onclick="setRoadmapWeek('all')">All 8 Weeks (56 Days)</button>`);
        weekTabsEl.innerHTML = weekBtns.join('');
      }

      const activeWeekObj = selWeek === 'all' ? null : (rm.weeks || []).find(w => w.week === selWeek);
      if (weekBannerEl) {
        if (activeWeekObj) {
          weekBannerEl.innerHTML = `<strong>${activeWeekObj.title}</strong> &mdash; ${activeWeekObj.focus}. <strong>Spaced Review / Catch-Up Buffer:</strong> Day ${activeWeekObj.bufferDay} &middot; <strong>Weekly Readiness Gate:</strong> Day ${activeWeekObj.assessmentDay}.`;
        } else {
          weekBannerEl.innerHTML = `<strong>Complete 8-Week View (Days 1&ndash;56)</strong> &mdash; Covering <strong>153/153</strong> canonical curriculum nodes in strict topological prerequisite order, including the 20h Two-Month Core Capstone Subset (Projects 01&ndash;03).`;
        }
      }

      const visibleDays = rm.days.filter(d => {
        if (selWeek !== 'all' && d.week !== selWeek) return false;
        if (catchUp === 'mandatory-core') return d.tier === 'mandatory-core';
        if (catchUp === 'core-recommended') return d.tier !== 'optional-advanced';
        return true;
      });

      daysGridEl.innerHTML = visibleDays.map(d => {
        const hs = d.hoursByScenario[scenId] || d.hoursByScenario['4h'];
        const chk = dayChecks[String(d.day)] || {};
        const isComplete = Boolean(chk.studied && chk.exercises && chk.implemented && chk.assessed);
        const typeCls = d.dayType.includes('assessment') ? 'day-assessment' : (d.dayType === 'review-buffer' ? 'day-buffer' : '');
        const primaryNodes = (d.nodeIds || []).map(id => getNodeById(id)).filter(Boolean);
        const displayNodes = primaryNodes.filter(n => !n.parentBranchId);
        const chipsHtml = (displayNodes.length ? displayNodes : (d.reviewNodeIds || []).slice(0, 6).map(id => getNodeById(id)).filter(Boolean))
          .map(n => {
            const st = getNodeProgressStateFromMap(n.id, nodeMap);
            const col = PROGRESS_STATE_META[st].color;
            return `<span class="nav-chip" style="border-color:${col};" onclick="selectRoadmapNode('${n.id}')">${n.code} ${n.title.split(':')[0].slice(0, 26)}</span>`;
          }).join('');

        const lectureLinks = (d.lecturePaths || []).map(p =>
          `<a class="quick-link-pill pill-slides" href="${p}" target="_blank" title="Open HTML Lecture (opening a lecture does NOT mark a topic as mastered)">[Lecture: ${p.split('/').pop().replace('.html', '')}]</a>`
        ).join('');
        const theoryLinks = (d.theoryPaths || []).slice(0, 3).map(p =>
          `<a class="quick-link-pill" href="${p}" target="_blank">[Theory: ${p.split('/').slice(-2).join('/')}]</a>`
        ).join('');
        const exLinks = (d.exerciseAssignments || []).slice(0, 2).map(ea => {
          const parts = [`<a class="quick-link-pill" href="${ea.problemsPath}" target="_blank">[${ea.nodeCode} Problems]</a>`];
          if (ea.hintsPath) parts.push(`<a class="quick-link-pill" href="${ea.hintsPath}" target="_blank">[Hints]</a>`);
          if (ea.solutionsPath) parts.push(`<a class="quick-link-pill" href="${ea.solutionsPath}" target="_blank">[Solutions]</a>`);
          return parts.join('');
        }).join('');
        const pyLinks = (d.implementationTask?.pythonPaths || []).slice(0, 2).map(p =>
          `<a class="quick-link-pill" href="${p}" target="_blank">[Py: ${p.split('/').pop()}]</a>`
        ).join('');
        const litSummary = (d.literatureRefs || []).slice(0, 2).map(r =>
          `${r.title} (${r.year || 'n.d.'}, ${r.priority})`
        ).join('; ');

        return `
          <article class="tm-day-card ${typeCls} ${isComplete ? 'day-complete' : ''}" data-roadmap-day="${d.day}">
            <div class="node-top">
              <span class="node-code">Week ${d.week} &middot; Day ${d.day} (${hs.total.toFixed(1)}h)</span>
              <span class="tm-tier-badge tm-tier-${d.tier}">${d.tier}</span>
            </div>
            <div class="mj-card-title">${d.title}</div>
            <div style="font-family:var(--font-mono);font-size:0.7rem;color:var(--text-muted);">
              Read ${hs.reading}h &middot; Slides ${hs.lecture}h &middot; Ex ${hs.exercises}h &middot; Py ${hs.implementation}h &middot; Rev ${hs.review}h &middot; Gate ${hs.assessment}h &middot; Buf ${hs.buffer}h
            </div>
            <div class="chip-list">${chipsHtml}</div>
            <div class="card-quick-links">${lectureLinks}${theoryLinks}${exLinks}${pyLinks}</div>
            <div class="tm-day-meta-list">
              <div><strong>Depth Target:</strong> ${d.depthTarget}</div>
              <div><strong>Exercises:</strong> ${d.exerciseSelection}</div>
              <div><strong>Proof / Derivation:</strong> ${d.proofOrDerivation}</div>
              <div><strong>Run Python:</strong> <code class="tm-cmd-code">${d.implementationTask?.command || ''}</code></div>
              <div><strong>Literature:</strong> ${litSummary}</div>
              <div><strong>Deliverable:</strong> ${d.expectedDeliverable}</div>
              <div><strong>Mastery Gate:</strong> ${d.masteryCriteria}</div>
              <div><strong>If Gate Fails:</strong> ${d.remediationIfFailed}</div>
            </div>
            <div class="tm-check-row">
              <label><input type="checkbox" data-day-check="studied" ${chk.studied ? 'checked' : ''} onchange="toggleRoadmapDayCheck(${d.day}, 'studied', this.checked)" /> Material Studied</label>
              <label><input type="checkbox" data-day-check="exercises" ${chk.exercises ? 'checked' : ''} onchange="toggleRoadmapDayCheck(${d.day}, 'exercises', this.checked)" /> Exercises Solved</label>
              <label><input type="checkbox" data-day-check="implemented" ${chk.implemented ? 'checked' : ''} onchange="toggleRoadmapDayCheck(${d.day}, 'implemented', this.checked)" /> Python Run</label>
              <label><input type="checkbox" data-day-check="assessed" ${chk.assessed ? 'checked' : ''} onchange="toggleRoadmapDayCheck(${d.day}, 'assessed', this.checked)" /> Gate Passed</label>
            </div>
          </article>
        `;
      }).join('');

      if (capstoneEl) {
        const dims = (rm.finalAssessment?.dimensions || []).map(dim =>
          `<li><strong>${dim.name} (${dim.weightPct}%):</strong> ${dim.evaluation}</li>`
        ).join('');
        const cont = (rm.postTwoMonthContinuation || []).map(c =>
          `<div style="margin-bottom:0.45rem;"><strong>${c.phase} (${c.estimatedHours}):</strong><ul style="margin:0.2rem 0 0 1.1rem;font-size:0.78rem;color:var(--text-secondary);">${c.actions.map(a => `<li>${a}</li>`).join('')}</ul></div>`
        ).join('');
        capstoneEl.innerHTML = `
          <div class="mj-card">
            <div class="node-top">
              <span class="node-code">Day 56 Capstone Rubric</span>
              <span class="mj-audit-badge">Pass &ge; ${rm.finalAssessment?.passingThresholdPct || 75}%</span>
            </div>
            <div class="mj-card-title">End-of-Program 9-Dimension Final Assessment</div>
            <ul style="margin:0.2rem 0 0 1.1rem;font-size:0.78rem;color:var(--text-secondary);line-height:1.45;">${dims}</ul>
          </div>
          <div class="mj-card">
            <div class="node-top">
              <span class="node-code">Weeks 9&ndash;24 Continuation</span>
              <span class="mj-audit-badge">Honest Post-8-Week Depth</span>
            </div>
            <div class="mj-card-title">Post-Two-Month Deepening &amp; Research Continuation Plan</div>
            ${cont}
          </div>
        `;
      }
    }

    function renderMasterJourneySummary() {
      const store = loadJourneyStore();
      const map = store.nodeStates || {};
      const dayChecks = store.roadmapDayChecks || {};
      const nodes = STUDY_PATH_DATA.nodes;
      const totalUnique = nodes.length;
      const counts = {
        'not-started': 0, 'in-progress': 0, 'studied': 0,
        'practiced': 0, 'assessed': 0, 'mastered': 0, 'needs-review': 0
      };
      let weightedSum = 0;

      nodes.forEach(n => {
        const st = getNodeProgressStateFromMap(n.id, map);
        counts[st] += 1;
        weightedSum += PROGRESS_STATE_META[st].weight;
      });

      // 5 Separated Honest Progress Meters
      const exposedNodes = counts['studied'] + counts['practiced'] + counts['assessed'] + counts['mastered'];
      const masteredNodes = counts['mastered'];
      const rmDays = (typeof TWO_MONTH_ROADMAP_DATA === 'object' && TWO_MONTH_ROADMAP_DATA?.days) ? TWO_MONTH_ROADMAP_DATA.days : [];
      const totalDays = rmDays.length || 56;
      const exDaysDone = Object.values(dayChecks).filter(c => c && c.exercises).length;
      const implDaysDone = Object.values(dayChecks).filter(c => c && c.implemented).length;
      const assessDaysDone = Object.values(dayChecks).filter(c => c && c.assessed).length;
      const assessedNodes = counts['assessed'] + counts['mastered'];

      const metersEl = document.getElementById('tm-honest-meters');
      if (metersEl) {
        const meters = [
          { label: 'Curriculum Exposure', val: `${exposedNodes} / ${totalUnique}`, pct: (100 * exposedNodes / Math.max(1, totalUnique)).toFixed(1), sub: 'Nodes Studied or higher' },
          { label: 'Exercises Completed', val: `${exDaysDone} / ${totalDays} days`, pct: (100 * exDaysDone / totalDays).toFixed(1), sub: `${counts['practiced'] + assessedNodes} practiced+ nodes` },
          { label: 'Assessments Passed', val: `${assessDaysDone} / ${totalDays} gates`, pct: (100 * assessDaysDone / totalDays).toFixed(1), sub: `${assessedNodes} assessed/mastered nodes` },
          { label: 'Practical Implementations', val: `${implDaysDone} / ${totalDays} days`, pct: (100 * implDaysDone / totalDays).toFixed(1), sub: 'Python runs & Capstones 01–03' },
          { label: 'Demonstrated Mastery', val: `${masteredNodes} / ${totalUnique}`, pct: (100 * masteredNodes / Math.max(1, totalUnique)).toFixed(1), sub: 'Explicitly mastered (never auto-set)' }
        ];
        metersEl.innerHTML = meters.map(m => `
          <div class="tm-meter-card">
            <div class="tm-meter-label">${m.label}</div>
            <div class="tm-meter-val">${m.val} <span style="font-size:0.74rem;color:var(--accent-primary);">(${m.pct}%)</span></div>
            <div class="mj-stage-mini-bar"><div class="mj-stage-mini-fill" style="width:${m.pct}%;"></div></div>
            <div class="tm-meter-sub">${m.sub}</div>
          </div>
        `).join('');
      }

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
      const hubsCount = nodes.filter(n => n.stage === '03-beyond-tda' && n.subBranches).length;
      const subsCount = nodes.filter(n => n.stage === '03-beyond-tda' && n.parentBranchId).length;
      const monosCount = nodes.filter(n => n.isMonograph).length;
      const groups = [
        { label: '00 Roots', list: nodes.filter(n => n.stage === '00-prerequisites') },
        { label: '01 Core TDA', list: nodes.filter(n => n.stage === '01-core-tda') },
        { label: '02 Adv TDA', list: nodes.filter(n => n.stage === '02-advanced-tda') },
        { label: `03 Hubs (${hubsCount})`, list: nodes.filter(n => n.stage === '03-beyond-tda' && n.subBranches) },
        { label: `03 Subs (${subsCount})`, list: nodes.filter(n => n.stage === '03-beyond-tda' && n.parentBranchId) },
        { label: `03 Monos (${monosCount})`, list: nodes.filter(n => n.isMonograph) },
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

    function buildExportPayload() {
      const store = loadJourneyStore();
      return {
        schemaVersion: '4.0.0',
        exportedAt: new Date().toISOString(),
        totalUniqueCurriculumNodes: STUDY_PATH_DATA.nodes.length,
        nodeStates: store.nodeStates,
        practiceChecks: store.practiceChecks,
        roadmapDayChecks: store.roadmapDayChecks,
        selectedScenario: store.selectedScenario,
        catchUpFilter: store.catchUpFilter,
        selectedWeek: store.selectedWeek
      };
    }

    function exportMasterJourneyProgress() {
      const payload = buildExportPayload();
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'tda-master-journey-progress.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 500);
      showJourneyToast('Exported Master Study Journey & Two-Month Roadmap progress JSON backup.');
    }

    function applyImportedJourneyPayload(parsed) {
      const rawStates = parsed.nodeStates || parsed;
      const validIds = new Set(STUDY_PATH_DATA.nodes.map(n => n.id));
      const sanitizedNodes = {};
      let importedCount = 0;
      Object.entries(rawStates || {}).forEach(([k, v]) => {
        const norm = normalizeProgressState(v);
        if (validIds.has(k) && norm !== 'not-started') {
          sanitizedNodes[k] = norm;
          importedCount += 1;
        }
      });
      const sanitizedDays = {};
      if (parsed.roadmapDayChecks && typeof parsed.roadmapDayChecks === 'object') {
        Object.entries(parsed.roadmapDayChecks).forEach(([dk, dv]) => {
          const dn = parseInt(dk, 10);
          if (dn >= 1 && dn <= 56 && dv && typeof dv === 'object') {
            sanitizedDays[String(dn)] = {
              studied: Boolean(dv.studied),
              exercises: Boolean(dv.exercises),
              implemented: Boolean(dv.implemented),
              assessed: Boolean(dv.assessed)
            };
          }
        });
      }
      const sanitizedPractice = (parsed.practiceChecks && typeof parsed.practiceChecks === 'object') ? parsed.practiceChecks : {};
      saveJourneyStore({
        nodeStates: sanitizedNodes,
        practiceChecks: sanitizedPractice,
        roadmapDayChecks: sanitizedDays,
        selectedScenario: ['3h', '4h', '5h', '6h'].includes(parsed.selectedScenario) ? parsed.selectedScenario : '4h',
        catchUpFilter: ['all', 'core-recommended', 'mandatory-core'].includes(parsed.catchUpFilter) ? parsed.catchUpFilter : 'all',
        selectedWeek: parsed.selectedWeek === 'all' || (Number.isInteger(parsed.selectedWeek) && parsed.selectedWeek >= 1 && parsed.selectedWeek <= 8) ? parsed.selectedWeek : 1
      });
      renderRoadmap();
      return importedCount;
    }

    function importMasterJourneyProgress(event) {
      const file = event.target?.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const parsed = JSON.parse(String(reader.result || '{}'));
          const importedCount = applyImportedJourneyPayload(parsed);
          showJourneyToast(`Imported ${importedCount} valid node states and roadmap progress from JSON.`);
        } catch (err) {
          showJourneyToast('Invalid JSON backup file — no changes made.');
        } finally {
          event.target.value = '';
        }
      };
      reader.readAsText(file);
    }

    function resetMasterJourneyProgress() {
      saveJourneyStore({
        nodeStates: {},
        practiceChecks: {},
        roadmapDayChecks: {},
        selectedScenario: '4h',
        catchUpFilter: 'all',
        selectedWeek: 1
      });
      renderRoadmap();
      showJourneyToast('Reset Master Study Journey & Two-Month Roadmap progress to initial state.');
    }

    function renderRoadmap() {
      const track = document.getElementById('roadmap-track-select')?.value || 'all';
      const stageFilter = document.getElementById('roadmap-stage-select')?.value || 'all';
      const stateFilter = document.getElementById('roadmap-state-select')?.value || 'all';
      const query = (document.getElementById('roadmap-search-input')?.value || '').trim().toLowerCase();

      const map = loadJourneyProgressMap();
      const mj = STUDY_PATH_DATA.masterJourney || {};

      renderMasterJourneySummary();
      renderTwoMonthRoadmap();
      renderTrunkAndDivergence(mj, map);
      renderParallelTracks(mj, map);
      renderMilestonesAndCheckpoints(mj, map);
      renderDoctoralPathway(mj, map);

      const stages = [
        { key: '00-prerequisites', title: 'Layer 0: Axiomatic Foundations', subtitle: 'Discrete Math, Proof Invariants & Graphs' },
        { key: '01-core-tda', title: 'Layer 1: Classical Paradigms (Core TDA)', subtitle: 'The 9 Classical Algorithmic Pillars' },
        { key: '02-advanced-tda', title: 'Layer 2: Advanced TDA & Hierarchies', subtitle: 'Graduate Extensions & Polyhedral Bounds' },
        { key: '03-beyond-tda', title: 'Layer 3: Multiverse (27 Branches + 9 Monographs)', subtitle: '118 Disciplinary Modules & Sub-Branches' },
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

      const store = loadJourneyStore();
      const practiceChecks = store.practiceChecks || {};
      const checklistHtml = (node.practiceBeforeAdvancing || []).map((item, idx) => {
        const storageKey = `tda-check-${node.id}-${idx}`;
        const unifiedKey = `${node.id}::${idx}`;
        let checked = Boolean(practiceChecks[unifiedKey]);
        if (!checked) {
          try { checked = localStorage.getItem(storageKey) === '1'; } catch (e) {}
        }
        return `
          <li>
            <input type="checkbox" id="${storageKey}" ${checked ? 'checked' : ''}
              onchange="togglePracticeCheck('${node.id}', ${idx}, this.checked)" />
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

      const levelBadge = node.learningLevel || `Level ${node.levelNumeric ?? node.layer ?? 3}`;

      panel.innerHTML = `
        <div class="milestone-header">
          <span class="year-badge">${node.code} &middot; ${node.stageLabel}</span>
          <span class="tag-chip">Step #${node.recommendedOrder} / ${STUDY_PATH_DATA.nodes.length}</span>
        </div>
        <h2 style="font-size:1.15rem;margin:0.35rem 0;">${node.title}</h2>

        <div style="background:var(--bg-secondary);border:1px solid var(--border-color);border-radius:8px;padding:0.75rem;margin:0.5rem 0;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap;margin-bottom:0.35rem;">
            <strong style="color:var(--accent-primary);font-size:0.84rem;">Personal Mastery Status (${readyNow ? 'Prerequisites Satisfied' : 'Prerequisites Pending'})</strong>
            <span class="tag-chip" style="color:var(--accent-amber);border-color:rgba(245,158,11,0.45);">${levelBadge}</span>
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
            ${nextNode ? `<button type="button" class="nav-pill" style="padding:0.18rem 0.55rem;font-size:0.76rem;" onclick="selectRoadmapNode('${nextNode.id}')">${nextNode.code} &mdash; ${nextNode.title}</button>` : 'Frontier Research Exploration'}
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
