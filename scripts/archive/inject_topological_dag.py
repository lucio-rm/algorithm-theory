#!/usr/bin/env python3
"""
inject_topological_dag.py
Updates renderRoadmap(), renderDagEdges(), and renderRoadmapInspector() in index.html.
"""

import re

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    new_roadmap_js = '''
    /* ==================== VIEW B: TOPOLOGICAL DAG & ROADMAP ==================== */
    function selectRoadmapNode(nodeId) {
      selectedNodeId = nodeId;
      initMultiverse();
      renderRoadmap();
    }

    function computeTopologicalAncestors(nodeId) {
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

      const prereqSet = new Set(activeNode.prerequisites || []);
      const unlockSet = new Set(activeNode.unlocks || []);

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

      // Sort so highlighted edges are drawn last (on top)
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

    function renderRoadmap() {
      const track = document.getElementById('roadmap-track-select').value;
      const stageFilter = document.getElementById('roadmap-stage-select').value;
      const categorySelect = document.getElementById('roadmap-category-select');
      const categoryFilter = categorySelect ? categorySelect.value : 'all';
      const query = document.getElementById('roadmap-search-input').value.trim().toLowerCase();

      const stages = [
        { key: '00-prerequisites', title: 'Layer 0: Axiomatic Foundations', subtitle: 'Discrete Math, Proof Invariants & Graphs' },
        { key: '01-core-tda', title: 'Layer 1: Classical Paradigms (Core TDA)', subtitle: 'The 9 Classical Algorithmic Pillars' },
        { key: '02-advanced-tda', title: 'Layer 2: Advanced TDA & Hierarchies', subtitle: 'Graduate Extensions & Polyhedral Bounds' },
        { key: '03-beyond-tda', title: 'Layer 3: Multiverse Nexus Disciplines', subtitle: 'Games, Physics, Optimization & Proof Complexity' },
        { key: '04-research-frontier', title: 'Layer 4: Doctoral Frontier & Open Barriers', subtitle: '2022–2026 Breakthroughs (~10 People Worldwide)' }
      ];

      const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
      const prereqSet = new Set(activeNode.prerequisites || []);
      const unlockSet = new Set(activeNode.unlocks || []);

      const container = document.getElementById('roadmap-stage-columns');
      container.innerHTML = '';

      stages.forEach(st => {
        if (stageFilter !== 'all' && stageFilter !== st.key) return;

        // Category filter check
        if (categoryFilter === 'spine' && (st.key === '02-advanced-tda' || st.key === '03-beyond-tda' || st.key === '04-research-frontier')) return;
        if (categoryFilter === 'multiverse' && (st.key === '00-prerequisites' || st.key === '01-core-tda')) return;

        const col = document.createElement('div');
        col.className = 'stage-column';
        col.innerHTML = `
          <div class="stage-col-header">
            <h3>${st.title}</h3>
            <span>${st.subtitle}</span>
          </div>
        `;

        const stageNodes = STUDY_PATH_DATA.nodes
          .filter(n => n.stage === st.key)
          .sort((a, b) => a.recommendedOrder - b.recommendedOrder);

        stageNodes.forEach(node => {
          const inTrack = track === 'all' || (node.tracks && node.tracks.includes(track));
          const haystack = [
            node.code, node.title, node.whyLearnFirst,
            ...(node.mathRequired || []), ...(node.recommendedReadings || [])
          ].join(' ').toLowerCase();
          const matchesQuery = !query || haystack.includes(query);

          const card = document.createElement('div');
          let classes = ['roadmap-node'];
          if (node.id === activeNode.id) classes.push('selected');
          else if (prereqSet.has(node.id)) classes.push('prereq-highlight');
          else if (unlockSet.has(node.id)) classes.push('unlock-highlight');
          if (!inTrack || !matchesQuery) classes.push('dimmed');

          card.className = classes.join(' ');
          card.setAttribute('data-node-id', node.id);
          card.onclick = () => selectRoadmapNode(node.id);
          
          const rarityBadge = node.rarityScore >= 5 ? '[Lv 5 · Frontier]' :
                              node.rarityScore === 4 ? '[Lv 4 · Nexus]' :
                              node.rarityScore === 3 ? '[Lv 3 · Master\'s]' :
                              node.rarityScore === 2 ? '[Lv 2 · Core]' : '[Lv 0 · Basic]';

          card.innerHTML = `
            <div class="node-top">
              <span class="node-code">${node.code}</span>
              <span class="node-order">${rarityBadge}</span>
            </div>
            <div class="node-title">${node.title}</div>
            <div style="font-size:0.7rem;color:var(--text-muted);margin-top:0.25rem;">
              Step #${node.recommendedOrder} · ${node.prerequisites ? node.prerequisites.length : 0} prereqs
            </div>
          `;
          col.appendChild(card);
        });

        container.appendChild(col);
      });

      renderRoadmapInspector(activeNode);

      // Render topological Bézier arrows after DOM paint
      requestAnimationFrame(() => {
        renderDagEdges(activeNode);
      });
    }

    function renderRoadmapInspector(node) {
      const panel = document.getElementById('roadmap-inspector');
      const nextNode = node.nextRecommended ? getNodeById(node.nextRecommended) : null;

      const prereqPills = (node.prerequisites || []).length
        ? node.prerequisites.map(pid => {
            const p = getNodeById(pid);
            return p ? `<span class="node-pill" onclick="selectRoadmapNode('${p.id}')">← ${p.code} ${p.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Axiomatic Entry Point — No Prior Repository Module Required</span>';

      const unlockPills = (node.unlocks || []).length
        ? node.unlocks.map(uid => {
            const u = getNodeById(uid);
            return u ? `<span class="node-pill" onclick="selectRoadmapNode('${u.id}')">→ ${u.code} ${u.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Capstone Research Horizon</span>';

      const parallelPills = (node.parallelWith || []).length
        ? node.parallelWith.map(pid => {
            const p = getNodeById(pid);
            return p ? `<span class="node-pill" onclick="selectRoadmapNode('${p.id}')">‖ ${p.code} ${p.title}</span>` : '';
          }).join('')
        : '<span class="tag-chip">Direct sequential prerequisite</span>';

      // Full topological predecessor chain
      const ancestors = computeTopologicalAncestors(node.id);
      const ancestorChainHtml = ancestors.length
        ? ancestors.map(aid => {
            const a = getNodeById(aid);
            return a ? `<span class="node-pill" onclick="selectRoadmapNode('${a.id}')">${a.code}</span>` : '';
          }).join(' <span style="color:var(--text-muted);font-size:0.75rem;">→</span> ')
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

      const stars = '★'.repeat(node.rarityScore || 3) + '☆'.repeat(5 - (node.rarityScore || 3));

      panel.innerHTML = `
        <div class="milestone-header">
          <span class="year-badge">${node.code} · ${node.stageLabel}</span>
          <span class="tag-chip">Recommended Step #${node.recommendedOrder} / 41</span>
        </div>
        <h2>${node.title}</h2>

        <div style="background:var(--bg-secondary);border:1px solid var(--border-color);border-radius:8px;padding:0.75rem;margin:0.75rem 0;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem;">
            <strong style="color:var(--accent-primary);font-size:0.85rem;">${node.layerTitle || 'Theory of Algorithms Stratum'}</strong>
            <span style="color:#f59e0b;letter-spacing:1px;font-size:0.85rem;">${stars}</span>
          </div>
          <div style="font-size:0.78rem;color:var(--text-secondary);">${node.rarity || 'Core Mathematical Curriculum'}</div>
        </div>

        <div class="resource-grid">
          <a class="resource-link-btn" href="${node.resources.readme}">[DOC] Overview</a>
          <a class="resource-link-btn" href="${node.resources.theory}">[THM] Theory &amp; Proofs</a>
          <a class="resource-link-btn" href="${node.resources.problems}">[EX] Problems (Lv 0–5)</a>
          <a class="resource-link-btn" href="${node.resources.solutions}">[SOL] Solutions</a>
          <a class="resource-link-btn" href="${node.resources.python}">[PY] Python Code</a>
          <a class="resource-link-btn" href="${node.resources.slides}">[SLI] HTML Slides</a>
        </div>

        <div class="inspector-section">
          <h4>Why Learn This Here?</h4>
          <p>${node.whyLearnFirst}</p>
        </div>

        <div class="inspector-section">
          <h4>Topological Ancestor Trail (Full Correlative Path)</h4>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.35rem;margin-top:0.35rem;">
            ${ancestorChainHtml}
          </div>
        </div>

        <div class="inspector-section">
          <h4>Direct Upstream Prerequisites</h4>
          <div class="pill-list">${prereqPills}</div>
        </div>

        <div class="inspector-section">
          <h4>Downstream Concepts Unlocked</h4>
          <div class="pill-list">${unlockPills}</div>
        </div>

        <div class="inspector-section">
          <h4>Next Step &amp; Parallel Study</h4>
          <p style="margin-bottom:0.35rem;font-size:0.82rem;">
            <strong>Immediate Next:</strong>
            ${nextNode ? `<a href="javascript:void(0)" onclick="selectRoadmapNode('${nextNode.id}')">${nextNode.code} — ${nextNode.title}</a>` : 'Research Frontier Exploration'}
          </p>
          <div class="pill-list">${parallelPills}</div>
        </div>

        <div class="inspector-section">
          <h4>Required Mathematical Machinery</h4>
          <div class="pill-list">
            ${(node.mathRequired || []).map(m => `<span class="tag-chip">${m}</span>`).join('')}
          </div>
        </div>

        <div class="inspector-section">
          <h4>What to Practice Before Advancing (Mastery Checklist)</h4>
          <ul class="checklist-ul">${checklistHtml}</ul>
        </div>

        <div class="inspector-section">
          <h4>Canonical Books &amp; Papers for This Level</h4>
          <ul class="checklist-ul">
            ${(node.recommendedReadings || []).map(r => `<li>• <span>${r}</span></li>`).join('')}
          </ul>
        </div>
      `;
    }
'''

    # Replace renderRoadmap and renderRoadmapInspector blocks in html
    start_pattern = r'function selectRoadmapNode\(nodeId\)\s*\{'
    end_pattern = r'/\* ==================== TIMELINE RENDERING ==================== \*/'

    m_start = re.search(start_pattern, html)
    m_end = re.search(end_pattern, html)

    if m_start and m_end:
        html = html[:m_start.start()] + new_roadmap_js + '\n    ' + html[m_end.start():]
        print('Successfully replaced renderRoadmap and renderRoadmapInspector!')

    # Add window resize and scroll listener for DAG arrows
    listener_code = '''
    window.addEventListener('resize', () => {
      const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
      renderDagEdges(activeNode);
    });
    const colContainer = document.getElementById('roadmap-stage-columns');
    if (colContainer) {
      colContainer.addEventListener('scroll', () => {
        const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
        renderDagEdges(activeNode);
      });
    }
'''
    if 'renderDagEdges(activeNode);' not in html:
        switch_view_pos = html.find("function switchView(viewName) {")
        if switch_view_pos != -1:
            html = html[:switch_view_pos] + listener_code + '\n    ' + html[switch_view_pos:]

    # In switchView('roadmap'), trigger renderDagEdges after switching
    html = html.replace(
        "if (viewName === 'roadmap') renderRoadmap();",
        "if (viewName === 'roadmap') { renderRoadmap(); setTimeout(() => { const aNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0]; renderDagEdges(aNode); }, 50); }"
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('index.html successfully updated with Topological DAG!')

if __name__ == '__main__':
    main()
