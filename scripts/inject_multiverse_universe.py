#!/usr/bin/env python3
"""
scripts/inject_multiverse_universe.py
Transforms index.html by injecting the flagship Interactive Multiverse Universe
("El Mundo de la Teoría Algorítmica") modeled after the Loki/Avengers Sacred Timeline
and diverging Nexus Branches across 8 fundamental scientific disciplines.
"""

import json
import re
import sys

def build_multiverse_css():
    return """
    /* ==========================================================================
       MULTIVERSE ALGORITHMIC UNIVERSE (AVENGERS / LOKI NEXUS STYLING)
       ========================================================================== */
    :root {
      --branch-econ: #f59e0b;
      --branch-econ-glow: rgba(245, 158, 11, 0.45);
      --branch-bio: #10b981;
      --branch-bio-glow: rgba(16, 185, 129, 0.45);
      --branch-quantum: #a855f7;
      --branch-quantum-glow: rgba(168, 85, 247, 0.5);
      --branch-cogsci: #f43f5e;
      --branch-cogsci-glow: rgba(244, 63, 94, 0.45);
      --branch-algebra: #6366f1;
      --branch-algebra-glow: rgba(99, 102, 241, 0.5);
      --branch-info: #14b8a6;
      --branch-info-glow: rgba(20, 184, 166, 0.45);
      --branch-distrib: #f97316;
      --branch-distrib-glow: rgba(249, 115, 22, 0.5);
      --branch-geom: #84cc16;
      --branch-geom-glow: rgba(132, 204, 22, 0.45);
      --trunk-gold: #fbbf24;
      --trunk-glow: rgba(251, 191, 36, 0.55);
    }

    .multiverse-hero {
      background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 27, 75, 0.85));
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.25rem 1.6rem;
      margin-bottom: 1.25rem;
      position: relative;
      overflow: hidden;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
    }

    .multiverse-hero::before {
      content: "";
      position: absolute;
      top: -50%;
      left: -20%;
      width: 140%;
      height: 200%;
      background: radial-gradient(circle at 50% 50%, rgba(99, 102, 241, 0.12), transparent 60%);
      pointer-events: none;
    }

    .multiverse-hero h2 {
      font-size: 1.35rem;
      font-weight: 800;
      color: #fff;
      margin-bottom: 0.35rem;
      display: flex;
      align-items: center;
      gap: 0.65rem;
      letter-spacing: -0.01em;
    }

    .multiverse-hero p {
      font-size: 0.86rem;
      color: var(--text-secondary);
      line-height: 1.55;
      max-width: 1200px;
    }

    .multiverse-toolbar {
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      justify-content: space-between;
      margin-top: 1rem;
      padding-top: 0.85rem;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }

    .branch-btn-group {
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
    }

    .branch-btn {
      padding: 0.35rem 0.75rem;
      border-radius: 7px;
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
      background: rgba(15, 23, 42, 0.8);
      border: 1.5px solid var(--border-color);
      color: var(--text-secondary);
      transition: all 0.18s ease;
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }

    .branch-btn:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
    }

    .branch-btn.active {
      color: #fff;
      box-shadow: 0 0 16px currentColor;
    }

    .branch-btn[data-branch="all"].active { border-color: #fff; color: #fff; background: rgba(255, 255, 255, 0.15); }
    .branch-btn[data-branch="econ"] { border-color: var(--branch-econ); }
    .branch-btn[data-branch="econ"].active { background: var(--branch-econ); color: #000; font-weight: 700; }
    .branch-btn[data-branch="bio"] { border-color: var(--branch-bio); }
    .branch-btn[data-branch="bio"].active { background: var(--branch-bio); color: #000; font-weight: 700; }
    .branch-btn[data-branch="quantum"] { border-color: var(--branch-quantum); }
    .branch-btn[data-branch="quantum"].active { background: var(--branch-quantum); color: #fff; }
    .branch-btn[data-branch="cogsci"] { border-color: var(--branch-cogsci); }
    .branch-btn[data-branch="cogsci"].active { background: var(--branch-cogsci); color: #fff; }
    .branch-btn[data-branch="algebra"] { border-color: var(--branch-algebra); }
    .branch-btn[data-branch="algebra"].active { background: var(--branch-algebra); color: #fff; }
    .branch-btn[data-branch="info"] { border-color: var(--branch-info); }
    .branch-btn[data-branch="info"].active { background: var(--branch-info); color: #000; font-weight: 700; }
    .branch-btn[data-branch="distrib"] { border-color: var(--branch-distrib); }
    .branch-btn[data-branch="distrib"].active { background: var(--branch-distrib); color: #000; font-weight: 700; }
    .branch-btn[data-branch="geom"] { border-color: var(--branch-geom); }
    .branch-btn[data-branch="geom"].active { background: var(--branch-geom); color: #000; font-weight: 700; }

    /* SVG Multiverse Canvas Container */
    .multiverse-canvas-wrap {
      background: radial-gradient(ellipse at 50% 50%, #0c1222 0%, #060913 100%);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      overflow: hidden;
      position: relative;
      margin-bottom: 1.5rem;
      box-shadow: 0 16px 48px rgba(0, 0, 0, 0.6);
    }

    .multiverse-svg-header {
      position: absolute;
      top: 1rem;
      left: 1.25rem;
      z-index: 10;
      pointer-events: none;
    }

    .multiverse-svg-header h3 {
      font-size: 0.95rem;
      font-weight: 700;
      color: #cbd5e1;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }

    .multiverse-svg-header span {
      font-size: 0.76rem;
      color: var(--text-muted);
    }

    .multiverse-svg {
      width: 100%;
      height: auto;
      min-height: 580px;
      display: block;
      user-select: none;
    }

    /* SVG elements animation and glow */
    .nexus-branch-path {
      fill: none;
      stroke-width: 3.5px;
      stroke-linecap: round;
      transition: all 0.28s ease;
      cursor: pointer;
    }

    .nexus-branch-path:hover {
      stroke-width: 6px;
      filter: drop-shadow(0 0 12px currentColor);
    }

    .nexus-branch-path.dimmed {
      opacity: 0.14;
      stroke-width: 1.5px;
    }

    .nexus-branch-path.highlighted {
      stroke-width: 5.5px;
      filter: drop-shadow(0 0 14px currentColor);
    }

    .trunk-line {
      stroke: #fbbf24;
      stroke-width: 6px;
      fill: none;
      filter: drop-shadow(0 0 10px rgba(251, 191, 36, 0.6));
    }

    .trunk-node-circle {
      fill: #0f172a;
      stroke: #fbbf24;
      stroke-width: 3.5px;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .trunk-node-circle:hover, .trunk-node-circle.active {
      fill: #fbbf24;
      stroke: #fff;
      r: 12px;
      filter: drop-shadow(0 0 16px rgba(251, 191, 36, 0.9));
    }

    .branch-node-circle {
      cursor: pointer;
      transition: all 0.2s ease;
      stroke-width: 2.8px;
    }

    .branch-node-circle:hover, .branch-node-circle.active {
      r: 10px;
      filter: drop-shadow(0 0 16px currentColor);
    }

    .node-text-label {
      font-family: var(--font-sans);
      font-size: 11px;
      font-weight: 600;
      fill: #f1f5f9;
      pointer-events: none;
      transition: all 0.2s ease;
    }

    .node-sub-label {
      font-family: var(--font-mono);
      font-size: 9px;
      fill: #94a3b8;
      pointer-events: none;
    }

    /* Multiverse Dossier Section */
    .multiverse-layout {
      display: grid;
      grid-template-columns: 1fr 480px;
      gap: 1.5rem;
      align-items: start;
    }

    @media (max-width: 1200px) {
      .multiverse-layout {
        grid-template-columns: 1fr;
      }
    }

    .multiverse-dossier-card {
      background: var(--bg-card);
      border: 1.5px solid var(--border-color);
      border-radius: 12px;
      padding: 1.4rem;
      box-shadow: var(--shadow-lg);
      position: sticky;
      top: 5rem;
    }

    .dossier-kicker {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.6rem;
      flex-wrap: wrap;
      gap: 0.5rem;
    }

    .dossier-branch-badge {
      font-size: 0.74rem;
      font-weight: 700;
      padding: 0.2rem 0.65rem;
      border-radius: 6px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .dossier-distance-badge {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      background: var(--bg-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
    }

    .dossier-title {
      font-size: 1.25rem;
      font-weight: 800;
      color: var(--text-primary);
      line-height: 1.35;
      margin-bottom: 0.5rem;
    }

    .dossier-authors {
      font-size: 0.82rem;
      color: var(--accent-primary);
      font-weight: 600;
      margin-bottom: 1rem;
    }

    .dossier-section {
      margin-top: 1rem;
      padding-top: 0.85rem;
      border-top: 1px solid var(--border-color);
    }

    .dossier-section h4 {
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
      margin-bottom: 0.4rem;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }

    .dossier-section p, .dossier-section div {
      font-size: 0.85rem;
      color: var(--text-secondary);
      line-height: 1.55;
    }

    .rarity-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.25rem 0.65rem;
      border-radius: 6px;
      background: rgba(244, 63, 94, 0.15);
      border: 1px solid rgba(244, 63, 94, 0.4);
      color: #fb7185;
      font-size: 0.78rem;
      font-weight: 700;
      margin-top: 0.25rem;
    }

    .proven-box {
      background: rgba(16, 185, 129, 0.08);
      border-left: 3px solid #10b981;
      padding: 0.65rem 0.85rem;
      border-radius: 0 6px 6px 0;
      margin-bottom: 0.5rem;
      font-size: 0.82rem;
      color: #d1fae5;
    }

    .open-box {
      background: rgba(245, 158, 11, 0.08);
      border-left: 3px solid #f59e0b;
      padding: 0.65rem 0.85rem;
      border-radius: 0 6px 6px 0;
      font-size: 0.82rem;
      color: #fef3c7;
    }

    .book-item {
      display: flex;
      gap: 0.5rem;
      margin-bottom: 0.45rem;
      font-size: 0.82rem;
      align-items: flex-start;
    }

    .book-tier {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      font-weight: 700;
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      white-space: nowrap;
    }

    .tier-bible { background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.4); }
    .tier-monograph { background: rgba(99, 102, 241, 0.2); color: #a5b4fc; border: 1px solid rgba(99, 102, 241, 0.4); }
    .tier-reference { background: rgba(16, 185, 129, 0.2); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.4); }
    """

def main():
    path = "index.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Insert CSS
    css = build_multiverse_css()
    if "MULTIVERSE ALGORITHMIC UNIVERSE" not in html:
        html = html.replace("</style>", css + "\n  </style>")

    # 2. Add header tab button
    old_switcher = """    <div class="view-switcher" role="tablist" aria-label="Primary Dashboard Experiences">
      <button id="tab-roadmap" class="view-btn active" onclick="switchView('roadmap')" role="tab" aria-selected="true">
        <span>🗺️ View B: Interactive Study Roadmap</span>
      </button>
      <button id="tab-timeline" class="view-btn" onclick="switchView('timeline')" role="tab" aria-selected="false">
        <span>⏳ View A: The Algorithmic Timeline (300 BCE–2026)</span>
      </button>
    </div>"""

    new_switcher = """    <div class="view-switcher" role="tablist" aria-label="Primary Dashboard Experiences">
      <button id="tab-multiverse" class="view-btn active" onclick="switchView('multiverse')" role="tab" aria-selected="true">
        <span>🌌 Multiverse Universe (The Loki / Avengers Timeline)</span>
      </button>
      <button id="tab-roadmap" class="view-btn" onclick="switchView('roadmap')" role="tab" aria-selected="false">
        <span>🗺️ View B: Study Roadmap</span>
      </button>
      <button id="tab-timeline" class="view-btn" onclick="switchView('timeline')" role="tab" aria-selected="false">
        <span>⏳ View A: Historical Timeline</span>
      </button>
    </div>"""

    if "tab-multiverse" not in html:
        html = html.replace(old_switcher, new_switcher)

    # 3. Add Multiverse View Section to Main
    multiverse_section_html = """
    <!-- ==================== VIEW M: THE MULTIVERSE ALGORITHMIC UNIVERSE ==================== -->
    <section id="view-multiverse" class="view-section active" aria-label="View M: The Multiverse Universe">
      <div class="multiverse-hero">
        <h2>🌌 The Multiverse of Algorithmic Theory: The Sacred Timeline &amp; 8 Nexus Branches</h2>
        <p>
          Classical Theory of Algorithms is the golden <strong>Sacred Timeline</strong> (Divide &amp; Conquer → Greedy → DP → LP → Flows → Reductions → Approx → Randomized).
          At critical mathematical junction points, reality fractures into <strong>8 vibrant disciplinary universes</strong>.
          Click any golden junction node on the Sacred Trunk to see which nexus branches erupt from it, or select any branch node to inspect its formal mechanics, real-world industry application, rarity index, landmark papers with DOIs, and the boundary between solid proven theorems and open frontiers.
        </p>

        <div class="multiverse-toolbar">
          <div class="branch-btn-group" id="multiverse-branch-filters">
            <button class="branch-btn active" data-branch="all" onclick="filterMultiverseBranch('all')">🌟 All 8 Nexus Disciplines</button>
            <button class="branch-btn" data-branch="econ" onclick="filterMultiverseBranch('econ')">🪙 Economics &amp; Game Theory</button>
            <button class="branch-btn" data-branch="bio" onclick="filterMultiverseBranch('bio')">🧬 Biology &amp; Evolutionary</button>
            <button class="branch-btn" data-branch="quantum" onclick="filterMultiverseBranch('quantum')">⚛️ Physics &amp; Quantum</button>
            <button class="branch-btn" data-branch="cogsci" onclick="filterMultiverseBranch('cogsci')">🧠 Cognitive Science &amp; RL</button>
            <button class="branch-btn" data-branch="algebra" onclick="filterMultiverseBranch('algebra')">📐 Algebra &amp; Lattice Crypto</button>
            <button class="branch-btn" data-branch="info" onclick="filterMultiverseBranch('info')">📡 Information Theory</button>
            <button class="branch-btn" data-branch="distrib" onclick="filterMultiverseBranch('distrib')">🌐 Distributed Consensus</button>
            <button class="branch-btn" data-branch="geom" onclick="filterMultiverseBranch('geom')">🌐 Geometry &amp; TDA</button>
          </div>
          <div style="display:flex;gap:0.5rem;align-items:center;">
            <input type="text" id="multiverse-search" class="filter-input" placeholder="Search algorithm, author, DOI, application..." oninput="handleMultiverseSearch()" style="min-width:240px;" />
            <button class="nav-pill" onclick="resetMultiverseHighlight()">↺ Reset View</button>
          </div>
        </div>
      </div>

      <div class="multiverse-layout">
        <div>
          <div class="multiverse-canvas-wrap">
            <div class="multiverse-svg-header">
              <h3>Interactive Algorithmic Multiverse (Click Any Node)</h3>
              <span>Center Golden Trunk: Core TDA Spine · Up/Down Radiations: Specialized Nexus Branches</span>
            </div>
            <svg id="multiverse-svg" class="multiverse-svg" viewBox="0 0 1600 860" preserveAspectRatio="xMidYMid meet">
              <defs>
                <filter id="glow-gold" x="-30%" y="-30%" width="160%" height="160%">
                  <feGaussianBlur stdDeviation="6" result="blur" />
                  <feMerge>
                    <feMergeNode in="blur" />
                    <feMergeNode in="SourceGraphic" />
                  </feMerge>
                </filter>
                <filter id="glow-branch" x="-30%" y="-30%" width="160%" height="160%">
                  <feGaussianBlur stdDeviation="5" result="blur" />
                  <feMerge>
                    <feMergeNode in="blur" />
                    <feMergeNode in="SourceGraphic" />
                  </feMerge>
                </filter>
              </defs>
              <!-- Dynamic conduits rendered by JS -->
              <g id="svg-grid-backdrop"></g>
              <g id="svg-branch-paths"></g>
              <g id="svg-trunk-path"></g>
              <g id="svg-nodes"></g>
            </svg>
          </div>

          <div class="epistemic-banner">
            <div>
              <strong>Deep Theoretical Monographs Available:</strong> Full graduate monographs with complete proofs, exercises, and literature reviews are stored in <a href="03-beyond-tda/branches/"><code>03-beyond-tda/branches/</code></a> and <a href="03-beyond-tda/multiverse-algorithmic-branches.md"><code>03-beyond-tda/multiverse-algorithmic-branches.md</code></a>.
            </div>
          </div>
        </div>

        <aside id="multiverse-dossier" class="multiverse-dossier-card" aria-live="polite">
          <!-- Rendered dynamically by JS -->
        </aside>
      </div>
    </section>
"""

    if 'id="view-multiverse"' not in html:
        # replace view-roadmap active class with regular view-section
        html = html.replace('<section id="view-roadmap" class="view-section active"', '<section id="view-roadmap" class="view-section"')
        html = html.replace('<!-- ==================== VIEW B: THE STUDY ROADMAP ==================== -->', multiverse_section_html + '\n    <!-- ==================== VIEW B: THE STUDY ROADMAP ==================== -->')

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("index.html base markup updated successfully.")

if __name__ == "__main__":
    main()
