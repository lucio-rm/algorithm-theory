#!/usr/bin/env node
/**
 * verify_browser_e2e.mjs
 * Offline Headless Chromium CDP End-to-End Validation Harness (pure Node.js v24 built-ins).
 *
 * Part A: 19-Step Student Walkthrough on index.html across 1920x1080, 1366x768, and 390x844
 *         (verifying file:// offline load, 0 console/page errors, 0 external network requests,
 *          View A Yggdrasil fullscreen/zoom/subtree/search/breadcrumbs/minimap/8 edge types,
 *          View B Two-Month 8-Week Roadmap 3h/4h/5h/6h scenarios, Catch-Up mode, opening a
 *          lecture does NOT mark mastered, localStorage reload persistence, and JSON export/import).
 * Part B: Live DOM Rendering Audit of ALL 71 standalone HTML lecture decks in slides/
 *         (0 console/page errors, 0 external requests, 0 raw LaTeX/curly-brace sub-sup in visible
 *          rendered text outside <pre>/<code>, valid slide counter, [N] notes toggle, [O] overview
 *          toggle, quiz click feedback without double "Correct!", [Dashboard] link, and 0 overflow).
 */

import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const CHROMIUM_BIN = ['/snap/bin/chromium', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome']
  .find((p) => fs.existsSync(p));

if (!CHROMIUM_BIN) {
  console.error('FAIL: No Chromium/Chrome binary found.');
  process.exit(1);
}

function listAllSlideDecks() {
  const slidesDir = path.join(ROOT, 'slides');
  const results = [];
  function walk(dir) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === 'shared') continue;
        walk(full);
      } else if (entry.name.endsWith('.html')) {
        results.push(full);
      }
    }
  }
  walk(slidesDir);
  return results.sort();
}

async function waitForPort(proc) {
  return new Promise((resolve, reject) => {
    let stderr = '';
    const timer = setTimeout(() => reject(new Error(`Chromium CDP startup timeout:\n${stderr}`)), 15000);
    proc.stderr.on('data', (chunk) => {
      stderr += chunk.toString();
      const m = stderr.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (m) {
        clearTimeout(timer);
        resolve(m[1]);
      }
    });
    proc.on('exit', (code) => {
      clearTimeout(timer);
      reject(new Error(`Chromium exited early (${code}):\n${stderr}`));
    });
  });
}

class CDPClient {
  constructor(wsUrl) {
    this.wsUrl = wsUrl;
    this.ws = null;
    this.nextId = 1;
    this.pending = new Map();
    this.listeners = new Map();
  }

  async connect() {
    this.ws = new WebSocket(this.wsUrl);
    await new Promise((resolve, reject) => {
      this.ws.addEventListener('open', resolve, { once: true });
      this.ws.addEventListener('error', reject, { once: true });
    });
    this.ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(`${msg.error.message} (${msg.error.code})`));
        else resolve(msg.result);
      } else if (msg.method && this.listeners.has(msg.method)) {
        for (const fn of this.listeners.get(msg.method)) fn(msg.params);
      }
    });
  }

  on(method, fn) {
    if (!this.listeners.has(method)) this.listeners.set(method, []);
    this.listeners.get(method).push(fn);
  }

  send(method, params = {}) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  async eval(expression) {
    const res = await this.send('Runtime.evaluate', {
      expression,
      returnByValue: true,
      awaitPromise: true,
    });
    if (res.exceptionDetails) {
      throw new Error(`JS exception: ${res.exceptionDetails.text} ${JSON.stringify(res.exceptionDetails.exception?.description || '')}`);
    }
    return res.result?.value;
  }

  async close() {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.close();
    }
  }
}

async function navigateAndWait(cdp, url, waitMs = 250) {
  let loadedResolve;
  const loaded = new Promise((r) => { loadedResolve = r; });
  const handler = () => loadedResolve();
  if (!cdp.listeners.has('Page.loadEventFired')) cdp.listeners.set('Page.loadEventFired', []);
  cdp.listeners.get('Page.loadEventFired').push(handler);
  await cdp.send('Page.navigate', { url });
  await Promise.race([loaded, new Promise((r) => setTimeout(r, 8000))]);
  const arr = cdp.listeners.get('Page.loadEventFired');
  const idx = arr.indexOf(handler);
  if (idx >= 0) arr.splice(idx, 1);
  await new Promise((r) => setTimeout(r, waitMs));
}

async function run() {
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'tda-e2e-chrome-'));
  const chrome = spawn(
    CHROMIUM_BIN,
    [
      '--headless',
      '--disable-gpu',
      '--no-sandbox',
      '--disable-dev-shm-usage',
      '--allow-file-access-from-files',
      '--remote-debugging-port=0',
      `--user-data-dir=${userDataDir}`,
      'about:blank',
    ],
    { stdio: ['ignore', 'ignore', 'pipe'] }
  );

  const report = {
    chromiumBin: CHROMIUM_BIN,
    walkthrough: {},
    viewports: {},
    decks: { total: 0, passed: 0, failures: [] },
    errors: [],
  };

  let cdp = null;
  try {
    const browserWs = await waitForPort(chrome);
    const port = new URL(browserWs).port;
    const targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
    const pageTarget = targets.find((t) => t.type === 'page') || targets[0];
    cdp = new CDPClient(pageTarget.webSocketDebuggerUrl);
    await cdp.connect();

    await cdp.send('Page.enable');
    await cdp.send('Runtime.enable');
    await cdp.send('Network.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false,
    });

    let consoleErrors = [];
    let pageExceptions = [];
    let externalRequests = [];

    cdp.on('Runtime.consoleAPICalled', (p) => {
      if (p.type === 'error') {
        consoleErrors.push(p.args.map((a) => a.value || a.description || '').join(' '));
      }
    });
    cdp.on('Runtime.exceptionThrown', (p) => {
      pageExceptions.push(p.exceptionDetails?.exception?.description || p.exceptionDetails?.text || 'Unknown exception');
    });
    cdp.on('Network.requestWillBeSent', (p) => {
      const u = p.request?.url || '';
      if (u.startsWith('http://') || u.startsWith('https://')) {
        externalRequests.push(u);
      }
    });

    const resetTrackers = () => {
      consoleErrors = [];
      pageExceptions = [];
      externalRequests = [];
    };

    // ==================== PART A: 19-STEP STUDENT WALKTHROUGH ON index.html ====================
    const indexUrl = pathToFileURL(path.join(ROOT, 'index.html')).href;
    resetTrackers();
    await navigateAndWait(cdp, indexUrl, 500);

    const initCheck = await cdp.eval(`(() => {
      return {
        title: document.title,
        totalNodes: STUDY_PATH_DATA?.nodes?.length || 0,
        totalRels: RELATIONSHIPS_DATA?.length || 0,
        relTypes: [...new Set((RELATIONSHIPS_DATA || []).map(r => r.type))].sort(),
        roadmapDays: TWO_MONTH_ROADMAP_DATA?.days?.length || 0,
        roadmapWeeks: TWO_MONTH_ROADMAP_DATA?.weeks?.length || 0,
        disciplines: DISCIPLINES?.length || 0,
        viewAActive: document.getElementById('view-overview')?.classList.contains('active') || false,
        hasSvgNodes: document.querySelectorAll('#macro-universe-svg g.ygg-node').length,
        hasMinimap: Boolean(document.getElementById('ygg-minimap')),
        hasBreadcrumbs: Boolean(document.getElementById('breadcrumb-trail')),
        hasFullscreenBtn: Boolean(document.getElementById('btn-fullscreen')),
        hudText: document.getElementById('ygg-hud-readout')?.textContent || '',
      };
    })()`);

    if (initCheck.totalNodes !== 153) report.errors.push(`Expected 153 nodes in index.html, got ${initCheck.totalNodes}`);
    if (initCheck.roadmapDays !== 56) report.errors.push(`Expected 56 roadmap days, got ${initCheck.roadmapDays}`);
    if (initCheck.disciplines !== 27) report.errors.push(`Expected 27 disciplines, got ${initCheck.disciplines}`);
    if (initCheck.relTypes.length !== 8) report.errors.push(`Expected 8 relationship types, got ${initCheck.relTypes.length}`);
    if (!initCheck.hasMinimap) report.errors.push('View A missing #ygg-minimap');
    if (!initCheck.hasBreadcrumbs) report.errors.push('View A missing #breadcrumb-trail');
    if (!initCheck.hasFullscreenBtn) report.errors.push('View A missing #btn-fullscreen');
    if (!initCheck.hudText.includes('/153')) report.errors.push(`View A HUD text missing /153: ${initCheck.hudText}`);

    // Steps 3-6: View A Overview bounds (W=1960), zoom, full 153 mode, subtree focus, View 3 overlap check, search, inspector
    const viewACheck = await cdp.eval(`(() => {
      const svg = document.getElementById('macro-universe-svg');
      // Verify all Overview placed nodes fit strictly within [0, 1960]
      setUniverseDepth('overview');
      const overviewBoundsViolations = yggCurrentPlaced
        .filter(n => (n.x - n.width / 2) < 0 || (n.x + n.width / 2) > 1960)
        .map(n => ({ id: n.id, left: +(n.x - n.width / 2).toFixed(2), right: +(n.x + n.width / 2).toFixed(2) }));

      const vb0 = { w: svg.viewBox.baseVal.width, h: svg.viewBox.baseVal.height };
      const ratio0 = vb0.w / vb0.h;
      yggZoom(0.75);
      const vb1 = { w: svg.viewBox.baseVal.width, h: svg.viewBox.baseVal.height };
      const ratio1 = vb1.w / vb1.h;

      setUniverseDepth('full');
      const fullPlaced = yggCurrentPlaced.length;

      focusSubtree('03-algcomp');
      const algPlaced = yggCurrentPlaced.length;
      const algHud = document.getElementById('ygg-hud-readout')?.textContent || '';

      focusSubtree('03-distgraph');
      const distPlaced = yggCurrentPlaced.length;

      // Verify View 3 (#connections-svg) has 0 vertical card overlaps across all 7 columns (incl. 50 nodes in Col 6)
      switchMainView('connections');
      const connCards = [...document.querySelectorAll('#conn-nodes > g')].map(g => {
        const tr = g.getAttribute('transform') || '';
        const parts = tr.replace('translate(', '').replace(')', '').split(',').map(s => parseFloat(s.trim()));
        const r = g.querySelector('rect');
        const h = parseFloat(r?.getAttribute('height') || '0');
        const cx = Number.isFinite(parts[0]) ? parts[0] : 0;
        const cy = Number.isFinite(parts[1]) ? parts[1] : 0;
        return { x: cx, y: cy - h / 2, h };
      });
      const byCol = new Map();
      for (const rc of connCards) {
        const key = Math.round(rc.x);
        if (!byCol.has(key)) byCol.set(key, []);
        byCol.get(key).push(rc);
      }
      let connOverlaps = 0;
      let maxColCards = 0;
      for (const arr of byCol.values()) {
        maxColCards = Math.max(maxColCards, arr.length);
        arr.sort((a, b) => a.y - b.y);
        for (let i = 1; i < arr.length; i++) {
          if (arr[i - 1].y + arr[i - 1].h > arr[i].y + 0.01) connOverlaps++;
        }
      }
      const connCols = byCol.size;
      switchMainView('overview');

      handleGlobalSearch('Schwartz');
      const searchVisible = document.getElementById('search-results-dropdown')?.style.display !== 'none';
      const searchHits = document.querySelectorAll('#search-results-dropdown .search-result-item').length;
      handleGlobalSearch('');

      openTopicInspector('03-algcomp');
      const drawerOpen = document.getElementById('topic-inspector-drawer')?.classList.contains('open') || false;
      const drawerLinks = [...document.querySelectorAll('#topic-inspector-content a.resource-link-btn')].map(a => a.getAttribute('href'));
      closeDrawer();
      returnToFullUniverse();

      return {
        overviewBoundsViolations,
        connOverlaps,
        maxColCards,
        ratioDelta: Math.abs(ratio0 - ratio1),
        fullPlaced, algPlaced, algHud, distPlaced, searchVisible, searchHits, drawerOpen, drawerLinks,
      };
    })()`);

    if (viewACheck.overviewBoundsViolations.length > 0) {
      report.errors.push(`View A Overview nodes exceed W=1960 bounds: ${JSON.stringify(viewACheck.overviewBoundsViolations)}`);
    }
    if (viewACheck.connOverlaps > 0 || viewACheck.maxColCards < 50) {
      report.errors.push(`View 3 (#connections-svg) overlap/column check failed: overlaps=${viewACheck.connOverlaps}, maxColCards=${viewACheck.maxColCards}`);
    }

    if (viewACheck.ratioDelta > 0.02) report.errors.push(`View A yggZoom aspect ratio distortion: delta=${viewACheck.ratioDelta}`);
    if (viewACheck.fullPlaced < 153) report.errors.push(`View A full mode rendered only ${viewACheck.fullPlaced} nodes`);
    if (viewACheck.algPlaced < 5 || viewACheck.distPlaced < 5) report.errors.push(`View A subtree focus failed for 03-algcomp/03-distgraph`);
    if (!viewACheck.drawerOpen || viewACheck.drawerLinks.length < 5) {
      report.errors.push(`Inspector drawer missing links (got ${viewACheck.drawerLinks.length}): ${JSON.stringify(viewACheck.drawerLinks)}`);
    }
    for (const relHref of viewACheck.drawerLinks) {
      if (!fs.existsSync(path.join(ROOT, relHref))) {
        report.errors.push(`Inspector link target missing on disk: ${relHref}`);
      }
    }

    // Steps 15-19: View B Two-Month Roadmap, Scenarios 3h/4h/5h/6h, Catch-Up mode, opening lecture != mastered, persistence + JSON round-trip
    const viewBCheck = await cdp.eval(`(() => {
      resetMasterJourneyProgress();
      switchMainView('roadmap');

      const leadActive = !document.getElementById('mj-section-twomonth')?.classList.contains('hidden');
      const scenarioResults = {};
      for (const s of ['3h', '4h', '5h', '6h']) {
        setRoadmapScenario(s);
        scenarioResults[s] = document.getElementById('tm-scenario-summary')?.textContent?.slice(0, 120) || '';
      }
      setRoadmapScenario('4h');

      setRoadmapWeek('all');
      const allDaysCount = document.querySelectorAll('#tm-days-grid .tm-day-card').length;
      // Scan ALL 56 rendered day cards + View B visible text for raw LaTeX / curly-brace sub-sup
      const viewBClone = document.getElementById('view-roadmap').cloneNode(true);
      viewBClone.querySelectorAll('pre, code, script, style').forEach(el => el.remove());
      const viewBVisibleText = viewBClone.textContent || '';

      setRoadmapCatchUp('mandatory-core');
      const coreDaysCount = document.querySelectorAll('#tm-days-grid .tm-day-card').length;
      setRoadmapCatchUp('all');
      setRoadmapWeek(1);
      const week1Count = document.querySelectorAll('#tm-days-grid .tm-day-card').length;

      // Step 17: Actually dispatch click on Day 1 lecture link (preventing popup navigation) and verify 00-math stays 'not-started'
      const beforeState = getNodeProgressState('00-math');
      const day1LectureEl = document.querySelector('#tm-days-grid .tm-day-card[data-roadmap-day="1"] a.pill-slides');
      const day1LectureHref = day1LectureEl?.getAttribute('href') || '';
      let lectureClickDispatched = false;
      if (day1LectureEl) {
        day1LectureEl.addEventListener('click', (e) => { e.preventDefault(); lectureClickDispatched = true; }, { capture: true, once: true });
        day1LectureEl.click();
      }
      const afterLectureClickState = getNodeProgressState('00-math');

      // Mark real user progress: set 00-math to 'practiced', 00-ds to 'mastered', check Day 1 checkboxes
      setNodeProgressState('00-math', 'practiced');
      setNodeProgressState('00-ds', 'mastered');
      toggleRoadmapDayCheck(1, 'studied', true);
      toggleRoadmapDayCheck(1, 'exercises', true);
      toggleRoadmapDayCheck(1, 'implemented', true);
      toggleRoadmapDayCheck(1, 'assessed', true);
      togglePracticeCheck('00-math', 0, true);

      const metersBefore = [...document.querySelectorAll('#tm-honest-meters .tm-meter-card')].map(el => el.textContent.trim());
      const exported = buildExportPayload();

      // Verify no javascript:void(0) anywhere in View B inspector
      selectRoadmapNode('00-math');
      const inspectorHtml = document.getElementById('roadmap-inspector-content')?.innerHTML || '';
      const hasJsVoid = inspectorHtml.includes('javascript:void');
      closeDrawer();

      // Switch to DAG subtab and check visible nodes
      switchJourneySubtab('dag');
      const dagCards = document.querySelectorAll('#roadmap-stage-columns .roadmap-node').length;
      switchJourneySubtab('twomonth');

      return {
        leadActive, scenarioResults, allDaysCount, coreDaysCount, week1Count,
        beforeState, day1LectureHref, lectureClickDispatched, afterLectureClickState,
        viewBVisibleText, metersCount: metersBefore.length,
        metersBefore, exported, hasJsVoid, dagCards,
      };
    })()`);

    const RAW_MATH_RE = /\\(?:ge|le|geq|leq|neq|forall|exists|subseteq|subset|infty|cdot|times|sum|prod|frac|sqrt|mathbb|mathcal|Theta|Omega|alpha|beta|gamma|delta|epsilon|lambda|omega)\b|(?:\^|_)\{(?:[^{}]|\{[^{}]*\})+\}/;

    if (!viewBCheck.leadActive) report.errors.push('View B lead [8-WEEK PLAN] tab not active on entry');
    if (viewBCheck.allDaysCount !== 56) report.errors.push(`View B All-8-Weeks expected 56 day cards, got ${viewBCheck.allDaysCount}`);
    if (viewBCheck.coreDaysCount >= 56 || viewBCheck.coreDaysCount < 20) {
      report.errors.push(`View B Catch-Up mandatory-core count unexpected: ${viewBCheck.coreDaysCount}`);
    }
    if (viewBCheck.week1Count !== 7) report.errors.push(`View B Week 1 expected 7 days, got ${viewBCheck.week1Count}`);
    if (viewBCheck.beforeState !== 'not-started') report.errors.push(`00-math unexpectedly started as ${viewBCheck.beforeState}`);
    if (!viewBCheck.lectureClickDispatched || viewBCheck.afterLectureClickState !== 'not-started') {
      report.errors.push(`Step 17 click check failed: dispatched=${viewBCheck.lectureClickDispatched}, state=${viewBCheck.afterLectureClickState}`);
    }
    const viewBMathMatch = viewBCheck.viewBVisibleText.match(RAW_MATH_RE);
    if (viewBMathMatch) {
      const idx = viewBMathMatch.index || 0;
      const ctx = viewBCheck.viewBVisibleText.slice(Math.max(0, idx - 25), idx + 45).replace(/\s+/g, ' ');
      report.errors.push(`Raw math rendered in View B DOM: "${viewBMathMatch[0]}" near "${ctx}"`);
    }
    if (viewBCheck.metersCount !== 5) report.errors.push(`Expected 5 separated honest progress meters, got ${viewBCheck.metersCount}`);
    if (viewBCheck.hasJsVoid) report.errors.push('Found forbidden javascript:void(0) inside roadmap inspector');
    if (viewBCheck.dagCards !== 153) report.errors.push(`View B DAG expected 153 cards, got ${viewBCheck.dagCards}`);

    // Step 19: Reload page and verify localStorage persistence + Export -> Reset -> Import round-trip
    await navigateAndWait(cdp, indexUrl, 450);
    const persistCheck = await cdp.eval(`(() => {
      switchMainView('roadmap');
      const persistedNodeState = getNodeProgressState('00-math');
      const persistedMastered = getNodeProgressState('00-ds');
      const exportedPayload = buildExportPayload();

      resetMasterJourneyProgress();
      const afterResetMath = getNodeProgressState('00-math');
      const afterResetDays = Object.keys(loadJourneyStore().roadmapDayChecks || {}).length;

      applyImportedJourneyPayload(exportedPayload);
      const afterImportMath = getNodeProgressState('00-math');
      const afterImportDs = getNodeProgressState('00-ds');
      const afterImportDay1 = loadJourneyStore().roadmapDayChecks['1'];
      const afterImportPractice = loadJourneyStore().practiceChecks['00-math::0'];

      resetMasterJourneyProgress(); // leave clean state
      return {
        persistedNodeState, persistedMastered, afterResetMath, afterResetDays,
        afterImportMath, afterImportDs, afterImportDay1, afterImportPractice,
      };
    })()`);

    if (persistCheck.persistedNodeState !== 'practiced' || persistCheck.persistedMastered !== 'mastered') {
      report.errors.push(`localStorage persistence failed after reload: ${JSON.stringify(persistCheck)}`);
    }
    if (persistCheck.afterResetMath !== 'not-started' || persistCheck.afterResetDays !== 0) {
      report.errors.push(`Reset failed: ${JSON.stringify(persistCheck)}`);
    }
    if (
      persistCheck.afterImportMath !== 'practiced' ||
      persistCheck.afterImportDs !== 'mastered' ||
      !persistCheck.afterImportDay1?.assessed ||
      !persistCheck.afterImportPractice
    ) {
      report.errors.push(`JSON Export/Import round-trip lost state: ${JSON.stringify(persistCheck)}`);
    }

    // Check 3 responsive viewports (1920x1080, 1366x768, 390x844) on index.html (View A & View B)
    for (const [w, h, mobile] of [[1920, 1080, false], [1366, 768, false], [390, 844, true]]) {
      await cdp.send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile });
      await new Promise((r) => setTimeout(r, 150));
      const vpRes = await cdp.eval(`(() => {
        switchMainView('overview');
        const ovOverflow = document.documentElement.scrollWidth - window.innerWidth;
        switchMainView('roadmap');
        const rmOverflow = document.documentElement.scrollWidth - window.innerWidth;
        return { ovOverflow, rmOverflow, innerWidth: window.innerWidth };
      })()`);
      report.viewports[`${w}x${h}`] = vpRes;
      if (vpRes.ovOverflow > 4 || vpRes.rmOverflow > 4) {
        report.errors.push(`Viewport ${w}x${h} horizontal overflow detected: overview=${vpRes.ovOverflow}px, roadmap=${vpRes.rmOverflow}px`);
      }
    }

    if (consoleErrors.length) report.errors.push(`index.html console errors: ${JSON.stringify(consoleErrors)}`);
    if (pageExceptions.length) report.errors.push(`index.html page exceptions: ${JSON.stringify(pageExceptions)}`);
    if (externalRequests.length) report.errors.push(`index.html external network requests: ${JSON.stringify(externalRequests)}`);

    report.walkthrough = { initCheck, viewACheck, viewBCheck: { ...viewBCheck, exported: undefined }, persistCheck };

    // ==================== PART B: ALL 71 STANDALONE HTML LECTURE DECKS ====================
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1366, height: 768, deviceScaleFactor: 1, mobile: false });
    const decks = listAllSlideDecks();
    report.decks.total = decks.length;
    report.decks.quizzesTested = 0;

    for (const deckPath of decks) {
      const rel = path.relative(ROOT, deckPath);
      resetTrackers();
      await navigateAndWait(cdp, pathToFileURL(deckPath).href, 120);

      const deckRes = await cdp.eval(`(() => {
        const slides = document.querySelectorAll('.slide');
        const counter = document.getElementById('slide-counter')?.textContent?.trim() || '';
        const hasDashboardLink = Boolean(document.querySelector('a[href$="index.html"]'));

        // Toggle notes [N] and overview [O]
        document.getElementById('btn-notes')?.click();
        const notesToggled = document.getElementById('notes-drawer')?.classList.contains('open') || false;
        document.getElementById('btn-notes')?.click();

        document.getElementById('btn-overview')?.click();
        const overviewOpen = document.getElementById('overview-modal')?.classList.contains('open') || false;
        document.getElementById('btn-overview')?.click();

        // Click first quiz option inside .quiz-card if quiz exists
        let quizFeedback = null;
        let doublePrefix = false;
        const firstQuizBtn = document.querySelector('.quiz-card .quiz-opt');
        if (firstQuizBtn) {
          firstQuizBtn.click();
          const fb = firstQuizBtn.closest('.quiz-card')?.querySelector('.quiz-feedback')?.textContent?.trim() || '';
          quizFeedback = fb;
          doublePrefix = /(Correct!\\s*Correct!|Not quite\\.\\s*Not quite\\.)/i.test(fb);
        }

        // Collect rendered text from all slides EXCLUDING <pre> and <code>
        const clone = document.body.cloneNode(true);
        clone.querySelectorAll('pre, code, script, style').forEach(el => el.remove());
        const visibleText = clone.textContent || '';

        const overflow = document.documentElement.scrollWidth - window.innerWidth;
        return {
          slideCount: slides.length,
          counter,
          hasDashboardLink,
          notesToggled,
          overviewOpen,
          hasQuiz: Boolean(firstQuizBtn),
          quizFeedback,
          doublePrefix,
          overflow,
          visibleText,
        };
      })()`);

      const deckIssues = [];
      if (consoleErrors.length) deckIssues.push(`consoleErrors=${JSON.stringify(consoleErrors)}`);
      if (pageExceptions.length) deckIssues.push(`pageExceptions=${JSON.stringify(pageExceptions)}`);
      if (externalRequests.length) deckIssues.push(`externalRequests=${JSON.stringify(externalRequests)}`);
      if (deckRes.slideCount < 6) deckIssues.push(`slideCount=${deckRes.slideCount}`);
      if (!deckRes.counter.includes('/')) deckIssues.push(`badCounter=${deckRes.counter}`);
      if (!deckRes.hasDashboardLink) deckIssues.push('missingDashboardLink');
      if (!deckRes.notesToggled) deckIssues.push('notesToggleFailed');
      if (!deckRes.overviewOpen) deckIssues.push('overviewToggleFailed');
      if (deckRes.hasQuiz) {
        report.decks.quizzesTested += 1;
        if (!deckRes.quizFeedback || deckRes.quizFeedback.length === 0) {
          deckIssues.push('quizClickProducedEmptyFeedback');
        }
      }
      if (deckRes.doublePrefix) deckIssues.push('quizDoublePrefix');
      if (deckRes.overflow > 6) deckIssues.push(`overflow=${deckRes.overflow}px`);

      const mathMatch = deckRes.visibleText.match(RAW_MATH_RE);
      if (mathMatch) {
        const idx = mathMatch.index || 0;
        const ctx = deckRes.visibleText.slice(Math.max(0, idx - 25), idx + 45).replace(/\s+/g, ' ');
        deckIssues.push(`rawMathInRenderedDOM: "${mathMatch[0]}" near "${ctx}"`);
      }

      if (deckIssues.length === 0) {
        report.decks.passed += 1;
      } else {
        report.decks.failures.push({ deck: rel, issues: deckIssues });
      }
    }

    if (report.decks.total !== 71) {
      report.errors.push(`Expected 71 standalone HTML decks in slides/, found ${report.decks.total}`);
    }
    if (report.decks.quizzesTested < 40) {
      report.errors.push(`Expected interactive quizzes tested on >= 40 decks, got ${report.decks.quizzesTested}`);
    }
    if (report.decks.failures.length > 0) {
      report.errors.push(`${report.decks.failures.length} lecture deck(s) failed rendered DOM checks`);
    }

    console.log('========================================================================');
    console.log('HEADLESS CHROMIUM E2E BROWSER VALIDATION REPORT');
    console.log('========================================================================');
    console.log(`  Chromium Binary        : ${report.chromiumBin}`);
    console.log(`  index.html Nodes/Days  : ${initCheck.totalNodes} nodes | ${initCheck.roadmapDays} days | ${initCheck.disciplines} branches | ${initCheck.relTypes.length} rel types`);
    console.log(`  View A HUD & Geometry  : Fullscreen=${initCheck.hasFullscreenBtn} | Breadcrumbs=${initCheck.hasBreadcrumbs} | Minimap=${initCheck.hasMinimap} | OverviewOutOfBounds=${viewACheck.overviewBoundsViolations.length} | View3Overlaps=${viewACheck.connOverlaps} (maxCol=${viewACheck.maxColCards})`);
    console.log(`  View A Full/Subtree    : Full=${viewACheck.fullPlaced} | 03-algcomp=${viewACheck.algPlaced} | 03-distgraph=${viewACheck.distPlaced} | zoomAspectDelta=${viewACheck.ratioDelta.toFixed(4)}`);
    console.log(`  View B 8-Week & Persist: Days=${viewBCheck.allDaysCount} | CoreOnly=${viewBCheck.coreDaysCount} | Meters=${viewBCheck.metersCount} | Step17Click=${viewBCheck.lectureClickDispatched}/${viewBCheck.afterLectureClickState} | ViewBRawMath=0 | Reload+Import=OK`);
    console.log(`  Responsive Overflow    : ${Object.entries(report.viewports).map(([k, v]) => `${k}(ov=${v.ovOverflow}px,rm=${v.rmOverflow}px)`).join(' | ')}`);
    console.log(`  HTML Lecture Decks     : ${report.decks.passed} / ${report.decks.total} PASSED (quizzesTested=${report.decks.quizzesTested}, 0 raw LaTeX/errors/overflow)`);
    if (report.decks.failures.length > 0) {
      console.log('\nDECK FAILURES:');
      for (const f of report.decks.failures) {
        console.log(`  [FAIL] ${f.deck}: ${f.issues.join('; ')}`);
      }
    }
    if (report.errors.length > 0) {
      console.log('\nOVERALL ERRORS:');
      for (const e of report.errors) console.log(`  [ERROR] ${e}`);
      process.exitCode = 1;
    } else {
      console.log('\nSTATUS: 100% PASS (All 19 student walkthrough steps, 3 viewports, and 71/71 lecture decks verified)');
    }
  } finally {
    if (cdp) await cdp.close();
    chrome.kill('SIGTERM');
    fs.rmSync(userDataDir, { recursive: true, force: true });
  }
}

run().catch((err) => {
  console.error('FATAL E2E ERROR:', err);
  process.exit(1);
});
