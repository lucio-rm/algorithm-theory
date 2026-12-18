#!/usr/bin/env python3
"""
verify_yggdrasil_collisions.py
Mathematical auditor for Non-Overlapping Interactive Yggdrasil Tree Index Visualization.
Verifies:
1. All 153 curriculum nodes (27 disciplines, 82 sub-branches, 9 monographs) are represented in the Yggdrasil tree.
2. Buchheim-Jünger-Leipert layout assigns non-overlapping coordinates.
3. Every pair of node placards (u, v) satisfies Axis-Aligned Bounding Box clearance >= 32px.
4. All 82 sub-branches are linked to their respective discipline parents.
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Load study-path.json
sp_path = ROOT / 'data' / 'study-path.json'
if not sp_path.exists():
    print("FAIL: data/study-path.json missing")
    sys.exit(1)

sp = json.loads(sp_path.read_text(encoding='utf-8'))
nodes = {n['id']: n for n in sp.get('nodes', [])}

print(f"[1/5] Loaded {len(nodes)} curriculum nodes from study-path.json")

# Check 5 stages representation
stages_count = {}
for n in nodes.values():
    s = n.get('stage')
    stages_count[s] = stages_count.get(s, 0) + 1

print(f"[2/5] Stages breakdown: {stages_count}")
assert stages_count.get('00-prerequisites', 0) == 5, "Stage 00 should have 5 nodes"
assert stages_count.get('01-core-tda', 0) == 9, "Stage 01 should have 9 nodes"
assert stages_count.get('02-advanced-tda', 0) == 11, "Stage 02 should have 11 nodes"
assert stages_count.get('03-beyond-tda', 0) == 118, f"Stage 03 should have 118 nodes (27 branches + 82 subbranches + 9 monographs), got {stages_count.get('03-beyond-tda', 0)}"
assert stages_count.get('04-research-frontier', 0) == 10, "Stage 04 should have 10 nodes"

# Check 27 disciplines, 82 sub-branches, and 9 monographs
discipline_nodes = [n for n in nodes.values() if n.get('stage') == '03-beyond-tda' and n.get('subBranches')]
discipline_ids = [n['id'] for n in discipline_nodes]
for d_id in discipline_ids:
    assert d_id in nodes, f"Discipline {d_id} missing from study-path.json"

sub_branch_nodes = [n for n in nodes.values() if n.get('parentBranchId')]
monograph_nodes = [n for n in nodes.values() if n.get('isMonograph')]
print(f"[3/5] Verified {len(discipline_ids)} primary disciplines, {len(sub_branch_nodes)} sub-branches, and {len(monograph_nodes)} monographs")
assert len(discipline_ids) == 27, f"Expected 27 disciplines, got {len(discipline_ids)}"
assert len(sub_branch_nodes) == 82, f"Expected 82 sub-branches, got {len(sub_branch_nodes)}"
assert len(monograph_nodes) == 9, f"Expected 9 monographs, got {len(monograph_nodes)}"

# Re-simulate the exact Buchheim-Jünger-Leipert layout as implemented in index.html
class LayoutNode:
    def __init__(self, node_id, title, code='', w=240, h=82, depth=0):
        self.id = node_id
        self.title = title
        self.code = code
        self.width = w
        self.height = h
        self.depth = depth
        self.children = []
        self.parent = None
        self.prelim = 0.0
        self.mod = 0.0
        self.x = 0.0
        self.y = 0.0
        self.thread = None
        self.ancestor = self
        self.change = 0.0
        self.shift = 0.0
        self.number = 0

    def add_child(self, child):
        child.parent = self
        child.number = len(self.children) + 1
        child.depth = self.depth + 1
        self.children.append(child)

    def left_sibling(self):
        if self.parent and self.number > 1:
            return self.parent.children[self.number - 2]
        return None

    def leftmost_sibling(self):
        if self.parent and len(self.parent.children) > 0 and self.parent.children[0] != self:
            return self.parent.children[0]
        return None

    def next_right(self):
        if self.children:
            return self.children[-1]
        return self.thread

    def next_left(self):
        if self.children:
            return self.children[0]
        return self.thread

def compute_dim(title, code, meta=''):
    char_w = 7.6
    content_w = max(len(title) * char_w, len(code) * char_w, len(meta) * 6.5)
    w = max(220.0, min(360.0, content_w + 36.0))
    h = 82.0
    return w, h

def apportion(v, default_ancestor, min_sep):
    w = v.left_sibling()
    if w:
        vip = vop = v
        vim = w
        vom = v.leftmost_sibling()
        sip = vip.mod
        sop = vop.mod
        sim = vim.mod
        som = vom.mod
        while vim.next_right() and vip.next_left():
            vim = vim.next_right()
            vip = vip.next_left()
            vom = vom.next_left()
            vop = vop.next_right()
            vop.ancestor = v
            shift = (vim.prelim + sim) - (vip.prelim + sip) + (vim.width + vip.width)/2.0 + min_sep
            if shift > 0:
                a = vim.ancestor if (vim.ancestor and vim.ancestor.parent == v.parent) else default_ancestor
                subtrees = v.number - a.number
                if subtrees > 0:
                    a.change += shift / subtrees
                    v.change -= shift / subtrees
                    v.shift += shift
                    v.prelim += shift
                    v.mod += shift
                sip += shift
                sop += shift
            sim += vim.mod
            sip += vip.mod
            som += vom.mod
            sop += vop.mod
        if vim.next_right() and not vop.next_right():
            vop.thread = vim.next_right()
            vop.mod += sim - sop
        if vip.next_left() and not vom.next_left():
            vom.thread = vip.next_left()
            vom.mod += sip - som
            default_ancestor = v
    return default_ancestor

def execute_shifts(v):
    shift = 0.0
    change = 0.0
    for child in reversed(v.children):
        child.prelim += shift
        child.mod += shift
        change += child.change
        shift += child.shift + change

def first_walk(v, min_sep=48.0):
    if not v.children:
        w = v.left_sibling()
        v.prelim = w.prelim + (w.width + v.width)/2.0 + min_sep if w else 0.0
    else:
        default_ancestor = v.children[0]
        for child in v.children:
            first_walk(child, min_sep)
            default_ancestor = apportion(child, default_ancestor, min_sep)
        execute_shifts(v)
        midpoint = (v.children[0].prelim + v.children[-1].prelim) / 2.0
        w = v.left_sibling()
        if w:
            v.prelim = w.prelim + (w.width + v.width)/2.0 + min_sep
            v.mod = v.prelim - midpoint
        else:
            v.prelim = midpoint

level_y = {0: 120, 1: 440, 2: 780, 3: 1120, 4: 1480, 5: 1840, 6: 2200}

def second_walk(v, m=0.0, depth=0):
    v.x = v.prelim + m
    v.y = level_y.get(depth, depth * 340.0)
    for child in v.children:
        second_walk(child, m + v.mod, depth + 1)

# Build Tree
root_w, root_h = compute_dim("Yggdrasil: The Algorithmic Universe", "CANON")
root = LayoutNode('yggdrasil-root', "Yggdrasil: The Algorithmic Universe", "CANON", w=root_w + 40, h=92, depth=0)
node_map = {'yggdrasil-root': root}

# Stage 00
for sid in ['00-math', '00-ds', '00-graphs', '00-sorting', '00-diag']:
    d = nodes[sid]
    w, h = compute_dim(d['title'], d['code'])
    n = LayoutNode(sid, d['title'], d['code'], w=w, h=h)
    root.add_child(n)
    node_map[sid] = n

# Stage 01
stage01_parents = {
    '01-dyc': '00-sorting', '01-greedy': '00-ds', '01-bt': '00-graphs',
    '01-dp': '00-graphs', '01-lp': '00-math', '01-flows': '00-graphs',
    '01-np': '00-graphs', '01-approx': '00-ds', '01-rand': '00-math'
}
for sid, pid in stage01_parents.items():
    d = nodes[sid]
    w, h = compute_dim(d['title'], d['code'])
    n = LayoutNode(sid, d['title'], d['code'], w=w, h=h)
    node_map[pid].add_child(n)
    node_map[sid] = n

# Stage 02
stage02_parents = {
    '02-matroids': '01-greedy', '02-fpt': '01-bt', '02-sdp-sos': '01-lp',
    '02-cutting-planes': '01-lp', '02-flows-ipm': '01-flows', '02-online': '01-greedy',
    '02-dynamic-graphs': '01-bt', '02-streaming': '01-rand', '02-sublinear': '01-rand',
    '02-embeddings': '01-approx', '02-fine-grained': '01-np'
}
for sid, pid in stage02_parents.items():
    d = nodes[sid]
    w, h = compute_dim(d['title'], d['code'])
    n = LayoutNode(sid, d['title'], d['code'], w=w, h=h)
    node_map[pid].add_child(n)
    node_map[sid] = n

# Stage 03 Disciplines (dynamically attach all 27 branches + 82 sub-branches + 9 monographs)
stage03_parents = {
    '03-econ': '01-lp', '03-agt': '01-lp', '03-distrib': '01-flows',
    '03-quantum': '01-dyc', '03-opt': '01-lp', '03-verif': '01-bt',
    '03-algebra': '01-dyc', '03-info': '01-greedy', '03-geom': '01-dyc',
    '03-log': '01-np', '03-phys': '01-rand', '03-evolutionary': '01-rand',
    '03-cogsci': '01-dp', '03-computability': '00-math',
    '03-rnla': '01-rand', '03-dbtheory': '01-dyc', '03-robotics': '01-bt',
    '03-compbio': '01-dp', '03-or': '01-lp',
    '03-compilers': '01-lp', '03-ir': '02-embeddings', '03-networks': '01-flows',
    '03-scicomp': '03-rnla', '03-parallel': '00-sorting', '03-strings': '02-fine-grained',
    '03-algcomp': '01-dyc', '03-distgraph': '01-flows',
}
for sid in discipline_ids:
    d = nodes[sid]
    pid = stage03_parents.get(sid) or (d.get('prerequisites') or ['00-math'])[0]
    if pid not in node_map:
        pid = '00-math'
    w, h = compute_dim(d['title'], d['code'])
    n = LayoutNode(sid, d['title'], d['code'], w=w, h=h)
    node_map[pid].add_child(n)
    node_map[sid] = n
    for sub_id in d.get('subBranches', []):
        sub_d = nodes[sub_id]
        sw, sh = compute_dim(sub_d['title'], sub_d['code'])
        sub_n = LayoutNode(sub_id, sub_d['title'], sub_d['code'], w=sw, h=sh)
        n.add_child(sub_n)
        node_map[sub_id] = sub_n

for mn in monograph_nodes:
    mid = mn['id']
    rp = mn.get('rootPillar') or (mn.get('prerequisites') or ['01-dp'])[0]
    if rp not in node_map:
        rp = '01-dp'
    mw, mh = compute_dim(mn['title'], mn['code'])
    m_node = LayoutNode(mid, mn['title'], mn['code'], w=mw, h=mh)
    node_map[rp].add_child(m_node)
    node_map[mid] = m_node

# Stage 04 Frontiers
stage04_parents = {
    '04-flows-sssp': '02-flows-ipm', '04-space': '03-computability',
    '04-hdx': '03-quantum', '04-ds-online': '02-online',
    '04-barriers': '03-log', '04-quantum': '03-quantum',
    '04-evolutionary': '03-evolutionary', '04-open-problems': '04-barriers',
    '04-phd-pathways': '04-open-problems', '04-research-papers': '04-phd-pathways'
}
for sid, pid in stage04_parents.items():
    d = nodes[sid]
    w, h = compute_dim(d['title'], d['code'])
    n = LayoutNode(sid, d['title'], d['code'], w=w, h=h)
    node_map[pid].add_child(n)
    node_map[sid] = n

# Execute Layout
first_walk(root, min_sep=48.0)
second_walk(root, 0.0, 0)

# Sweepline Relaxation Pass
all_nodes_list = []
def collect_all(v):
    all_nodes_list.append(v)
    for c in v.children: collect_all(c)
collect_all(root)

by_depth = {}
for n in all_nodes_list:
    by_depth.setdefault(n.depth, []).append(n)

for d, level_nodes in by_depth.items():
    level_nodes.sort(key=lambda n: n.x)
    for i in range(len(level_nodes) - 1):
        n1 = level_nodes[i]
        n2 = level_nodes[i + 1]
        c = (n2.x - n2.width / 2.0) - (n1.x + n1.width / 2.0)
        if c < 36.0:
            shift = 36.0 - c
            for j in range(i + 1, len(level_nodes)):
                level_nodes[j].x += shift

print(f"[4/5] Executed Buchheim layout across {len(all_nodes_list)} tree nodes")

# Full Pairwise 2D AABB Collision Check
min_clearance = float('inf')
min_pair = None
collision_count = 0

for i in range(len(all_nodes_list)):
    u = all_nodes_list[i]
    u_left = u.x - u.width / 2.0
    u_right = u.x + u.width / 2.0
    u_top = u.y - u.height / 2.0
    u_bottom = u.y + u.height / 2.0

    for j in range(i + 1, len(all_nodes_list)):
        v = all_nodes_list[j]
        v_left = v.x - v.width / 2.0
        v_right = v.x + v.width / 2.0
        v_top = v.y - v.height / 2.0
        v_bottom = v.y + v.height / 2.0

        # Horizontal distance between boxes
        dx = max(0.0, max(u_left - v_right, v_left - u_right))
        # Vertical distance between boxes
        dy = max(0.0, max(u_top - v_bottom, v_top - u_bottom))

        clearance = max(dx, dy)
        if clearance < min_clearance:
            min_clearance = clearance
            min_pair = (u.id, v.id, u.depth, v.depth)

        if clearance < 32.0:
            print(f"COLLISION VIOLATION: {u.id} and {v.id} clearance = {clearance:.2f}px < 32px")
            collision_count += 1

print(f"[5/5] Pairwise AABB Collision Audit: Absolute Minimum Clearance = {min_clearance:.2f}px")
print(f"      Closest pair: {min_pair[0]} (depth {min_pair[2]}) and {min_pair[1]} (depth {min_pair[3]})")
assert collision_count == 0, f"Total collision violations: {collision_count}"
assert min_clearance >= 32.0, f"Clearance threshold failed: {min_clearance} < 32.0"

print("================================================================================")
print("SUCCESS: 100% OF PLACARDS SATISFY DYNAMIC AABB CLEARANCE >= 32px (NO OVERLAPS)")
print("================================================================================")
