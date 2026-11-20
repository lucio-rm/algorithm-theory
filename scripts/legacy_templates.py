"""
legacy_templates.py
Intact legacy Roadmap (View B) and Timeline (View A) templates
extracted from git commit 8602241~1:index.html.
Eliminates circular runtime self-scraping of index.html.
"""

LEGACY_CSS = r"""
    /* ==========================================================================
       VIEW B: ROADMAP DAG & SWIMLANES
       ========================================================================== */
    .roadmap-canvas-wrapper {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.25rem;
      overflow-x: auto;
      width: 100%;
      position: relative;
    }

    .dag-legend {
      display: flex;
      flex-wrap: wrap;
      gap: 1.25rem;
      margin-bottom: 1rem;
      padding-bottom: 0.85rem;
      border-bottom: 1px solid var(--border-color);
      font-size: 0.82rem;
      color: var(--text-secondary);
    }
    .legend-item {
      display: flex;
      align-items: center;
      gap: 0.45rem;
    }
    .legend-dot {
      width: 12px;
      height: 12px;
      border-radius: 3px;
    }

    .stage-grid {
      display: grid;
      grid-template-columns: repeat(5, minmax(320px, 1fr));
      gap: 1.4rem;
      position: relative;
      min-width: 1680px;
      transition: all 0.25s ease;
    }

    .stage-grid.single-stage {
      display: block;
      min-width: 0;
      width: 100%;
    }

    .stage-grid.single-stage .stage-column {
      width: 100%;
      background: var(--bg-card);
      border: 1.5px solid var(--border-color);
      border-radius: 18px;
      padding: 1.8rem 2.2rem;
    }

    .stage-grid.single-stage .stage-column-body {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(420px, 1fr));
      gap: 1.75rem;
      margin-top: 1.5rem;
    }

    .stage-column-body {
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }

    .card-quick-links {
      display: flex;
      flex-wrap: wrap;
      gap: 0.45rem;
      margin-top: 0.85rem;
      padding-top: 0.75rem;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }

    .quick-link-pill {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      font-weight: 700;
      padding: 0.28rem 0.65rem;
      border-radius: 6px;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      text-decoration: none;
      transition: all 0.15s ease;
    }

    .quick-link-pill:hover {
      border-color: var(--accent-primary);
      color: var(--accent-primary);
      text-decoration: none;
      transform: translateY(-1px);
    }

    .quick-link-pill.pill-slides {
      border-color: rgba(168, 85, 247, 0.4);
      color: var(--accent-purple);
      background: rgba(168, 85, 247, 0.1);
    }

    .quick-link-pill.pill-slides:hover {
      border-color: var(--accent-purple);
      background: var(--accent-purple);
      color: #fff;
    }

    .stage-column {
      background: rgba(15, 23, 42, 0.75);
      border: 1.5px solid var(--border-color);
      border-radius: 14px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      gap: 1rem;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
    }

    .stage-col-header {
      padding-bottom: 0.85rem;
      border-bottom: 2px solid var(--border-color);
      margin-bottom: 0.45rem;
    }
    .stage-col-header h3 {
      font-size: 1.05rem;
      font-weight: 800;
    }
    .stage-col-header span {
      font-size: 0.82rem;
      color: var(--text-muted);
    }

    .roadmap-node {
      background: var(--bg-card);
      border: 1.5px solid var(--border-color);
      border-radius: 10px;
      padding: 0.95rem 1.1rem;
      cursor: pointer;
      transition: all 0.16s ease;
      position: relative;
    }
    .roadmap-node:hover {
      border-color: var(--accent-primary);
      transform: translateY(-2px);
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.4);
    }
    .roadmap-node.selected {
      border-color: var(--accent-primary);
      background: rgba(56, 189, 248, 0.14);
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.4), 0 8px 24px rgba(0, 0, 0, 0.5);
    }
    .roadmap-node.prereq-highlight {
      border-color: var(--accent-amber);
      background: rgba(251, 191, 36, 0.14);
    }
    .roadmap-node.unlock-highlight {
      border-color: var(--accent-emerald);
      background: rgba(52, 211, 153, 0.14);
    }
    .roadmap-node.dimmed {
      opacity: 0.25;
    }

    .node-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.35rem;
    }
    .node-code {
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 800;
      color: var(--accent-primary);
    }
    .node-order {
      font-size: 0.74rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
    }
    .node-title {
      font-size: 0.94rem;
      font-weight: 700;
      line-height: 1.4;
      color: var(--text-primary);
    }

    .pill-list {
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
      margin-top: 0.35rem;
    }
    .node-pill {
      font-size: 0.74rem;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      cursor: pointer;
    }
    .node-pill:hover {
      border-color: var(--accent-primary);
      color: var(--accent-primary);
    }

    .checklist-ul {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 0.45rem;
      margin-top: 0.4rem;
    }
    .checklist-ul li {
      display: flex;
      align-items: flex-start;
      gap: 0.5rem;
      font-size: 0.82rem;
      color: var(--text-secondary);
    }
    .checklist-ul input[type="checkbox"] {
      margin-top: 0.24rem;
      accent-color: var(--accent-emerald);
      cursor: pointer;
    }

    .resource-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.5rem;
      margin-top: 0.5rem;
    }
    .resource-link-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 0.52rem 0.65rem;
      border-radius: 7px;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      font-size: 0.8rem;
      font-weight: 600;
      text-align: center;
    }
    .resource-link-btn:hover {
      border-color: var(--accent-primary);
      color: var(--accent-primary);
      text-decoration: none;
    }

    /* ==========================================================================
       VIEW A: PANORAMIC TIMELINE & EPOCH RIBBON
       ========================================================================== */
    .epoch-ribbon {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 0.75rem;
      margin-bottom: 1.5rem;
      width: 100%;
    }
    .epoch-ribbon-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.75rem 0.95rem;
      cursor: pointer;
      transition: all 0.18s ease;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
    }
    .epoch-ribbon-card:hover, .epoch-ribbon-card.active {
      border-color: var(--accent-primary);
      background: var(--bg-elevated);
      transform: translateY(-2px);
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    }
    .epoch-ribbon-card.active {
      border-left: 3px solid var(--accent-primary);
    }
    .epoch-card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.72rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
    }
    .epoch-card-title {
      font-size: 0.84rem;
      font-weight: 700;
      color: var(--text-primary);
      line-height: 1.3;
    }
    .epoch-card-count {
      font-size: 0.72rem;
      color: var(--accent-primary);
      font-weight: 600;
    }

    /* Panoramic Alternating Timeline Stream */
    .timeline-stream-panoramic {
      position: relative;
      width: 100%;
      max-width: 2200px;
      margin: 1.5rem auto;
      padding: 1.5rem 0;
    }
    .timeline-stream-panoramic::before {
      content: '';
      position: absolute;
      top: 0;
      bottom: 0;
      left: 50%;
      width: 4px;
      background: linear-gradient(180deg, var(--accent-primary) 0%, var(--accent-secondary) 50%, var(--accent-emerald) 100%);
      transform: translateX(-50%);
      border-radius: 2px;
      box-shadow: 0 0 14px rgba(56, 189, 248, 0.35);
    }

    .timeline-item-row {
      position: relative;
      width: 100%;
      display: flex;
      margin-bottom: 2.75rem;
    }
    .timeline-item-row.left {
      justify-content: flex-start;
      padding-right: calc(50% + 3.2rem);
    }
    .timeline-item-row.right {
      justify-content: flex-end;
      padding-left: calc(50% + 3.2rem);
    }

    .timeline-spine-node {
      position: absolute;
      left: 50%;
      top: 2rem;
      transform: translate(-50%, -50%);
      width: 20px;
      height: 20px;
      border-radius: 50%;
      background: var(--accent-primary);
      border: 3.5px solid var(--bg-primary);
      box-shadow: 0 0 12px var(--accent-primary);
      z-index: 5;
      transition: all 0.2s ease;
    }
    .timeline-item-row:hover .timeline-spine-node {
      transform: translate(-50%, -50%) scale(1.35);
      background: #fff;
    }
    .timeline-item-row.contemporary .timeline-spine-node {
      background: var(--accent-emerald);
      box-shadow: 0 0 16px var(--accent-emerald);
    }

    .timeline-arm {
      position: absolute;
      top: 2rem;
      height: 2px;
      background: var(--border-color);
      z-index: 3;
    }
    .timeline-item-row.left .timeline-arm {
      right: 50%;
      width: 3.2rem;
    }
    .timeline-item-row.right .timeline-arm {
      left: 50%;
      width: 3.2rem;
    }
    .timeline-item-row:hover .timeline-arm {
      background: var(--accent-primary);
    }

    .timeline-panoramic-card {
      background: linear-gradient(180deg, rgba(20, 30, 51, 0.95) 0%, rgba(14, 22, 38, 0.98) 100%);
      border: 1.5px solid var(--border-color);
      border-radius: 16px;
      padding: 1.6rem 2rem;
      width: 100%;
      box-shadow: var(--shadow-lg);
      transition: all 0.22s ease;
      position: relative;
      cursor: pointer;
    }
    .timeline-panoramic-card:hover {
      border-color: var(--accent-primary);
      transform: translateY(-3px);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4);
    }
    .timeline-panoramic-card.selected {
      border-color: var(--accent-primary);
      box-shadow: 0 0 0 2px var(--accent-primary), 0 12px 32px rgba(0, 0, 0, 0.5);
    }

    .year-badge {
      font-family: var(--font-mono);
      font-size: 0.8rem;
      font-weight: 700;
      padding: 0.18rem 0.55rem;
      border-radius: 5px;
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent-primary);
    }
    .timeline-item-row.contemporary .year-badge {
      background: rgba(52, 211, 153, 0.16);
      color: var(--accent-emerald);
    }

    .tag-row {
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
    }
    .tag-chip {
      font-size: 0.72rem;
      padding: 0.15rem 0.55rem;
      border-radius: 99px;
      background: var(--bg-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
    }

    @media (max-width: 980px) {
      .timeline-stream-panoramic::before {
        left: 24px;
      }
      .timeline-item-row.left, .timeline-item-row.right {
        padding-left: 60px;
        padding-right: 0;
        justify-content: flex-start;
      }
      .timeline-spine-node {
        left: 24px;
      }
      .timeline-arm {
        left: 24px !important;
        right: auto !important;
        width: 36px !important;
      }
    }

"""

LEGACY_HTML = r"""
    <!-- ==================== VIEW C: THE ALGORITHMIC TIMELINE ==================== -->
    <section id="view-timeline" class="view-section" aria-label="View C: The Algorithmic Timeline">
      <div class="epistemic-banner">
        <div>
          <strong>Source-Backed Historical &amp; Contemporary Corpus (c. 300 BCE — November 3, 2026):</strong>
          This timeline curates verifiable landmark discoveries explaining the structural evolution of algorithmic theory from Euclid and Turing to STOC/FOCS 2022–2026.
        </div>
        <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="openDrawer('timeline-inspector')">[¶ Inspector]</button>
      </div>

      <!-- Full-Width Interactive Epoch Navigator Ribbon -->
      <div class="epoch-ribbon" id="timeline-epoch-ribbon">
        <!-- Rendered dynamically by JS -->
      </div>

      <div class="filter-toolbar">
        <div class="filter-group">
          <label for="timeline-era-select">Historical Period / Era</label>
          <select id="timeline-era-select" class="filter-select" onchange="renderTimeline()">
            <option value="all">All Historical &amp; Contemporary Periods</option>
            <option value="Foundations &amp; Computability">Foundations &amp; Computability (300 BCE–1949)</option>
            <option value="Classical Paradigms &amp; Optimization">Classical Paradigms &amp; Optimization (1950–1969)</option>
            <option value="Complexity, NP-Completeness &amp; Randomization">Complexity, NP-Completeness &amp; Randomization (1970–1989)</option>
            <option value="Approximation, Streaming, PCP &amp; Parameterized Era">Approximation, Streaming, PCP &amp; Parameterized Era (1990–2009)</option>
            <option value="Fine-Grained, Spectral &amp; Modern Graph Era">Fine-Grained, Spectral &amp; Modern Graph Era (2010–2020)</option>
            <option value="Contemporary Breakthroughs (2021–2026)">Contemporary Breakthroughs (2021–2026)</option>
          </select>
        </div>
        <div class="filter-group">
          <label for="timeline-horizon-select">Historical vs. Contemporary</label>
          <select id="timeline-horizon-select" class="filter-select" onchange="renderTimeline()">
            <option value="all">All Milestones</option>
            <option value="historical">Classical &amp; Foundational (300 BCE–2020)</option>
            <option value="contemporary">Contemporary Frontier Only (2021–2026)</option>
          </select>
        </div>
        <div class="filter-group">
          <label for="timeline-search-input">Search By Researcher, Theorem, Venue, or Paradigm</label>
          <input id="timeline-search-input" type="text" class="filter-input" placeholder="e.g., Tarjan, Cook, Dantzig, FOCS 2022, STOC 2025, Flow..." oninput="renderTimeline()" />
        </div>
      </div>

      <!-- Alternating Staggered 2-Column Stream -->
      <div id="timeline-list" class="timeline-stream-panoramic"></div>
    </section>
  </main>

  <!-- Slide-Out Drawers -->
  <aside id="multiverse-dossier" class="slide-drawer" aria-live="polite">
    <div class="drawer-header">
      <div class="drawer-header-title">◈ Algorithmic Multiverse Dossier</div>
      <button class="drawer-close-btn" onclick="closeDrawer('multiverse-dossier')">✕ Close</button>
    </div>
    <div class="drawer-body" id="multiverse-dossier-content"></div>
  </aside>

  <aside id="roadmap-inspector" class="slide-drawer" aria-live="polite">
    <div class="drawer-header">
      <div class="drawer-header-title">§ Module Dossier &amp; Mastery Inspector</div>
      <button class="drawer-close-btn" onclick="closeDrawer('roadmap-inspector')">✕ Close</button>
    </div>
    <div class="drawer-body" id="roadmap-inspector-content"></div>
  </aside>

  <aside id="timeline-inspector" class="slide-drawer" aria-live="polite">
    <div class="drawer-header">
      <div class="drawer-header-title">¶ Historical &amp; Contemporary Monograph</div>
      <button class="drawer-close-btn" onclick="closeDrawer('timeline-inspector')">✕ Close</button>
    </div>
    <div class="drawer-body" id="timeline-inspector-content"></div>
  </aside>

"""

LEGACY_JS = r"""    function computeTopologicalAncestors(nodeId) {
      const ancestors = [];
      const visited = new Set();
      function dfs(currId) {
        const curr = getNodeById(currId);
        if (!curr || !curr.prerequisites) return;
        for (const pid of curr.prerequisites) {
          if (!visited.has(pid)) {
            visited.add(pid);
            dfs(pid);
            ancestors.push(pid);
          }
        }
      }
      dfs(nodeId);
      return ancestors;
    }

    function renderDagEdges(activeNode) {
      const svgLayer = document.getElementById('dag-arrows-layer');
      const svg = document.getElementById('roadmap-dag-arrows-svg');
      const container = document.getElementById('roadmap-stage-columns');
      if (!svgLayer || !svg || !container) return;

      svgLayer.innerHTML = '';

      const cRect = container.getBoundingClientRect();
      const sWidth = Math.max(container.scrollWidth, container.clientWidth);
      const sHeight = Math.max(container.scrollHeight, container.clientHeight);

      svg.setAttribute('width', sWidth);
      svg.setAttribute('height', sHeight);
      svg.setAttribute('viewBox', `0 0 ${sWidth} ${sHeight}`);

      const edgesToDraw = [];

      STUDY_PATH_DATA.nodes.forEach(targetNode => {
        (targetNode.prerequisites || []).forEach(sourceId => {
          const sEl = document.querySelector(`[data-node-id="${sourceId}"]`);
          const tEl = document.querySelector(`[data-node-id="${targetNode.id}"]`);
          if (!sEl || !tEl) return;
          if (sEl.offsetParent === null || tEl.offsetParent === null) return;

          const sR = sEl.getBoundingClientRect();
          const tR = tEl.getBoundingClientRect();

          const x1 = sR.right - cRect.left + container.scrollLeft;
          const y1 = sR.top + sR.height / 2 - cRect.top + container.scrollTop;
          const x2 = tR.left - cRect.left + container.scrollLeft;
          const y2 = tR.top + tR.height / 2 - cRect.top + container.scrollTop;

          const isPrereq = targetNode.id === activeNode.id;
          const isUnlock = sourceId === activeNode.id;

          edgesToDraw.push({ x1, y1, x2, y2, isPrereq, isUnlock, sourceId, targetId: targetNode.id });
        });
      });

      edgesToDraw.sort((a, b) => {
        const aVal = a.isPrereq || a.isUnlock ? 1 : 0;
        const bVal = b.isPrereq || b.isUnlock ? 1 : 0;
        return aVal - bVal;
      });

      edgesToDraw.forEach(edge => {
        const dx = Math.max(25, Math.abs(edge.x2 - edge.x1) * 0.45);
        const d = (edge.x2 > edge.x1)
          ? `M ${edge.x1} ${edge.y1} C ${edge.x1 + dx} ${edge.y1}, ${edge.x2 - dx} ${edge.y2}, ${edge.x2} ${edge.y2}`
          : `M ${edge.x1} ${edge.y1} C ${edge.x1 + 35} ${edge.y1 - 25}, ${edge.x2 - 35} ${edge.y2 - 25}, ${edge.x2} ${edge.y2}`;

        const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        path.setAttribute('d', d);
        path.setAttribute('fill', 'none');

        if (edge.isPrereq) {
          path.setAttribute('stroke', '#f59e0b');
          path.setAttribute('stroke-width', '2.8');
          path.setAttribute('marker-end', 'url(#dag-arrow-prereq)');
          path.setAttribute('opacity', '1');
        } else if (edge.isUnlock) {
          path.setAttribute('stroke', '#10b981');
          path.setAttribute('stroke-width', '2.8');
          path.setAttribute('marker-end', 'url(#dag-arrow-unlock)');
          path.setAttribute('opacity', '1');
        } else {
          path.setAttribute('stroke', 'rgba(148, 163, 184, 0.22)');
          path.setAttribute('stroke-width', '1.2');
          path.setAttribute('marker-end', 'url(#dag-arrow-default)');
          path.setAttribute('opacity', '0.35');
        }

        svgLayer.appendChild(path);
      });
    }

    /* ==========================================================================
       VIEW C: TIMELINE & EPOCH RIBBON
       ========================================================================== */
    function renderEpochRibbon() {
      const ribbonEl = document.getElementById('timeline-epoch-ribbon');
      if (!ribbonEl) return;

      const currentEra = document.getElementById('timeline-era-select').value;

      const epochData = [
        { key: 'Foundations & Computability', title: 'Foundations & Computability', span: '300 BCE–1949', count: 5 },
        { key: 'Classical Paradigms & Optimization', title: 'Classical Paradigms & Optimization', span: '1950–1969', count: 10 },
        { key: 'Complexity, NP-Completeness & Randomization', title: 'Complexity, NP & Randomization', span: '1970–1989', count: 15 },
        { key: 'Approximation, Streaming, PCP & Parameterized Era', title: 'Approximation & Parameterized', span: '1990–2009', count: 13 },
        { key: 'Fine-Grained, Spectral & Modern Graph Era', title: 'Fine-Grained & Modern Graph', span: '2010–2020', count: 3 },
        { key: 'Contemporary Breakthroughs (2021–2026)', title: 'Contemporary Breakthroughs', span: '2021–2026', count: 9 }
      ];

      ribbonEl.innerHTML = epochData.map(ep => {
        const isActive = currentEra === ep.key;
        return `
          <div class="epoch-ribbon-card ${isActive ? 'active' : ''}" onclick="selectEpochRibbon('${ep.key}')">
            <div class="epoch-card-header">
              <span>${ep.span}</span>
              <span class="epoch-card-count">${ep.count} Landmarks</span>
            </div>
            <div class="epoch-card-title">${ep.title}</div>
          </div>
        `;
      }).join('');
    }

    function selectEpochRibbon(eraKey) {
      const selectEl = document.getElementById('timeline-era-select');
      if (!selectEl) return;
      if (selectEl.value === eraKey) {
        selectEl.value = 'all';
      } else {
        selectEl.value = eraKey;
      }
      renderTimeline();
    }

    function selectMilestone(msId) {
      selectedMilestoneId = msId;
      const ms = TIMELINE_DATA.find(m => m.id === msId);
      renderTimeline();
      if (ms) {
        renderTimelineInspector(ms);
        openDrawer('timeline-inspector');
      }
    }

    function renderTimeline() {
      const era = document.getElementById('timeline-era-select').value;
      const horizon = document.getElementById('timeline-horizon-select').value;
      const query = document.getElementById('timeline-search-input').value.trim().toLowerCase();

      const filtered = TIMELINE_DATA.filter(ms => {
        if (era !== 'all' && ms.era !== era) return false;
        if (horizon === 'historical' && ms.isContemporary) return false;
        if (horizon === 'contemporary' && !ms.isContemporary) return false;
        if (query) {
          const hay = [
            ms.displayYear, ms.title, ms.contribution, ms.area, ms.paradigm,
            ms.whyItMatters, ms.source.citation, ...(ms.researchers || [])
          ].join(' ').toLowerCase();
          if (!hay.includes(query)) return false;
        }
        return true;
      });

      renderEpochRibbon();

      const streamEl = document.getElementById('timeline-list');
      if (!streamEl) return;
      streamEl.innerHTML = '';

      if (filtered.length === 0) {
        streamEl.innerHTML = '<div style="text-align:center;padding:3rem;color:var(--text-muted);"><p>No milestones match the current filters.</p></div>';
        return;
      }

      const activeMs = filtered.find(m => m.id === selectedMilestoneId) || filtered[0];

      filtered.forEach((ms, index) => {
        const isEven = index % 2 === 0;
        const row = document.createElement('div');
        row.className = `timeline-item-row ${isEven ? 'left' : 'right'} ${ms.isContemporary ? 'contemporary' : ''}`;

        const card = document.createElement('div');
        card.className = `timeline-panoramic-card ${ms.id === activeMs.id ? 'selected' : ''}`;
        card.onclick = () => selectMilestone(ms.id);

        const doiBtn = ms.source && ms.source.url
          ? `<a class="resource-link-btn" href="${ms.source.url}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">[DOI] Source</a>`
          : '';

        const firstRepoLink = ms.repoLinks && ms.repoLinks.length > 0
          ? `<a class="resource-link-btn" href="${ms.repoLinks[0].path}" onclick="event.stopPropagation()">[DIR] Module</a>`
          : '';

        card.innerHTML = `
          <div class="milestone-header" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.4rem;">
            <span class="year-badge">${ms.displayYear}</span>
            <div class="tag-row">
              <span class="tag-chip">${ms.era}</span>
              <span class="tag-chip">${ms.paradigm}</span>
            </div>
          </div>
          <div class="milestone-title" style="font-size:1.08rem;font-weight:700;margin:0.35rem 0;">${ms.title}</div>
          <div class="milestone-authors" style="color:var(--accent-primary);font-size:0.85rem;font-weight:600;margin-bottom:0.45rem;">
            ${(ms.researchers || []).join(', ')}
          </div>
          <div class="milestone-summary" style="font-size:0.87rem;line-height:1.55;color:var(--text-secondary);margin-bottom:0.75rem;">
            ${ms.contribution}
          </div>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;align-items:center;">
            <button class="nav-pill" onclick="selectMilestone('${ms.id}'); openDrawer('timeline-inspector'); event.stopPropagation();">
              [INSP] Full Dossier
            </button>
            ${doiBtn}
            ${firstRepoLink}
          </div>
        `;

        row.innerHTML = `
          <div class="timeline-spine-node" title="${ms.displayYear} · ${ms.title}"></div>
          <div class="timeline-arm"></div>
        `;
        row.appendChild(card);
        streamEl.appendChild(row);
      });

      renderTimelineInspector(activeMs);
    }

    function renderTimelineInspector(ms) {
      const panel = document.getElementById('timeline-inspector-content');
      if (!panel) return;

      const repoLinksHtml = (ms.repoLinks || []).map(link =>
        `<a class="resource-link-btn" href="${link.path}">[DIR] ${link.label}</a>`
      ).join('');

      panel.innerHTML = `
        <div class="milestone-header" style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.6rem;">
          <span class="year-badge">${ms.displayYear}</span>
          <span class="tag-chip">${ms.era}</span>
        </div>
        <h2 style="font-size:1.2rem;font-weight:800;color:var(--text-primary);margin-bottom:0.4rem;">${ms.title}</h2>
        <div class="milestone-authors" style="color:var(--accent-primary);font-size:0.85rem;font-weight:600;margin-bottom:1rem;">
          ${(ms.researchers || []).join(', ')}
        </div>

        <div class="dossier-section">
          <h4>Scientific Contribution &amp; Result</h4>
          <p>${ms.contribution}</p>
        </div>

        <div class="dossier-section">
          <h4>Why It Matters Historically &amp; Algorithmically</h4>
          <p>${ms.whyItMatters}</p>
        </div>

        <div class="dossier-section">
          <h4>Field &amp; Paradigm</h4>
          <div class="pill-list">
            <span class="tag-chip">Paradigm: ${ms.paradigm}</span>
            <span class="tag-chip">Area: ${ms.area}</span>
          </div>
        </div>

        <div class="dossier-section">
          <h4>Primary Publication &amp; Verification</h4>
          <p style="margin-bottom:0.45rem;">${ms.source.citation}</p>
          <a class="resource-link-btn" href="${ms.source.url}" target="_blank" rel="noopener noreferrer">[SRC] Open Primary Source / DOI / arXiv</a>
        </div>

        <div class="dossier-section">
          <h4>Study This Inside the Repository</h4>
          <div class="resource-grid">${repoLinksHtml}</div>
        </div>
      `;
    }

"""
