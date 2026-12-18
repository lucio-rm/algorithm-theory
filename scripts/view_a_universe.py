"""
view_a_universe.py
Builds View A (Yggdrasil Fullscreen Universe) for index.html.

Provides a 100vw x 100vh interactive fullscreen hierarchical universe with:
- Progressive semantic depth scaling (Overview / Intermediate / Full / Subtree Focus)
- Browser Fullscreen API + pseudo-fullscreen fallback + Escape exit
- Collapsible Left Panel (Depth, Stage filters, Branch tree index, 8 Typed Relationship overlays)
- Collapsible Right Info Panel (Live 7-state mastery sync, prereqs, unlocks, resources)
- Dynamic subtree fitting (fitSubtreeToViewport), Back to Parent, Return to Full Universe
- Cursor-centered wheel zoom, pointer drag pan, Fit-to-Screen, Reset Camera, Live Minimap
- Expand/collapse per branch showing child & descendant counts without label shrinkage
"""

VIEW_A_CSS = r"""
    /* ==========================================================================
       VIEW A: YGGDRASIL FULLSCREEN UNIVERSE (100vw x 100vh)
       ========================================================================== */
    .ygg-fullscreen-root {
      display: flex;
      flex: 1 1 0%;
      width: 100%;
      height: 100%;
      min-height: 0;
      position: relative;
      overflow: hidden;
      background-color: var(--bg-primary);
    }
    .ygg-fullscreen-root:fullscreen,
    .ygg-fullscreen-root:-webkit-full-screen,
    .ygg-fullscreen-root.is-pseudo-fullscreen {
      position: fixed !important;
      inset: 0 !important;
      width: 100vw !important;
      height: 100vh !important;
      z-index: 2200 !important;
    }

    .ygg-side-panel {
      width: 295px;
      flex-shrink: 0;
      background-color: var(--bg-secondary);
      border-right: 1px solid var(--border-color);
      display: flex;
      flex-direction: column;
      height: 100%;
      min-height: 0;
      overflow-y: auto;
      z-index: 25;
      transition: width 0.2s ease, padding 0.2s ease, opacity 0.15s ease;
    }
    .ygg-side-panel.right {
      width: 335px;
      border-right: none;
      border-left: 1px solid var(--border-color);
    }
    .ygg-side-panel.collapsed {
      width: 0 !important;
      min-width: 0 !important;
      padding: 0 !important;
      border: none !important;
      overflow: hidden !important;
      opacity: 0;
      pointer-events: none;
    }

    .ygg-panel-header {
      padding: 0.75rem 1rem;
      border-bottom: 1px solid var(--border-color);
      background: var(--bg-elevated);
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: sticky;
      top: 0;
      z-index: 5;
    }
    .ygg-panel-title {
      font-size: 0.84rem;
      font-weight: 800;
      letter-spacing: 0.02em;
      color: var(--text-primary);
    }
    .ygg-panel-section {
      padding: 0.75rem 0.95rem;
      border-bottom: 1px solid var(--border-color);
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    .ygg-panel-label {
      font-size: 0.71rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-muted);
    }
    .ygg-select {
      width: 100%;
      background: var(--bg-card);
      color: var(--text-primary);
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 0.42rem 0.6rem;
      font-size: 0.8rem;
      font-weight: 600;
      outline: none;
      cursor: pointer;
    }
    .ygg-select:focus { border-color: var(--accent-primary); }

    .ygg-depth-pills {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.35rem;
    }
    .ygg-depth-btn {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      font-size: 0.74rem;
      font-weight: 700;
      padding: 0.36rem 0.45rem;
      border-radius: 6px;
      cursor: pointer;
      text-align: center;
    }
    .ygg-depth-btn:hover { border-color: var(--accent-primary); color: var(--text-primary); }
    .ygg-depth-btn.active {
      background: var(--accent-primary);
      color: #080c16;
      border-color: var(--accent-primary);
    }

    .ygg-rel-toggle {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.4rem;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 0.32rem 0.55rem;
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--text-secondary);
      cursor: pointer;
      transition: all 0.14s ease;
    }
    .ygg-rel-toggle.active {
      border-color: var(--rel-color, var(--accent-primary));
      background: var(--bg-elevated);
      color: var(--text-primary);
    }
    .ygg-rel-badge {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
    }
    .ygg-rel-swatch {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--rel-color, var(--accent-primary));
      flex-shrink: 0;
    }

    .ygg-branch-tree-list {
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
      max-height: 280px;
      overflow-y: auto;
    }
    .ygg-branch-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.4rem;
      padding: 0.32rem 0.5rem;
      border-radius: 6px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      cursor: pointer;
      font-size: 0.74rem;
      color: var(--text-secondary);
    }
    .ygg-branch-item:hover, .ygg-branch-item.active {
      border-color: var(--accent-primary);
      color: var(--text-primary);
      background: var(--bg-elevated);
    }

    /* Center Interactive Canvas Area */
    .ygg-canvas-stage {
      flex: 1;
      min-width: 0;
      height: 100%;
      position: relative;
      overflow: hidden;
      background: radial-gradient(circle at 50% 35%, rgba(56, 189, 248, 0.06), transparent 65%), var(--bg-primary);
      cursor: grab;
    }
    .ygg-canvas-stage:active { cursor: grabbing; }
    .ygg-universe-svg {
      width: 100%;
      height: 100%;
      display: block;
      user-select: none;
    }

    .ygg-hud-top {
      position: absolute;
      top: 10px;
      left: 12px;
      right: 12px;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      flex-wrap: wrap;
      gap: 0.45rem;
      z-index: 30;
      pointer-events: none;
    }
    .ygg-hud-top-left {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.4rem;
      background: rgba(14, 22, 38, 0.90);
      backdrop-filter: blur(8px);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.4rem 0.7rem;
      box-shadow: 0 6px 20px rgba(0,0,0,0.35);
      max-width: 100%;
      pointer-events: auto;
    }
    [data-theme="light"] .ygg-hud-top-left,
    [data-theme="light"] .ygg-hud-top-right,
    [data-theme="light"] .ygg-minimap-box {
      background: rgba(255, 255, 255, 0.92);
    }
    .ygg-hud-top-right {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.35rem;
      background: rgba(14, 22, 38, 0.90);
      backdrop-filter: blur(8px);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.38rem 0.55rem;
      box-shadow: 0 6px 20px rgba(0,0,0,0.35);
      max-width: 100%;
      pointer-events: auto;
      margin-left: auto;
    }
    .ygg-hud-bottom-left {
      position: absolute;
      bottom: 14px;
      left: 14px;
      max-width: min(440px, calc(100% - 260px));
      background: rgba(14, 22, 38, 0.93);
      backdrop-filter: blur(8px);
      border: 1px solid var(--border-color);
      border-left: 3px solid var(--accent-primary);
      border-radius: 8px;
      padding: 0.55rem 0.8rem;
      font-size: 0.76rem;
      color: var(--text-secondary);
      z-index: 30;
      display: none;
    }
    .ygg-hud-bottom-left.visible { display: block; }
    [data-theme="light"] .ygg-hud-bottom-left {
      background: rgba(255, 255, 255, 0.95);
    }

    .ygg-minimap-box {
      position: absolute;
      bottom: 14px;
      right: 14px;
      width: 220px;
      height: 126px;
      background: rgba(8, 12, 22, 0.92);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      overflow: hidden;
      z-index: 30;
      box-shadow: var(--shadow-lg);
      cursor: crosshair;
    }
    .ygg-minimap-svg { width: 100%; height: 100%; display: block; }
    .ygg-minimap-viewport {
      position: absolute;
      border: 2px solid var(--accent-primary);
      background: rgba(56, 189, 248, 0.16);
      border-radius: 3px;
      pointer-events: none;
    }

    .ygg-crumbs-inline {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.3rem;
      font-size: 0.77rem;
      color: var(--text-muted);
    }
    .ygg-telemetry-pill {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--accent-amber);
      background: rgba(251, 191, 36, 0.12);
      border: 1px solid rgba(251, 191, 36, 0.35);
      padding: 0.18rem 0.5rem;
      border-radius: 99px;
      white-space: nowrap;
    }

    @media (max-width: 1440px) {
      .ygg-side-panel { width: 240px; }
      .ygg-side-panel.right { width: 270px; }
    }
    @media (max-width: 1180px) {
      .ygg-side-panel {
        position: absolute;
        top: 0;
        bottom: 0;
        left: 0;
        z-index: 45;
        box-shadow: var(--shadow-lg);
      }
      .ygg-side-panel.right { left: auto; right: 0; }
    }
    @media (max-width: 900px) {
      .ygg-fullscreen-root { height: 100%; min-height: 0; }
      .ygg-canvas-stage { height: 100%; min-height: 0; }
      .ygg-minimap-box { width: 145px; height: 84px; }
    }
"""

VIEW_A_HTML = r"""
    <!-- ==================== VIEW A: YGGDRASIL FULLSCREEN UNIVERSE ==================== -->
    <section id="view-overview" class="view-section active" aria-label="View A: Yggdrasil Fullscreen Universe">
      <div class="ygg-fullscreen-root" id="ygg-fullscreen-root">
        <!-- Collapsible Left Control & Relationship Overlay Panel -->
        <aside class="ygg-side-panel" id="ygg-left-panel" aria-label="Yggdrasil Controls and Typed Relationships">
          <div class="ygg-panel-header">
            <span class="ygg-panel-title">&#9672; Yggdrasil Controls</span>
            <button class="hud-btn" onclick="toggleSidePanel('left')" title="Collapse Left Panel">&laquo;</button>
          </div>

          <div class="ygg-panel-section">
            <span class="ygg-panel-label">Semantic Depth Scale</span>
            <div class="ygg-depth-pills" id="ygg-depth-pills">
              <button class="ygg-depth-btn active" data-depth="overview" onclick="setUniverseDepth('overview')">Overview</button>
              <button class="ygg-depth-btn" data-depth="intermediate" onclick="setUniverseDepth('intermediate')">+ Monographs</button>
              <button class="ygg-depth-btn" data-depth="full" onclick="setUniverseDepth('full')">Full (153)</button>
              <button class="ygg-depth-btn" data-depth="subtree" onclick="setUniverseDepth('subtree')">Subtree Focus</button>
            </div>
          </div>

          <div class="ygg-panel-section">
            <label class="ygg-panel-label" for="branch-quick-jump">Explore &amp; Auto-Fit Branch</label>
            <select id="branch-quick-jump" class="ygg-select" onchange="jumpToBranch(this.value)">
              <option value="">Select any branch (03.01 &ndash; 03.27)...</option>
            </select>
            <div class="tier-filter-group" id="overview-tier-filters" style="margin-top:0.25rem;">
              <button class="tier-btn active" data-tier="all" onclick="filterOverviewTier('all')">All</button>
              <button class="tier-btn" data-tier="00-prerequisites" onclick="filterOverviewTier('00-prerequisites')">00</button>
              <button class="tier-btn" data-tier="01-core-tda" onclick="filterOverviewTier('01-core-tda')">01</button>
              <button class="tier-btn" data-tier="02-advanced-tda" onclick="filterOverviewTier('02-advanced-tda')">02</button>
              <button class="tier-btn" data-tier="03-beyond-tda" onclick="filterOverviewTier('03-beyond-tda')">03</button>
              <button class="tier-btn" data-tier="04-research-frontier" onclick="filterOverviewTier('04-research-frontier')">04</button>
            </div>
          </div>

          <div class="ygg-panel-section">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span class="ygg-panel-label">Knowledge Graph Overlays (8 Types)</span>
              <span style="display:flex;gap:0.25rem;">
                <button class="hud-btn" style="padding:0.12rem 0.35rem;font-size:0.68rem;" onclick="toggleAllUniverseRels(true)">All</button>
                <button class="hud-btn" style="padding:0.12rem 0.35rem;font-size:0.68rem;" onclick="toggleAllUniverseRels(false)">None</button>
              </span>
            </div>
            <div id="ygg-rel-overlay-list" style="display:flex;flex-direction:column;gap:0.28rem;"></div>
          </div>

          <div class="ygg-panel-section">
            <span class="ygg-panel-label" id="ygg-branch-dir-label">27 Disciplines &amp; 9 Monographs</span>
            <div class="ygg-branch-tree-list" id="ygg-branch-tree-list"></div>
          </div>
        </aside>

        <!-- Fullscreen Interactive Canvas Workspace -->
        <div class="ygg-canvas-stage" id="ygg-canvas-wrap">
          <!-- Floating Breadcrumb & Camera HUD Row -->
          <div class="ygg-hud-top">
            <div class="ygg-hud-top-left" id="ygg-hud-nav">
              <div class="ygg-crumbs-inline" id="breadcrumb-trail">
                <span class="crumb-link" onclick="returnToFullUniverse()">&#9672; Yggdrasil Universe</span>
              </div>
              <button id="btn-back-parent" class="hud-btn" onclick="navigateBackToParent()" title="Navigate to Parent Node">&uarr; Parent</button>
              <button id="btn-full-universe" class="hud-btn" onclick="returnToFullUniverse()" title="Return to Complete Overview">&#10226; Full Universe</button>
              <span class="ygg-telemetry-pill" id="ygg-hud-readout">Overview</span>
            </div>

            <div class="ygg-hud-top-right">
              <button id="btn-toggle-left-panel" class="hud-btn" onclick="toggleSidePanel('left')" aria-expanded="true" title="Toggle Left Panel">[Sidebar]</button>
              <button id="btn-zoom-in" class="hud-btn" onclick="yggZoom(0.78)" title="Zoom In">[+]</button>
              <button id="btn-zoom-out" class="hud-btn" onclick="yggZoom(1.28)" title="Zoom Out">[&minus;]</button>
              <button id="btn-fit-screen" class="hud-btn" onclick="fitToScreen()" title="Fit Entire Visible Graph to Viewport">[Fit Screen]</button>
              <button id="btn-reset-camera" class="hud-btn" onclick="resetCamera()" title="Reset Camera &amp; Depth">[Reset]</button>
              <button id="btn-branch-focus" class="hud-btn" onclick="fitSubtreeToViewport()" title="Focus &amp; Auto-Fit Selected Branch Subtree">[Focus Subtree]</button>
              <button id="btn-toggle-right-panel" class="hud-btn" onclick="toggleSidePanel('right')" aria-expanded="true" title="Toggle Inspector Panel">[Inspector]</button>
              <button id="btn-fullscreen" class="hud-btn" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="toggleCanvasFullscreen()" title="Toggle Browser Fullscreen (Esc to exit)">[&#9974; Fullscreen]</button>
            </div>
          </div>

          <!-- Active Knowledge Edge Explanation Overlay -->
          <div class="ygg-hud-bottom-left" id="ygg-rel-explain-toast"></div>

          <!-- Live Interactive Minimap -->
          <div class="ygg-minimap-box" id="ygg-minimap" title="Click or drag inside minimap to pan Yggdrasil">
            <svg id="ygg-minimap-svg" class="ygg-minimap-svg" viewBox="0 0 1960 1060"></svg>
            <div class="ygg-minimap-viewport" id="ygg-minimap-viewport"></div>
          </div>

          <!-- Primary Vector Canvas -->
          <svg id="macro-universe-svg" class="ygg-universe-svg" viewBox="0 0 1960 1060" preserveAspectRatio="xMidYMid meet">
            <defs>
              <filter id="glow-gold" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="5" result="blur" />
                <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
              </filter>
              <filter id="glow-branch" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="4" result="blur" />
                <feMerge><feMergeNode in="blur" /><feMergeNode in="SourceGraphic" /></feMerge>
              </filter>
            </defs>
            <g id="macro-grid"></g>
            <g id="macro-conduits"></g>
            <g id="macro-rel-edges"></g>
            <g id="macro-nodes"></g>
          </svg>
        </div>

        <!-- Collapsible Right Node Dossier & Progress Panel -->
        <aside class="ygg-side-panel right" id="ygg-right-panel" aria-label="Selected Topic Information Panel">
          <div class="ygg-panel-header">
            <span class="ygg-panel-title" id="ygg-right-title">&#9636; Topic Dossier</span>
            <button class="hud-btn" onclick="toggleSidePanel('right')" title="Collapse Right Panel">&raquo;</button>
          </div>
          <div id="ygg-right-body" style="padding:0.9rem;display:flex;flex-direction:column;gap:0.9rem;"></div>
        </aside>
      </div>
    </section>
"""

VIEW_A_JS = r"""
    /* ==========================================================================
       VIEW A ENGINE: YGGDRASIL FULLSCREEN UNIVERSE & SUBTREE AUTO-FITTING
       ========================================================================== */
    let yggDepthMode = 'overview';       // 'overview' | 'intermediate' | 'full' | 'subtree'
    let focusedSubtreeId = null;         // Node ID currently focused in subtree exploration
    let expandedBranchSet = new Set();   // Manually toggled Stage 03 hubs / group hubs
    let activeUniverseRelTypes = new Set(); // Overlay relation types toggled in View A
    let activeRelEdgeFocus = null;       // Currently inspected cross-link edge
    let yggCurrentBounds = { minX: 0, minY: 0, width: 1960, height: 1060 };
    let yggCurrentPlaced = [];

    const YGG_STAGE03_PARENT = {
      '03-econ': '01-lp', '03-agt': '01-lp', '03-distrib': '01-flows',
      '03-quantum': '01-dyc', '03-opt': '01-lp', '03-verif': '01-bt',
      '03-algebra': '01-dyc', '03-info': '01-greedy', '03-geom': '01-dyc',
      '03-log': '01-np', '03-phys': '01-rand', '03-evolutionary': '01-rand',
      '03-cogsci': '01-dp', '03-computability': '00-math',
      '03-rnla': '01-rand', '03-dbtheory': '01-dyc', '03-robotics': '01-bt',
      '03-compbio': '01-dp', '03-or': '01-lp',
      '03-compilers': '01-lp', '03-ir': '02-embeddings', '03-networks': '01-flows',
      '03-scicomp': '03-rnla', '03-parallel': '00-sorting', '03-strings': '02-fine-grained',
      '03-algcomp': '01-dyc', '03-distgraph': '01-flows'
    };

    function getTreeParentId(nodeId) {
      const n = getNodeById(nodeId);
      if (!n) return null;
      if (n.parentBranchId) return n.parentBranchId;
      if (n.isMonograph) return n.rootPillar || '01-dp';
      if (YGG_STAGE03_PARENT[nodeId]) return YGG_STAGE03_PARENT[nodeId];
      if (n.prerequisites && n.prerequisites.length > 0) return n.prerequisites[0];
      return null;
    }

    function countDescendants(nodeId) {
      const n = getNodeById(nodeId);
      if (!n) return 0;
      let count = (n.subBranches || []).length;
      if (n.stage === '03-beyond-tda' && n.subBranches) {
        // count connected monographs hung from this hub too
        count += STUDY_PATH_DATA.nodes.filter(m => m.isMonograph && m.rootPillar === nodeId).length;
      }
      return count;
    }

    function setUniverseDepth(mode) {
      yggDepthMode = mode;
      document.querySelectorAll('#ygg-depth-pills .ygg-depth-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-depth') === mode);
      });
      if (mode === 'subtree' && !focusedSubtreeId) {
        focusedSubtreeId = selectedNodeId || '03-compilers';
      }
      if (mode !== 'subtree') focusedSubtreeId = null;
      renderUniverseOverview();
      updateBreadcrumbs();
    }

    function filterOverviewTier(tier) {
      activeOverviewTier = tier;
      document.querySelectorAll('#overview-tier-filters .tier-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-tier') === tier);
      });
      renderUniverseOverview();
    }

    function toggleSidePanel(side) {
      const el = document.getElementById(side === 'left' ? 'ygg-left-panel' : 'ygg-right-panel');
      const btn = document.getElementById(side === 'left' ? 'btn-toggle-left-panel' : 'btn-toggle-right-panel');
      if (!el) return;
      const nowCollapsed = el.classList.toggle('collapsed');
      if (btn) btn.setAttribute('aria-expanded', nowCollapsed ? 'false' : 'true');
      setTimeout(() => { syncMinimapViewport(); }, 220);
    }

    function toggleCanvasFullscreen() {
      const rootEl = document.getElementById('ygg-fullscreen-root');
      if (!rootEl) return;
      const isPseudo = rootEl.classList.contains('is-pseudo-fullscreen');
      if (document.fullscreenElement) {
        document.exitFullscreen().catch(() => {});
        rootEl.classList.remove('is-pseudo-fullscreen');
      } else if (isPseudo) {
        rootEl.classList.remove('is-pseudo-fullscreen');
      } else if (rootEl.requestFullscreen) {
        rootEl.requestFullscreen().catch(() => {
          rootEl.classList.add('is-pseudo-fullscreen');
        });
      } else {
        rootEl.classList.add('is-pseudo-fullscreen');
      }
      setTimeout(() => syncMinimapViewport(), 120);
    }

    document.addEventListener('fullscreenchange', () => {
      const rootEl = document.getElementById('ygg-fullscreen-root');
      if (rootEl && !document.fullscreenElement) {
        rootEl.classList.remove('is-pseudo-fullscreen');
      }
      syncFullscreenButtonLabel();
      setTimeout(() => syncMinimapViewport(), 100);
    });

    function syncFullscreenButtonLabel() {
      const btn = document.getElementById('btn-fullscreen');
      const rootEl = document.getElementById('ygg-fullscreen-root');
      if (!btn || !rootEl) return;
      const active = Boolean(document.fullscreenElement) || rootEl.classList.contains('is-pseudo-fullscreen');
      btn.textContent = active ? '[Exit Fullscreen]' : '[⛶ Fullscreen]';
    }

    function focusSubtree(nodeId) {
      if (!nodeId) return;
      const n = getNodeById(nodeId);
      if (!n) return;
      selectedNodeId = n.id;
      focusedSubtreeId = n.id;
      yggDepthMode = 'subtree';
      if (window.innerWidth <= 1180) {
        const lp = document.getElementById('ygg-left-panel');
        if (lp && !lp.classList.contains('collapsed')) {
          lp.classList.add('collapsed');
          document.getElementById('btn-toggle-left-panel')?.setAttribute('aria-expanded', 'false');
        }
      }
      if (window.innerWidth < 900) {
        const rp = document.getElementById('ygg-right-panel');
        if (rp && !rp.classList.contains('collapsed')) {
          rp.classList.add('collapsed');
          document.getElementById('btn-toggle-right-panel')?.setAttribute('aria-expanded', 'false');
        }
      }
      document.querySelectorAll('#ygg-depth-pills .ygg-depth-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-depth') === 'subtree');
      });
      renderUniverseOverview();
      renderRightInspector(n.id);
      updateBreadcrumbs();
    }

    function fitSubtreeToViewport() {
      if (!focusedSubtreeId) {
        focusSubtree(selectedNodeId || activeBranchId || '03-compilers');
        return;
      }
      fitToScreen();
    }

    function navigateBackToParent() {
      const target = focusedSubtreeId || selectedNodeId;
      const pId = getTreeParentId(target);
      if (!pId) {
        returnToFullUniverse();
        return;
      }
      if (pId.startsWith('00-')) {
        returnToFullUniverse();
        selectedNodeId = pId;
        renderRightInspector(pId);
        return;
      }
      focusSubtree(pId);
    }

    function returnToFullUniverse() {
      focusedSubtreeId = null;
      expandedBranchSet.clear();
      activeOverviewTier = 'all';
      if (window.innerWidth < 900) {
        document.getElementById('ygg-left-panel')?.classList.add('collapsed');
        document.getElementById('ygg-right-panel')?.classList.add('collapsed');
        document.getElementById('btn-toggle-left-panel')?.setAttribute('aria-expanded', 'false');
        document.getElementById('btn-toggle-right-panel')?.setAttribute('aria-expanded', 'false');
      }
      document.querySelectorAll('#overview-tier-filters .tier-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-tier') === 'all');
      });
      setUniverseDepth('overview');
    }

    function toggleBranchExpand(branchId) {
      if (expandedBranchSet.has(branchId)) expandedBranchSet.delete(branchId);
      else expandedBranchSet.add(branchId);
      renderUniverseOverview();
    }

    function toggleUniverseRelType(relType) {
      if (activeUniverseRelTypes.has(relType)) activeUniverseRelTypes.delete(relType);
      else activeUniverseRelTypes.add(relType);
      renderRelOverlayButtons();
      renderUniverseOverview();
    }

    function toggleAllUniverseRels(enable) {
      activeUniverseRelTypes = enable ? new Set(Object.keys(REL_COLORS)) : new Set();
      renderRelOverlayButtons();
      renderUniverseOverview();
    }

    function renderRelOverlayButtons() {
      const container = document.getElementById('ygg-rel-overlay-list');
      if (!container) return;
      container.innerHTML = Object.entries(REL_COLORS).map(([rtype, color]) => {
        const active = activeUniverseRelTypes.has(rtype);
        const cnt = RELATIONSHIPS_DATA.filter(r => r.type === rtype).length;
        return `
          <div class="ygg-rel-toggle ${active ? 'active' : ''}" style="--rel-color:${color};" onclick="toggleUniverseRelType('${rtype}')">
            <span class="ygg-rel-badge"><span class="ygg-rel-swatch" style="--rel-color:${color};"></span>${rtype.replaceAll('_', ' ')}</span>
            <span style="font-family:var(--font-mono);opacity:0.85;">${cnt}</span>
          </div>
        `;
      }).join('');
    }

    function renderLeftBranchDirectory() {
      const listEl = document.getElementById('ygg-branch-tree-list');
      const jumpEl = document.getElementById('branch-quick-jump');
      const lblEl = document.getElementById('ygg-branch-dir-label');
      const monos = STUDY_PATH_DATA.nodes.filter(n => n.isMonograph);
      if (lblEl) lblEl.textContent = `${DISCIPLINES.length} Disciplines & ${monos.length} Monographs`;

      if (jumpEl && jumpEl.options.length <= 1) {
        DISCIPLINES.forEach(d => {
          const opt = document.createElement('option');
          opt.value = d.id;
          opt.textContent = `${d.code} · ${d.name}`;
          jumpEl.appendChild(opt);
        });
        const grp = document.createElement('optgroup');
        grp.label = 'Connected Monographs (03.OF)';
        monos.forEach(m => {
          const opt = document.createElement('option');
          opt.value = m.id;
          opt.textContent = `${m.code} · ${m.title}`;
          grp.appendChild(opt);
        });
        jumpEl.appendChild(grp);
      }

      if (!listEl) return;
      let html = DISCIPLINES.map(d => {
        const active = (focusedSubtreeId === d.id || selectedNodeId === d.id);
        return `
          <div class="ygg-branch-item ${active ? 'active' : ''}" onclick="focusSubtree('${d.id}')">
            <span style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis;"><strong style="color:${d.color};">${d.code}</strong> ${d.name}</span>
            <span class="tag-chip" style="font-size:0.68rem;">+${d.subBranches.length}</span>
          </div>
        `;
      }).join('');
      html += monos.map(m => `
        <div class="ygg-branch-item ${selectedNodeId === m.id ? 'active' : ''}" onclick="focusSubtree('${m.id}')">
          <span style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis;"><strong style="color:#38bdf8;">${m.code}</strong> ${m.title}</span>
          <span class="tag-chip" style="font-size:0.68rem;">OF</span>
        </div>
      `).join('');
      listEl.innerHTML = html;
    }

    function fitToScreen() {
      const svg = document.getElementById('macro-universe-svg');
      const wrap = document.getElementById('ygg-canvas-wrap');
      if (!svg || !wrap) return;
      const b = yggCurrentBounds;
      const cw = Math.max(wrap.clientWidth || 1200, 320);
      const ch = Math.max(wrap.clientHeight || 720, 320);
      const targetAspect = cw / ch;
      let vw = b.width;
      let vh = b.height;
      let vx = b.minX;
      let vy = b.minY;
      if (vw / vh > targetAspect) {
        const nh = vw / targetAspect;
        vy -= (nh - vh) / 2;
        vh = nh;
      } else {
        const nw = vh * targetAspect;
        vx -= (nw - vw) / 2;
        vw = nw;
      }
      svg.setAttribute('viewBox', `${vx.toFixed(1)} ${vy.toFixed(1)} ${vw.toFixed(1)} ${vh.toFixed(1)}`);
      syncMinimapViewport();
    }

    function resetCamera() {
      returnToFullUniverse();
    }

    function yggZoom(factor) {
      const svg = document.getElementById('macro-universe-svg');
      if (!svg) return;
      const vb = svg.viewBox.baseVal;
      if (!vb || vb.width <= 0 || vb.height <= 0) return;
      const minScale = Math.max(260 / vb.width, 160 / vb.height);
      const maxScale = Math.min(28000 / vb.width, 18000 / vb.height);
      const scale = Math.max(minScale, Math.min(maxScale, factor));
      const nw = vb.width * scale;
      const nh = vb.height * scale;
      vb.x += (vb.width - nw) / 2;
      vb.y += (vb.height - nh) / 2;
      vb.width = nw;
      vb.height = nh;
      syncMinimapViewport();
    }

    function syncMinimapViewport() {
      const svg = document.getElementById('macro-universe-svg');
      const vp = document.getElementById('ygg-minimap-viewport');
      const box = document.getElementById('ygg-minimap');
      if (!svg || !vp || !box) return;
      const vb = svg.viewBox.baseVal;
      const b = yggCurrentBounds;
      if (!b.width || !b.height) return;
      const leftPct = Math.max(0, Math.min(96, ((vb.x - b.minX) / b.width) * 100));
      const topPct = Math.max(0, Math.min(96, ((vb.y - b.minY) / b.height) * 100));
      const widthPct = Math.max(4, Math.min(100 - leftPct, (vb.width / b.width) * 100));
      const heightPct = Math.max(4, Math.min(100 - topPct, (vb.height / b.height) * 100));
      vp.style.left = `${leftPct.toFixed(1)}%`;
      vp.style.top = `${topPct.toFixed(1)}%`;
      vp.style.width = `${widthPct.toFixed(1)}%`;
      vp.style.height = `${heightPct.toFixed(1)}%`;

      const readout = document.getElementById('ygg-hud-readout');
      if (readout) {
        const totalNodes = STUDY_PATH_DATA.nodes.length;
        const zoomPct = Math.round((b.width / Math.max(1, vb.width)) * 100);
        const modeName = yggDepthMode === 'subtree' ? 'Subtree Focus' : (yggDepthMode === 'full' ? `Full ${totalNodes} Nodes` : (yggDepthMode === 'intermediate' ? 'Intermediate' : 'Overview'));
        readout.textContent = `${modeName} · ${yggCurrentPlaced.length}/${totalNodes} nodes · ${zoomPct}%`;
      }
    }

    function buildSubtreeHierarchy(targetId) {
      const target = getNodeById(targetId) || getNodeById('03-compilers') || STUDY_PATH_DATA.nodes[0];
      // Ascend parent chain (capped to prevent loops)
      const chain = [];
      let cur = target;
      const seen = new Set();
      while (cur && !seen.has(cur.id)) {
        seen.add(cur.id);
        chain.unshift(cur);
        const pid = getTreeParentId(cur.id);
        cur = pid ? getNodeById(pid) : null;
      }

      const nodesById = {};
      const placed = [];
      const edges = [];

      // Create root spine down to focus target + include descendants/branches
      let parentLayout = null;
      chain.forEach((n, idx) => {
        const lNode = new YggdrasilLayoutNode(n, n.id === target.id ? 340 : 280, 84, idx);
        if (parentLayout) parentLayout.addChild(lNode);
        parentLayout = lNode;
        nodesById[n.id] = lNode;
      });

      const rootLayout = nodesById[chain[0].id];
      const focusLayout = nodesById[target.id];

      // Add children/descendants of focus target
      if (target.subBranches && target.subBranches.length > 0) {
        target.subBranches.forEach(sbId => {
          const sb = getNodeById(sbId);
          if (sb && !nodesById[sb.id]) {
            const c = new YggdrasilLayoutNode(sb, 285, 84, focusLayout.depth + 1);
            focusLayout.addChild(c);
            nodesById[sb.id] = c;
          }
        });
      } else {
        // Add direct unlocked nodes (max 6 for clean subtree focus legibility)
        (target.unlocks || []).slice(0, 6).forEach(uid => {
          const un = getNodeById(uid);
          if (un && !nodesById[un.id]) {
            const c = new YggdrasilLayoutNode(un, 275, 84, focusLayout.depth + 1);
            focusLayout.addChild(c);
            nodesById[un.id] = c;
            if (un.subBranches && un.subBranches.length > 0 && expandedBranchSet.has(un.id)) {
              un.subBranches.forEach(sbId => {
                const sb = getNodeById(sbId);
                if (sb && !nodesById[sb.id]) {
                  const sc = new YggdrasilLayoutNode(sb, 255, 82, c.depth + 1);
                  c.addChild(sc);
                  nodesById[sb.id] = sc;
                }
              });
            }
          }
        });
      }

      runBuchheimLayout(rootLayout, 28.0);

      function walk(v) {
        placed.push({
          id: v.id,
          code: v.data.code || v.id,
          title: v.data.title,
          stage: v.data.stage,
          x: v.x,
          y: v.depth * 140 + 62,
          width: v.width,
          height: v.height,
          color: getNodeColor(v.data),
          isBranchHub: Boolean(v.data.subBranches && v.data.subBranches.length),
          childCount: countDescendants(v.id),
          expanded: true,
          fontSize: v.id === target.id ? 24 : 19
        });
        v.children.forEach(ch => {
          edges.push([v.id, ch.id, getNodeColor(ch.data)]);
          walk(ch);
        });
      }
      walk(rootLayout);
      return { placed, edges };
    }

    function buildOverviewOrFullLayout() {
      const nodes = STUDY_PATH_DATA.nodes;
      if (yggDepthMode === 'full') {
        // Full 154-node Buchheim tree across all stages
        const rootFake = { id: 'ygg-root', code: 'CANON', title: `Yggdrasil: Algorithmic Universe (${STUDY_PATH_DATA.nodes.length} Nodes)`, stage: '00-prerequisites' };
        const root = new YggdrasilLayoutNode(rootFake, 340, 88, 0);
        const lMap = { 'ygg-root': root };

        const attach = (nid, pid, w = 245) => {
          const d = getNodeById(nid);
          if (!d || lMap[nid]) return;
          const p = lMap[pid] || root;
          const ln = new YggdrasilLayoutNode(d, w, 84, p.depth + 1);
          p.addChild(ln);
          lMap[nid] = ln;
        };

        nodes.filter(n => n.stage === '00-prerequisites').forEach(n => attach(n.id, 'ygg-root', 260));
        const s01p = {'01-dyc':'00-sorting','01-greedy':'00-ds','01-bt':'00-graphs','01-dp':'00-graphs','01-lp':'00-math','01-flows':'00-graphs','01-np':'00-graphs','01-approx':'00-ds','01-rand':'00-math'};
        nodes.filter(n => n.stage === '01-core-tda').forEach(n => attach(n.id, s01p[n.id] || '00-math', 240));
        const s02p = {'02-matroids':'01-greedy','02-fpt':'01-bt','02-sdp-sos':'01-lp','02-cutting-planes':'01-lp','02-flows-ipm':'01-flows','02-online':'01-greedy','02-dynamic-graphs':'01-bt','02-streaming':'01-rand','02-sublinear':'01-rand','02-embeddings':'01-approx','02-fine-grained':'01-np'};
        nodes.filter(n => n.stage === '02-advanced-tda').forEach(n => attach(n.id, s02p[n.id] || '01-dp', 240));
        nodes.filter(n => n.stage === '03-beyond-tda' && n.subBranches).forEach(hub => {
          attach(hub.id, YGG_STAGE03_PARENT[hub.id] || '01-lp', 240);
          hub.subBranches.forEach(sb => attach(sb, hub.id, 225));
        });
        nodes.filter(n => n.isMonograph).forEach(m => attach(m.id, m.rootPillar || '01-dp', 225));
        const s04p = {'04-flows-sssp':'02-flows-ipm','04-space':'03-computability','04-hdx':'03-quantum','04-ds-online':'02-online','04-barriers':'03-log','04-quantum':'03-quantum','04-evolutionary':'03-evolutionary','04-open-problems':'04-barriers','04-phd-pathways':'04-open-problems','04-research-papers':'04-phd-pathways'};
        nodes.filter(n => n.stage === '04-research-frontier').forEach(n => attach(n.id, s04p[n.id] || '04-barriers', 240));

        runBuchheimLayout(root, 44.0);
        const placed = [];
        const edges = [];
        function collectFull(v) {
          if (v.id !== 'ygg-root') {
            placed.push({
              id: v.id, code: v.data.code, title: v.data.title, stage: v.data.stage,
              x: v.x, y: v.depth * 230, width: v.width, height: v.height,
              color: getNodeColor(v.data), isBranchHub: Boolean(v.data.subBranches),
              childCount: countDescendants(v.id), expanded: true, fontSize: 14
            });
          }
          v.children.forEach(ch => {
            if (v.id !== 'ygg-root') edges.push([v.id, ch.id, getNodeColor(ch.data)]);
            collectFull(ch);
          });
        }
        collectFull(root);
        return { placed, edges };
      }

      // Clean 1960x1060 widescreen Macro Overview (with expandable hubs & optional monographs)
      const placed = [];
      const edges = [];
      const W = 1960;

      // Stage 00: 5 nodes at y=68
      const s00 = nodes.filter(n => n.stage === '00-prerequisites');
      s00.forEach((n, i) => {
        placed.push({ id: n.id, code: n.code, title: n.title, stage: n.stage, x: 205 + i * 387, y: 68, width: 344, height: 78, color: '#38bdf8', fontSize: 19, childCount: 0 });
      });

      // Stage 01: 9 nodes at y=188
      const s01 = nodes.filter(n => n.stage === '01-core-tda');
      s01.forEach((n, i) => {
        placed.push({ id: n.id, code: n.code, title: n.title, stage: n.stage, x: 118 + i * 215, y: 188, width: 200, height: 78, color: '#fbbf24', fontSize: 18.5, childCount: 0 });
      });

      // Stage 02: 11 nodes split into two staggered crisp rows (y=304 & y=396)
      const s02 = nodes.filter(n => n.stage === '02-advanced-tda');
      s02.forEach((n, i) => {
        const row = i < 6 ? 0 : 1;
        const idx = row === 0 ? i : i - 6;
        const count = row === 0 ? 6 : 5;
        const span = W - 180;
        const step = span / count;
        const x = 90 + step * (idx + 0.5);
        const y = row === 0 ? 304 : 396;
        placed.push({ id: n.id, code: n.code, title: n.title, stage: n.stage, x, y, width: 288, height: 74, color: '#a855f7', fontSize: 18.5, childCount: 0 });
      });

      // Stage 03: 27 Disciplines arranged cleanly in 3 symmetric rows of 9 within W=1960
      const hubs = nodes.filter(n => n.stage === '03-beyond-tda' && n.subBranches);
      const s03Cols = Math.ceil(hubs.length / 3);
      hubs.forEach((n, idx) => {
        const r = Math.floor(idx / s03Cols);
        const col = idx % s03Cols;
        const rowStart = r * s03Cols;
        const colsInRow = Math.min(s03Cols, hubs.length - rowStart);
        const step = (W - 100) / colsInRow;
        const x = 50 + step * (col + 0.5);
        const y = 516 + r * 112;
        const desc = countDescendants(n.id);
        const isExp = expandedBranchSet.has(n.id);
        placed.push({
          id: n.id, code: n.code, title: n.title, stage: n.stage, x, y,
          width: 196, height: 82, color: getNodeColor(n), isBranchHub: true,
          childCount: desc, expanded: isExp, fontSize: 17.5
        });
        if (isExp) {
          const subs = n.subBranches.map(id => getNodeById(id)).filter(Boolean);
          subs.forEach((sb, si) => {
            const sx = Math.max(120, Math.min(W - 120, x + (si - (subs.length - 1) / 2) * 192));
            const sy = y + 92;
            placed.push({
              id: sb.id, code: sb.code, title: sb.title, stage: sb.stage,
              x: sx, y: sy, width: 180, height: 60, color: getNodeColor(n), fontSize: 15.5, childCount: 0
            });
            edges.push([n.id, sb.id, getNodeColor(n)]);
          });
        }
      });

      let yOffsetFrontier = 875;
      if (yggDepthMode === 'intermediate') {
        // Reveal 9 Connected Monographs (03-of-*) cleanly in their own dedicated band
        const monos = nodes.filter(n => n.isMonograph);
        monos.forEach((m, i) => {
          const step = (W - 100) / monos.length;
          const x = 50 + step * (i + 0.5);
          placed.push({
            id: m.id, code: m.code, title: m.title, stage: m.stage, x, y: 865,
            width: 198, height: 74, color: '#06b6d4', fontSize: 17, childCount: 0
          });
          edges.push([m.rootPillar || '01-dp', m.id, '#06b6d4']);
        });
        yOffsetFrontier = 975;
      }

      // Stage 04: 10 Frontier Nodes in two clean rows of 5
      const s04 = nodes.filter(n => n.stage === '04-research-frontier');
      s04.forEach((n, i) => {
        const r = i < 5 ? 0 : 1;
        const c = i % 5;
        const x = 205 + c * 387;
        const y = yOffsetFrontier + r * 86;
        placed.push({ id: n.id, code: n.code, title: n.title, stage: n.stage, x, y, width: 344, height: 72, color: '#f43f5e', fontSize: 18.5, childCount: 0 });
      });

      // Structural Spine Conduits
      const byId = {};
      placed.forEach(p => { byId[p.id] = p; });
      const baseEdges = [
        ['00-sorting', '01-dyc'], ['00-ds', '01-greedy'], ['00-graphs', '01-bt'],
        ['00-graphs', '01-dp'], ['00-math', '01-lp'], ['00-graphs', '01-flows'],
        ['00-graphs', '01-np'], ['00-ds', '01-approx'], ['00-math', '01-rand'],
        ['01-greedy', '02-matroids'], ['01-bt', '02-fpt'], ['01-lp', '02-sdp-sos'],
        ['01-lp', '02-cutting-planes'], ['01-flows', '02-flows-ipm'], ['01-greedy', '02-online'],
        ['01-bt', '02-dynamic-graphs'], ['01-rand', '02-streaming'], ['01-rand', '02-sublinear'],
        ['01-approx', '02-embeddings'], ['01-np', '02-fine-grained']
      ];
      baseEdges.forEach(([u, v]) => {
        if (byId[u] && byId[v]) edges.push([u, v, byId[v].color]);
      });
      hubs.forEach(h => {
        const pid = YGG_STAGE03_PARENT[h.id] || '01-lp';
        if (byId[pid] && byId[h.id]) edges.push([pid, h.id, byId[h.id].color]);
      });
      const fEdges = [
        ['02-flows-ipm', '04-flows-sssp'], ['03-computability', '04-space'],
        ['03-quantum', '04-hdx'], ['02-online', '04-ds-online'], ['03-log', '04-barriers'],
        ['03-quantum', '04-quantum'], ['03-evolutionary', '04-evolutionary'],
        ['04-barriers', '04-open-problems'], ['04-open-problems', '04-phd-pathways'],
        ['04-phd-pathways', '04-research-papers']
      ];
      fEdges.forEach(([u, v]) => {
        if (byId[u] && byId[v]) edges.push([u, v, '#f43f5e']);
      });

      return { placed, edges };
    }

    function renderUniverseOverview() {
      const svg = document.getElementById('macro-universe-svg');
      const gridG = document.getElementById('macro-grid');
      const conduitsG = document.getElementById('macro-conduits');
      const relG = document.getElementById('macro-rel-edges');
      const nodesG = document.getElementById('macro-nodes');
      if (!svg || !gridG || !conduitsG || !nodesG) return;

      renderRelOverlayButtons();
      renderLeftBranchDirectory();
      renderRightInspector(selectedNodeId);

      const layout = (yggDepthMode === 'subtree' && focusedSubtreeId)
        ? buildSubtreeHierarchy(focusedSubtreeId)
        : buildOverviewOrFullLayout();

      const placed = layout.placed;
      const edges = layout.edges;
      yggCurrentPlaced = placed;

      let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
      placed.forEach(n => {
        minX = Math.min(minX, n.x - n.width / 2);
        maxX = Math.max(maxX, n.x + n.width / 2);
        minY = Math.min(minY, n.y - n.height / 2);
        maxY = Math.max(maxY, n.y + n.height / 2);
      });
      if (!isFinite(minX)) { minX = 0; maxX = 1960; minY = 0; maxY = 1060; }
      const padX = yggDepthMode === 'subtree' ? 36 : 40;
      const padTop = yggDepthMode === 'subtree' ? 148 : 78;
      const padBottom = yggDepthMode === 'subtree' ? 132 : 36;
      yggCurrentBounds = {
        minX: minX - padX,
        minY: minY - padTop,
        width: Math.max(640, (maxX - minX) + padX * 2),
        height: Math.max(420, (maxY - minY) + padTop + padBottom)
      };

      gridG.innerHTML = '';
      conduitsG.innerHTML = '';
      if (relG) relG.innerHTML = '';
      nodesG.innerHTML = '';

      const palette = getSvgThemePalette();
      const placedMap = {};
      placed.forEach(n => { placedMap[n.id] = n; });

      // Subtle horizontal stage reference rules
      const yRows = [...new Set(placed.map(n => Math.round(n.y)))];
      yRows.forEach(y => {
        const l = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        l.setAttribute('x1', String(yggCurrentBounds.minX));
        l.setAttribute('y1', String(y));
        l.setAttribute('x2', String(yggCurrentBounds.minX + yggCurrentBounds.width));
        l.setAttribute('y2', String(y));
        l.setAttribute('stroke', palette.gridLine);
        l.setAttribute('stroke-dasharray', '4 8');
        gridG.appendChild(l);
      });

      // Base structural conduits
      edges.forEach(([uId, vId, col]) => {
        const u = placedMap[uId];
        const v = placedMap[vId];
        if (!u || !v) return;
        const dimmed = activeOverviewTier !== 'all' && u.stage !== activeOverviewTier && v.stage !== activeOverviewTier;
        const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        const sy = u.y + u.height / 2;
        const ey = v.y - v.height / 2;
        const dy = ey - sy;
        p.setAttribute('d', `M ${u.x} ${sy} C ${u.x} ${sy + dy * 0.5}, ${v.x} ${ey - dy * 0.5}, ${v.x} ${ey}`);
        p.setAttribute('stroke', col || '#38bdf8');
        p.setAttribute('stroke-width', yggDepthMode === 'subtree' ? '2.8' : '1.8');
        p.setAttribute('stroke-opacity', dimmed ? '0.08' : (activeUniverseRelTypes.size > 0 ? '0.18' : '0.45'));
        p.setAttribute('fill', 'none');
        conduitsG.appendChild(p);
      });

      // Highlighted Cross-Disciplinary Knowledge Edges Overlay (8 Typed Relationships)
      if (relG && activeUniverseRelTypes.size > 0) {
        const activeEdges = RELATIONSHIPS_DATA.filter(r => activeUniverseRelTypes.has(r.type));
        activeEdges.forEach(r => {
          const u = placedMap[r.source];
          const v = placedMap[r.target];
          if (!u || !v) return;
          const color = REL_COLORS[r.type] || '#38bdf8';
          const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
          const midX = (u.x + v.x) / 2;
          const midY = (u.y + v.y) / 2 - 48;
          p.setAttribute('d', `M ${u.x} ${u.y} Q ${midX} ${midY}, ${v.x} ${v.y}`);
          p.setAttribute('stroke', color);
          p.setAttribute('stroke-width', '2.8');
          p.setAttribute('stroke-dasharray', r.type === 'SPECIALIZES_IN' ? '' : '7 4');
          p.setAttribute('fill', 'none');
          p.style.cursor = 'pointer';
          p.onclick = (ev) => {
            ev.stopPropagation();
            showUniverseEdgeExplanation(r);
          };
          const title = document.createElementNS('http://www.w3.org/2000/svg', 'title');
          title.textContent = `${r.type}: ${r.source} -> ${r.target}\n${r.rationale}`;
          p.appendChild(title);
          relG.appendChild(p);
        });
      }

      // Render Node Placards
      const progMap = typeof loadJourneyProgressMap === 'function' ? loadJourneyProgressMap() : {};
      placed.forEach(node => {
        const dimmed = activeOverviewTier !== 'all' && node.stage !== activeOverviewTier;
        const isSelected = selectedNodeId === node.id || focusedSubtreeId === node.id;
        const matchesSearch = searchQuery && (
          node.title.toLowerCase().includes(searchQuery) ||
          node.code.toLowerCase().includes(searchQuery) ||
          node.id.toLowerCase().includes(searchQuery)
        );
        const curState = progMap[node.id] || 'not-started';

        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('transform', `translate(${node.x}, ${node.y})`);
        g.setAttribute('data-ygg-node', node.id);
        g.style.cursor = 'pointer';
        g.style.opacity = dimmed ? '0.18' : '1.0';

        g.onclick = () => {
          selectedNodeId = node.id;
          const rp = document.getElementById('ygg-right-panel');
          if (rp && rp.classList.contains('collapsed') && window.innerWidth >= 900) {
            rp.classList.remove('collapsed');
            document.getElementById('btn-toggle-right-panel')?.setAttribute('aria-expanded', 'true');
          }
          renderRightInspector(node.id);
          if (node.isBranchHub && yggDepthMode !== 'subtree') {
            focusSubtree(node.id);
          } else {
            renderUniverseOverview();
          }
        };

        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        rect.setAttribute('x', String(-node.width / 2));
        rect.setAttribute('y', String(-node.height / 2));
        rect.setAttribute('width', String(node.width));
        rect.setAttribute('height', String(node.height));
        rect.setAttribute('rx', '9');
        rect.setAttribute('fill', isSelected ? palette.cardBgSelected : palette.cardBg);
        rect.setAttribute('stroke', matchesSearch ? '#38bdf8' : (isSelected ? '#fbbf24' : node.color));
        rect.setAttribute('stroke-width', isSelected || matchesSearch ? '3' : '1.7');
        if (isSelected) rect.setAttribute('filter', 'url(#glow-gold)');
        g.appendChild(rect);

        // Completion indicator strip at top-right
        if (curState !== 'not-started') {
          const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
          dot.setAttribute('cx', String(node.width / 2 - 14));
          dot.setAttribute('cy', String(-node.height / 2 + 14));
          dot.setAttribute('r', '5.5');
          dot.setAttribute('fill', (typeof PROGRESS_STATE_META !== 'undefined' && PROGRESS_STATE_META[curState]?.color) || '#10b981');
          g.appendChild(dot);
        }

        const fTitle = node.fontSize || 16;
        const tCode = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tCode.setAttribute('x', String(-node.width / 2 + 12));
        tCode.setAttribute('y', String(-node.height / 2 + 19));
        tCode.setAttribute('fill', node.color);
        tCode.setAttribute('font-size', '12.5px');
        tCode.setAttribute('font-weight', '800');
        tCode.textContent = node.code;
        g.appendChild(tCode);

        const tTitle = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tTitle.setAttribute('x', String(-node.width / 2 + 12));
        tTitle.setAttribute('y', String(-node.height / 2 + 42));
        tTitle.setAttribute('fill', palette.textPrimary);
        tTitle.setAttribute('font-size', `${fTitle}px`);
        tTitle.setAttribute('font-weight', '700');
        const maxTitleChars = Math.floor((node.width - 24) / (fTitle * 0.56));
        tTitle.textContent = node.title.length > maxTitleChars ? node.title.slice(0, maxTitleChars - 1) + '…' : node.title;
        g.appendChild(tTitle);

        const tSub = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        tSub.setAttribute('x', String(-node.width / 2 + 12));
        tSub.setAttribute('y', String(-node.height / 2 + node.height - 12));
        tSub.setAttribute('fill', node.isBranchHub ? '#fbbf24' : palette.textMuted);
        tSub.setAttribute('font-size', '11.5px');
        tSub.setAttribute('font-weight', node.isBranchHub ? '700' : '500');
        const subText = node.isBranchHub
          ? (yggDepthMode === 'subtree' ? `${node.childCount} sub-topics · Focused` : `+${node.childCount} descendants · Focus`)
          : getClassification(node.id);
        const maxSubChars = Math.floor((node.width - 28) / 6.8);
        tSub.textContent = subText.length > maxSubChars ? subText.slice(0, maxSubChars - 1) + '…' : subText;
        g.appendChild(tSub);

        // Interactive inline expand/collapse toggle pill on collapsed hubs in overview mode
        if (node.isBranchHub && yggDepthMode === 'overview') {
          const btnG = document.createElementNS('http://www.w3.org/2000/svg', 'g');
          btnG.onclick = (ev) => {
            ev.stopPropagation();
            toggleBranchExpand(node.id);
          };
          const br = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
          br.setAttribute('x', String(node.width / 2 - 42));
          br.setAttribute('y', String(-node.height / 2 + 6));
          br.setAttribute('width', '34');
          br.setAttribute('height', '18');
          br.setAttribute('rx', '4');
          br.setAttribute('fill', palette.nodeBg);
          br.setAttribute('stroke', node.color);
          br.setAttribute('stroke-width', '1.2');
          btnG.appendChild(br);

          const bt = document.createElementNS('http://www.w3.org/2000/svg', 'text');
          bt.setAttribute('x', String(node.width / 2 - 25));
          bt.setAttribute('y', String(-node.height / 2 + 19));
          bt.setAttribute('text-anchor', 'middle');
          bt.setAttribute('fill', node.color);
          bt.setAttribute('font-size', '11px');
          bt.setAttribute('font-weight', '800');
          bt.textContent = node.expanded ? '−' : `+${node.childCount}`;
          btnG.appendChild(bt);
          g.appendChild(btnG);
        }

        const svgTitle = document.createElementNS('http://www.w3.org/2000/svg', 'title');
        svgTitle.textContent = `${node.code}: ${node.title}\nClick to inspect or focus subtree.`;
        g.appendChild(svgTitle);

        nodesG.appendChild(g);
      });

      // Render Minimap items
      const miniSvg = document.getElementById('ygg-minimap-svg');
      if (miniSvg) {
        miniSvg.setAttribute('viewBox', `${yggCurrentBounds.minX} ${yggCurrentBounds.minY} ${yggCurrentBounds.width} ${yggCurrentBounds.height}`);
        miniSvg.innerHTML = placed.map(n =>
          `<rect x="${n.x - n.width / 2}" y="${n.y - n.height / 2}" width="${n.width}" height="${n.height}" rx="4" fill="${n.color}" fill-opacity="0.7" />`
        ).join('');
      }

      bindUniverseCanvasInteractions();
      fitToScreen();
      syncFullscreenButtonLabel();
    }

    function showUniverseEdgeExplanation(edge) {
      const box = document.getElementById('ygg-rel-explain-toast');
      if (!box) return;
      const src = getNodeById(edge.source);
      const tgt = getNodeById(edge.target);
      const col = REL_COLORS[edge.type] || '#38bdf8';
      box.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.25rem;">
          <strong style="color:${col};">${edge.type}</strong>
          <button class="hud-btn" style="padding:0.1rem 0.35rem;font-size:0.68rem;" onclick="document.getElementById('ygg-rel-explain-toast').classList.remove('visible')">✕</button>
        </div>
        <div><strong>${src ? src.code : edge.source}</strong> &rarr; <strong>${tgt ? tgt.code : edge.target}</strong></div>
        <div style="margin-top:0.2rem;">${edge.rationale}</div>
      `;
      box.classList.add('visible');
    }

    function bindUniverseCanvasInteractions() {
      const wrap = document.getElementById('ygg-canvas-wrap');
      const svg = document.getElementById('macro-universe-svg');
      const mini = document.getElementById('ygg-minimap');
      if (!wrap || !svg || wrap._yggBound) return;
      wrap._yggBound = true;

      wrap.addEventListener('wheel', (e) => {
        e.preventDefault();
        const factor = e.deltaY > 0 ? 1.12 : 0.89;
        const vb = svg.viewBox.baseVal;
        if (!vb || vb.width <= 0 || vb.height <= 0) return;
        const rect = wrap.getBoundingClientRect();
        const rx = (e.clientX - rect.left) / Math.max(1, rect.width);
        const ry = (e.clientY - rect.top) / Math.max(1, rect.height);
        const minScale = Math.max(260 / vb.width, 160 / vb.height);
        const maxScale = Math.min(28000 / vb.width, 18000 / vb.height);
        const scale = Math.max(minScale, Math.min(maxScale, factor));
        const nw = vb.width * scale;
        const nh = vb.height * scale;
        vb.x += (vb.width - nw) * rx;
        vb.y += (vb.height - nh) * ry;
        vb.width = nw;
        vb.height = nh;
        syncMinimapViewport();
      }, { passive: false });

      let dragging = false, sx = 0, sy = 0, svx = 0, svy = 0;
      wrap.addEventListener('pointerdown', (e) => {
        if (e.target.closest('.ygg-hud-top-left') || e.target.closest('.ygg-hud-top-right') || e.target.closest('.ygg-minimap-box') || e.target.closest('.ygg-hud-bottom-left') || e.target.closest('[data-ygg-node]')) return;
        dragging = true;
        sx = e.clientX; sy = e.clientY;
        const vb = svg.viewBox.baseVal;
        svx = vb.x; svy = vb.y;
        try { wrap.setPointerCapture(e.pointerId); } catch (err) {}
      });
      wrap.addEventListener('pointermove', (e) => {
        if (!dragging) return;
        const vb = svg.viewBox.baseVal;
        const scaleX = vb.width / Math.max(1, wrap.clientWidth);
        const scaleY = vb.height / Math.max(1, wrap.clientHeight);
        vb.x = svx - (e.clientX - sx) * scaleX;
        vb.y = svy - (e.clientY - sy) * scaleY;
        syncMinimapViewport();
      });
      const stopDrag = (e) => {
        dragging = false;
        try { wrap.releasePointerCapture(e.pointerId); } catch (err) {}
      };
      wrap.addEventListener('pointerup', stopDrag);
      wrap.addEventListener('pointercancel', stopDrag);

      if (mini) {
        mini.addEventListener('click', (e) => {
          const rect = mini.getBoundingClientRect();
          const rx = (e.clientX - rect.left) / Math.max(1, rect.width);
          const ry = (e.clientY - rect.top) / Math.max(1, rect.height);
          const vb = svg.viewBox.baseVal;
          const b = yggCurrentBounds;
          vb.x = b.minX + rx * b.width - vb.width / 2;
          vb.y = b.minY + ry * b.height - vb.height / 2;
          syncMinimapViewport();
        });
      }
    }

    function renderRightInspector(nodeId) {
      const body = document.getElementById('ygg-right-body');
      const titleEl = document.getElementById('ygg-right-title');
      const node = getNodeById(nodeId) || STUDY_PATH_DATA.nodes[0];
      if (!body || !node) return;

      if (titleEl) titleEl.textContent = `${node.code || node.id} · Dossier`;
      const curState = typeof getNodeProgressState === 'function' ? getNodeProgressState(node.id) : 'not-started';
      const stOpts = typeof PROGRESS_STATE_META !== 'undefined'
        ? Object.entries(PROGRESS_STATE_META).map(([k, m]) => `<option value="${k}" ${k === curState ? 'selected' : ''}>${m.label}</option>`).join('')
        : '';

      const res = node.resources || {};
      const subs = (node.subBranches || []).map(id => getNodeById(id)).filter(Boolean);
      const prereqs = (node.prerequisites || []).map(id => getNodeById(id)).filter(Boolean);
      const unlocks = (node.unlocks || []).map(id => getNodeById(id)).filter(Boolean);
      const rels = RELATIONSHIPS_DATA.filter(r => r.source === node.id || r.target === node.id).slice(0, 8);

      body.innerHTML = `
        <div>
          <div class="dossier-pill-row" style="margin-bottom:0.4rem;">
            <span class="dossier-stage-pill">${node.stageLabel || node.stage}</span>
            <span class="dossier-classification-pill">${getClassification(node.id)}</span>
          </div>
          <h3 style="font-size:1.05rem;font-weight:800;color:var(--text-primary);line-height:1.3;">${node.title}</h3>
        </div>

        <div>
          <label class="ygg-panel-label" style="display:block;margin-bottom:0.3rem;">Personal Study Progress (Synced with View B)</label>
          <select class="ygg-select" onchange="setNodeProgressState('${node.id}', this.value)">${stOpts}</select>
        </div>

        <div style="display:flex;gap:0.4rem;flex-wrap:wrap;">
          <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="focusSubtree('${node.id}')">&#9738; Focus Subtree</button>
          <button class="nav-pill" onclick="switchMainView('roadmap'); selectRoadmapNode('${node.id}');">&sect; Inspect in View B</button>
        </div>

        <div class="dossier-section">
          <h4>Core Intuition &amp; Role</h4>
          <p>${node.whyLearnFirst || ''}</p>
        </div>

        ${subs.length > 0 ? `
        <div class="dossier-section">
          <h4>Specialized Sub-Branches (${subs.length})</h4>
          <div class="chip-list">${subs.map(s => `<span class="nav-chip" onclick="focusSubtree('${s.id}')">${s.code} ${s.title}</span>`).join('')}</div>
        </div>` : ''}

        <div class="dossier-section">
          <h4>Prerequisites (${prereqs.length}) &amp; Unlocks (${unlocks.length})</h4>
          <div class="chip-list">
            ${prereqs.map(p => `<span class="nav-chip" onclick="focusSubtree('${p.id}')">&larr; ${p.code}</span>`).join('')}
            ${unlocks.slice(0, 8).map(u => `<span class="nav-chip" onclick="focusSubtree('${u.id}')">&rarr; ${u.code}</span>`).join('')}
          </div>
        </div>

        <div class="dossier-section">
          <h4>Cross-Disciplinary Edges (${rels.length})</h4>
          ${rels.map(r => {
            const otherId = r.source === node.id ? r.target : r.source;
            const other = getNodeById(otherId);
            return `<div style="font-size:0.74rem;padding:0.35rem;background:var(--bg-card);border:1px solid var(--border-color);border-radius:5px;cursor:pointer;" onclick="focusSubtree('${otherId}')">
              <strong style="color:${REL_COLORS[r.type] || '#38bdf8'};">${r.type}</strong> &harr; ${other ? other.code + ' ' + other.title : otherId}
            </div>`;
          }).join('')}
        </div>

        <div class="dossier-section">
          <h4>Primary Deliverables</h4>
          <div class="resource-links-grid">
            ${res.readme ? `<a class="resource-link-btn" href="${res.readme}" target="_blank">[DOC] Monograph</a>` : ''}
            ${res.problems ? `<a class="resource-link-btn" href="${res.problems}" target="_blank">[EX] Problems</a>` : ''}
            ${res.solutions ? `<a class="resource-link-btn" href="${res.solutions}" target="_blank">[SOL] Solutions</a>` : ''}
            ${res.python ? `<a class="resource-link-btn" href="${res.python}" target="_blank">[PY] Code</a>` : ''}
            ${res.slides ? `<a class="resource-link-btn" href="${res.slides}" target="_blank">[SLI] Slides</a>` : ''}
          </div>
        </div>
      `;
    }
"""
