#!/usr/bin/env python3
"""
Comprehensive visual and architectural overhaul of index.html for Milestone 6.
"""

import json
import re
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"

def build_overhauled_index():
    original = INDEX_HTML.read_text(encoding="utf-8")

    # Extract embedded JSON data
    m_tl = re.search(r'<script id="embedded-timeline-data" type="application/json">(.*?)</script>', original, re.DOTALL)
    m_sp = re.search(r'<script id="embedded-study-path-data" type="application/json">(.*?)</script>', original, re.DOTALL)
    if not m_tl or not m_sp:
        raise RuntimeError("Failed to extract embedded JSON blocks from index.html")

    timeline_json = m_tl.group(1).strip()
    study_path_json = m_sp.group(1).strip()

    # Extract and update MULTIVERSE_DATA
    m_mv = re.search(r'const MULTIVERSE_DATA = ({.*?});', original)
    if not m_mv:
        raise RuntimeError("Failed to extract MULTIVERSE_DATA from index.html")

    mv_data = json.loads(m_mv.group(1))

    # Update trunk node coordinates for 3600 x 2100 canvas
    trunk_coords = {
        'ST-0': (300, 1050, []),
        'ST-1': (700, 1050, ['quantum', 'algebra']),
        'ST-2': (1100, 1050, ['geom', 'info', 'bio']),
        'ST-3': (1500, 1050, ['cogsci']),
        'ST-4': (1900, 1050, ['opt', 'econ']),
        'ST-5': (2300, 1050, ['verif', 'distrib']),
        'ST-6': (2700, 1050, ['log']),
        'ST-7': (3100, 1050, []),
        'ST-8': (3500, 1050, ['phys']),
    }

    for t in mv_data['trunk']:
        tid = t['id']
        if tid in trunk_coords:
            t['x'] = trunk_coords[tid][0]
            t['y'] = trunk_coords[tid][1]
            t['branchesOriginated'] = trunk_coords[tid][2]

    # Fix branch typos
    for b in mv_data['branches']:
        if b['id'] == 'algebra':
            b['icon'] = '[ALG]'
        elif b['id'] == 'geom':
            b['icon'] = '[GEOM]'
            b['rootNodeId'] = 'ST-2'

    mv_json_str = json.dumps(mv_data, separators=(',', ':'))

    html_content = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>theory-of-algorithms — Academic Curriculum &amp; Research Dashboard</title>
  <style>
    :root {{
      --bg-primary: #080c16;
      --bg-secondary: #0e1626;
      --bg-card: #141e33;
      --bg-elevated: #1b2844;
      --text-primary: #f8fafc;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --border-color: #243452;
      --accent-primary: #38bdf8;
      --accent-secondary: #818cf8;
      --accent-emerald: #34d399;
      --accent-amber: #fbbf24;
      --accent-rose: #fb7185;
      --accent-purple: #c084fc;
      --shadow-lg: 0 16px 36px rgba(0, 0, 0, 0.55);
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, monospace;
      --font-serif: 'Merriweather', 'Georgia', serif;

      /* 12 Disciplinary Nexus Branch Colors & Glows */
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
      --branch-log: #ec4899;
      --branch-log-glow: rgba(236, 72, 153, 0.45);
      --branch-phys: #06b6d4;
      --branch-phys-glow: rgba(6, 182, 212, 0.45);
      --branch-opt: #eab308;
      --branch-opt-glow: rgba(234, 179, 8, 0.45);
      --branch-verif: #3b82f6;
      --branch-verif-glow: rgba(59, 130, 246, 0.45);
      --trunk-gold: #fbbf24;
      --trunk-glow: rgba(251, 191, 36, 0.55);
    }}

    [data-theme="light"] {{
      --bg-primary: #f8fafc;
      --bg-secondary: #ffffff;
      --bg-card: #ffffff;
      --bg-elevated: #f1f5f9;
      --text-primary: #0f172a;
      --text-secondary: #334155;
      --text-muted: #64748b;
      --border-color: #cbd5e1;
      --accent-primary: #0284c7;
      --accent-secondary: #4f46e5;
      --accent-emerald: #059669;
      --accent-amber: #d97706;
      --accent-rose: #e11d48;
      --accent-purple: #7c3aed;
      --shadow-lg: 0 10px 25px rgba(15, 23, 42, 0.08);
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      background-color: var(--bg-primary);
      color: var(--text-primary);
      font-family: var(--font-sans);
      line-height: 1.6;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}

    a {{
      color: var(--accent-primary);
      text-decoration: none;
    }}
    a:hover {{
      text-decoration: underline;
    }}

    /* Top Header & Navigation */
    header.top-header {{
      background: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      position: sticky;
      top: 0;
      z-index: 100;
      padding: 0.85rem 2rem;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      box-shadow: var(--shadow-lg);
    }}

    .brand-block {{
      display: flex;
      align-items: center;
      gap: 0.85rem;
    }}

    .brand-logo {{
      width: 42px;
      height: 42px;
      border-radius: 10px;
      background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: var(--font-mono);
      font-weight: 800;
      font-size: 1.1rem;
      color: #fff;
      letter-spacing: -0.5px;
    }}

    .brand-title h1 {{
      font-size: 1.2rem;
      font-weight: 700;
      letter-spacing: -0.02em;
    }}

    .brand-title p {{
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    .view-switcher {{
      display: flex;
      background: var(--bg-elevated);
      padding: 0.3rem;
      border-radius: 10px;
      border: 1px solid var(--border-color);
      gap: 0.3rem;
    }}

    .view-btn {{
      border: none;
      background: transparent;
      color: var(--text-secondary);
      padding: 0.55rem 1.15rem;
      border-radius: 7px;
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
      display: flex;
      align-items: center;
      gap: 0.45rem;
    }}

    .view-btn.active {{
      background: var(--bg-card);
      color: var(--accent-primary);
      box-shadow: 0 2px 8px rgba(0,0,0,0.25);
      border: 1px solid var(--border-color);
    }}

    .header-actions {{
      display: flex;
      align-items: center;
      gap: 0.65rem;
      flex-wrap: wrap;
    }}

    .nav-pill {{
      padding: 0.42rem 0.85rem;
      border-radius: 7px;
      border: 1px solid var(--border-color);
      background: var(--bg-elevated);
      color: var(--text-secondary);
      font-size: 0.8rem;
      font-weight: 500;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      transition: all 0.16s ease;
    }}
    .nav-pill:hover {{
      border-color: var(--accent-primary);
      color: var(--accent-primary);
      text-decoration: none;
    }}

    /* Hero Stats Ribbon */
    .stats-ribbon {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 0.95rem;
      padding: 1.15rem 2rem;
      background: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
    }}

    .stat-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.75rem 1rem;
      display: flex;
      flex-direction: column;
    }}

    .stat-card .stat-value {{
      font-size: 1.25rem;
      font-weight: 700;
      font-family: var(--font-mono);
      color: var(--accent-primary);
    }}

    .stat-card .stat-label {{
      font-size: 0.76rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}

    /* Main Workspace Layout (Container Liberated) */
    main.dashboard-container {{
      flex: 1;
      padding: 1.25rem 2rem;
      width: 100%;
      max-width: none;
      margin: 0;
    }}

    .view-section {{
      display: none;
    }}
    .view-section.active {{
      display: block;
    }}

    /* Epistemic Notice Banner */
    .epistemic-banner {{
      background: var(--bg-card);
      border-left: 4px solid var(--accent-primary);
      border-top: 1px solid var(--border-color);
      border-right: 1px solid var(--border-color);
      border-bottom: 1px solid var(--border-color);
      padding: 0.85rem 1.25rem;
      border-radius: 8px;
      margin-bottom: 1.25rem;
      font-size: 0.86rem;
      color: var(--text-secondary);
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
      flex-wrap: wrap;
    }}

    /* Filter Toolbar */
    .filter-toolbar {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 1rem 1.25rem;
      margin-bottom: 1.25rem;
      display: flex;
      flex-wrap: wrap;
      gap: 0.85rem;
      align-items: center;
    }}

    .filter-group {{
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
      min-width: 180px;
      flex: 1;
    }}

    .filter-group label {{
      font-size: 0.72rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
    }}

    .filter-input, .filter-select {{
      background: var(--bg-elevated);
      color: var(--text-primary);
      border: 1px solid var(--border-color);
      border-radius: 6px;
      padding: 0.52rem 0.8rem;
      font-size: 0.86rem;
      font-family: var(--font-sans);
    }}

    .filter-input:focus, .filter-select:focus {{
      outline: none;
      border-color: var(--accent-primary);
    }}

    /* ==========================================================================
       SLIDE-OUT DRAWER ARCHITECTURE (SHARED SYSTEM)
       ========================================================================== */
    .drawer-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.55);
      backdrop-filter: blur(3px);
      z-index: 1000;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.24s ease;
    }}
    .drawer-backdrop.open {{
      opacity: 1;
      pointer-events: auto;
    }}

    .slide-drawer {{
      position: fixed;
      top: 0;
      right: 0;
      bottom: 0;
      width: 550px;
      max-width: 92vw;
      height: 100vh;
      background: var(--bg-card);
      border-left: 1px solid var(--border-color);
      box-shadow: -12px 0 42px rgba(0, 0, 0, 0.65);
      z-index: 1001;
      transform: translateX(105%);
      transition: transform 0.28s cubic-bezier(0.16, 1, 0.3, 1);
      display: flex;
      flex-direction: column;
    }}
    .slide-drawer.open {{
      transform: translateX(0);
    }}

    .drawer-header {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 1rem 1.4rem;
      border-bottom: 1px solid var(--border-color);
      background: var(--bg-secondary);
      flex-shrink: 0;
    }}
    .drawer-header-title {{
      font-size: 0.95rem;
      font-weight: 700;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}
    .drawer-close-btn {{
      border: 1px solid var(--border-color);
      background: var(--bg-elevated);
      color: var(--text-secondary);
      border-radius: 6px;
      padding: 0.35rem 0.75rem;
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      transition: all 0.16s ease;
    }}
    .drawer-close-btn:hover {{
      border-color: var(--accent-rose);
      color: var(--accent-rose);
    }}
    .drawer-body {{
      flex: 1;
      overflow-y: auto;
      padding: 1.4rem;
    }}

    /* ==========================================================================
       VIEW M: MULTIVERSE UNIVERSE
       ========================================================================== */
    .multiverse-hero {{
      background: linear-gradient(135deg, rgba(14, 22, 38, 0.95), rgba(27, 40, 68, 0.85));
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 1.35rem 1.75rem;
      margin-bottom: 1.25rem;
      position: relative;
      overflow: hidden;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
    }}

    .multiverse-hero h2 {{
      font-size: 1.35rem;
      font-weight: 800;
      color: #fff;
      margin-bottom: 0.35rem;
      display: flex;
      align-items: center;
      gap: 0.65rem;
      letter-spacing: -0.01em;
    }}

    .multiverse-hero p {{
      font-size: 0.87rem;
      color: var(--text-secondary);
      line-height: 1.55;
      max-width: 1400px;
    }}

    .multiverse-toolbar {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      justify-content: space-between;
      margin-top: 1rem;
      padding-top: 0.85rem;
      border-top: 1px solid rgba(255, 255, 255, 0.08);
    }}

    .branch-btn-group {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
    }}

    .branch-btn {{
      padding: 0.36rem 0.75rem;
      border-radius: 7px;
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
      background: rgba(14, 22, 38, 0.8);
      border: 1.5px solid var(--border-color);
      color: var(--text-secondary);
      transition: all 0.18s ease;
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }}

    .branch-btn:hover {{
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
    }}

    .branch-btn.active {{
      color: #fff;
      box-shadow: 0 0 16px currentColor;
    }}

    .branch-btn[data-branch="all"].active {{ border-color: #fff; color: #fff; background: rgba(255, 255, 255, 0.15); }}
    .branch-btn[data-branch="econ"] {{ border-color: var(--branch-econ); }}
    .branch-btn[data-branch="econ"].active {{ background: var(--branch-econ); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="bio"] {{ border-color: var(--branch-bio); }}
    .branch-btn[data-branch="bio"].active {{ background: var(--branch-bio); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="quantum"] {{ border-color: var(--branch-quantum); }}
    .branch-btn[data-branch="quantum"].active {{ background: var(--branch-quantum); color: #fff; }}
    .branch-btn[data-branch="cogsci"] {{ border-color: var(--branch-cogsci); }}
    .branch-btn[data-branch="cogsci"].active {{ background: var(--branch-cogsci); color: #fff; }}
    .branch-btn[data-branch="algebra"] {{ border-color: var(--branch-algebra); }}
    .branch-btn[data-branch="algebra"].active {{ background: var(--branch-algebra); color: #fff; }}
    .branch-btn[data-branch="info"] {{ border-color: var(--branch-info); }}
    .branch-btn[data-branch="info"].active {{ background: var(--branch-info); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="distrib"] {{ border-color: var(--branch-distrib); }}
    .branch-btn[data-branch="distrib"].active {{ background: var(--branch-distrib); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="geom"] {{ border-color: var(--branch-geom); }}
    .branch-btn[data-branch="geom"].active {{ background: var(--branch-geom); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="log"] {{ border-color: var(--branch-log); }}
    .branch-btn[data-branch="log"].active {{ background: var(--branch-log); color: #fff; }}
    .branch-btn[data-branch="phys"] {{ border-color: var(--branch-phys); }}
    .branch-btn[data-branch="phys"].active {{ background: var(--branch-phys); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="opt"] {{ border-color: var(--branch-opt); }}
    .branch-btn[data-branch="opt"].active {{ background: var(--branch-opt); color: #000; font-weight: 700; }}
    .branch-btn[data-branch="verif"] {{ border-color: var(--branch-verif); }}
    .branch-btn[data-branch="verif"].active {{ background: var(--branch-verif); color: #fff; }}

    /* Canvas Wrap & SVG */
    .multiverse-canvas-wrap {{
      background: radial-gradient(ellipse at 50% 50%, #0c1426 0%, #050812 100%);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      overflow: hidden;
      position: relative;
      margin-bottom: 1.5rem;
      box-shadow: 0 16px 48px rgba(0, 0, 0, 0.6);
      width: 100%;
    }}

    .multiverse-svg-header {{
      position: absolute;
      top: 1.1rem;
      left: 1.35rem;
      z-index: 10;
      pointer-events: none;
    }}

    .multiverse-svg-header h3 {{
      font-size: 0.95rem;
      font-weight: 700;
      color: #cbd5e1;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }}

    .multiverse-svg-header span {{
      font-size: 0.76rem;
      color: var(--text-muted);
    }}

    .multiverse-svg {{
      width: 100%;
      height: 740px;
      display: block;
      user-select: none;
      cursor: grab;
      touch-action: none;
    }}
    .multiverse-svg.dragging {{
      cursor: grabbing;
    }}

    /* Floating Camera HUD */
    .canvas-hud {{
      position: absolute;
      bottom: 1.25rem;
      right: 1.25rem;
      z-index: 20;
      background: rgba(14, 22, 38, 0.88);
      backdrop-filter: blur(12px);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.45rem 0.75rem;
      display: flex;
      gap: 0.45rem;
      align-items: center;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
    }}
    .hud-btn {{
      padding: 0.36rem 0.68rem;
      border-radius: 6px;
      border: 1px solid var(--border-color);
      background: var(--bg-card);
      color: var(--text-secondary);
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.3rem;
      transition: all 0.16s ease;
    }}
    .hud-btn:hover {{
      border-color: var(--accent-primary);
      color: var(--accent-primary);
    }}
    .hud-select {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      border-radius: 6px;
      padding: 0.36rem 0.68rem;
      font-size: 0.78rem;
      cursor: pointer;
    }}
    .hud-select:focus {{
      outline: none;
      border-color: var(--accent-primary);
    }}

    /* SVG elements styling */
    .nexus-branch-path {{
      fill: none;
      stroke-width: 4px;
      stroke-linecap: round;
      transition: all 0.28s ease;
      cursor: pointer;
    }}
    .nexus-branch-path:hover {{
      stroke-width: 7px;
      filter: drop-shadow(0 0 14px currentColor);
    }}
    .nexus-branch-path.dimmed {{
      opacity: 0.16;
      stroke-width: 1.8px;
    }}
    .nexus-branch-path.highlighted {{
      stroke-width: 6.5px;
      filter: drop-shadow(0 0 16px currentColor);
    }}

    .trunk-line {{
      stroke: var(--trunk-gold);
      stroke-width: 7.5px;
      stroke-linecap: round;
      fill: none;
      filter: drop-shadow(0 0 12px rgba(251, 191, 36, 0.65));
    }}

    .trunk-node-circle {{
      fill: #080c16;
      stroke: var(--trunk-gold);
      stroke-width: 3.5px;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .trunk-node-circle:hover, .trunk-node-circle.active {{
      fill: var(--trunk-gold);
      stroke: #fff;
      filter: drop-shadow(0 0 18px rgba(251, 191, 36, 0.95));
    }}

    .branch-node-circle {{
      cursor: pointer;
      transition: all 0.2s ease;
      stroke-width: 2.8px;
    }}
    .branch-node-circle:hover, .branch-node-circle.active {{
      filter: drop-shadow(0 0 18px currentColor);
    }}

    /* Milestone Placards with Crisp Stroke Order (Zero Cutoff) */
    .node-placard-id {{
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.04em;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 4px;
      stroke-linejoin: round;
    }}
    .node-placard-title {{
      font-family: var(--font-sans);
      font-size: 13px;
      font-weight: 700;
      letter-spacing: -0.01em;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 4px;
      stroke-linejoin: round;
    }}
    .node-placard-authors {{
      font-family: var(--font-sans);
      font-size: 10.5px;
      font-weight: 500;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 3.5px;
      stroke-linejoin: round;
    }}
    .branch-node-group:hover .node-placard-title {{
      fill: #38bdf8;
    }}
    .branch-node-group.dimmed {{
      opacity: 0.18;
    }}

    .trunk-node-code {{
      font-family: var(--font-mono);
      font-size: 13.5px;
      font-weight: 800;
      letter-spacing: 0.05em;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 4px;
      stroke-linejoin: round;
    }}
    .trunk-node-title {{
      font-family: var(--font-sans);
      font-size: 12.5px;
      font-weight: 700;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 4px;
      stroke-linejoin: round;
    }}
    .trunk-node-paradigm {{
      font-family: var(--font-sans);
      font-size: 10.5px;
      font-weight: 500;
      paint-order: stroke fill;
      stroke: #060913;
      stroke-width: 3.5px;
      stroke-linejoin: round;
    }}

    /* Dossier content inside slide drawer */
    .dossier-kicker {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.6rem;
      flex-wrap: wrap;
      gap: 0.5rem;
    }}
    .dossier-branch-badge {{
      font-size: 0.74rem;
      font-weight: 700;
      padding: 0.2rem 0.65rem;
      border-radius: 6px;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}
    .dossier-distance-badge {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      background: var(--bg-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
    }}
    .dossier-title {{
      font-size: 1.25rem;
      font-weight: 800;
      color: var(--text-primary);
      line-height: 1.35;
      margin-bottom: 0.5rem;
    }}
    .dossier-authors {{
      font-size: 0.82rem;
      color: var(--accent-primary);
      font-weight: 600;
      margin-bottom: 1rem;
    }}
    .dossier-section {{
      margin-top: 1rem;
      padding-top: 0.85rem;
      border-top: 1px solid var(--border-color);
    }}
    .dossier-section h4 {{
      font-size: 0.82rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-muted);
      margin-bottom: 0.4rem;
    }}
    .dossier-section p, .dossier-section div {{
      font-size: 0.85rem;
      color: var(--text-secondary);
      line-height: 1.55;
    }}

    .rarity-pill {{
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
    }}
    .proven-box {{
      background: rgba(16, 185, 129, 0.08);
      border-left: 3px solid #10b981;
      padding: 0.65rem 0.85rem;
      border-radius: 0 6px 6px 0;
      margin-bottom: 0.5rem;
      font-size: 0.82rem;
      color: #d1fae5;
    }}
    .open-box {{
      background: rgba(245, 158, 11, 0.08);
      border-left: 3px solid #f59e0b;
      padding: 0.65rem 0.85rem;
      border-radius: 0 6px 6px 0;
      font-size: 0.82rem;
      color: #fef3c7;
    }}
    .book-item {{
      display: flex;
      gap: 0.5rem;
      margin-bottom: 0.45rem;
      font-size: 0.82rem;
      align-items: flex-start;
    }}
    .book-tier {{
      font-family: var(--font-mono);
      font-size: 0.68rem;
      font-weight: 700;
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      white-space: nowrap;
    }}
    .tier-bible {{ background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.4); }}
    .tier-monograph {{ background: rgba(99, 102, 241, 0.2); color: #a5b4fc; border: 1px solid rgba(99, 102, 241, 0.4); }}
    .tier-reference {{ background: rgba(16, 185, 129, 0.2); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.4); }}

    /* ==========================================================================
       VIEW B: ROADMAP DAG & SWIMLANES
       ========================================================================== */
    .roadmap-canvas-wrapper {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.25rem;
      overflow-x: auto;
      width: 100%;
      position: relative;
    }}

    .dag-legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 1.25rem;
      margin-bottom: 1rem;
      padding-bottom: 0.85rem;
      border-bottom: 1px solid var(--border-color);
      font-size: 0.82rem;
      color: var(--text-secondary);
    }}
    .legend-item {{
      display: flex;
      align-items: center;
      gap: 0.45rem;
    }}
    .legend-dot {{
      width: 12px;
      height: 12px;
      border-radius: 3px;
    }}

    .stage-grid {{
      display: grid;
      grid-template-columns: repeat(5, minmax(320px, 1fr));
      gap: 1.25rem;
      position: relative;
      min-width: 1650px;
    }}

    .stage-column {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 0.95rem;
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
    }}

    .stage-col-header {{
      padding-bottom: 0.65rem;
      border-bottom: 2px solid var(--border-color);
      margin-bottom: 0.35rem;
    }}
    .stage-col-header h3 {{
      font-size: 0.92rem;
      font-weight: 700;
    }}
    .stage-col-header span {{
      font-size: 0.74rem;
      color: var(--text-muted);
    }}

    .roadmap-node {{
      background: var(--bg-card);
      border: 1.5px solid var(--border-color);
      border-radius: 8px;
      padding: 0.75rem 0.85rem;
      cursor: pointer;
      transition: all 0.16s ease;
      position: relative;
    }}
    .roadmap-node:hover {{
      border-color: var(--accent-primary);
      transform: translateY(-2px);
    }}
    .roadmap-node.selected {{
      border-color: var(--accent-primary);
      background: rgba(56, 189, 248, 0.12);
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.3);
    }}
    .roadmap-node.prereq-highlight {{
      border-color: var(--accent-amber);
      background: rgba(251, 191, 36, 0.11);
    }}
    .roadmap-node.unlock-highlight {{
      border-color: var(--accent-emerald);
      background: rgba(52, 211, 153, 0.11);
    }}
    .roadmap-node.dimmed {{
      opacity: 0.25;
    }}

    .node-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.25rem;
    }}
    .node-code {{
      font-family: var(--font-mono);
      font-size: 0.74rem;
      font-weight: 700;
      color: var(--accent-primary);
    }}
    .node-order {{
      font-size: 0.7rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
    }}
    .node-title {{
      font-size: 0.86rem;
      font-weight: 600;
      line-height: 1.35;
      color: var(--text-primary);
    }}

    .pill-list {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.35rem;
      margin-top: 0.35rem;
    }}
    .node-pill {{
      font-size: 0.74rem;
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      background: var(--bg-elevated);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      cursor: pointer;
    }}
    .node-pill:hover {{
      border-color: var(--accent-primary);
      color: var(--accent-primary);
    }}

    .checklist-ul {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 0.45rem;
      margin-top: 0.4rem;
    }}
    .checklist-ul li {{
      display: flex;
      align-items: flex-start;
      gap: 0.5rem;
      font-size: 0.82rem;
      color: var(--text-secondary);
    }}
    .checklist-ul input[type="checkbox"] {{
      margin-top: 0.24rem;
      accent-color: var(--accent-emerald);
      cursor: pointer;
    }}

    .resource-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.5rem;
      margin-top: 0.5rem;
    }}
    .resource-link-btn {{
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
    }}
    .resource-link-btn:hover {{
      border-color: var(--accent-primary);
      color: var(--accent-primary);
      text-decoration: none;
    }}

    /* ==========================================================================
       VIEW A: PANORAMIC TIMELINE & EPOCH RIBBON
       ========================================================================== */
    .epoch-ribbon {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 0.75rem;
      margin-bottom: 1.5rem;
      width: 100%;
    }}
    .epoch-ribbon-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 0.75rem 0.95rem;
      cursor: pointer;
      transition: all 0.18s ease;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
    }}
    .epoch-ribbon-card:hover, .epoch-ribbon-card.active {{
      border-color: var(--accent-primary);
      background: var(--bg-elevated);
      transform: translateY(-2px);
      box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    }}
    .epoch-ribbon-card.active {{
      border-left: 3px solid var(--accent-primary);
    }}
    .epoch-card-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.72rem;
      color: var(--text-muted);
      font-family: var(--font-mono);
    }}
    .epoch-card-title {{
      font-size: 0.84rem;
      font-weight: 700;
      color: var(--text-primary);
      line-height: 1.3;
    }}
    .epoch-card-count {{
      font-size: 0.72rem;
      color: var(--accent-primary);
      font-weight: 600;
    }}

    /* Panoramic Alternating Timeline Stream */
    .timeline-stream-panoramic {{
      position: relative;
      width: 100%;
      max-width: 1500px;
      margin: 1.5rem auto;
      padding: 1.5rem 0;
    }}
    .timeline-stream-panoramic::before {{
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
    }}

    .timeline-item-row {{
      position: relative;
      width: 100%;
      display: flex;
      margin-bottom: 2.25rem;
    }}
    .timeline-item-row.left {{
      justify-content: flex-start;
      padding-right: calc(50% + 2.5rem);
    }}
    .timeline-item-row.right {{
      justify-content: flex-end;
      padding-left: calc(50% + 2.5rem);
    }}

    .timeline-spine-node {{
      position: absolute;
      left: 50%;
      top: 1.6rem;
      transform: translate(-50%, -50%);
      width: 18px;
      height: 18px;
      border-radius: 50%;
      background: var(--accent-primary);
      border: 3px solid var(--bg-primary);
      box-shadow: 0 0 10px var(--accent-primary);
      z-index: 5;
      transition: all 0.2s ease;
    }}
    .timeline-item-row:hover .timeline-spine-node {{
      transform: translate(-50%, -50%) scale(1.3);
      background: #fff;
    }}
    .timeline-item-row.contemporary .timeline-spine-node {{
      background: var(--accent-emerald);
      box-shadow: 0 0 14px var(--accent-emerald);
    }}

    .timeline-arm {{
      position: absolute;
      top: 1.6rem;
      height: 2px;
      background: var(--border-color);
      z-index: 3;
    }}
    .timeline-item-row.left .timeline-arm {{
      right: 50%;
      width: 2.5rem;
    }}
    .timeline-item-row.right .timeline-arm {{
      left: 50%;
      width: 2.5rem;
    }}
    .timeline-item-row:hover .timeline-arm {{
      background: var(--accent-primary);
    }}

    .timeline-panoramic-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.25rem 1.45rem;
      width: 100%;
      box-shadow: var(--shadow-lg);
      transition: all 0.2s ease;
      position: relative;
      cursor: pointer;
    }}
    .timeline-panoramic-card:hover {{
      border-color: var(--accent-primary);
      transform: translateY(-3px);
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4);
    }}
    .timeline-panoramic-card.selected {{
      border-color: var(--accent-primary);
      box-shadow: 0 0 0 2px var(--accent-primary), 0 12px 32px rgba(0, 0, 0, 0.5);
    }}

    .year-badge {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      font-weight: 700;
      padding: 0.18rem 0.55rem;
      border-radius: 5px;
      background: rgba(56, 189, 248, 0.14);
      color: var(--accent-primary);
    }}
    .timeline-item-row.contemporary .year-badge {{
      background: rgba(52, 211, 153, 0.16);
      color: var(--accent-emerald);
    }}

    .tag-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
    }}
    .tag-chip {{
      font-size: 0.72rem;
      padding: 0.15rem 0.55rem;
      border-radius: 99px;
      background: var(--bg-elevated);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
    }}

    @media (max-width: 980px) {{
      .timeline-stream-panoramic::before {{
        left: 24px;
      }}
      .timeline-item-row.left, .timeline-item-row.right {{
        padding-left: 60px;
        padding-right: 0;
        justify-content: flex-start;
      }}
      .timeline-spine-node {{
        left: 24px;
      }}
      .timeline-arm {{
        left: 24px !important;
        right: auto !important;
        width: 36px !important;
      }}
    }}

    footer.site-footer {{
      border-top: 1px solid var(--border-color);
      background: var(--bg-secondary);
      padding: 1.15rem 2rem;
      font-size: 0.82rem;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.75rem;
    }}
  </style>
</head>
<body>
  <header class="top-header">
    <div class="brand-block">
      <div class="brand-logo">TDA</div>
      <div class="brand-title">
        <h1>theory-of-algorithms</h1>
        <p>From Undergraduate Foundations to Contemporary Theoretical Computer Science Research</p>
      </div>
    </div>

    <div class="view-switcher" role="tablist" aria-label="Primary Dashboard Experiences">
      <button id="tab-multiverse" class="view-btn active" onclick="switchView('multiverse')" role="tab" aria-selected="true">
        <span>◈ Multiverse Universe: The Algorithmic Nexus</span>
      </button>
      <button id="tab-roadmap" class="view-btn" onclick="switchView('roadmap')" role="tab" aria-selected="false">
        <span>§ View B: Topological Study Roadmap</span>
      </button>
      <button id="tab-timeline" class="view-btn" onclick="switchView('timeline')" role="tab" aria-selected="false">
        <span>¶ View A: Historical Timeline</span>
      </button>
    </div>

    <div class="header-actions">
      <a class="nav-pill" href="workspace/README.md">[WORK] Student Workspace</a>
      <a class="nav-pill" href="README.md">[DOCS] Repository Guide</a>
      <a class="nav-pill" href="slides/README.md">[SLIDES] HTML Lecture Slides</a>
      <a class="nav-pill" href="docs/curriculum-map.md">[MAP] Curriculum Map</a>
      <a class="nav-pill" href="docs/bibliography.md">[BIB] Bibliography</a>
      <a class="nav-pill" href="docs/audit/legacy-mathematics.md">[AUDIT] Math Audit</a>
      <button class="nav-pill" id="theme-toggle-btn" onclick="toggleTheme()" title="Switch Dark / Light Mode">◑ Theme</button>
    </div>
  </header>

  <section class="stats-ribbon">
    <div class="stat-card">
      <span class="stat-value">5 Stages (00 → 04)</span>
      <span class="stat-label">Prerequisites to PhD Frontier</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">15 Exercises Per Topic</span>
      <span class="stat-label">Strict 1 L0, 1 L1, 5 L2, 5 L4, 3 L5 Distribution</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">11 Advanced + 13 Beyond</span>
      <span class="stat-label">Evolutionary, Game Theory &amp; Frontiers</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">24 HTML Slide Decks</span>
      <span class="stat-label">100% Offline Interactive Presentations</span>
    </div>
    <div class="stat-card">
      <span class="stat-value">Student Lab &amp; Sandbox</span>
      <span class="stat-label">Dedicated workspace/ for Independent Study</span>
    </div>
  </section>

  <main class="dashboard-container">
    
    <!-- ==================== VIEW M: THE MULTIVERSE ALGORITHMIC UNIVERSE ==================== -->
    <section id="view-multiverse" class="view-section active" aria-label="View M: The Multiverse Universe">
      <div class="multiverse-hero">
        <h2>◈ The Multiverse of Algorithmic Theory: Central Spine &amp; 12 Nexus Disciplines</h2>
        <p>
          Classical Theory of Algorithms is the golden <strong>Central Spine</strong> (Divide &amp; Conquer → Greedy → DP → LP → Flows → Reductions → Approx → Randomized).
          At critical mathematical junction points, theoretical computer science radiates into <strong>12 specialized disciplinary branches</strong>.
          Click any golden junction node on the Sacred Trunk to see which nexus branches erupt from it, or select any branch node to inspect its formal mechanics, real-world industry application, pedagogical difficulty level, landmark papers with DOIs, and the boundary between solid proven theorems and open frontiers.
        </p>

        <div class="multiverse-toolbar">
          <div class="branch-btn-group" id="multiverse-branch-filters">
            <button class="branch-btn active" data-branch="all" onclick="filterMultiverseBranch('all')">[ALL] All 12 Nexus Disciplines</button>
            <button class="branch-btn" data-branch="econ" onclick="filterMultiverseBranch('econ')">[ECON] Economics &amp; Game Theory</button>
            <button class="branch-btn" data-branch="bio" onclick="filterMultiverseBranch('bio')">[BIO] Biology &amp; Evolutionary</button>
            <button class="branch-btn" data-branch="quantum" onclick="filterMultiverseBranch('quantum')">[QTM] Physics &amp; Quantum</button>
            <button class="branch-btn" data-branch="cogsci" onclick="filterMultiverseBranch('cogsci')">[COG] Cognitive Science &amp; RL</button>
            <button class="branch-btn" data-branch="algebra" onclick="filterMultiverseBranch('algebra')">[ALG] Algebra &amp; Lattice Crypto</button>
            <button class="branch-btn" data-branch="info" onclick="filterMultiverseBranch('info')">[INF] Information Theory</button>
            <button class="branch-btn" data-branch="distrib" onclick="filterMultiverseBranch('distrib')">[DIST] Distributed Consensus</button>
            <button class="branch-btn" data-branch="geom" onclick="filterMultiverseBranch('geom')">[GEOM] Geometry &amp; TDA</button>
            <button class="branch-btn" data-branch="log" onclick="filterMultiverseBranch('log')">[LOG] Proof Complexity &amp; PCP</button>
            <button class="branch-btn" data-branch="phys" onclick="filterMultiverseBranch('phys')">[PHYS] Statistical Physics &amp; Spin Glasses</button>
            <button class="branch-btn" data-branch="opt" onclick="filterMultiverseBranch('opt')">[OPT] Continuous Optimization &amp; Info Geometry</button>
            <button class="branch-btn" data-branch="verif" onclick="filterMultiverseBranch('verif')">[VERIF] Formal Verification &amp; SMT</button>
          </div>
          <div style="display:flex;gap:0.5rem;align-items:center;">
            <input type="text" id="multiverse-search" class="filter-input" placeholder="Search algorithm, author, DOI, application..." oninput="handleMultiverseSearch()" style="min-width:240px;" />
            <button class="nav-pill" onclick="resetMultiverseHighlight()">↺ Reset View</button>
            <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="openDrawer('multiverse-dossier')">[◈ Dossier]</button>
          </div>
        </div>
      </div>

      <div class="multiverse-workspace">
        <div class="multiverse-canvas-wrap">
          <div class="multiverse-svg-header">
            <h3>◈ Interactive Algorithmic Multiverse (Pan &amp; Zoom Active)</h3>
            <span>Center Golden Trunk: Core TDA Spine · Up/Down Radiations: 12 Disciplinary Nexus Branches · Drag to Pan, Scroll to Zoom</span>
          </div>

          <!-- Floating Glassmorphic HUD -->
          <div class="canvas-hud">
            <button class="hud-btn" onclick="zoomCanvas(0.8)" title="Zoom In">[+] In</button>
            <button class="hud-btn" onclick="zoomCanvas(1.25)" title="Zoom Out">[−] Out</button>
            <button class="hud-btn" onclick="resetCanvasZoom()" title="Reset Zoom">[1:1] Reset</button>
            <button class="hud-btn" onclick="focusMultiverseSector('all')" title="Fit All Cosmos">[⛶ Fit]</button>
            <select id="hud-sector-select" class="hud-select" onchange="focusMultiverseSector(this.value)">
              <option value="all">◈ Full Algorithmic Cosmos</option>
              <option value="trunk">§ Central Golden Trunk (Core TDA)</option>
              <optgroup label="North Disciplinary Branches (Upward)">
                <option value="quantum">[QTM] Physics &amp; Quantum</option>
                <option value="algebra">[ALG] Algebra &amp; Cryptography</option>
                <option value="geom">[GEOM] Geometry &amp; TDA</option>
                <option value="opt">[OPT] Continuous Optimization</option>
                <option value="econ">[ECON] Economics &amp; Game Theory</option>
                <option value="log">[LOG] Proof Complexity &amp; PCP</option>
              </optgroup>
              <optgroup label="South Disciplinary Branches (Downward)">
                <option value="info">[INF] Information Theory</option>
                <option value="bio">[BIO] Biology &amp; Evolutionary</option>
                <option value="cogsci">[COG] Cognitive Science &amp; RL</option>
                <option value="verif">[VERIF] Formal Verification &amp; SMT</option>
                <option value="distrib">[DIST] Distributed Consensus</option>
                <option value="phys">[PHYS] Statistical Physics &amp; Spin Glasses</option>
              </optgroup>
            </select>
            <button class="hud-btn" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="openDrawer('multiverse-dossier')" title="Open Multiverse Dossier Drawer">
              [◈ Dossier]
            </button>
          </div>

          <svg id="multiverse-svg" class="multiverse-svg" viewBox="0 0 3600 2100" preserveAspectRatio="xMidYMid meet">
            <defs>
              <filter id="glow-gold" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="7" result="blur" />
                <feMerge>
                  <feMergeNode in="blur" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>
              <filter id="glow-branch" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="6" result="blur" />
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
          <button class="nav-pill" onclick="openDrawer('multiverse-dossier')">[◈ Open Multiverse Dossier]</button>
        </div>
      </div>
    </section>

    <!-- ==================== VIEW B: THE STUDY ROADMAP ==================== -->
    <section id="view-roadmap" class="view-section" aria-label="View B: The Study Roadmap">
      <div class="epistemic-banner">
        <div>
          <strong>Interactive Conceptual Dependency Graph (Stages 00 → 04):</strong>
          Click any module card to highlight its <span style="color:var(--accent-amber);font-weight:600;">upstream prerequisites</span> and <span style="color:var(--accent-emerald);font-weight:600;">unlocked downstream topics</span>, inspect required mathematics and papers, check off mastery exercises, and launch its Theory, Exercises, Python code, or HTML Slides.
        </div>
        <button class="nav-pill" style="border-color:var(--accent-primary);color:var(--accent-primary);" onclick="openDrawer('roadmap-inspector')">[§ Inspector]</button>
      </div>

      <div class="filter-toolbar">
        <div class="filter-group">
          <label for="roadmap-category-select">Curriculum Line</label>
          <select id="roadmap-category-select" class="filter-select" onchange="renderRoadmap()">
            <option value="all">Unified (Central Spine + Multiverse Nexus)</option>
            <option value="spine">Central Spine Only (FIUBA / Classical TDA Core)</option>
            <option value="multiverse">Multiverse Radiations Only (Frontier Disciplines)</option>
          </select>
        </div>
        <div class="filter-group">
          <label for="roadmap-track-select">Specialization Pathway</label>
          <select id="roadmap-track-select" class="filter-select" onchange="renderRoadmap()">
            <option value="all">Complete Master Curriculum (Recommended Sequence #1 → #36)</option>
            <option value="graphs-flows">Graph Algorithms &amp; Continuous/Combinatorial Optimization</option>
            <option value="complexity-lowerbounds">Computational, Fine-Grained &amp; Structural Complexity</option>
            <option value="approx-convex">Approximation, Polyhedral Hierarchies &amp; Submodularity</option>
            <option value="randomized-sublinear">Randomized, Streaming, Sketching &amp; Sublinear Algorithms</option>
            <option value="games-online">Algorithmic Game Theory, Online Learning &amp; Privacy</option>
          </select>
        </div>
        <div class="filter-group">
          <label for="roadmap-stage-select">Filter by Stage</label>
          <select id="roadmap-stage-select" class="filter-select" onchange="renderRoadmap()">
            <option value="all">All 5 Curriculum Stages</option>
            <option value="00-prerequisites">Stage 00: Prerequisites &amp; Foundations</option>
            <option value="01-core-tda">Stage 01: Core Theory of Algorithms</option>
            <option value="02-advanced-tda">Stage 02: Advanced TDA &amp; Mastery</option>
            <option value="03-beyond-tda">Stage 03: Beyond TDA &amp; Neighboring Fields</option>
            <option value="04-research-frontier">Stage 04: Research Frontier &amp; PhD Preparation</option>
          </select>
        </div>
        <div class="filter-group">
          <label for="roadmap-search-input">Search Concepts, Theorems, or Algorithms</label>
          <input id="roadmap-search-input" type="text" class="filter-input" placeholder="e.g., Dijkstra, Duality, Treewidth, Chernoff, SETH..." oninput="renderRoadmap()" />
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

    <!-- ==================== VIEW A: THE ALGORITHMIC TIMELINE ==================== -->
    <section id="view-timeline" class="view-section" aria-label="View A: The Algorithmic Timeline">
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

  <div id="drawer-backdrop" class="drawer-backdrop" onclick="closeDrawer()"></div>

  <footer class="site-footer">
    <div><strong>theory-of-algorithms</strong> — Comprehensive Learning &amp; Research Infrastructure (Python 3 · English · Offline HTML)</div>
    <div>Verified through November 3, 2026 · Zero external runtime dependencies</div>
  </footer>

  <script id="embedded-timeline-data" type="application/json">{timeline_json}</script>
  <script id="embedded-study-path-data" type="application/json">{study_path_json}</script>

  <script>
    let TIMELINE_DATA = JSON.parse(document.getElementById('embedded-timeline-data').textContent);
    let STUDY_PATH_DATA = JSON.parse(document.getElementById('embedded-study-path-data').textContent);

    let selectedNodeId = '00-math';
    let selectedMilestoneId = TIMELINE_DATA[TIMELINE_DATA.length - 2].id;

    function toggleTheme() {{
      const html = document.documentElement;
      const current = html.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      try {{
        localStorage.setItem('tda-theme', next);
      }} catch (e) {{}}
    }}

    /* Drawer Management */
    function openDrawer(drawerId) {{
      document.querySelectorAll('.slide-drawer').forEach(d => {{
        if (d.id !== drawerId) d.classList.remove('open');
      }});
      const drawer = document.getElementById(drawerId);
      const backdrop = document.getElementById('drawer-backdrop');
      if (drawer) drawer.classList.add('open');
      if (backdrop) backdrop.classList.add('open');
    }}

    function closeDrawer(drawerId) {{
      if (drawerId) {{
        const drawer = document.getElementById(drawerId);
        if (drawer) drawer.classList.remove('open');
      }} else {{
        document.querySelectorAll('.slide-drawer').forEach(d => d.classList.remove('open'));
      }}
      const anyOpen = document.querySelector('.slide-drawer.open');
      const backdrop = document.getElementById('drawer-backdrop');
      if (backdrop && !anyOpen) backdrop.classList.remove('open');
    }}

    document.addEventListener('keydown', (e) => {{
      if (e.key === 'Escape') closeDrawer();
    }});

    function getNodeById(id) {{
      return STUDY_PATH_DATA.nodes.find(n => n.id === id);
    }}

    function computeTopologicalAncestors(nodeId) {{
      const ancestors = [];
      const visited = new Set();
      function dfs(currId) {{
        const curr = getNodeById(currId);
        if (!curr || !curr.prerequisites) return;
        for (const pid of curr.prerequisites) {{
          if (!visited.has(pid)) {{
            visited.add(pid);
            dfs(pid);
            ancestors.push(pid);
          }}
        }}
      }}
      dfs(nodeId);
      return ancestors;
    }}

    function renderDagEdges(activeNode) {{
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
      svg.setAttribute('viewBox', `0 0 ${{sWidth}} ${{sHeight}}`);

      const prereqSet = new Set(activeNode.prerequisites || []);
      const unlockSet = new Set(activeNode.unlocks || []);

      const edgesToDraw = [];

      STUDY_PATH_DATA.nodes.forEach(targetNode => {{
        (targetNode.prerequisites || []).forEach(sourceId => {{
          const sEl = document.querySelector(`[data-node-id="${{sourceId}}"]`);
          const tEl = document.querySelector(`[data-node-id="${{targetNode.id}}"]`);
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

          edgesToDraw.push({{ x1, y1, x2, y2, isPrereq, isUnlock, sourceId, targetId: targetNode.id }});
        }});
      }});

      edgesToDraw.sort((a, b) => {{
        const aVal = a.isPrereq || a.isUnlock ? 1 : 0;
        const bVal = b.isPrereq || b.isUnlock ? 1 : 0;
        return aVal - bVal;
      }});

      edgesToDraw.forEach(edge => {{
        const dx = Math.max(25, Math.abs(edge.x2 - edge.x1) * 0.45);
        const d = (edge.x2 > edge.x1)
          ? `M ${{edge.x1}} ${{edge.y1}} C ${{edge.x1 + dx}} ${{edge.y1}}, ${{edge.x2 - dx}} ${{edge.y2}}, ${{edge.x2}} ${{edge.y2}}`
          : `M ${{edge.x1}} ${{edge.y1}} C ${{edge.x1 + 35}} ${{edge.y1 - 25}}, ${{edge.x2 - 35}} ${{edge.y2 - 25}}, ${{edge.x2}} ${{edge.y2}}`;

        const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        path.setAttribute('d', d);
        path.setAttribute('fill', 'none');

        if (edge.isPrereq) {{
          path.setAttribute('stroke', '#f59e0b');
          path.setAttribute('stroke-width', '2.8');
          path.setAttribute('marker-end', 'url(#dag-arrow-prereq)');
          path.setAttribute('opacity', '1');
        }} else if (edge.isUnlock) {{
          path.setAttribute('stroke', '#10b981');
          path.setAttribute('stroke-width', '2.8');
          path.setAttribute('marker-end', 'url(#dag-arrow-unlock)');
          path.setAttribute('opacity', '1');
        }} else {{
          path.setAttribute('stroke', 'rgba(148, 163, 184, 0.22)');
          path.setAttribute('stroke-width', '1.2');
          path.setAttribute('marker-end', 'url(#dag-arrow-default)');
          path.setAttribute('opacity', '0.35');
        }}

        svgLayer.appendChild(path);
      }});
    }}

    function renderRoadmap() {{
      const track = document.getElementById('roadmap-track-select').value;
      const stageFilter = document.getElementById('roadmap-stage-select').value;
      const categorySelect = document.getElementById('roadmap-category-select');
      const categoryFilter = categorySelect ? categorySelect.value : 'all';
      const query = document.getElementById('roadmap-search-input').value.trim().toLowerCase();

      const stages = [
        {{ key: '00-prerequisites', title: 'Layer 0: Axiomatic Foundations', subtitle: 'Discrete Math, Proof Invariants & Graphs' }},
        {{ key: '01-core-tda', title: 'Layer 1: Classical Paradigms (Core TDA)', subtitle: 'The 9 Classical Algorithmic Pillars' }},
        {{ key: '02-advanced-tda', title: 'Layer 2: Advanced TDA & Hierarchies', subtitle: 'Graduate Extensions & Polyhedral Bounds' }},
        {{ key: '03-beyond-tda', title: 'Layer 3: Multiverse Nexus Disciplines', subtitle: 'Games, Physics, Optimization & Proof Complexity' }},
        {{ key: '04-research-frontier', title: 'Layer 4: Doctoral Frontier & Open Barriers', subtitle: '2022–2026 Frontier Breakthroughs & Unresolved Challenges' }}
      ];

      const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
      const prereqSet = new Set(activeNode.prerequisites || []);
      const unlockSet = new Set(activeNode.unlocks || []);

      const container = document.getElementById('roadmap-stage-columns');
      container.innerHTML = '';

      stages.forEach(st => {{
        if (stageFilter !== 'all' && stageFilter !== st.key) return;

        if (categoryFilter === 'spine' && (st.key === '02-advanced-tda' || st.key === '03-beyond-tda' || st.key === '04-research-frontier')) return;
        if (categoryFilter === 'multiverse' && (st.key === '00-prerequisites' || st.key === '01-core-tda')) return;

        const col = document.createElement('div');
        col.className = 'stage-column';
        col.innerHTML = `
          <div class="stage-col-header">
            <h3>${{st.title}}</h3>
            <span>${{st.subtitle}}</span>
          </div>
        `;

        const stageNodes = STUDY_PATH_DATA.nodes
          .filter(n => n.stage === st.key)
          .sort((a, b) => a.recommendedOrder - b.recommendedOrder);

        stageNodes.forEach(node => {{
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
                              node.rarityScore === 3 ? '[Lv 3 · Masters]' :
                              node.rarityScore === 2 ? '[Lv 2 · Core]' : '[Lv 0 · Basic]';

          card.innerHTML = `
            <div class="node-top">
              <span class="node-code">${{node.code}}</span>
              <span class="node-order">${{rarityBadge}}</span>
            </div>
            <div class="node-title">${{node.title}}</div>
            <div style="font-size:0.7rem;color:var(--text-muted);margin-top:0.25rem;">
              Step #${{node.recommendedOrder}} · ${{node.prerequisites ? node.prerequisites.length : 0}} prereqs
            </div>
          `;
          col.appendChild(card);
        }});

        container.appendChild(col);
      }});

      renderRoadmapInspector(activeNode);

      requestAnimationFrame(() => {{
        renderDagEdges(activeNode);
      }});
    }}

    function selectRoadmapNode(nodeId) {{
      selectedNodeId = nodeId;
      const activeNode = getNodeById(nodeId);
      renderRoadmap();
      if (activeNode) {{
        renderRoadmapInspector(activeNode);
        openDrawer('roadmap-inspector');
      }}
    }}

    function renderRoadmapInspector(node) {{
      const panel = document.getElementById('roadmap-inspector-content');
      if (!panel) return;

      const nextNode = node.nextRecommended ? getNodeById(node.nextRecommended) : null;

      const prereqPills = (node.prerequisites || []).length
        ? node.prerequisites.map(pid => {{
            const p = getNodeById(pid);
            return p ? `<span class="node-pill" onclick="selectRoadmapNode('${{p.id}}')">← ${{p.code}} ${{p.title}}</span>` : '';
          }}).join('')
        : '<span class="tag-chip">Axiomatic Entry Point — No Prior Repository Module Required</span>';

      const unlockPills = (node.unlocks || []).length
        ? node.unlocks.map(uid => {{
            const u = getNodeById(uid);
            return u ? `<span class="node-pill" onclick="selectRoadmapNode('${{u.id}}')">→ ${{u.code}} ${{u.title}}</span>` : '';
          }}).join('')
        : '<span class="tag-chip">Capstone Research Horizon</span>';

      const parallelPills = (node.parallelWith || []).length
        ? node.parallelWith.map(pid => {{
            const p = getNodeById(pid);
            return p ? `<span class="node-pill" onclick="selectRoadmapNode('${{p.id}}')">‖ ${{p.code}} ${{p.title}}</span>` : '';
          }}).join('')
        : '<span class="tag-chip">Direct sequential prerequisite</span>';

      const ancestors = computeTopologicalAncestors(node.id);
      const ancestorChainHtml = ancestors.length
        ? ancestors.map(aid => {{
            const a = getNodeById(aid);
            return a ? `<span class="node-pill" onclick="selectRoadmapNode('${{a.id}}')">${{a.code}}</span>` : '';
          }}).join(' <span style="color:var(--text-muted);font-size:0.75rem;">→</span> ')
        : '<span class="tag-chip">Foundational Root (Zero Ancestors)</span>';

      const checklistHtml = (node.practiceBeforeAdvancing || []).map((item, idx) => {{
        const storageKey = `tda-check-${{node.id}}-${{idx}}`;
        let checked = false;
        try {{ checked = localStorage.getItem(storageKey) === '1'; }} catch (e) {{}}
        return `
          <li>
            <input type="checkbox" id="${{storageKey}}" ${{checked ? 'checked' : ''}}
              onchange="try {{ localStorage.setItem('${{storageKey}}', this.checked ? '1' : '0'); }} catch(e){{}}" />
            <label for="${{storageKey}}">${{item}}</label>
          </li>
        `;
      }}).join('');

      const stars = '◆'.repeat(node.rarityScore || 3) + '◇'.repeat(5 - (node.rarityScore || 3));

      panel.innerHTML = `
        <div class="milestone-header">
          <span class="year-badge">${{node.code}} · ${{node.stageLabel}}</span>
          <span class="tag-chip">Recommended Step #${{node.recommendedOrder}} / 41</span>
        </div>
        <h2 style="font-size:1.15rem;margin:0.35rem 0;">${{node.title}}</h2>

        <div style="background:var(--bg-secondary);border:1px solid var(--border-color);border-radius:8px;padding:0.75rem;margin:0.75rem 0;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.35rem;">
            <strong style="color:var(--accent-primary);font-size:0.85rem;">${{node.layerTitle || 'Theory of Algorithms Stratum'}}</strong>
            <span style="color:#f59e0b;letter-spacing:1px;font-size:0.85rem;">${{stars}}</span>
          </div>
          <div style="font-size:0.78rem;color:var(--text-secondary);">${{node.rarity || 'Core Mathematical Curriculum'}}</div>
        </div>

        <div class="resource-grid">
          <a class="resource-link-btn" href="${{node.resources.readme}}">[DOC] Overview</a>
          <a class="resource-link-btn" href="${{node.resources.theory}}">[THM] Theory &amp; Proofs</a>
          <a class="resource-link-btn" href="${{node.resources.problems}}">[EX] Problems (Lv 0–5)</a>
          <a class="resource-link-btn" href="${{node.resources.solutions}}">[SOL] Solutions</a>
          <a class="resource-link-btn" href="${{node.resources.python}}">[PY] Python Code</a>
          <a class="resource-link-btn" href="${{node.resources.slides}}">[SLI] HTML Slides</a>
          ${{(node.resources.modularSlides || []).map((ms, i) => `
            <a class="resource-link-btn" href="${{ms.path}}" title="${{ms.title}}">[SLI-${{String.fromCharCode(65 + i)}}] Part ${{String.fromCharCode(65 + i)}} Slides</a>
          `).join('')}}
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Why Learn This Here?</h4>
          <p style="font-size:0.86rem;color:var(--text-secondary);">${{node.whyLearnFirst}}</p>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Topological Ancestor Trail (Full Correlative Path)</h4>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.35rem;margin-top:0.35rem;">
            ${{ancestorChainHtml}}
          </div>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Direct Upstream Prerequisites</h4>
          <div class="pill-list">${{prereqPills}}</div>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Downstream Concepts Unlocked</h4>
          <div class="pill-list">${{unlockPills}}</div>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Next Step &amp; Parallel Study</h4>
          <p style="margin-bottom:0.35rem;font-size:0.82rem;color:var(--text-secondary);">
            <strong>Immediate Next:</strong>
            ${{nextNode ? `<a href="javascript:void(0)" onclick="selectRoadmapNode('${{nextNode.id}}')">${{nextNode.code}} — ${{nextNode.title}}</a>` : 'Research Frontier Exploration'}}
          </p>
          <div class="pill-list">${{parallelPills}}</div>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Required Mathematical Machinery</h4>
          <div class="pill-list">
            ${{(node.mathRequired || []).map(m => `<span class="tag-chip">${{m}}</span>`).join('')}}
          </div>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">What to Practice Before Advancing (Mastery Checklist)</h4>
          <ul class="checklist-ul">${{checklistHtml}}</ul>
        </div>

        <div class="inspector-section" style="margin-top:1rem;padding-top:0.85rem;border-top:1px solid var(--border-color);">
          <h4 style="font-size:0.75rem;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.4rem;">Canonical Books &amp; Papers for This Level</h4>
          <ul class="checklist-ul">
            ${{(node.recommendedReadings || []).map(r => `<li>• <span>${{r}}</span></li>`).join('')}}
          </ul>
        </div>
      `;
    }}

    /* ==========================================================================
       VIEW A: TIMELINE & EPOCH RIBBON
       ========================================================================== */
    function renderEpochRibbon() {{
      const ribbonEl = document.getElementById('timeline-epoch-ribbon');
      if (!ribbonEl) return;

      const currentEra = document.getElementById('timeline-era-select').value;

      const epochData = [
        {{ key: 'Foundations & Computability', title: 'Foundations & Computability', span: '300 BCE–1949', count: 5 }},
        {{ key: 'Classical Paradigms & Optimization', title: 'Classical Paradigms & Optimization', span: '1950–1969', count: 10 }},
        {{ key: 'Complexity, NP-Completeness & Randomization', title: 'Complexity, NP & Randomization', span: '1970–1989', count: 15 }},
        {{ key: 'Approximation, Streaming, PCP & Parameterized Era', title: 'Approximation & Parameterized', span: '1990–2009', count: 13 }},
        {{ key: 'Fine-Grained, Spectral & Modern Graph Era', title: 'Fine-Grained & Modern Graph', span: '2010–2020', count: 3 }},
        {{ key: 'Contemporary Breakthroughs (2021–2026)', title: 'Contemporary Breakthroughs', span: '2021–2026', count: 9 }}
      ];

      ribbonEl.innerHTML = epochData.map(ep => {{
        const isActive = currentEra === ep.key;
        return `
          <div class="epoch-ribbon-card ${{isActive ? 'active' : ''}}" onclick="selectEpochRibbon('${{ep.key}}')">
            <div class="epoch-card-header">
              <span>${{ep.span}}</span>
              <span class="epoch-card-count">${{ep.count}} Landmarks</span>
            </div>
            <div class="epoch-card-title">${{ep.title}}</div>
          </div>
        `;
      }}).join('');
    }}

    function selectEpochRibbon(eraKey) {{
      const selectEl = document.getElementById('timeline-era-select');
      if (!selectEl) return;
      if (selectEl.value === eraKey) {{
        selectEl.value = 'all';
      }} else {{
        selectEl.value = eraKey;
      }}
      renderTimeline();
    }}

    function selectMilestone(msId) {{
      selectedMilestoneId = msId;
      const ms = TIMELINE_DATA.find(m => m.id === msId);
      renderTimeline();
      if (ms) {{
        renderTimelineInspector(ms);
        openDrawer('timeline-inspector');
      }}
    }}

    function renderTimeline() {{
      const era = document.getElementById('timeline-era-select').value;
      const horizon = document.getElementById('timeline-horizon-select').value;
      const query = document.getElementById('timeline-search-input').value.trim().toLowerCase();

      const filtered = TIMELINE_DATA.filter(ms => {{
        if (era !== 'all' && ms.era !== era) return false;
        if (horizon === 'historical' && ms.isContemporary) return false;
        if (horizon === 'contemporary' && !ms.isContemporary) return false;
        if (query) {{
          const hay = [
            ms.displayYear, ms.title, ms.contribution, ms.area, ms.paradigm,
            ms.whyItMatters, ms.source.citation, ...(ms.researchers || [])
          ].join(' ').toLowerCase();
          if (!hay.includes(query)) return false;
        }}
        return true;
      }});

      renderEpochRibbon();

      const streamEl = document.getElementById('timeline-list');
      if (!streamEl) return;
      streamEl.innerHTML = '';

      if (filtered.length === 0) {{
        streamEl.innerHTML = '<div style="text-align:center;padding:3rem;color:var(--text-muted);"><p>No milestones match the current filters.</p></div>';
        return;
      }}

      const activeMs = filtered.find(m => m.id === selectedMilestoneId) || filtered[0];

      filtered.forEach((ms, index) => {{
        const isEven = index % 2 === 0;
        const row = document.createElement('div');
        row.className = `timeline-item-row ${{isEven ? 'left' : 'right'}} ${{ms.isContemporary ? 'contemporary' : ''}}`;

        const card = document.createElement('div');
        card.className = `timeline-panoramic-card ${{ms.id === activeMs.id ? 'selected' : ''}}`;
        card.onclick = () => selectMilestone(ms.id);

        const doiBtn = ms.source && ms.source.url
          ? `<a class="resource-link-btn" href="${{ms.source.url}}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()">[DOI] Source</a>`
          : '';

        const firstRepoLink = ms.repoLinks && ms.repoLinks.length > 0
          ? `<a class="resource-link-btn" href="${{ms.repoLinks[0].path}}" onclick="event.stopPropagation()">[DIR] Module</a>`
          : '';

        card.innerHTML = `
          <div class="milestone-header" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;margin-bottom:0.4rem;">
            <span class="year-badge">${{ms.displayYear}}</span>
            <div class="tag-row">
              <span class="tag-chip">${{ms.era}}</span>
              <span class="tag-chip">${{ms.paradigm}}</span>
            </div>
          </div>
          <div class="milestone-title" style="font-size:1.08rem;font-weight:700;margin:0.35rem 0;">${{ms.title}}</div>
          <div class="milestone-authors" style="color:var(--accent-primary);font-size:0.85rem;font-weight:600;margin-bottom:0.45rem;">
            ${{(ms.researchers || []).join(', ')}}
          </div>
          <div class="milestone-summary" style="font-size:0.87rem;line-height:1.55;color:var(--text-secondary);margin-bottom:0.75rem;">
            ${{ms.contribution}}
          </div>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;align-items:center;">
            <button class="nav-pill" onclick="selectMilestone('${{ms.id}}'); openDrawer('timeline-inspector'); event.stopPropagation();">
              [INSP] Full Dossier
            </button>
            ${{doiBtn}}
            ${{firstRepoLink}}
          </div>
        `;

        row.innerHTML = `
          <div class="timeline-spine-node" title="${{ms.displayYear}} · ${{ms.title}}"></div>
          <div class="timeline-arm"></div>
        `;
        row.appendChild(card);
        streamEl.appendChild(row);
      }});

      renderTimelineInspector(activeMs);
    }}

    function renderTimelineInspector(ms) {{
      const panel = document.getElementById('timeline-inspector-content');
      if (!panel) return;

      const repoLinksHtml = (ms.repoLinks || []).map(link =>
        `<a class="resource-link-btn" href="${{link.path}}">[DIR] ${{link.label}}</a>`
      ).join('');

      panel.innerHTML = `
        <div class="milestone-header" style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.6rem;">
          <span class="year-badge">${{ms.displayYear}}</span>
          <span class="tag-chip">${{ms.era}}</span>
        </div>
        <h2 style="font-size:1.2rem;font-weight:800;color:var(--text-primary);margin-bottom:0.4rem;">${{ms.title}}</h2>
        <div class="milestone-authors" style="color:var(--accent-primary);font-size:0.85rem;font-weight:600;margin-bottom:1rem;">
          ${{(ms.researchers || []).join(', ')}}
        </div>

        <div class="dossier-section">
          <h4>Scientific Contribution &amp; Result</h4>
          <p>${{ms.contribution}}</p>
        </div>

        <div class="dossier-section">
          <h4>Why It Matters Historically &amp; Algorithmically</h4>
          <p>${{ms.whyItMatters}}</p>
        </div>

        <div class="dossier-section">
          <h4>Field &amp; Paradigm</h4>
          <div class="pill-list">
            <span class="tag-chip">Paradigm: ${{ms.paradigm}}</span>
            <span class="tag-chip">Area: ${{ms.area}}</span>
          </div>
        </div>

        <div class="dossier-section">
          <h4>Primary Publication &amp; Verification</h4>
          <p style="margin-bottom:0.45rem;">${{ms.source.citation}}</p>
          <a class="resource-link-btn" href="${{ms.source.url}}" target="_blank" rel="noopener noreferrer">[SRC] Open Primary Source / DOI / arXiv</a>
        </div>

        <div class="dossier-section">
          <h4>Study This Inside the Repository</h4>
          <div class="resource-grid">${{repoLinksHtml}}</div>
        </div>
      `;
    }}

    /* ==========================================================================
       MULTIVERSE UNIVERSE JAVASCRIPT CONTROLLER & PAN-ZOOM ENGINE
       ========================================================================== */
    const MULTIVERSE_DATA = {mv_json_str};

    let activeMultiverseBranch = 'all';
    let activeMultiverseNodeId = 'QTM-1';
    let highlightedTrunkNodeId = null;

    /* Pan-Zoom Camera Engine */
    let canvasState = {{
      minX: 0,
      minY: 0,
      width: 3600,
      height: 2100,
      isDragging: false,
      startX: 0,
      startY: 0,
      startMinX: 0,
      startMinY: 0,
      animId: null
    }};

    function updateSvgViewBox() {{
      const svg = document.getElementById('multiverse-svg');
      if (svg) {{
        svg.setAttribute('viewBox', `${{canvasState.minX}} ${{canvasState.minY}} ${{canvasState.width}} ${{canvasState.height}}`);
      }}
    }}

    function zoomCanvas(factor, clientCenterX, clientCenterY) {{
      const svg = document.getElementById('multiverse-svg');
      if (!svg) return;
      const rect = svg.getBoundingClientRect();

      const normX = clientCenterX !== undefined ? (clientCenterX - rect.left) / rect.width : 0.5;
      const normY = clientCenterY !== undefined ? (clientCenterY - rect.top) / rect.height : 0.5;

      const svgCursorX = canvasState.minX + normX * canvasState.width;
      const svgCursorY = canvasState.minY + normY * canvasState.height;

      let newWidth = canvasState.width * factor;
      if (newWidth < 900) newWidth = 900;
      if (newWidth > 7200) newWidth = 7200;

      const newHeight = newWidth * (2100 / 3600);

      canvasState.minX = svgCursorX - normX * newWidth;
      canvasState.minY = svgCursorY - normY * newHeight;
      canvasState.width = newWidth;
      canvasState.height = newHeight;

      updateSvgViewBox();
    }}

    function animateCamera(targetMinX, targetMinY, targetW, targetH, duration = 320) {{
      if (canvasState.animId) cancelAnimationFrame(canvasState.animId);

      const startMinX = canvasState.minX;
      const startMinY = canvasState.minY;
      const startW = canvasState.width;
      const startH = canvasState.height;
      const startTime = performance.now();

      function step(now) {{
        const elapsed = now - startTime;
        const progress = Math.min(1, elapsed / duration);
        const ease = progress < 0.5 ? 2 * progress * progress : -1 + (4 - 2 * progress) * progress;

        canvasState.minX = startMinX + (targetMinX - startMinX) * ease;
        canvasState.minY = startMinY + (targetMinY - startMinY) * ease;
        canvasState.width = startW + (targetW - startW) * ease;
        canvasState.height = startH + (targetH - startH) * ease;
        updateSvgViewBox();

        if (progress < 1) {{
          canvasState.animId = requestAnimationFrame(step);
        }} else {{
          canvasState.animId = null;
        }}
      }}

      canvasState.animId = requestAnimationFrame(step);
    }}

    function resetCanvasZoom() {{
      animateCamera(0, 0, 3600, 2100);
      const hudSelect = document.getElementById('hud-sector-select');
      if (hudSelect) hudSelect.value = 'all';
    }}

    function focusMultiverseSector(sectorKey) {{
      const sectors = {{
        all:     {{ x: 0,    y: 0,    w: 3600, h: 2100 }},
        trunk:   {{ x: 150,  y: 750,  w: 3450, h: 650 }},
        quantum: {{ x: 120,  y: 60,   w: 750,  h: 1080 }},
        algebra: {{ x: 580,  y: 60,   w: 550,  h: 1080 }},
        geom:    {{ x: 1020, y: 60,   w: 550,  h: 1080 }},
        opt:     {{ x: 1550, y: 60,   w: 550,  h: 1080 }},
        econ:    {{ x: 1850, y: 60,   w: 750,  h: 1080 }},
        log:     {{ x: 2600, y: 60,   w: 750,  h: 1080 }},
        info:    {{ x: 250,  y: 980,  w: 950,  h: 1100 }},
        bio:     {{ x: 800,  y: 980,  w: 550,  h: 1100 }},
        cogsci:  {{ x: 1250, y: 980,  w: 550,  h: 1100 }},
        verif:   {{ x: 1800, y: 980,  w: 550,  h: 1100 }},
        distrib: {{ x: 2250, y: 980,  w: 650,  h: 1100 }},
        phys:    {{ x: 2950, y: 980,  w: 650,  h: 1100 }}
      }};

      const target = sectors[sectorKey] || sectors.all;
      animateCamera(target.x, target.y, target.w, target.h, 350);

      const hudSelect = document.getElementById('hud-sector-select');
      if (hudSelect && hudSelect.value !== sectorKey) hudSelect.value = sectorKey;
    }}

    function initCanvasPanZoom() {{
      const svg = document.getElementById('multiverse-svg');
      if (!svg) return;

      svg.addEventListener('pointerdown', (e) => {{
        if (e.button !== 0 && e.pointerType === 'mouse') return;
        if (e.target.closest('.branch-node-circle, .trunk-node-circle, .branch-placard-group')) return;

        if (canvasState.animId) {{
          cancelAnimationFrame(canvasState.animId);
          canvasState.animId = null;
        }}

        canvasState.isDragging = true;
        canvasState.startX = e.clientX;
        canvasState.startY = e.clientY;
        canvasState.startMinX = canvasState.minX;
        canvasState.startMinY = canvasState.minY;
        svg.classList.add('dragging');
        svg.setPointerCapture(e.pointerId);
      }});

      svg.addEventListener('pointermove', (e) => {{
        if (!canvasState.isDragging) return;
        const rect = svg.getBoundingClientRect();
        const scale = canvasState.width / rect.width;
        const dx = (e.clientX - canvasState.startX) * scale;
        const dy = (e.clientY - canvasState.startY) * scale;

        canvasState.minX = canvasState.startMinX - dx;
        canvasState.minY = canvasState.startMinY - dy;
        updateSvgViewBox();
      }});

      const stopDrag = (e) => {{
        if (canvasState.isDragging) {{
          canvasState.isDragging = false;
          svg.classList.remove('dragging');
          try {{ svg.releasePointerCapture(e.pointerId); }} catch(err) {{}}
        }}
      }};

      svg.addEventListener('pointerup', stopDrag);
      svg.addEventListener('pointercancel', stopDrag);
      svg.addEventListener('pointerleave', stopDrag);

      svg.addEventListener('wheel', (e) => {{
        e.preventDefault();
        const factor = e.deltaY < 0 ? 0.88 : 1.14;
        zoomCanvas(factor, e.clientX, e.clientY);
      }}, {{ passive: false }});
    }}

    /* 12 Dedicated Non-Overlapping Sector Coordinates */
    const branchGeometry = {{
      // 6 North Branches (launching upwards into Y < 1050):
      quantum: {{ startX: 700,  startY: 1050, cp1X: 520,  cp1Y: 680,  cp2X: 320,  cp2Y: 380,  endX: 240,  endY: 160 }},
      algebra: {{ startX: 700,  startY: 1050, cp1X: 720,  cp1Y: 680,  cp2X: 780,  cp2Y: 360,  endX: 820,  endY: 140 }},
      geom:    {{ startX: 1100, startY: 1050, cp1X: 1180, cp1Y: 680,  cp2X: 1280, cp2Y: 360,  endX: 1340, endY: 140 }},
      opt:     {{ startX: 1900, startY: 1050, cp1X: 1880, cp1Y: 680,  cp2X: 1840, cp2Y: 360,  endX: 1820, endY: 130 }},
      econ:    {{ startX: 1900, startY: 1050, cp1X: 2080, cp1Y: 680,  cp2X: 2320, cp2Y: 380,  endX: 2440, endY: 150 }},
      log:     {{ startX: 2700, startY: 1050, cp1X: 2840, cp1Y: 680,  cp2X: 3050, cp2Y: 380,  endX: 3150, endY: 160 }},

      // 6 South Branches (launching downwards into Y > 1050):
      info:    {{ startX: 1100, startY: 1050, cp1X: 850,  cp1Y: 1420, cp2X: 550,  cp2Y: 1720, endX: 400,  endY: 1960 }},
      bio:     {{ startX: 1100, startY: 1050, cp1X: 1060, cp1Y: 1420, cp2X: 980,  cp2Y: 1720, endX: 940,  endY: 1980 }},
      cogsci:  {{ startX: 1500, startY: 1050, cp1X: 1480, cp1Y: 1420, cp2X: 1490, cp2Y: 1720, endX: 1480, endY: 2000 }},
      verif:   {{ startX: 2300, startY: 1050, cp1X: 2200, cp1Y: 1420, cp2X: 2080, cp2Y: 1720, endX: 2020, endY: 1980 }},
      distrib: {{ startX: 2300, startY: 1050, cp1X: 2420, cp1Y: 1420, cp2X: 2560, cp2Y: 1720, endX: 2620, endY: 1960 }},
      phys:    {{ startX: 3500, startY: 1050, cp1X: 3450, cp1Y: 1420, cp2X: 3340, cp2Y: 1720, endX: 3260, endY: 1940 }}
    }};

    function initMultiverse() {{
      renderMultiverseSVG();
      selectMultiverseNode(activeMultiverseNodeId, false);
      initCanvasPanZoom();
    }}

    function switchView(viewName) {{
      closeDrawer();
      document.getElementById('view-multiverse').classList.toggle('active', viewName === 'multiverse');
      document.getElementById('view-roadmap').classList.toggle('active', viewName === 'roadmap');
      document.getElementById('view-timeline').classList.toggle('active', viewName === 'timeline');

      const btnMulti = document.getElementById('tab-multiverse');
      const btnRoad = document.getElementById('tab-roadmap');
      const btnTime = document.getElementById('tab-timeline');

      if (btnMulti) {{
        btnMulti.classList.toggle('active', viewName === 'multiverse');
        btnMulti.setAttribute('aria-selected', viewName === 'multiverse');
      }}
      if (btnRoad) {{
        btnRoad.classList.toggle('active', viewName === 'roadmap');
        btnRoad.setAttribute('aria-selected', viewName === 'roadmap');
      }}
      if (btnTime) {{
        btnTime.classList.toggle('active', viewName === 'timeline');
        btnTime.setAttribute('aria-selected', viewName === 'timeline');
      }}

      if (viewName === 'roadmap') {{
        requestAnimationFrame(() => {{
          const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
          renderRoadmap();
          renderDagEdges(activeNode);
        }});
      }} else if (viewName === 'multiverse') {{
        requestAnimationFrame(() => {{
          updateSvgViewBox();
        }});
      }} else if (viewName === 'timeline') {{
        requestAnimationFrame(() => {{
          renderEpochRibbon();
        }});
      }}
    }}

    function filterMultiverseBranch(branchId) {{
      activeMultiverseBranch = branchId;
      document.querySelectorAll('#multiverse-branch-filters .branch-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-branch') === branchId);
      }});

      if (branchId !== 'all') {{
        focusMultiverseSector(branchId);
        const br = MULTIVERSE_DATA.branches.find(b => b.id === branchId);
        if (br && br.milestones.length > 0) {{
          selectMultiverseNode(br.milestones[0].id);
        }}
      }} else {{
        resetMultiverseHighlight();
        focusMultiverseSector('all');
      }}

      renderMultiverseSVG();
    }}

    function selectMultiverseNode(nodeId, shouldOpenDrawer = true) {{
      activeMultiverseNodeId = nodeId;
      highlightedTrunkNodeId = null;
      renderMultiverseSVG();
      renderMultiverseDossier(nodeId, shouldOpenDrawer);
    }}

    function selectTrunkNode(trunkId, shouldOpenDrawer = true) {{
      highlightedTrunkNodeId = trunkId;
      activeMultiverseNodeId = null;
      renderMultiverseSVG();
      renderTrunkDossier(trunkId, shouldOpenDrawer);
    }}

    function resetMultiverseHighlight() {{
      activeMultiverseBranch = 'all';
      highlightedTrunkNodeId = null;
      document.querySelectorAll('#multiverse-branch-filters .branch-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-branch') === 'all');
      }});
      const search = document.getElementById('multiverse-search');
      if (search) search.value = '';
      renderMultiverseSVG();
      resetCanvasZoom();
    }}

    function handleMultiverseSearch() {{
      renderMultiverseSVG();
    }}

    function renderMultiverseSVG() {{
      const svg = document.getElementById('multiverse-svg');
      const svgGrid = document.getElementById('svg-grid-backdrop');
      const svgBranches = document.getElementById('svg-branch-paths');
      const svgTrunk = document.getElementById('svg-trunk-path');
      const svgNodes = document.getElementById('svg-nodes');
      if (!svg || !svgGrid || !svgBranches || !svgTrunk || !svgNodes) return;

      svgGrid.innerHTML = '';
      svgBranches.innerHTML = '';
      svgTrunk.innerHTML = '';
      svgNodes.innerHTML = '';

      const queryInput = document.getElementById('multiverse-search');
      const query = queryInput ? queryInput.value.trim().toLowerCase() : '';

      // 1. Astronomical Grid Backdrop
      for (let x = 300; x <= 3500; x += 400) {{
        const vLine = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        vLine.setAttribute('x1', String(x));
        vLine.setAttribute('y1', '80');
        vLine.setAttribute('x2', String(x));
        vLine.setAttribute('y2', '2020');
        vLine.setAttribute('stroke', 'rgba(255, 255, 255, 0.035)');
        vLine.setAttribute('stroke-dasharray', '4 8');
        svgGrid.appendChild(vLine);
      }}

      for (let y = 200; y <= 2000; y += 250) {{
        const hLine = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        hLine.setAttribute('x1', '150');
        hLine.setAttribute('y1', String(y));
        hLine.setAttribute('x2', '3550');
        hLine.setAttribute('y2', String(y));
        hLine.setAttribute('stroke', 'rgba(255, 255, 255, 0.035)');
        hLine.setAttribute('stroke-dasharray', '4 8');
        svgGrid.appendChild(hLine);
      }}

      // 2. Central Golden Trunk Line (Y = 1050)
      const trunkPoints = MULTIVERSE_DATA.trunk;
      const trunkD = `M ${{trunkPoints[0].x}} 1050 L ${{trunkPoints[trunkPoints.length - 1].x}} 1050`;
      const trunkPathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      trunkPathEl.setAttribute('d', trunkD);
      trunkPathEl.setAttribute('class', 'trunk-line');
      svgTrunk.appendChild(trunkPathEl);

      // 3. 12 Dedicated Non-Overlapping Branch Corridors
      MULTIVERSE_DATA.branches.forEach(branch => {{
        const geom = branchGeometry[branch.id];
        if (!geom) return;

        const isDimmed = activeMultiverseBranch !== 'all' && activeMultiverseBranch !== branch.id;
        const isHighlighted = activeMultiverseBranch === branch.id || (highlightedTrunkNodeId && branch.rootNodeId === highlightedTrunkNodeId);

        const curveD = `M ${{geom.startX}} ${{geom.startY}} C ${{geom.cp1X}} ${{geom.cp1Y}}, ${{geom.cp2X}} ${{geom.cp2Y}}, ${{geom.endX}} ${{geom.endY}}`;
        const pathEl = document.createElementNS('http://www.w3.org/2000/svg', 'path');
        pathEl.setAttribute('d', curveD);
        pathEl.setAttribute('class', `nexus-branch-path ${{isDimmed ? 'dimmed' : ''}} ${{isHighlighted ? 'highlighted' : ''}}`);
        pathEl.setAttribute('stroke', branch.color);
        pathEl.style.color = branch.color;
        pathEl.onclick = () => filterMultiverseBranch(branch.id);
        svgBranches.appendChild(pathEl);

        // Calculate 5 milestone positions along Bézier curve (t = 0.22, 0.40, 0.58, 0.76, 0.94)
        branch.milestones.forEach((ms, idx) => {{
          const t = 0.22 + idx * 0.18;
          const u = 1 - t;
          const nodeX = u*u*u*geom.startX + 3*u*u*t*geom.cp1X + 3*u*t*t*geom.cp2X + t*t*t*geom.endX;
          const nodeY = u*u*u*geom.startY + 3*u*u*t*geom.cp1Y + 3*u*t*t*geom.cp2Y + t*t*t*geom.endY;

          const isNodeActive = activeMultiverseNodeId === ms.id;
          const matchesQuery = query ? [ms.id, ms.title, ms.authors].join(' ').toLowerCase().includes(query) : true;

          const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
          g.setAttribute('class', `branch-node-group ${{isDimmed ? 'dimmed' : ''}}`);
          g.style.cursor = 'pointer';
          g.onclick = (e) => {{
            e.stopPropagation();
            selectMultiverseNode(ms.id);
          }};

          // Outer halo ring
          const halo = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
          halo.setAttribute('cx', String(nodeX));
          halo.setAttribute('cy', String(nodeY));
          halo.setAttribute('r', isNodeActive ? '13' : '9');
          halo.setAttribute('fill', 'rgba(11, 15, 25, 0.9)');
          halo.setAttribute('stroke', branch.color);
          halo.setAttribute('stroke-width', isNodeActive ? '3' : '2');
          if (isNodeActive) halo.setAttribute('filter', 'url(#glow-branch)');
          g.appendChild(halo);

          // Inner solid core
          const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
          circle.setAttribute('cx', String(nodeX));
          circle.setAttribute('cy', String(nodeY));
          circle.setAttribute('r', isNodeActive ? '7' : (matchesQuery && query ? '6' : '4.5'));
          circle.setAttribute('fill', isNodeActive ? '#ffffff' : branch.color);
          circle.setAttribute('class', `branch-node-circle ${{isNodeActive ? 'active' : ''}}`);
          g.appendChild(circle);

          // Milestone Placard text block (Full Title, NO truncation!)
          const textGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g');
          textGroup.setAttribute('class', 'branch-placard-group');

          let textX = nodeX + 16;
          let textAnchor = 'start';
          if (nodeX > 3250 || (branch.id === 'log' && idx >= 3)) {{
            textX = nodeX - 16;
            textAnchor = 'end';
          }}

          // Line 1: Badge / ID + Era
          const t1 = document.createElementNS('http://www.w3.org/2000/svg', 'text');
          t1.setAttribute('x', String(textX));
          t1.setAttribute('y', String(nodeY - 8));
          t1.setAttribute('text-anchor', textAnchor);
          t1.setAttribute('class', 'node-placard-id');
          t1.setAttribute('fill', branch.color);
          t1.textContent = `${{ms.id}} ${{ms.era ? `· ${{ms.era}}` : ''}}`;
          textGroup.appendChild(t1);

          // Line 2: Full Title
          const t2 = document.createElementNS('http://www.w3.org/2000/svg', 'text');
          t2.setAttribute('x', String(textX));
          t2.setAttribute('y', String(nodeY + 8));
          t2.setAttribute('text-anchor', textAnchor);
          t2.setAttribute('class', 'node-placard-title');
          t2.setAttribute('fill', isNodeActive ? '#ffffff' : '#f1f5f9');
          t2.textContent = ms.title;
          textGroup.appendChild(t2);

          // Line 3: Authors
          if (ms.authors) {{
            const t3 = document.createElementNS('http://www.w3.org/2000/svg', 'text');
            t3.setAttribute('x', String(textX));
            t3.setAttribute('y', String(nodeY + 22));
            t3.setAttribute('text-anchor', textAnchor);
            t3.setAttribute('class', 'node-placard-authors');
            t3.setAttribute('fill', '#94a3b8');
            t3.textContent = ms.authors;
            textGroup.appendChild(t3);
          }}

          g.appendChild(textGroup);
          svgNodes.appendChild(g);
        }});
      }});

      // 4. Golden Trunk Nodes (ST-0 through ST-8)
      MULTIVERSE_DATA.trunk.forEach(tNode => {{
        const isTrunkActive = highlightedTrunkNodeId === tNode.id;
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.style.cursor = 'pointer';
        g.onclick = (e) => {{
          e.stopPropagation();
          selectTrunkNode(tNode.id);
        }};

        // Outer halo
        const halo = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        halo.setAttribute('cx', String(tNode.x));
        halo.setAttribute('cy', '1050');
        halo.setAttribute('r', isTrunkActive ? '18' : '13');
        halo.setAttribute('fill', 'rgba(15, 23, 42, 0.95)');
        halo.setAttribute('stroke', '#fbbf24');
        halo.setAttribute('stroke-width', isTrunkActive ? '4' : '3');
        if (isTrunkActive) halo.setAttribute('filter', 'url(#glow-gold)');
        g.appendChild(halo);

        // Core dot
        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', String(tNode.x));
        circle.setAttribute('cy', '1050');
        circle.setAttribute('r', isTrunkActive ? '9' : '6.5');
        circle.setAttribute('fill', '#fbbf24');
        g.appendChild(circle);

        const isRightEdge = tNode.x > 3200;
        const isLeftEdge = tNode.x < 400;
        const textAnchor = isRightEdge ? 'end' : (isLeftEdge ? 'start' : 'middle');
        const labelX = isRightEdge ? tNode.x - 18 : (isLeftEdge ? tNode.x + 18 : tNode.x);

        // Code label above trunk (y = 1018)
        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', String(labelX));
        text.setAttribute('y', '1018');
        text.setAttribute('text-anchor', textAnchor);
        text.setAttribute('class', 'trunk-node-code');
        text.setAttribute('fill', '#fbbf24');
        text.textContent = tNode.code;
        g.appendChild(text);

        // Title below trunk (y = 1084)
        const sub = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        sub.setAttribute('x', String(labelX));
        sub.setAttribute('y', '1084');
        sub.setAttribute('text-anchor', textAnchor);
        sub.setAttribute('class', 'trunk-node-title');
        sub.setAttribute('fill', '#f1f5f9');
        sub.textContent = tNode.title;
        g.appendChild(sub);

        // Paradigm below title (y = 1104)
        const pgm = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        pgm.setAttribute('x', String(labelX));
        pgm.setAttribute('y', '1104');
        pgm.setAttribute('text-anchor', textAnchor);
        pgm.setAttribute('class', 'trunk-node-paradigm');
        pgm.setAttribute('fill', '#94a3b8');
        pgm.textContent = tNode.paradigm;
        g.appendChild(pgm);

        svgNodes.appendChild(g);
      }});
    }}

    function renderMultiverseDossier(nodeId, shouldOpenDrawer = true) {{
      const panel = document.getElementById('multiverse-dossier-content');
      if (!panel) return;

      let foundBranch = null;
      let foundMilestone = null;

      for (const br of MULTIVERSE_DATA.branches) {{
        for (const ms of br.milestones) {{
          if (ms.id === nodeId) {{
            foundBranch = br;
            foundMilestone = ms;
            break;
          }}
        }}
        if (foundMilestone) break;
      }}

      if (!foundMilestone) return;

      const booksHtml = (foundMilestone.books && foundMilestone.books.length > 0)
        ? foundMilestone.books.map(b => `
            <div class="book-item">
              <span class="book-tier ${{b.tier || 'tier-monograph'}}">${{b.label || 'MONOGRAPH'}}</span>
              <span>${{b.title}}</span>
            </div>
          `).join('')
        : `<p style="font-size:0.84rem;color:var(--text-secondary);">Consult the complete branch research monograph in <code>${{foundBranch.monographPath}}</code>.</p>`;

      const mechanicsText = foundMilestone.mechanics || foundMilestone.summary || 'Formal algorithmic specification documented in the branch monograph.';
      const industryText = foundMilestone.industry || foundMilestone.applications || 'Widely used in production systems, algorithmic trading, and modern AI foundation research.';
      const whyLearnText = foundMilestone.whyLearn || 'Establishes fundamental theoretical limits, optimal bounds, and algorithmic frameworks for this disciplinary nexus.';
      const levelText = foundMilestone.level || foundMilestone.rarity || 'Advanced TDA Frontier';
      const rarityBadge = foundMilestone.rarity || 'Level 4 · Specialized Disciplinary Nexus';

      const provenBoxHtml = foundMilestone.proven ? `
        <div class="proven-box">
          <strong>Solid Proven Ground:</strong> ${{foundMilestone.proven}}
        </div>
      ` : '';

      const openFrontierHtml = foundMilestone.openFrontier ? `
        <div class="open-box">
          <strong>The Open Frontier:</strong> ${{foundMilestone.openFrontier}}
          <div style="font-size:0.75rem;margin-top:0.35rem;opacity:0.85;">
            <em>Notice to Student: If you prove or beat this bound, you have made a genuine worldwide theoretical discovery.</em>
          </div>
        </div>
      ` : '';

      const citationText = foundMilestone.citation || `${{foundMilestone.authors}} (DOI: ${{foundMilestone.doi}})`;

      panel.innerHTML = `
        <div class="dossier-kicker">
          <span class="dossier-branch-badge" style="background:${{foundBranch.color}};color:${{foundBranch.color === '#f59e0b' || foundBranch.color === '#10b981' || foundBranch.color === '#14b8a6' || foundBranch.color === '#84cc16' || foundBranch.color === '#eab308' || foundBranch.color === '#06b6d4' ? '#000' : '#fff'}}">
            ${{foundBranch.icon}} ${{foundBranch.name}}
          </span>
          <span class="dossier-distance-badge">Divergence: ${{foundBranch.divergenceAngle}} · ${{foundBranch.distance}}</span>
        </div>

        <div class="dossier-title">${{foundMilestone.title}} ${{foundMilestone.era ? `(${{foundMilestone.era}})` : ''}}</div>
        <div class="dossier-authors">Key Researchers: ${{foundMilestone.authors}}</div>

        <div style="margin-bottom:0.75rem;">
          <span class="tag-chip" style="border-color:${{foundBranch.color}};">${{levelText}}</span>
          <span class="rarity-pill">[RARITY] ${{rarityBadge}}</span>
        </div>

        <div class="dossier-section">
          <h4>Formal Algorithmic Mechanics</h4>
          <p>${{mechanicsText}}</p>
        </div>

        <div class="dossier-section">
          <h4>Why You Must Learn This (Grounding)</h4>
          <p>${{whyLearnText}}</p>
        </div>

        <div class="dossier-section">
          <h4>Where It Is Used Today in Industry &amp; Tech</h4>
          <p>${{industryText}}</p>
        </div>

        ${{provenBoxHtml || openFrontierHtml ? `
        <div class="dossier-section">
          <h4>Solid Proven Ground vs. The Open Research Frontier</h4>
          ${{provenBoxHtml}}
          ${{openFrontierHtml}}
        </div>
        ` : ''}}

        <div class="dossier-section">
          <h4>Foundational Reading &amp; Canon</h4>
          ${{booksHtml}}
        </div>

        <div class="dossier-section">
          <h4>Primary Publication &amp; DOI</h4>
          <p style="margin-bottom:0.4rem;">${{citationText}}</p>
          <a class="resource-link-btn" href="https://doi.org/${{foundMilestone.doi}}" target="_blank" rel="noopener noreferrer">
            [DOI] Open Primary Paper (DOI: ${{foundMilestone.doi}})
          </a>
        </div>

        <div class="dossier-section">
          <h4>Full Branch Monograph in Repository</h4>
          <a class="resource-link-btn" href="${{foundBranch.monographPath}}" target="_blank">
            [MONO] Open Complete Branch Monograph (${{foundBranch.name}})
          </a>
        </div>
      `;

      if (shouldOpenDrawer) {{
        openDrawer('multiverse-dossier');
      }}
    }}

    function renderTrunkDossier(trunkId, shouldOpenDrawer = true) {{
      const panel = document.getElementById('multiverse-dossier-content');
      if (!panel) return;

      const tNode = MULTIVERSE_DATA.trunk.find(t => t.id === trunkId);
      if (!tNode) return;

      const branchingList = (tNode.branchesOriginated || []).map(bId => {{
        const br = MULTIVERSE_DATA.branches.find(b => b.id === bId);
        return br ? `<span class="dossier-branch-badge" style="background:${{br.color}};color:${{br.color === '#f59e0b' || br.color === '#10b981' || br.color === '#14b8a6' || br.color === '#84cc16' || br.color === '#eab308' || br.color === '#06b6d4' ? '#000' : '#fff'}};cursor:pointer;margin:0.2rem;display:inline-block;" onclick="filterMultiverseBranch('${{br.id}}')">${{br.icon}} ${{br.name}}</span>` : '';
      }}).join('');

      panel.innerHTML = `
        <div class="dossier-kicker">
          <span class="dossier-branch-badge" style="background:#fbbf24;color:#000;">THE SACRED TIMELINE (CORE TDA SPINDLE)</span>
          <span class="dossier-distance-badge">Spine Coordinate: X=${{tNode.x}}, Y=1050</span>
        </div>

        <div class="dossier-title">${{tNode.code}}: ${{tNode.title}}</div>
        <div class="dossier-authors">Paradigm: ${{tNode.paradigm}}</div>

        <div class="dossier-section">
          <h4>Theoretical Canon &amp; Invariants</h4>
          <p>${{tNode.summary}}</p>
        </div>

        <div class="dossier-section">
          <h4>Nexus Branches Originating Here</h4>
          <p style="margin-bottom:0.5rem;">The following specialized disciplines fracture and branch out from this core milestone:</p>
          <div>${{branchingList || '<span class="tag-chip">Foundational baseline node</span>'}}</div>
        </div>

        <div class="dossier-section">
          <h4>How to Study This Milestone</h4>
          <p>Master this stage on the Sacred Timeline before adventuring into its diverging nexus branches. You must have rock-solid algorithmic foundations before attempting research-grade frontier theories.</p>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-top:0.6rem;">
            <a class="resource-link-btn" href="javascript:void(0)" onclick="closeDrawer(); switchView('roadmap');">[MAP] View in Study Roadmap</a>
            <a class="resource-link-btn" href="slides/README.md">[SLI] Launch Lecture Slides</a>
          </div>
        </div>
      `;

      if (shouldOpenDrawer) {{
        openDrawer('multiverse-dossier');
      }}
    }}

    /* Initialize Theme, Components, and Listeners */
    (function init() {{
      try {{
        const savedTheme = localStorage.getItem('tda-theme');
        if (savedTheme === 'light' || savedTheme === 'dark') {{
          document.documentElement.setAttribute('data-theme', savedTheme);
        }}
      }} catch (e) {{}}

      initMultiverse();
      renderRoadmap();
      renderTimeline();

      // Dynamic resize observer for Roadmap DAG arrows
      if (window.ResizeObserver) {{
        const ro = new ResizeObserver(() => {{
          const stageColsEl = document.getElementById('roadmap-stage-columns');
          if (stageColsEl && stageColsEl.offsetParent !== null) {{
            const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
            renderDagEdges(activeNode);
          }}
        }});
        const stageColsEl = document.getElementById('roadmap-stage-columns');
        if (stageColsEl) ro.observe(stageColsEl);
      }}

      // Scroll listener on Roadmap container
      const roadmapWrap = document.querySelector('.roadmap-canvas-wrapper');
      if (roadmapWrap) {{
        roadmapWrap.addEventListener('scroll', () => {{
          const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
          renderDagEdges(activeNode);
        }});
      }}

      // Window resize listener
      window.addEventListener('resize', () => {{
        const activeNode = getNodeById(selectedNodeId) || STUDY_PATH_DATA.nodes[0];
        renderDagEdges(activeNode);
      }});
    }})();
  </script>
</body>
</html>"""

    INDEX_HTML.write_text(html_content, encoding="utf-8")
    print("Successfully overhauled index.html!")

if __name__ == "__main__":
    build_overhauled_index()
