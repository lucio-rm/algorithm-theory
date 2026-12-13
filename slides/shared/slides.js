/**
 * THEORY OF ALGORITHMS — ACADEMIC HTML PRESENTATION CONTROLLER (slides.js)
 * Zero External Dependencies · 100% Offline · Keyboard, Touch, Fragments,
 * Overview Grid [O], Pedagogical Notes [N], Theme Switcher [T], Quiz Engine
 */
(function () {
  'use strict';

  const STORAGE_THEME_KEY = 'tda_slides_theme';

  class PresentationController {
    constructor() {
      this.slides = Array.from(document.querySelectorAll('section.slide'));
      this.currentIndex = 0;
      this.notesOpen = false;
      this.overviewOpen = false;

      if (this.slides.length === 0) return;

      this.initTheme();
      this.ensureAuxiliaryDOM();
      this.renderMathTypography();
      this.bindElements();
      this.highlightCodeBlocks();
      this.initQuizzes();
      this.bindEvents();

      // Check URL hash (#slide-3)
      const hashMatch = window.location.hash.match(/^#slide-(\d+)$/);
      if (hashMatch) {
        const idx = parseInt(hashMatch[1], 10) - 1;
        if (idx >= 0 && idx < this.slides.length) {
          this.currentIndex = idx;
        }
      }

      this.render();
    }

    initTheme() {
      let saved = null;
      try {
        saved = localStorage.getItem(STORAGE_THEME_KEY);
      } catch (_) {}
      const theme = saved === 'light' || saved === 'dark' ? saved : 'dark';
      document.documentElement.setAttribute('data-theme', theme);
    }

    toggleTheme() {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try {
        localStorage.setItem(STORAGE_THEME_KEY, next);
      } catch (_) {}
      this.updateThemeButton(next);
    }

    updateThemeButton(theme) {
      if (!this.btnTheme) return;
      const modeLabel = theme === 'dark' ? 'Light [T]' : 'Dark [T]';
      this.btnTheme.textContent = modeLabel;
    }

    ensureAuxiliaryDOM() {
      // Ensure a one-click Dashboard Home link exists in the deck toolbar
      const toolbarControls = document.querySelector('.toolbar-controls');
      if (toolbarControls && !document.querySelector('a[href$="index.html"]')) {
        const homeLink = document.createElement('a');
        homeLink.className = 'tb-btn';
        homeLink.href = '../../index.html';
        homeLink.id = 'btn-dashboard-home';
        homeLink.title = 'Return to Theory of Algorithms Dashboard (View A & View B)';
        homeLink.style.textDecoration = 'none';
        homeLink.textContent = '⌂ Dashboard';
        toolbarControls.insertBefore(homeLink, toolbarControls.firstChild);
      }

      // Ensure Notes Drawer exists and has valid content/close controls
      let drawer = document.getElementById('notes-drawer');
      if (!drawer) {
        drawer = document.createElement('div');
        drawer.id = 'notes-drawer';
        drawer.className = 'notes-drawer';
        drawer.innerHTML = `
          <div class="notes-drawer-header">
            <span>Pedagogical &amp; Speaker Notes (Press [N] to toggle)</span>
            <button type="button" class="tb-btn" id="btn-close-notes">Close [Esc]</button>
          </div>
          <div class="notes-drawer-content" id="notes-drawer-content"></div>
        `;
        document.body.appendChild(drawer);
      } else if (!drawer.querySelector('#notes-drawer-content')) {
        const legacyContent = drawer.querySelector('#notes-content, .notes-content');
        if (legacyContent) {
          legacyContent.id = 'notes-drawer-content';
          legacyContent.classList.add('notes-drawer-content');
        } else {
          const contentEl = document.createElement('div');
          contentEl.id = 'notes-drawer-content';
          contentEl.className = 'notes-drawer-content';
          drawer.appendChild(contentEl);
        }
      }

      // Ensure Overview Modal exists
      let modal = document.getElementById('overview-modal');
      if (!modal) {
        modal = document.createElement('div');
        modal.id = 'overview-modal';
        modal.className = 'overview-modal';
        const staleGrid = document.getElementById('overview-grid');
        if (staleGrid) staleGrid.remove();
        modal.innerHTML = `
          <div class="overview-top">
            <h2>Slide Overview Grid (${this.slides.length} Slides)</h2>
            <button type="button" class="tb-btn" id="btn-close-overview">Close [Esc / O]</button>
          </div>
          <div class="overview-grid" id="overview-grid"></div>
        `;
        document.body.appendChild(modal);
      }
    }

    bindElements() {
      this.btnPrev = document.getElementById('btn-prev');
      this.btnNext = document.getElementById('btn-next');
      this.btnReveal = document.getElementById('btn-reveal');
      this.btnOverview = document.getElementById('btn-overview');
      this.btnNotes = document.getElementById('btn-notes');
      this.btnTheme = document.getElementById('btn-theme');
      this.counterEl = document.getElementById('slide-counter');
      this.progressEl = document.getElementById('progress-fill');

      this.notesDrawer = document.getElementById('notes-drawer');
      this.notesContent = document.getElementById('notes-drawer-content') || document.getElementById('notes-content');
      this.btnCloseNotes = document.getElementById('btn-close-notes') || document.getElementById('btn-notes-close');

      this.overviewModal = document.getElementById('overview-modal');
      this.overviewGrid = document.getElementById('overview-grid');
      this.btnCloseOverview = document.getElementById('btn-close-overview');

      this.buildOverviewCards();
      this.updateThemeButton(document.documentElement.getAttribute('data-theme') || 'dark');
    }

    getMathSymbolMap() {
      return [
        [/\\not\\le_T(?![a-zA-Z])/g, '≰_T'],
        [/\\not\\le(?![a-zA-Z])/g, '≰'],
        [/\\le_p(?![a-zA-Z])|\\le_P(?![a-zA-Z])|\\le_\{p\}/g, '≤<sub>p</sub>'],
        [/\\equiv_P(?![a-zA-Z])|\\equiv_p(?![a-zA-Z])/g, '≡<sub>P</sub>'],
        [/\\le(?![a-zA-Z])|\\leq(?![a-zA-Z])/g, '≤'],
        [/\\ge(?![a-zA-Z])|\\geq(?![a-zA-Z])/g, '≥'],
        [/\\ne(?![a-zA-Z])|\\neq(?![a-zA-Z])/g, '≠'],
        [/\\notin(?![a-zA-Z])/g, '∉'],
        [/\\in(?![a-zA-Z])/g, '∈'],
        [/\\text\{([^}]+)\}/g, '$1'],
        [/\\mathbf\{([^}]+)\}/g, '$1'],
        [/\\mathrm\{([^}]+)\}/g, '$1'],
        [/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, '($1 / $2)'],
        [/\\sqrt\{([^{}]+)\}/g, '√($1)'],
        [/\\quad|\\qquad|\\[,;:!]/g, ' '],
        [/\\max(?![a-zA-Z])/g, 'max'],
        [/\\min(?![a-zA-Z])/g, 'min'],
        [/\\log(?![a-zA-Z])/g, 'log'],
        [/\\ln(?![a-zA-Z])/g, 'ln'],
        [/\\exp(?![a-zA-Z])/g, 'exp'],
        [/\\limsup(?![a-zA-Z])/g, 'lim sup'],
        [/\\liminf(?![a-zA-Z])/g, 'lim inf'],
        [/\\lim(?![a-zA-Z])/g, 'lim'],
        [/\\left\s*([(\[{|.])?/g, '$1'],
        [/\\right\s*([)\]}|.])?/g, '$1'],
        [/\\subsetneq(?![a-zA-Z])/g, '⊊'],
        [/\\subseteq(?![a-zA-Z])/g, '⊆'],
        [/\\subset(?![a-zA-Z])/g, '⊂'],
        [/\\cup(?![a-zA-Z])/g, '∪'],
        [/\\cap(?![a-zA-Z])/g, '∩'],
        [/\\setminus(?![a-zA-Z])/g, ' ∖ '],
        [/\\emptyset(?![a-zA-Z])/g, '∅'],
        [/\\forall(?![a-zA-Z])/g, '∀'],
        [/\\exists(?![a-zA-Z])/g, '∃'],
        [/\\leftrightarrow(?![a-zA-Z])/g, '↔'],
        [/\\to(?![a-zA-Z])|\\rightarrow(?![a-zA-Z])/g, '→'],
        [/\\leftarrow(?![a-zA-Z])|\\gets(?![a-zA-Z])/g, '←'],
        [/\\implies(?![a-zA-Z])|\\Rightarrow(?![a-zA-Z])/g, '⇒'],
        [/\\iff(?![a-zA-Z])|\\Leftrightarrow(?![a-zA-Z])/g, '⇔'],
        [/\\cdot(?![a-zA-Z])/g, '·'],
        [/\\times(?![a-zA-Z])/g, '×'],
        [/\\pm(?![a-zA-Z])/g, '±'],
        [/\\infty(?![a-zA-Z])/g, '∞'],
        [/\\sum(?![a-zA-Z])/g, '∑'],
        [/\\prod(?![a-zA-Z])/g, '∏'],
        [/\\Theta(?![a-zA-Z])/g, 'Θ'],
        [/\\Omega(?![a-zA-Z])/g, 'Ω'],
        [/\\Sigma(?![a-zA-Z])/g, 'Σ'],
        [/\\Phi(?![a-zA-Z])/g, 'Φ'],
        [/\\Delta(?![a-zA-Z])/g, 'Δ'],
        [/\\Lambda(?![a-zA-Z])/g, 'Λ'],
        [/\\Pi(?![a-zA-Z])/g, 'Π'],
        [/\\alpha(?![a-zA-Z])/g, 'α'],
        [/\\beta(?![a-zA-Z])/g, 'β'],
        [/\\gamma(?![a-zA-Z])/g, 'γ'],
        [/\\delta(?![a-zA-Z])/g, 'δ'],
        [/\\varepsilon(?![a-zA-Z])|\\epsilon(?![a-zA-Z])/g, 'ε'],
        [/\\lambda(?![a-zA-Z])/g, 'λ'],
        [/\\mu(?![a-zA-Z])/g, 'μ'],
        [/\\pi(?![a-zA-Z])/g, 'π'],
        [/\\sigma(?![a-zA-Z])/g, 'σ'],
        [/\\tau(?![a-zA-Z])/g, 'τ'],
        [/\\phi(?![a-zA-Z])/g, 'φ'],
        [/\\chi(?![a-zA-Z])/g, 'χ'],
        [/\\omega(?![a-zA-Z])/g, 'ω'],
        [/\\equiv(?![a-zA-Z])/g, '≡'],
        [/\\approx(?![a-zA-Z])/g, '≈'],
        [/\\lor(?![a-zA-Z])/g, '∨'],
        [/\\neg(?![a-zA-Z])/g, '¬'],
        [/\\vdash(?![a-zA-Z])/g, '⊢'],
        [/\\nvdash(?![a-zA-Z])/g, '⊬'],
        [/\\square(?![a-zA-Z])/g, '□'],
        [/\\downarrow(?![a-zA-Z])/g, '↓'],
        [/\\oplus(?![a-zA-Z])/g, '⊕'],
        [/\\otimes(?![a-zA-Z])/g, '⊗'],
        [/\\ll(?![a-zA-Z])/g, '≪'],
        [/\\gg(?![a-zA-Z])/g, '≫'],
        [/\\langle(?![a-zA-Z])/g, '⟨'],
        [/\\rangle(?![a-zA-Z])/g, '⟩'],
        [/\\ulcorner(?![a-zA-Z])/g, '⌜'],
        [/\\urcorner(?![a-zA-Z])/g, '⌝'],
        [/\\partial(?![a-zA-Z])/g, '∂'],
        [/\\dots(?![a-zA-Z])/g, '…'],
        [/\\pmod\s*\{([^}]+)\}/g, '(mod $1)'],
        [/\\pmod\s+([A-Za-z0-9_]+)/g, '(mod $1)'],
        [/\\tilde\{O\}/g, 'Õ'],
        [/\\tilde(?![a-zA-Z])/g, '~'],
        [/\\gcd(?![a-zA-Z])/g, 'gcd'],
        [/\\det(?![a-zA-Z])/g, 'det'],
        [/\\\{/g, '{'],
        [/\\\}/g, '}'],
        [/\\mathcal\{O\}\(([^)]+)\)/g, 'O($1)'],
        [/\\mathcal\{([A-Za-z0-9]+)\}/g, '$1'],
        [/\\mathbb\{R\}/g, 'ℝ'],
        [/\\mathbb\{N\}/g, 'ℕ'],
        [/\\mathbb\{Z\}/g, 'ℤ'],
        [/\\mathbb\{Q\}/g, 'ℚ'],
        [/\\mathbb\{C\}/g, 'ℂ'],
        [/\\mathbb\{E\}/g, '𝔼']
      ];
    }

    formatMathHTML(rawText) {
      const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
      let out = esc(String(rawText || ''));
      for (const [pattern, replacement] of this.getMathSymbolMap()) {
        out = out.replace(pattern, replacement);
      }
      out = out.replace(/\^\{([^{}]+)\}/g, '<sup>$1</sup>');
      out = out.replace(/_\{([^{}]+)\}/g, '<sub>$1</sub>');
      out = out.replace(/([A-Za-z0-9)\]}α-ωΑ-Ω])\^([0-9]+|[nkmtijdc*+-])(?![A-Za-z0-9_])/g, '$1<sup>$2</sup>');
      out = out.replace(/(?<![A-Za-z0-9_/.:-])([A-Za-zα-ωΑ-Ω])_([0-9]+|[ijknmrt])(?![A-Za-z0-9_.-])/g, '$1<sub>$2</sub>');
      return out;
    }

    renderMathTypography() {
      const symbolMap = this.getMathSymbolMap();
      const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

      const walkTextNodes = (element) => {
        if (!element || element.nodeType === Node.COMMENT_NODE) return;
        const tag = element.tagName ? element.tagName.toUpperCase() : '';
        if (tag === 'SCRIPT' || tag === 'STYLE' || tag === 'CODE' || tag === 'PRE' || tag === 'SVG') return;

        if (element.nodeType === Node.TEXT_NODE) {
          let text = element.nodeValue;
          if (!text || (!text.includes('$') && !text.includes('\\') && !text.includes('^{') && !text.includes('_{'))) return;

          if (text.includes('$') && /(?<![a-zA-Z0-9\\])\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?![a-zA-Z0-9])/.test(text)) {
            const span = document.createElement('span');
            let html = esc(text).replace(/(?<![a-zA-Z0-9\\])\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?![a-zA-Z0-9])/g, (_match, inner) => {
              let clean = inner;
              for (const [pattern, replacement] of symbolMap) {
                clean = clean.replace(pattern, replacement);
              }
              clean = clean.replace(/\^\{([^{}]+)\}/g, '<sup>$1</sup>');
              clean = clean.replace(/\^([0-9a-zA-Z])/g, '<sup>$1</sup>');
              clean = clean.replace(/_\{([^{}]+)\}/g, '<sub>$1</sub>');
              clean = clean.replace(/_([0-9a-zA-Z])/g, '<sub>$1</sub>');
              return `<span class="math">${clean}</span>`;
            });
            span.innerHTML = html;
            if (element.parentNode) {
              element.parentNode.replaceChild(span, element);
            }
          } else if (text.includes('^{') || text.includes('_{')) {
            const span = document.createElement('span');
            span.innerHTML = this.formatMathHTML(text);
            if (element.parentNode) {
              element.parentNode.replaceChild(span, element);
            }
          } else {
            for (const [pattern, replacement] of symbolMap) {
              text = text.replace(pattern, replacement);
            }
            element.nodeValue = text;
          }
          return;
        }

        const children = Array.from(element.childNodes);
        for (const child of children) {
          walkTextNodes(child);
        }
      };

      walkTextNodes(document.body);
    }

    buildOverviewCards() {
      if (!this.overviewGrid) return;
      this.overviewGrid.innerHTML = '';
      this.slides.forEach((slide, idx) => {
        const titleEl = slide.querySelector('h1, h2');
        const tagEl = slide.querySelector('.slide-tag, .lecture-kicker');
        const frags = slide.querySelectorAll('.fragment').length;

        const card = document.createElement('div');
        card.className = 'overview-card';
        card.dataset.index = String(idx);
        card.innerHTML = `
          <div class="ov-num">Slide ${idx + 1} / ${this.slides.length}${ tagEl ? ' · ' + tagEl.textContent : '' }</div>
          <div class="ov-title">${titleEl ? titleEl.textContent : 'Slide ' + (idx + 1)}</div>
          <div class="ov-meta">${frags > 0 ? frags + ' progressive step(s)' : 'Direct view'}</div>
        `;
        card.addEventListener('click', () => {
          this.goToSlide(idx, true);
          this.toggleOverview(false);
        });
        this.overviewGrid.appendChild(card);
      });
    }

    getFragments(slideIndex = this.currentIndex) {
      const slide = this.slides[slideIndex];
      if (!slide) return [];
      return Array.from(slide.querySelectorAll('.fragment'));
    }

    nextStepOrSlide() {
      const frags = this.getFragments();
      const nextHidden = frags.find((el) => !el.classList.contains('visible'));
      if (nextHidden) {
        nextHidden.classList.add('visible');
        nextHidden.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        this.updateControls();
        return;
      }
      if (this.currentIndex < this.slides.length - 1) {
        this.currentIndex += 1;
        this.render();
      }
    }

    prevStepOrSlide() {
      const frags = this.getFragments();
      const visibleFrags = frags.filter((el) => el.classList.contains('visible'));
      if (visibleFrags.length > 0) {
        visibleFrags[visibleFrags.length - 1].classList.remove('visible');
        this.updateControls();
        return;
      }
      if (this.currentIndex > 0) {
        this.currentIndex -= 1;
        this.render();
      }
    }

    revealAllFragmentsOnCurrentSlide() {
      const frags = this.getFragments();
      const nextHidden = frags.find((el) => !el.classList.contains('visible'));
      if (nextHidden) {
        nextHidden.classList.add('visible');
        nextHidden.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
      this.updateControls();
    }

    goToSlide(index, revealFragments = false) {
      if (index < 0 || index >= this.slides.length) return;
      this.currentIndex = index;
      if (revealFragments) {
        this.getFragments(index).forEach((f) => f.classList.add('visible'));
      }
      this.render();
    }

    render() {
      this.slides.forEach((slide, idx) => {
        if (idx === this.currentIndex) {
          slide.classList.add('active');
        } else {
          slide.classList.remove('active');
        }
      });

      try {
        window.history.replaceState(null, '', `#slide-${this.currentIndex + 1}`);
      } catch (_) {}

      this.updateControls();
      this.updateNotesContent();
      this.updateOverviewHighlight();
    }

    updateControls() {
      const total = this.slides.length;
      const current = this.currentIndex + 1;

      if (this.counterEl) {
        this.counterEl.textContent = `${current} / ${total}`;
      }

      if (this.progressEl) {
        const pct = total > 0 ? (current / total) * 100 : 0;
        this.progressEl.style.width = `${pct.toFixed(2)}%`;
      }

      const frags = this.getFragments();
      const hiddenCount = frags.filter((el) => !el.classList.contains('visible')).length;
      const visibleCount = frags.length - hiddenCount;

      if (this.btnPrev) {
        this.btnPrev.disabled = this.currentIndex === 0 && visibleCount === 0;
      }
      if (this.btnNext) {
        this.btnNext.disabled = this.currentIndex === total - 1 && hiddenCount === 0;
      }
      if (this.btnReveal) {
        if (hiddenCount > 0) {
          this.btnReveal.style.display = 'inline-flex';
          this.btnReveal.textContent = `Reveal Step (${hiddenCount})`;
        } else {
          this.btnReveal.style.display = 'none';
        }
      }
    }

    updateNotesContent() {
      if (!this.notesContent) return;
      const activeSlide = this.slides[this.currentIndex];
      const notesEl = activeSlide ? activeSlide.querySelector('aside.notes') : null;
      if (notesEl && notesEl.innerHTML.trim()) {
        this.notesContent.innerHTML = notesEl.innerHTML;
      } else {
        this.notesContent.innerHTML = '<em>No speaker notes recorded for this slide.</em>';
      }
    }

    updateOverviewHighlight() {
      if (!this.overviewGrid) return;
      const cards = this.overviewGrid.querySelectorAll('.overview-card');
      cards.forEach((card, idx) => {
        card.classList.toggle('current', idx === this.currentIndex);
      });
    }

    toggleNotes(forceState) {
      this.notesOpen = typeof forceState === 'boolean' ? forceState : !this.notesOpen;
      if (this.notesDrawer) {
        this.notesDrawer.classList.toggle('open', this.notesOpen);
      }
    }

    toggleOverview(forceState) {
      this.overviewOpen = typeof forceState === 'boolean' ? forceState : !this.overviewOpen;
      if (this.overviewModal) {
        this.overviewModal.classList.toggle('open', this.overviewOpen);
      }
    }

    initQuizzes() {
      const quizCards = document.querySelectorAll('.quiz-card');
      quizCards.forEach((card) => {
        const options = Array.from(card.querySelectorAll('.quiz-opt'));
        const feedback = card.querySelector('.quiz-feedback');

        options.forEach((opt) => {
          opt.addEventListener('click', () => {
            const isCorrect = opt.getAttribute('data-correct') === 'true';
            options.forEach((o) => {
              o.classList.remove('correct', 'incorrect');
              if (o.getAttribute('data-correct') === 'true') {
                o.classList.add('correct');
              }
            });
            if (!isCorrect) {
              opt.classList.add('incorrect');
            }
            if (feedback) {
              const customExp = opt.getAttribute('data-explanation');
              if (customExp) {
                const trimmed = customExp.trim();
                const alreadyPrefixed = /^(?:✓|✗|Correct[!.:]|Incorrect[!.:]|Not quite[!.:])/i.test(trimmed);
                const prefix = alreadyPrefixed ? '' : (isCorrect ? '✓ Correct! ' : '✗ Not quite. ');
                feedback.innerHTML = (prefix ? `<strong>${prefix}</strong>` : '') + this.formatMathHTML(trimmed);
              }
              feedback.classList.add('show');
            }
          });
        });
      });
    }

    highlightCodeBlocks() {
      const codeBlocks = document.querySelectorAll('pre.code-block code');
      const pyKeywords = new Set([
        'def', 'return', 'if', 'elif', 'else', 'for', 'while', 'in', 'not',
        'and', 'or', 'import', 'from', 'as', 'class', 'pass', 'break',
        'continue', 'True', 'False', 'None', 'lambda', 'yield', 'with', 'assert'
      ]);
      const pyBuiltins = new Set([
        'len', 'range', 'min', 'max', 'sum', 'sorted', 'enumerate', 'zip',
        'set', 'dict', 'list', 'tuple', 'float', 'int', 'abs', 'any', 'all'
      ]);

      codeBlocks.forEach((block) => {
        // Skip if already contains manual span highlighting
        if (block.querySelector('span')) return;
        const raw = block.textContent || '';
        const lines = raw.split('\n');
        const highlightedLines = lines.map((line) => {
          // Separate trailing comment
          const commentIdx = line.indexOf('#');
          let codePart = line;
          let commentPart = '';
          if (commentIdx !== -1) {
            codePart = line.slice(0, commentIdx);
            commentPart = line.slice(commentIdx);
          }
          // Escape HTML
          const esc = (s) =>
            s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

          let html = esc(codePart).replace(
            /\b([A-Za-z_][A-Za-z0-9_]*|\d+(?:\.\d+)?)\b/g,
            (match) => {
              if (pyKeywords.has(match)) return `<span class="kw">${match}</span>`;
              if (pyBuiltins.has(match)) return `<span class="fn">${match}</span>`;
              if (/^\d/.test(match)) return `<span class="num">${match}</span>`;
              return match;
            }
          );
          if (commentPart) {
            html += `<span class="cm">${esc(commentPart)}</span>`;
          }
          return html;
        });
        block.innerHTML = highlightedLines.join('\n');
      });
    }

    bindEvents() {
      if (this.btnPrev) {
        this.btnPrev.addEventListener('click', () => this.prevStepOrSlide());
      }
      if (this.btnNext) {
        this.btnNext.addEventListener('click', () => this.nextStepOrSlide());
      }
      if (this.btnReveal) {
        this.btnReveal.addEventListener('click', () => this.revealAllFragmentsOnCurrentSlide());
      }
      if (this.btnOverview) {
        this.btnOverview.addEventListener('click', () => this.toggleOverview());
      }
      if (this.btnNotes) {
        this.btnNotes.addEventListener('click', () => this.toggleNotes());
      }
      if (this.btnTheme) {
        this.btnTheme.addEventListener('click', () => this.toggleTheme());
      }
      if (this.btnCloseNotes) {
        this.btnCloseNotes.addEventListener('click', () => this.toggleNotes(false));
      }
      if (this.btnCloseOverview) {
        this.btnCloseOverview.addEventListener('click', () => this.toggleOverview(false));
      }

      window.addEventListener('keydown', (e) => {
        if (e.target && ['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) {
          return;
        }
        if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
          if (this.overviewOpen) return;
          e.preventDefault();
          this.nextStepOrSlide();
        } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
          if (this.overviewOpen) return;
          e.preventDefault();
          this.prevStepOrSlide();
        } else if (e.key === 'Home') {
          e.preventDefault();
          this.goToSlide(0);
        } else if (e.key === 'End') {
          e.preventDefault();
          this.goToSlide(this.slides.length - 1);
        } else if (e.key === 't' || e.key === 'T') {
          e.preventDefault();
          this.toggleTheme();
        } else if (e.key === 'o' || e.key === 'O') {
          e.preventDefault();
          this.toggleOverview();
        } else if (e.key === 'n' || e.key === 'N') {
          e.preventDefault();
          this.toggleNotes();
        } else if (e.key === 'f' || e.key === 'F') {
          e.preventDefault();
          try {
            if (!document.fullscreenElement) {
              document.documentElement.requestFullscreen?.();
            } else {
              document.exitFullscreen?.();
            }
          } catch (_) {}
        } else if (e.key === 'Escape') {
          this.toggleOverview(false);
          this.toggleNotes(false);
        }
      });

      // Touch events for mobile swipe navigation
      let touchStartX = 0;
      let touchStartY = 0;

      window.addEventListener('touchstart', (e) => {
        if (e.touches && e.touches.length === 1) {
          touchStartX = e.touches[0].clientX;
          touchStartY = e.touches[0].clientY;
        }
      }, { passive: true });

      window.addEventListener('touchend', (e) => {
        if (this.overviewOpen) return;
        if (e.changedTouches && e.changedTouches.length === 1) {
          const touchEndX = e.changedTouches[0].clientX;
          const touchEndY = e.changedTouches[0].clientY;
          const diffX = touchEndX - touchStartX;
          const diffY = touchEndY - touchStartY;
          // Minimum horizontal displacement of 50px, predominantly horizontal gesture
          if (Math.abs(diffX) > 50 && Math.abs(diffX) > Math.abs(diffY)) {
            if (diffX < 0) {
              // Swiped left -> advance to next slide/step
              this.nextStepOrSlide();
            } else {
              // Swiped right -> return to previous slide/step
              this.prevStepOrSlide();
            }
          }
        }
      }, { passive: true });
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    window.tdaDeck = new PresentationController();
  });
})();
