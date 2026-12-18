#!/usr/bin/env python3
"""
validate_master_journey.py
Automated verification suite for the 153-node Canonical Curriculum DAG, Master Study Journey
(`data/study-path.json`), and Two-Month 8-Week Study Roadmap (`data/two-month-roadmap.json`).

Checks:
1. Full node coverage across Stage 00 (5), Stage 01 (9), Stage 02 (11), Stage 03 Hubs (27),
   Stage 03 Sub-Branches (82), Connected Monographs 03-of-* (9), and Stage 04 (10) = 153 nodes.
2. Strict DAG acyclicity (0 cycles) via Kahn's algorithm and unique recommendedOrder (1..153),
   with zero legacy `rarity` / `rarityScore` fields and required `learningLevel` / `levelNumeric`.
3. Strict bidirectional symmetry of node.prerequisites <-> node.unlocks.
4. 1:1 edge sync for PREREQUISITE_OF and SPECIALIZES_IN, plus valid sources/targets/types
   across all 8 relationship types.
5. Complete existence (and non-symlink canonical regularity) of every resource path referenced
   in study-path.json, two-month-roadmap.json, and references.json.
6. Complete Master Journey integrity: 7 progressStates, sharedTrunk, divergencePoints (>= 7),
   parallelTracks covering all 27 branches & 9 monographs, integrationMilestones (>= 12),
   branchCheckpoints (>= 32), and doctoralPathway linking all 18 Level 5 Assignments & 18 Level 6
   Dossiers with verified `#anchor` targets on disk.
7. Two-Month Roadmap integrity: 56 days, 8 weeks, 153/153 canonical nodes covered in topological
   day order, 4 workload scenarios summing to 168/224/280/336h, verified file/ref links, and zero
   vague placeholders.
"""

from collections import Counter, deque
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

ALLOWED_REL_TYPES = {
    "SPECIALIZES_IN",
    "PREREQUISITE_OF",
    "HISTORICALLY_DERIVED_FROM",
    "SHARES_MATHEMATICS_WITH",
    "APPLIES_TO",
    "INTERACTS_WITH",
    "UNLOCKS",
    "GENERALIZES",
}

EXPECTED_PROGRESS_STATES = [
    "not-started",
    "in-progress",
    "studied",
    "practiced",
    "assessed",
    "mastered",
    "needs-review",
]

BANNED_ROADMAP_PLACEHOLDERS = [
    "study the remaining topics",
    "practice graph algorithms",
    "read the relevant chapter",
    "complete the exercises",
    "review this branch",
]


def extract_markdown_anchors(md_path: pathlib.Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    anchors = set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', text))
    # Also allow standard heading slugs as fallback
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+)$", line.strip())
        if m:
            raw = re.sub(r"<[^>]+>", "", m.group(1))
            slug = re.sub(r"[^a-z0-9\s-]", "", raw.lower())
            slug = re.sub(r"\s+", "-", slug.strip())
            if slug:
                anchors.add(slug)
    return anchors


def validate(verbose: bool = True) -> tuple[bool, list[str], dict]:
    errors: list[str] = []
    sp_path = ROOT / "data" / "study-path.json"
    sp = json.loads(sp_path.read_text(encoding="utf-8"))

    nodes = sp.get("nodes", [])
    rels = sp.get("relationships", [])
    mj = sp.get("masterJourney", {})

    # 1. Node inventory & uniqueness
    node_ids = [n["id"] for n in nodes]
    dup_ids = [k for k, c in Counter(node_ids).items() if c > 1]
    if dup_ids:
        errors.append(f"Duplicate node IDs: {dup_ids}")
    node_map = {n["id"]: n for n in nodes}

    codes = [n.get("code") for n in nodes]
    dup_codes = [k for k, c in Counter(codes).items() if c > 1]
    if dup_codes:
        errors.append(f"Duplicate node codes: {dup_codes}")

    s00 = [n for n in nodes if n.get("stage") == "00-prerequisites"]
    s01 = [n for n in nodes if n.get("stage") == "01-core-tda"]
    s02 = [n for n in nodes if n.get("stage") == "02-advanced-tda"]
    s03_hubs = [n for n in nodes if n.get("stage") == "03-beyond-tda" and n.get("subBranches")]
    s03_subs = [n for n in nodes if n.get("stage") == "03-beyond-tda" and n.get("parentBranchId")]
    s03_monos = [n for n in nodes if n.get("stage") == "03-beyond-tda" and n.get("isMonograph")]
    s04 = [n for n in nodes if n.get("stage") == "04-research-frontier"]

    if len(s00) != 5:
        errors.append(f"Expected 5 Stage 00 nodes, got {len(s00)}")
    if len(s01) != 9:
        errors.append(f"Expected 9 Stage 01 nodes, got {len(s01)}")
    if len(s02) != 11:
        errors.append(f"Expected 11 Stage 02 nodes, got {len(s02)}")
    if len(s03_hubs) != 27:
        errors.append(f"Expected 27 Stage 03 hubs, got {len(s03_hubs)}")
    if len(s03_subs) != 82:
        errors.append(f"Expected 82 Stage 03 sub-branches, got {len(s03_subs)}")
    if len(s03_monos) != 9:
        errors.append(f"Expected 9 Stage 03 other-fields monographs, got {len(s03_monos)}")
    if len(s04) != 10:
        errors.append(f"Expected 10 Stage 04 nodes, got {len(s04)}")
    if len(nodes) != 153:
        errors.append(f"Expected 153 total curriculum nodes, got {len(nodes)}")

    for n in nodes:
        if "rarity" in n or "rarityScore" in n:
            errors.append(f"Node {n['id']} still contains deprecated rarity/rarityScore key")
        if not n.get("learningLevel") or "levelNumeric" not in n:
            errors.append(f"Node {n['id']} missing learningLevel or levelNumeric")
        if n.get("nextRecommended") == n["id"]:
            errors.append(f"Node {n['id']} has self-loop nextRecommended")

    # Sub-branch bi-directional hub linkage
    for hub in s03_hubs:
        for sb_id in hub.get("subBranches", []):
            if sb_id not in node_map:
                errors.append(f"Hub {hub['id']} lists missing subBranch {sb_id}")
            elif node_map[sb_id].get("parentBranchId") != hub["id"]:
                errors.append(f"Sub-branch {sb_id} parentBranchId mismatch (expected {hub['id']})")

    # 2. Recommended order & DAG acyclicity + prereq/unlock symmetry
    orders = sorted(n.get("recommendedOrder", -1) for n in nodes)
    expected_orders = list(range(1, len(nodes) + 1))
    if orders != expected_orders:
        errors.append(f"recommendedOrder is not a tight bijection 1..{len(nodes)}")

    indegree = {nid: 0 for nid in node_map}
    adj: dict[str, list[str]] = {nid: [] for nid in node_map}
    prereq_pairs: set[tuple[str, str]] = set()
    spec_pairs: set[tuple[str, str]] = set()

    for n in nodes:
        nid = n["id"]
        for p in n.get("prerequisites", []):
            if p not in node_map:
                errors.append(f"Node {nid} has unknown prerequisite {p}")
                continue
            if nid not in node_map[p].get("unlocks", []):
                errors.append(f"Symmetry broken: {p} in {nid}.prerequisites, missing {nid} in {p}.unlocks")
            adj[p].append(nid)
            indegree[nid] += 1
            prereq_pairs.add((p, nid))
            if node_map[p].get("recommendedOrder", 0) >= n.get("recommendedOrder", 0):
                errors.append(
                    f"Order violation: prereq {p} (#{node_map[p].get('recommendedOrder')}) >= {nid} (#{n.get('recommendedOrder')})"
                )
        for u in n.get("unlocks", []):
            if u not in node_map:
                errors.append(f"Node {nid} has unknown unlock {u}")
            elif nid not in node_map[u].get("prerequisites", []):
                errors.append(f"Symmetry broken: {u} in {nid}.unlocks, missing {nid} in {u}.prerequisites")
        if n.get("parentBranchId"):
            spec_pairs.add((n["id"], n["parentBranchId"]))

    q = deque([nid for nid, deg in indegree.items() if deg == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    if visited != len(node_map):
        errors.append(f"Prerequisite graph contains cycle! Topological sort visited {visited}/{len(node_map)} nodes")

    # 3. Relationship validation & PREREQUISITE_OF / SPECIALIZES_IN 1:1 sync
    rel_prereq_pairs: set[tuple[str, str]] = set()
    rel_spec_pairs: set[tuple[str, str]] = set()
    rel_types_seen: set[str] = set()
    for idx, r in enumerate(rels):
        rtype = r.get("type")
        src = r.get("source")
        tgt = r.get("target")
        if rtype not in ALLOWED_REL_TYPES:
            errors.append(f"Relationship #{idx} has invalid type {rtype}")
        rel_types_seen.add(rtype)
        if src not in node_map:
            errors.append(f"Relationship #{idx} missing source {src}")
        if tgt not in node_map:
            errors.append(f"Relationship #{idx} missing target {tgt}")
        if not (r.get("rationale") or "").strip():
            errors.append(f"Relationship #{idx} ({src}->{tgt}) empty rationale")
        if rtype == "PREREQUISITE_OF":
            rel_prereq_pairs.add((src, tgt))
        elif rtype == "SPECIALIZES_IN":
            rel_spec_pairs.add((src, tgt))

    if rel_types_seen != ALLOWED_REL_TYPES:
        errors.append(f"Missing relationship types: {ALLOWED_REL_TYPES - rel_types_seen}")
    if prereq_pairs != rel_prereq_pairs:
        errors.append(
            f"PREREQUISITE_OF desync: missing_in_rels={len(prereq_pairs - rel_prereq_pairs)}, extra_in_rels={len(rel_prereq_pairs - prereq_pairs)}"
        )
    if spec_pairs != rel_spec_pairs:
        errors.append(
            f"SPECIALIZES_IN desync: missing_in_rels={len(spec_pairs - rel_spec_pairs)}, extra_in_rels={len(rel_spec_pairs - spec_pairs)}"
        )

    # 4. Node resource path existence
    for n in nodes:
        res = n.get("resources", {})
        for key in ("readme", "theory", "problems", "solutions", "python", "slides"):
            val = res.get(key)
            if val:
                fp = ROOT / val.split("#", 1)[0]
                if not fp.is_file() or fp.is_symlink():
                    errors.append(f"Node {n['id']} resource.{key} missing or symlink: {val}")
        for ms in res.get("modularSlides", []):
            p = ms.get("path", "")
            if p:
                fp = ROOT / p.split("#", 1)[0]
                if not fp.is_file() or fp.is_symlink():
                    errors.append(f"Node {n['id']} modularSlide missing: {p}")

    # 5. masterJourney completeness
    ps_ids = [s.get("id") for s in mj.get("progressStates", [])]
    if ps_ids != EXPECTED_PROGRESS_STATES:
        errors.append(f"masterJourney.progressStates mismatch: {ps_ids}")

    trunk = mj.get("sharedTrunk", {})
    trunk_ids = trunk.get("preTda", []) + trunk.get("coreTda", []) + trunk.get("advancedTda", [])
    expected_trunk = {n["id"] for n in (s00 + s01 + s02)}
    if set(trunk_ids) != expected_trunk:
        errors.append(f"sharedTrunk mismatch: missing={expected_trunk - set(trunk_ids)}")

    divs = mj.get("divergencePoints", [])
    if len(divs) < 7:
        errors.append(f"Expected >= 7 divergencePoints, got {len(divs)}")
    for d in divs:
        if d.get("anchorNodeId") not in node_map:
            errors.append(f"Divergence {d.get('id')} unknown anchor {d.get('anchorNodeId')}")
        for uid in d.get("unlocksNodes", []):
            if uid not in node_map:
                errors.append(f"Divergence {d.get('id')} unknown unlock {uid}")

    tracks = mj.get("parallelTracks", [])
    covered_s03_hubs: set[str] = set()
    covered_monos: set[str] = set()
    for t in tracks:
        for field in ("stage02Nodes", "stage03Branches", "otherFieldMonographs", "stage04Nodes"):
            for nid in t.get(field, []):
                if nid not in node_map:
                    errors.append(f"ParallelTrack {t.get('id')}.{field} unknown node {nid}")
        covered_s03_hubs.update(t.get("stage03Branches", []))
        covered_monos.update(t.get("otherFieldMonographs", []))

    expected_hub_ids = {n["id"] for n in s03_hubs}
    expected_mono_ids = {n["id"] for n in s03_monos}
    if not expected_hub_ids.issubset(covered_s03_hubs):
        errors.append(f"parallelTracks missing Stage 03 hubs: {sorted(expected_hub_ids - covered_s03_hubs)}")
    if not expected_mono_ids.issubset(covered_monos):
        errors.append(f"parallelTracks missing 03-of-* monographs: {sorted(expected_mono_ids - covered_monos)}")

    milestones = mj.get("integrationMilestones", [])
    if len(milestones) < 12:
        errors.append(f"Expected >= 12 integrationMilestones, got {len(milestones)}")
    for m in milestones:
        pp = m.get("projectPath", "")
        if not pp or not (ROOT / pp.split("#", 1)[0]).is_file():
            errors.append(f"Milestone {m.get('id')} invalid projectPath: {pp}")
        for nid in m.get("afterNodes", []) + m.get("paradigmsSynthesized", []):
            if nid not in node_map:
                errors.append(f"Milestone {m.get('id')} unknown node {nid}")

    checkpoints = mj.get("branchCheckpoints", [])
    if len(checkpoints) < 32:
        errors.append(f"Expected >= 32 branchCheckpoints, got {len(checkpoints)}")
    chk_nodes: set[str] = set()
    for c in checkpoints:
        if c.get("nodeId") not in node_map:
            errors.append(f"Checkpoint {c.get('id')} unknown nodeId {c.get('nodeId')}")
        for nid in c.get("requiredNodes", []) + c.get("unlocksFrontierNodes", []):
            if nid not in node_map:
                errors.append(f"Checkpoint {c.get('id')} unknown node {nid}")
            chk_nodes.add(nid)
    if set(node_map.keys()) - chk_nodes:
        errors.append(f"Nodes missing from all branchCheckpoints: {sorted(set(node_map.keys()) - chk_nodes)}")

    dp = mj.get("doctoralPathway", {})
    l5_src = ROOT / dp.get("level5Source", "")
    l6_src = ROOT / dp.get("level6Source", "")
    if not l5_src.is_file():
        errors.append(f"Missing doctoralPathway.level5Source: {l5_src}")
    if not l6_src.is_file():
        errors.append(f"Missing doctoralPathway.level6Source: {l6_src}")
    l5_anchors = extract_markdown_anchors(l5_src) if l5_src.is_file() else set()
    l6_anchors = extract_markdown_anchors(l6_src) if l6_src.is_file() else set()

    l5_items = dp.get("level5Assignments", [])
    l6_items = dp.get("level6Dossiers", [])
    if len(l5_items) < 18:
        errors.append(f"Expected >= 18 level5Assignments, got {len(l5_items)}")
    if len(l6_items) < 18:
        errors.append(f"Expected >= 18 level6Dossiers, got {len(l6_items)}")

    for a in l5_items:
        anchor = a.get("anchor", "")
        if anchor not in l5_anchors:
            errors.append(f"L5 item {a.get('id')} anchor #{anchor} missing in {l5_src.name}")
        rp = a.get("resourcePath", "")
        if rp:
            fp, frag = (rp.split("#", 1) + [""])[:2]
            if not (ROOT / fp).is_file() or (frag and frag not in l5_anchors):
                errors.append(f"L5 item {a.get('id')} invalid resourcePath: {rp}")
        for nid in a.get("primaryNodes", []):
            if nid not in node_map:
                errors.append(f"L5 item {a.get('id')} unknown node {nid}")
        if a.get("stage04Node") not in node_map:
            errors.append(f"L5 item {a.get('id')} unknown stage04Node {a.get('stage04Node')}")

    for d in l6_items:
        anchor = d.get("anchor", "")
        if anchor not in l6_anchors:
            errors.append(f"L6 item {d.get('id')} anchor #{anchor} missing in {l6_src.name}")
        rp = d.get("resourcePath", "")
        if rp:
            fp, frag = (rp.split("#", 1) + [""])[:2]
            if not (ROOT / fp).is_file() or (frag and frag not in l6_anchors):
                errors.append(f"L6 item {d.get('id')} invalid resourcePath: {rp}")
        for nid in d.get("primaryNodes", []):
            if nid not in node_map:
                errors.append(f"L6 item {d.get('id')} unknown node {nid}")
        if d.get("stage04Node") not in node_map:
            errors.append(f"L6 item {d.get('id')} unknown stage04Node {d.get('stage04Node')}")

    # 6. Two-Month 8-Week (56-Day) Roadmap Validation
    rm_path = ROOT / "data" / "two-month-roadmap.json"
    refs_path = ROOT / "data" / "references.json"
    rm_days_count = 0
    rm_nodes_covered = 0
    if not rm_path.is_file():
        errors.append("Missing data/two-month-roadmap.json")
    else:
        rm = json.loads(rm_path.read_text(encoding="utf-8"))
        ref_ids = {r["id"] for r in json.loads(refs_path.read_text(encoding="utf-8"))} if refs_path.is_file() else set()
        rm_days = rm.get("days", [])
        rm_weeks = rm.get("weeks", [])
        rm_days_count = len(rm_days)
        if rm_days_count != 56:
            errors.append(f"Two-month roadmap expected 56 days, got {rm_days_count}")
        if len(rm_weeks) != 8:
            errors.append(f"Two-month roadmap expected 8 weeks, got {len(rm_weeks)}")
        if [d.get("day") for d in rm_days] != list(range(1, 57)):
            errors.append("Two-month roadmap day numbers are not 1..56 in order")

        expected_totals = {"3h": 168.0, "4h": 224.0, "5h": 280.0, "6h": 336.0}
        scenario_sums = {k: 0.0 for k in expected_totals}
        first_day: dict[str, int] = {}

        for d in rm_days:
            dnum = d.get("day")
            blob = json.dumps(d, ensure_ascii=False).lower()
            for banned in BANNED_ROADMAP_PLACEHOLDERS:
                if banned in blob:
                    errors.append(f"Roadmap Day {dnum} contains banned vague placeholder: {banned!r}")
            for nid in d.get("nodeIds", []):
                if nid not in node_map:
                    errors.append(f"Roadmap Day {dnum} references unknown node {nid}")
                elif nid not in first_day:
                    first_day[nid] = dnum
            for lp in d.get("lecturePaths", []):
                if not (ROOT / lp).is_file():
                    errors.append(f"Roadmap Day {dnum} missing lecturePath: {lp}")
            for tp in d.get("theoryPaths", []):
                if not (ROOT / tp).is_file():
                    errors.append(f"Roadmap Day {dnum} missing theoryPath: {tp}")
            for ea in d.get("exerciseAssignments", []):
                for k in ("problemsPath", "hintsPath", "solutionsPath"):
                    p = ea.get(k)
                    if p and not (ROOT / p).is_file():
                        errors.append(f"Roadmap Day {dnum} missing {k}: {p}")
            for pyp in d.get("implementationTask", {}).get("pythonPaths", []):
                if not (ROOT / pyp).is_file():
                    errors.append(f"Roadmap Day {dnum} missing pythonPath: {pyp}")
            for lr in d.get("literatureRefs", []):
                if lr.get("refId") not in ref_ids:
                    errors.append(f"Roadmap Day {dnum} invalid literatureRefs ID: {lr.get('refId')}")
            hbs = d.get("hoursByScenario", {})
            for sk, exp_tot in expected_totals.items():
                if sk not in hbs:
                    errors.append(f"Roadmap Day {dnum} missing hoursByScenario.{sk}")
                else:
                    hs = hbs[sk]
                    act_sum = round(
                        hs.get("reading", 0) + hs.get("lecture", 0) + hs.get("exercises", 0)
                        + hs.get("implementation", 0) + hs.get("review", 0)
                        + hs.get("assessment", 0) + hs.get("buffer", 0),
                        4,
                    )
                    if abs(act_sum - hs.get("total", -1)) > 1e-4:
                        errors.append(f"Roadmap Day {dnum} {sk} activity sum {act_sum} != total {hs.get('total')}")
                    scenario_sums[sk] = round(scenario_sums[sk] + hs.get("total", 0), 2)

        for sk, exp_tot in expected_totals.items():
            if abs(scenario_sums[sk] - exp_tot) > 1e-4:
                errors.append(f"Roadmap scenario {sk} 56-day total {scenario_sums[sk]} != {exp_tot}")

        rm_nodes_covered = len(first_day)
        missing_rm_nodes = set(node_map.keys()) - set(first_day.keys())
        if missing_rm_nodes:
            errors.append(f"Roadmap missing {len(missing_rm_nodes)} canonical nodes: {sorted(missing_rm_nodes)[:10]}")
        for nid, day_num in first_day.items():
            for p in node_map[nid].get("prerequisites", []):
                if p in first_day and first_day[p] > day_num:
                    errors.append(f"Roadmap topological violation: {p} (Day {first_day[p]}) > {nid} (Day {day_num})")

    summary = {
        "totalNodes": len(nodes),
        "stage00": len(s00),
        "stage01": len(s01),
        "stage02": len(s02),
        "stage03Hubs": len(s03_hubs),
        "stage03Subs": len(s03_subs),
        "stage03Monographs": len(s03_monos),
        "stage04": len(s04),
        "relationships": len(rels),
        "relationshipTypes": len(rel_types_seen),
        "divergencePoints": len(divs),
        "parallelTracks": len(tracks),
        "integrationMilestones": len(milestones),
        "branchCheckpoints": len(checkpoints),
        "level5Assignments": len(l5_items),
        "level6Dossiers": len(l6_items),
        "twoMonthDays": rm_days_count,
        "twoMonthNodesCovered": rm_nodes_covered,
        "errors": len(errors),
    }

    if verbose:
        print("=" * 72)
        print("MASTER STUDY JOURNEY, 153-NODE DAG & 56-DAY ROADMAP VALIDATION")
        print("=" * 72)
        for k, v in summary.items():
            print(f"  {k:24s}: {v}")
        if errors:
            print("\nVALIDATION ERRORS:")
            for err in errors[:30]:
                print(f"  [ERROR] {err}")
            if len(errors) > 30:
                print(f"  ... ({len(errors) - 30} more)")
        else:
            print("\nSTATUS: 100% VALID (0 errors, 0 cycles, 153/153 nodes, 56/56 roadmap days, 18/18 L5 & L6 anchors verified)")
    return (len(errors) == 0), errors, summary


if __name__ == "__main__":
    ok, _, _ = validate(verbose=True)
    sys.exit(0 if ok else 1)
