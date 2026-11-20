#!/usr/bin/env python3
"""
Parallel, External-Memory, and Cache-Oblivious Algorithms
=========================================================

Pure Python 3 standard-library implementations for Branch 24 (03-parallel):
1. Work-Span DAG model & Brent's Scheduling Theorem simulator (level-by-level
   synchronous schedule and greedy list schedule).
2. Blelloch work-efficient parallel prefix-sum (exclusive/inclusive scan:
   up-sweep reduce + down-sweep distribute) and Wyllie pointer-jumping list ranking.
3. Aggarwal-Vitter (N, M, B) External-Memory DAM simulator: block-aligned
   k-way external merge sort and paged B-tree with exact block I/O accounting.
4. Cache-oblivious (M, B) ideal-cache LRU simulator with three canonical
   cache-oblivious algorithms (none parameterized by M or B):
   - Cache-oblivious recursive matrix transpose
   - van Emde Boas (vEB) recursive static BST layout vs. BFS layout
   - Cache-oblivious k-Funnelsort via recursive binary merger trees

Zero external dependencies (Python standard library only).
"""

from __future__ import annotations

from collections import OrderedDict, deque
from dataclasses import dataclass
import heapq
import math
import random
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# 1. Work-Span DAG Model & Brent's Scheduling Theorem Simulator
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TaskNode:
    """A unit-cost or positive-integer-cost node in a computation DAG."""

    node_id: str
    deps: Tuple[str, ...] = ()
    cost: int = 1


class WorkSpanDAG:
    """Directed acyclic computation graph tracking work W and critical-path span D."""

    def __init__(self) -> None:
        self._nodes: Dict[str, TaskNode] = {}
        self._children: Dict[str, List[str]] = {}

    def add_task(
        self,
        node_id: str,
        deps: Sequence[str] = (),
        cost: int = 1,
    ) -> None:
        if node_id in self._nodes:
            raise ValueError(f"Duplicate task id: {node_id}")
        if cost < 1:
            raise ValueError(f"Task cost must be >= 1, got {cost}")
        node = TaskNode(node_id=node_id, deps=tuple(deps), cost=cost)
        self._nodes[node_id] = node
        self._children.setdefault(node_id, [])
        for dep in deps:
            self._children.setdefault(dep, []).append(node_id)

    @property
    def tasks(self) -> Dict[str, TaskNode]:
        return dict(self._nodes)

    def topological_order(self) -> List[str]:
        """Return a valid topological order or raise ValueError if cyclic/missing dep."""
        in_deg: Dict[str, int] = {}
        for nid, node in self._nodes.items():
            for dep in node.deps:
                if dep not in self._nodes:
                    raise ValueError(f"Task {nid!r} depends on missing task {dep!r}")
            in_deg[nid] = len(node.deps)

        q: deque[str] = deque(sorted(nid for nid, d in in_deg.items() if d == 0))
        order: List[str] = []
        while q:
            u = q.popleft()
            order.append(u)
            for v in sorted(self._children.get(u, [])):
                in_deg[v] -= 1
                if in_deg[v] == 0:
                    q.append(v)

        if len(order) != len(self._nodes):
            raise ValueError("Computation graph contains a cycle.")
        return order

    def expand_to_unit_dag(self) -> "WorkSpanDAG":
        """Expand each task of cost c into a chain of c unit-cost tasks."""
        unit_dag = WorkSpanDAG()
        for nid in self.topological_order():
            node = self._nodes[nid]
            parent_ends = tuple(f"{nid}__dep_{d}" for d in node.deps)
            # Map original deps to the last unit node of each dependency
            actual_deps = tuple(f"{d}__u{self._nodes[d].cost - 1}" for d in node.deps)
            _ = parent_ends
            for step in range(node.cost):
                uid = f"{nid}__u{step}"
                deps_u = actual_deps if step == 0 else (f"{nid}__u{step - 1}",)
                unit_dag.add_task(uid, deps=deps_u, cost=1)
        return unit_dag

    def compute_work_and_span(self) -> Tuple[int, int, Dict[str, int]]:
        """
        Compute total work W, critical-path span D, and earliest finish time per node.
        """
        order = self.topological_order()
        if not order:
            return 0, 0, {}
        finish_time: Dict[str, int] = {}
        total_work = 0
        for nid in order:
            node = self._nodes[nid]
            total_work += node.cost
            est_start = max((finish_time[d] for d in node.deps), default=0)
            finish_time[nid] = est_start + node.cost
        span = max(finish_time.values(), default=0)
        return total_work, span, finish_time


def simulate_brent_schedule(dag: WorkSpanDAG, num_processors: int) -> Dict[str, Any]:
    """
    Simulate P-processor execution on the unit-expanded DAG using both:
    1. Brent's level-by-level synchronous schedule: sum_{i=1}^D ceil(w_i / P)
    2. Greedy list schedule (work-conserving across ready tasks)

    Verifies Brent's constructive upper bound:
        max(ceil(W / P), D) <= T_P <= floor((W - D) / P) + D <= ceil(W / P) + D.
    """
    if num_processors < 1:
        raise ValueError("num_processors must be >= 1")

    unit_dag = dag.expand_to_unit_dag()
    work, span, finish_times = unit_dag.compute_work_and_span()
    if work == 0:
        return {
            "work": 0,
            "span": 0,
            "processors": num_processors,
            "level_steps": 0,
            "greedy_steps": 0,
            "brent_bound_tight": 0,
            "brent_bound_loose": 0,
        }

    # 1. Level-by-level synchronous execution (Brent's constructive proof)
    level_counts: Dict[int, int] = {}
    for _, level in finish_times.items():
        level_counts[level] = level_counts.get(level, 0) + 1

    level_steps = sum(
        (level_counts.get(lvl, 0) + num_processors - 1) // num_processors
        for lvl in range(1, span + 1)
    )

    # 2. Greedy list scheduling on unit DAG
    nodes = unit_dag.tasks
    children: Dict[str, List[str]] = {nid: [] for nid in nodes}
    rem_deps: Dict[str, int] = {}
    for nid, node in nodes.items():
        rem_deps[nid] = len(node.deps)
        for dep in node.deps:
            children[dep].append(nid)

    # Prioritize nodes with larger remaining critical-path height (standard list tie-breaker)
    rev_height: Dict[str, int] = {nid: 1 for nid in nodes}
    for nid in reversed(unit_dag.topological_order()):
        if children[nid]:
            rev_height[nid] = 1 + max(rev_height[ch] for ch in children[nid])

    ready_heap: List[Tuple[int, str]] = []
    for nid, deg in rem_deps.items():
        if deg == 0:
            heapq.heappush(ready_heap, (-rev_height[nid], nid))

    greedy_steps = 0
    executed = 0
    while executed < work:
        batch: List[str] = []
        while ready_heap and len(batch) < num_processors:
            _, nid = heapq.heappop(ready_heap)
            batch.append(nid)
        if not batch:
            raise RuntimeError("Deadlock during greedy DAG scheduling.")
        greedy_steps += 1
        executed += len(batch)
        for nid in batch:
            for ch in children[nid]:
                rem_deps[ch] -= 1
                if rem_deps[ch] == 0:
                    heapq.heappush(ready_heap, (-rev_height[ch], ch))

    brent_tight = (work - span) // num_processors + span
    brent_loose = (work + num_processors - 1) // num_processors + span
    lower_bound = max((work + num_processors - 1) // num_processors, span)

    assert lower_bound <= level_steps <= brent_tight <= brent_loose
    assert lower_bound <= greedy_steps <= brent_tight <= brent_loose

    return {
        "work": work,
        "span": span,
        "processors": num_processors,
        "level_steps": level_steps,
        "greedy_steps": greedy_steps,
        "lower_bound": lower_bound,
        "brent_bound_tight": brent_tight,
        "brent_bound_loose": brent_loose,
    }


def build_parallel_reduction_dag(n: int) -> WorkSpanDAG:
    """Build a binary-tree parallel reduction DAG on n leaves (W = n-1, D = ceil(log2 n))."""
    if n < 1:
        raise ValueError("n must be >= 1")
    dag = WorkSpanDAG()
    if n == 1:
        dag.add_task("leaf_0", cost=1)
        return dag

    current = [f"leaf_{i}" for i in range(n)]
    for nid in current:
        dag.add_task(nid, cost=1)

    level = 0
    while len(current) > 1:
        nxt: List[str] = []
        for idx in range(0, len(current), 2):
            if idx + 1 < len(current):
                pid = f"red_L{level}_{idx // 2}"
                dag.add_task(pid, deps=(current[idx], current[idx + 1]), cost=1)
                nxt.append(pid)
            else:
                nxt.append(current[idx])
        current = nxt
        level += 1
    return dag


# ---------------------------------------------------------------------------
# 2. Blelloch Work-Efficient Scan & Wyllie List Ranking
# ---------------------------------------------------------------------------

def blelloch_exclusive_scan(
    arr: Sequence[float],
    op: Callable[[float, float], float] = lambda a, b: a + b,
    identity: float = 0.0,
) -> Tuple[List[float], Dict[str, int]]:
    """
    Blelloch (1990) work-efficient exclusive prefix scan:
    Up-sweep (parallel tree reduce) followed by down-sweep (root-to-leaf distribute).

    Pads internally to m = 2^ceil(log2 n) and slices back to n.
    Returns (exclusive_prefix_list, {"work_ops": ..., "span_steps": ..., "padded_len": m}).
    """
    n = len(arr)
    if n == 0:
        return [], {"work_ops": 0, "span_steps": 0, "padded_len": 0}
    if n == 1:
        return [identity], {"work_ops": 0, "span_steps": 0, "padded_len": 1}

    m = 1
    while m < n:
        m *= 2

    buf = list(arr) + [identity] * (m - n)
    work_ops = 0
    span_steps = 0

    # Up-sweep (Reduce) phase
    step = 1
    while step < m:
        span_steps += 1
        stride = step * 2
        for i in range(0, m, stride):
            buf[i + stride - 1] = op(buf[i + step - 1], buf[i + stride - 1])
            work_ops += 1
        step = stride

    # Set root to identity for exclusive scan
    buf[m - 1] = identity

    # Down-sweep phase
    step = m // 2
    while step >= 1:
        span_steps += 1
        stride = step * 2
        for i in range(0, m, stride):
            left_val = buf[i + step - 1]
            buf[i + step - 1] = buf[i + stride - 1]
            buf[i + stride - 1] = op(buf[i + stride - 1], left_val)
            work_ops += 1
        step //= 2

    return buf[:n], {"work_ops": work_ops, "span_steps": span_steps, "padded_len": m}


def blelloch_inclusive_scan(
    arr: Sequence[float],
    op: Callable[[float, float], float] = lambda a, b: a + b,
    identity: float = 0.0,
) -> Tuple[List[float], Dict[str, int]]:
    """Inclusive prefix scan derived from Blelloch exclusive scan in +1 parallel step."""
    excl, stats = blelloch_exclusive_scan(arr, op=op, identity=identity)
    if not arr:
        return [], stats
    incl = [op(e, x) for e, x in zip(excl, arr)]
    stats = dict(stats)
    stats["work_ops"] += len(arr)
    stats["span_steps"] += 1
    return incl, stats


def parallel_list_ranking(next_idx: Sequence[int]) -> Tuple[List[int], Dict[str, int]]:
    """
    Wyllie's synchronous pointer-jumping algorithm for parallel list ranking.

    Args:
        next_idx: successor array of length n where next_idx[i] == -1 denotes tail/sink.

    Returns:
        dist: distance (number of hops) from each node i to the tail (-1).
        stats: {"rounds": O(log n), "work_ops": O(n log n)}.
    """
    n = len(next_idx)
    if n == 0:
        return [], {"rounds": 0, "work_ops": 0}

    succ = list(next_idx)
    dist = [0 if succ[i] == -1 else 1 for i in range(n)]
    rounds = 0
    work_ops = n

    while any(s != -1 for s in succ):
        rounds += 1
        new_succ = list(succ)
        new_dist = list(dist)
        for i in range(n):
            j = succ[i]
            if j != -1:
                new_dist[i] = dist[i] + dist[j]
                new_succ[i] = succ[j]
                work_ops += 1
        succ = new_succ
        dist = new_dist
        if rounds > n + 2:
            raise ValueError("Cycle detected in linked list during pointer jumping.")

    return dist, {"rounds": rounds, "work_ops": work_ops}


# ---------------------------------------------------------------------------
# 3. External-Memory DAM (N, M, B) Simulator: Merge Sort & B-Tree
# ---------------------------------------------------------------------------

class ExternalMemoryBlockManager:
    """
    Aggarwal-Vitter (1988) two-level Disk Access Machine (DAM) accounting:
    - Unlimited external disk organized in blocks of size B.
    - Internal memory capacity M elements (M // B blocks).
    """

    def __init__(self, M: int, B: int) -> None:
        if B < 1 or M < 2 * B:
            raise ValueError(f"Require B >= 1 and M >= 2*B, got M={M}, B={B}")
        self.M = M
        self.B = B
        self.ram_blocks = M // B
        self.disk_blocks: Dict[int, List[Any]] = {}
        self._next_block_id = 0
        self.block_reads = 0
        self.block_writes = 0

    @property
    def total_ios(self) -> int:
        return self.block_reads + self.block_writes

    def reset_counters(self) -> None:
        self.block_reads = 0
        self.block_writes = 0

    def write_sequence_to_disk(self, items: Sequence[Any]) -> List[int]:
        """Write items to contiguous-sized disk blocks, charging 1 I/O per block."""
        bids: List[int] = []
        for start in range(0, len(items), self.B):
            bid = self._next_block_id
            self._next_block_id += 1
            self.disk_blocks[bid] = list(items[start : start + self.B])
            self.block_writes += 1
            bids.append(bid)
        return bids

    def read_block(self, bid: int) -> List[Any]:
        self.block_reads += 1
        return list(self.disk_blocks[bid])

    def write_block(self, items: Sequence[Any]) -> int:
        if len(items) > self.B:
            raise ValueError(f"Block capacity B={self.B} exceeded: {len(items)}")
        bid = self._next_block_id
        self._next_block_id += 1
        self.disk_blocks[bid] = list(items)
        self.block_writes += 1
        return bid


def external_merge_sort(data: Sequence[Any], M: int, B: int) -> Tuple[List[Any], Dict[str, int]]:
    """
    Aggarwal-Vitter optimal k-way external merge sort with k = floor(M/B) - 1.

    Explicitly simulates:
    - Initial disk layout of input blocks
    - Pass 0: Read chunks of <= M elements (<= M//B blocks), sort in RAM, write runs
    - Merge passes: k-way merge using k input block buffers + 1 output block buffer
    """
    n = len(data)
    mgr = ExternalMemoryBlockManager(M=M, B=B)
    input_bids = mgr.write_sequence_to_disk(data)
    mgr.reset_counters()  # Measure I/Os of the sort itself (excluding initial input creation)

    if n == 0:
        return [], {"total_ios": 0, "reads": 0, "writes": 0, "passes": 0, "k": max(2, M // B - 1)}

    # Pass 0: Form sorted runs of size <= M
    ram_blocks = M // B
    runs: List[List[int]] = []
    for idx in range(0, len(input_bids), ram_blocks):
        chunk: List[Any] = []
        for bid in input_bids[idx : idx + ram_blocks]:
            chunk.extend(mgr.read_block(bid))
        chunk.sort()
        runs.append(mgr.write_sequence_to_disk(chunk))

    k = max(2, ram_blocks - 1)
    passes = 1

    # Merge passes: merge up to k runs at a time
    while len(runs) > 1:
        passes += 1
        next_runs: List[List[int]] = []
        for start in range(0, len(runs), k):
            group = runs[start : start + k]
            if len(group) == 1:
                # Single leftover run passes through without extra I/O if unmerged,
                # or copy cleanly; passing block IDs forward preserves exact sortedness.
                next_runs.append(group[0])
                continue

            # Initialize k input block buffers (each holds at most B items)
            run_block_pos = [0] * len(group)
            run_buffers: List[List[Any]] = []
            run_elem_pos = [0] * len(group)
            heap: List[Tuple[Any, int]] = []

            for r_i, run_bids in enumerate(group):
                if run_bids:
                    buf = mgr.read_block(run_bids[0])
                    run_block_pos[r_i] = 1
                    run_buffers.append(buf)
                    if buf:
                        heapq.heappush(heap, (buf[0], r_i))
                else:
                    run_buffers.append([])

            out_buf: List[Any] = []
            merged_bids: List[int] = []
            while heap:
                val, r_i = heapq.heappop(heap)
                out_buf.append(val)
                if len(out_buf) == B:
                    merged_bids.append(mgr.write_block(out_buf))
                    out_buf.clear()

                run_elem_pos[r_i] += 1
                if run_elem_pos[r_i] >= len(run_buffers[r_i]):
                    if run_block_pos[r_i] < len(group[r_i]):
                        next_bid = group[r_i][run_block_pos[r_i]]
                        run_block_pos[r_i] += 1
                        run_buffers[r_i] = mgr.read_block(next_bid)
                        run_elem_pos[r_i] = 0
                    else:
                        run_buffers[r_i] = []

                if run_elem_pos[r_i] < len(run_buffers[r_i]):
                    heapq.heappush(heap, (run_buffers[r_i][run_elem_pos[r_i]], r_i))

            if out_buf:
                merged_bids.append(mgr.write_block(out_buf))
            next_runs.append(merged_bids)
        runs = next_runs

    # Read back final sorted run purely to return materialized Python list to caller
    # without polluting sort I/O metrics.
    final_output: List[Any] = []
    for bid in runs[0]:
        final_output.extend(mgr.disk_blocks[bid])

    return final_output, {
        "total_ios": mgr.total_ios,
        "reads": mgr.block_reads,
        "writes": mgr.block_writes,
        "passes": passes,
        "k": k,
    }


@dataclass
class _BTreeNode:
    node_id: int
    leaf: bool
    keys: List[Any]
    values: List[Any]
    children: List[int]


class ExternalBTree:
    """
    Disk-backed B-tree of minimum degree t (max keys per node = 2*t - 1)
    with explicit block-level page cache and I/O counters.
    """

    def __init__(self, min_degree: int = 4, cache_pages: int = 1) -> None:
        if min_degree < 2:
            raise ValueError("B-tree min_degree t must be >= 2")
        if cache_pages < 1:
            raise ValueError("cache_pages must be >= 1")
        self.t = min_degree
        self.cache_pages = cache_pages
        self._nodes: Dict[int, _BTreeNode] = {}
        self._next_id = 0
        self._lru: OrderedDict[int, None] = OrderedDict()
        self.page_reads = 0
        self.page_writes = 0
        self.root_id = self._alloc_node(leaf=True)

    def _alloc_node(self, leaf: bool) -> int:
        nid = self._next_id
        self._next_id += 1
        self._nodes[nid] = _BTreeNode(
            node_id=nid, leaf=leaf, keys=[], values=[], children=[]
        )
        self._touch_page(nid, write=True)
        return nid

    def _touch_page(self, nid: int, write: bool = False) -> _BTreeNode:
        if nid in self._lru:
            self._lru.move_to_end(nid)
        else:
            if len(self._lru) >= self.cache_pages:
                self._lru.popitem(last=False)
            self._lru[nid] = None
            if not write:
                self.page_reads += 1
        if write:
            self.page_writes += 1
        return self._nodes[nid]

    def reset_io_counters(self) -> None:
        self.page_reads = 0
        self.page_writes = 0
        self._lru.clear()

    @property
    def total_ios(self) -> int:
        return self.page_reads + self.page_writes

    def height(self) -> int:
        h = 1
        curr = self._nodes[self.root_id]
        while not curr.leaf:
            curr = self._nodes[curr.children[0]]
            h += 1
        return h

    def search(self, key: Any) -> Optional[Any]:
        curr_id = self.root_id
        while True:
            node = self._touch_page(curr_id, write=False)
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            if i < len(node.keys) and key == node.keys[i]:
                return node.values[i]
            if node.leaf:
                return None
            curr_id = node.children[i]

    def range_query(self, lo: Any, hi: Any) -> List[Tuple[Any, Any]]:
        results: List[Tuple[Any, Any]] = []
        self._range_rec(self.root_id, lo, hi, results)
        return results

    def _range_rec(
        self, nid: int, lo: Any, hi: Any, out: List[Tuple[Any, Any]]
    ) -> None:
        node = self._touch_page(nid, write=False)
        for i, k in enumerate(node.keys):
            if not node.leaf and lo <= k:
                self._range_rec(node.children[i], lo, hi, out)
            if lo <= k <= hi:
                out.append((k, node.values[i]))
            if k > hi:
                return
        if not node.leaf:
            self._range_rec(node.children[len(node.keys)], lo, hi, out)

    def insert(self, key: Any, value: Any = None) -> None:
        root = self._touch_page(self.root_id, write=False)
        if len(root.keys) == 2 * self.t - 1:
            new_root_id = self._alloc_node(leaf=False)
            new_root = self._nodes[new_root_id]
            new_root.children.append(self.root_id)
            self.root_id = new_root_id
            self._split_child(new_root_id, 0)
            self._insert_non_full(new_root_id, key, value)
        else:
            self._insert_non_full(self.root_id, key, value)

    def _split_child(self, parent_id: int, idx: int) -> None:
        t = self.t
        parent = self._touch_page(parent_id, write=True)
        child_id = parent.children[idx]
        child = self._touch_page(child_id, write=True)
        sibling_id = self._alloc_node(leaf=child.leaf)
        sibling = self._nodes[sibling_id]

        mid_key = child.keys[t - 1]
        mid_val = child.values[t - 1]

        sibling.keys = child.keys[t:]
        sibling.values = child.values[t:]
        child.keys = child.keys[: t - 1]
        child.values = child.values[: t - 1]

        if not child.leaf:
            sibling.children = child.children[t:]
            child.children = child.children[:t]

        parent.keys.insert(idx, mid_key)
        parent.values.insert(idx, mid_val)
        parent.children.insert(idx + 1, sibling_id)

    def _insert_non_full(self, nid: int, key: Any, value: Any) -> None:
        node = self._touch_page(nid, write=False)
        i = len(node.keys) - 1
        if node.leaf:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            if i >= 0 and node.keys[i] == key:
                node.values[i] = value
                self._touch_page(nid, write=True)
                return
            node.keys.insert(i + 1, key)
            node.values.insert(i + 1, value)
            self._touch_page(nid, write=True)
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            if i >= 0 and node.keys[i] == key:
                node.values[i] = value
                self._touch_page(nid, write=True)
                return
            child_idx = i + 1
            child = self._touch_page(node.children[child_idx], write=False)
            if len(child.keys) == 2 * self.t - 1:
                self._split_child(nid, child_idx)
                node = self._nodes[nid]
                if key == node.keys[child_idx]:
                    node.values[child_idx] = value
                    self._touch_page(nid, write=True)
                    return
                if key > node.keys[child_idx]:
                    child_idx += 1
            self._insert_non_full(node.children[child_idx], key, value)


# ---------------------------------------------------------------------------
# 4. Cache-Oblivious (M, B) Ideal-Cache LRU Simulator & Algorithms
# ---------------------------------------------------------------------------

class IdealCacheSimulator:
    """
    Two-level cache simulator with block size B and cache capacity M
    (num_lines = M // B) under exact LRU replacement.
    """

    def __init__(self, M: int, B: int) -> None:
        if B < 1 or M < B:
            raise ValueError(f"Require B >= 1 and M >= B, got M={M}, B={B}")
        self.M = M
        self.B = B
        self.num_lines = M // B
        self._mem: Dict[int, Any] = {}
        self._cache: OrderedDict[int, None] = OrderedDict()
        self.cache_misses = 0
        self.cache_hits = 0

    @property
    def total_accesses(self) -> int:
        return self.cache_misses + self.cache_hits

    def reset_stats(self) -> None:
        self._cache.clear()
        self.cache_misses = 0
        self.cache_hits = 0

    def _access_line(self, addr: int) -> None:
        line_id = addr // self.B
        if line_id in self._cache:
            self.cache_hits += 1
            self._cache.move_to_end(line_id)
        else:
            self.cache_misses += 1
            if len(self._cache) >= self.num_lines:
                self._cache.popitem(last=False)
            self._cache[line_id] = None

    def alloc_array(self, base_addr: int, data: Sequence[Any]) -> int:
        """Load initial data into backing memory without counting warmup accesses."""
        for offset, val in enumerate(data):
            self._mem[base_addr + offset] = val
        return base_addr + len(data)

    def read(self, addr: int) -> Any:
        self._access_line(addr)
        return self._mem.get(addr, 0)

    def write(self, addr: int, val: Any) -> None:
        self._access_line(addr)
        self._mem[addr] = val

    def dump_slice(self, base_addr: int, length: int) -> List[Any]:
        return [self._mem.get(base_addr + i, None) for i in range(length)]


def naive_transpose(
    sim: IdealCacheSimulator,
    src_base: int,
    dst_base: int,
    rows: int,
    cols: int,
) -> None:
    """Naive row-major read / column-major write transpose (thrashing for large cols/rows)."""
    for r in range(rows):
        for c in range(cols):
            val = sim.read(src_base + r * cols + c)
            sim.write(dst_base + c * rows + r, val)


def cache_oblivious_transpose(
    sim: IdealCacheSimulator,
    src_base: int,
    dst_base: int,
    rows: int,
    cols: int,
    leaf_threshold: int = 2,
) -> None:
    """
    Frigo-Leiserson-Prokop cache-oblivious recursive matrix transpose.
    Notice: neither M nor B is passed to this algorithm.
    """

    def _rec(r0: int, r_len: int, c0: int, c_len: int) -> None:
        if r_len <= 0 or c_len <= 0:
            return
        if r_len <= leaf_threshold and c_len <= leaf_threshold:
            for r in range(r0, r0 + r_len):
                for c in range(c0, c0 + c_len):
                    val = sim.read(src_base + r * cols + c)
                    sim.write(dst_base + c * rows + r, val)
            return
        if r_len >= c_len:
            mid = r_len // 2
            _rec(r0, mid, c0, c_len)
            _rec(r0 + mid, r_len - mid, c0, c_len)
        else:
            mid = c_len // 2
            _rec(r0, r_len, c0, mid)
            _rec(r0, r_len, c0 + mid, c_len - mid)

    _rec(0, rows, 0, cols)


@dataclass
class StaticBSTLayout:
    """Flat memory-array encoding of a static BST via node records (key, left_idx, right_idx)."""

    keys: List[Any]
    left_child: List[int]
    right_child: List[int]
    root_idx: int


def _build_balanced_bst_nodes(
    sorted_keys: Sequence[Any],
) -> Tuple[List[Any], List[int], List[int], int]:
    """Build a height-balanced static BST over sorted_keys; returns (keys, left, right, root)."""
    n = len(sorted_keys)
    if n == 0:
        return [], [], [], -1

    keys: List[Any] = []
    left: List[int] = []
    right: List[int] = []

    def _build(lo: int, hi: int) -> int:
        if lo > hi:
            return -1
        mid = (lo + hi) // 2
        idx = len(keys)
        keys.append(sorted_keys[mid])
        left.append(-1)
        right.append(-1)
        left[idx] = _build(lo, mid - 1)
        right[idx] = _build(mid + 1, hi)
        return idx

    root = _build(0, n - 1)
    return keys, left, right, root


def build_bfs_layout(sorted_keys: Sequence[Any]) -> StaticBSTLayout:
    """Standard BFS (level-order) layout of a balanced static BST."""
    keys, left, right, root = _build_balanced_bst_nodes(sorted_keys)
    if root == -1:
        return StaticBSTLayout([], [], [], -1)

    order: List[int] = []
    q: deque[int] = deque([root])
    while q:
        u = q.popleft()
        order.append(u)
        if left[u] != -1:
            q.append(left[u])
        if right[u] != -1:
            q.append(right[u])

    remap = {old: new for new, old in enumerate(order)}
    out_keys = [keys[u] for u in order]
    out_left = [remap[left[u]] if left[u] != -1 else -1 for u in order]
    out_right = [remap[right[u]] if right[u] != -1 else -1 for u in order]
    return StaticBSTLayout(out_keys, out_left, out_right, remap[root])


def build_veb_layout(sorted_keys: Sequence[Any]) -> StaticBSTLayout:
    """
    van Emde Boas (vEB) recursive cache-oblivious layout of a balanced static BST.
    Splits tree of height h at depth ceil(h/2): top subtree is laid out contiguously,
    followed contiguously by each bottom subtree recursively (independent of M and B).
    """
    keys, left, right, root = _build_balanced_bst_nodes(sorted_keys)
    if root == -1:
        return StaticBSTLayout([], [], [], -1)

    # Compute height of subtree rooted at each node
    def _height(u: int) -> int:
        if u == -1:
            return 0
        return 1 + max(_height(left[u]), _height(right[u]))

    order: List[int] = []

    def _collect_nodes_within_depth(
        u: int, depth: int, max_depth: int, top_nodes: List[int], bottom_roots: List[int]
    ) -> None:
        if u == -1:
            return
        if depth == max_depth:
            bottom_roots.append(u)
            return
        top_nodes.append(u)
        _collect_nodes_within_depth(left[u], depth + 1, max_depth, top_nodes, bottom_roots)
        _collect_nodes_within_depth(right[u], depth + 1, max_depth, top_nodes, bottom_roots)

    def _veb_order(u: int, h: int) -> None:
        if u == -1:
            return
        if h <= 1:
            order.append(u)
            return
        top_h = (h + 1) // 2
        bot_h = h - top_h
        # Collect top subtree nodes of depth < top_h and roots of bottom subtrees at depth == top_h
        top_nodes: List[int] = []
        bottom_roots: List[int] = []
        _collect_nodes_within_depth(u, 0, top_h, top_nodes, bottom_roots)
        # Recursively lay out the top subtree using its induced sub-tree structure
        # Since top_h <= ceil(h/2) and bottom subtrees have height <= bot_h, recurse on both.
        _veb_top(u, top_h)
        for br in bottom_roots:
            _veb_order(br, bot_h)

    def _veb_top(u: int, h_limit: int) -> None:
        if u == -1 or h_limit <= 0:
            return
        if h_limit == 1:
            order.append(u)
            return
        top_h = (h_limit + 1) // 2
        bot_h = h_limit - top_h
        bottom_roots: List[int] = []
        _collect_nodes_within_depth(u, 0, top_h, [], bottom_roots)
        _veb_top(u, top_h)
        for br in bottom_roots:
            _veb_top(br, bot_h)

    total_h = _height(root)
    _veb_order(root, total_h)

    assert len(order) == len(keys), f"vEB permutation mismatch: {len(order)} != {len(keys)}"
    remap = {old: new for new, old in enumerate(order)}
    out_keys = [keys[u] for u in order]
    out_left = [remap[left[u]] if left[u] != -1 else -1 for u in order]
    out_right = [remap[right[u]] if right[u] != -1 else -1 for u in order]
    return StaticBSTLayout(out_keys, out_left, out_right, remap[root])


def search_static_bst(
    sim: IdealCacheSimulator,
    layout: StaticBSTLayout,
    base_addr: int,
    target: Any,
) -> bool:
    """
    Search a flat-array BST layout (3 words per node: key, left, right) inside IdealCacheSimulator.
    """
    if layout.root_idx == -1:
        return False
    idx = layout.root_idx
    while idx != -1:
        node_addr = base_addr + 3 * idx
        k = sim.read(node_addr)
        if target == k:
            return True
        if target < k:
            idx = sim.read(node_addr + 1)
        else:
            idx = sim.read(node_addr + 2)
    return False


def encode_layout_in_sim(
    sim: IdealCacheSimulator,
    layout: StaticBSTLayout,
    base_addr: int,
) -> int:
    """Load a StaticBSTLayout into IdealCacheSimulator memory starting at base_addr."""
    flat: List[Any] = []
    for k, lc, rc in zip(layout.keys, layout.left_child, layout.right_child):
        flat.extend((k, lc, rc))
    return sim.alloc_array(base_addr, flat)


# ---------------------------------------------------------------------------
# Cache-Oblivious k-Funnelsort (Frigo-Leiserson-Prokop 1999)
# ---------------------------------------------------------------------------

class _SimCircularBuffer:
    """Contiguous slice in IdealCacheSimulator acting as a circular FIFO edge buffer."""

    def __init__(self, sim: IdealCacheSimulator, base_addr: int, capacity: int) -> None:
        self.sim = sim
        self.base_addr = base_addr
        self.capacity = capacity
        self.head = 0
        self.tail = 0
        self.count = 0
        self.exhausted = False

    def is_full(self) -> bool:
        return self.count == self.capacity

    def is_empty(self) -> bool:
        return self.count == 0

    def push(self, val: Any) -> None:
        self.sim.write(self.base_addr + self.tail, val)
        self.tail = (self.tail + 1) % self.capacity
        self.count += 1

    def peek(self) -> Any:
        return self.sim.read(self.base_addr + self.head)

    def pop(self) -> Any:
        val = self.sim.read(self.base_addr + self.head)
        self.head = (self.head + 1) % self.capacity
        self.count -= 1
        return val


class _StreamSlice:
    """Read-only cursor over a sorted input subarray inside IdealCacheSimulator."""

    def __init__(self, sim: IdealCacheSimulator, base_addr: int, length: int) -> None:
        self.sim = sim
        self.base_addr = base_addr
        self.length = length
        self.pos = 0
        self.cached_val: Optional[Any] = None
        self.has_cached = False

    def is_empty(self) -> bool:
        return self.pos >= self.length

    def peek(self) -> Any:
        if not self.has_cached:
            self.cached_val = self.sim.read(self.base_addr + self.pos)
            self.has_cached = True
        return self.cached_val

    def pop(self) -> Any:
        val = self.peek()
        self.pos += 1
        self.has_cached = False
        return val


class _BinaryMergeNode:
    """Binary merger node pulling from two upstream buffers/streams into one output buffer."""

    def __init__(
        self,
        left_src: Any,
        right_src: Any,
        left_producer: Optional["_BinaryMergeNode"],
        right_producer: Optional["_BinaryMergeNode"],
        out_buf: _SimCircularBuffer,
    ) -> None:
        self.left_src = left_src
        self.right_src = right_src
        self.left_producer = left_producer
        self.right_producer = right_producer
        self.out_buf = out_buf

    def fill(self) -> None:
        """Fill out_buf until full or both inputs are completely exhausted."""
        while not self.out_buf.is_full():
            if self.left_src.is_empty() and self.left_producer is not None and not self.left_src.exhausted:
                self.left_producer.fill()
            if self.right_src.is_empty() and self.right_producer is not None and not self.right_src.exhausted:
                self.right_producer.fill()

            l_empty = self.left_src.is_empty()
            r_empty = self.right_src.is_empty()
            if l_empty and r_empty:
                self.out_buf.exhausted = True
                return
            if l_empty:
                self.out_buf.push(self.right_src.pop())
            elif r_empty:
                self.out_buf.push(self.left_src.pop())
            else:
                if self.left_src.peek() <= self.right_src.peek():
                    self.out_buf.push(self.left_src.pop())
                else:
                    self.out_buf.push(self.right_src.pop())


def _build_k_funnel_tree(
    sim: IdealCacheSimulator,
    input_streams: List[_StreamSlice],
    out_buf: _SimCircularBuffer,
    arena_cursor: List[int],
) -> _BinaryMergeNode:
    """
    Construct a recursive Frigo-Leiserson-Prokop k-merger tree whose middle-cut
    edge buffers of size ceil(d^{3/2}) are allocated contiguously in van Emde Boas
    tree order inside IdealCacheSimulator memory.
    """
    k = len(input_streams)
    assert k >= 2

    # First build a balanced binary merge topology with leaf count k
    class _TopoNode:
        def __init__(self, left: Any, right: Any, leaf_stream: Optional[_StreamSlice] = None) -> None:
            self.left = left
            self.right = right
            self.leaf_stream = leaf_stream
            self.height = 0 if leaf_stream is not None else 1 + max(left.height, right.height)

    def _build_topo(streams: List[_StreamSlice]) -> _TopoNode:
        if len(streams) == 1:
            return _TopoNode(None, None, leaf_stream=streams[0])
        mid = len(streams) // 2
        return _TopoNode(_build_topo(streams[:mid]), _build_topo(streams[mid:]))

    topo_root = _build_topo(input_streams)
    edge_buffers: Dict[int, _SimCircularBuffer] = {}

    def _collect_cut_edges(
        node: _TopoNode, depth: int, cut_depth: int, top_edges: List[_TopoNode], bot_roots: List[_TopoNode]
    ) -> None:
        if node.leaf_stream is not None:
            return
        if depth == cut_depth:
            bot_roots.append(node)
            return
        top_edges.append(node)
        _collect_cut_edges(node.left, depth + 1, cut_depth, top_edges, bot_roots)
        _collect_cut_edges(node.right, depth + 1, cut_depth, top_edges, bot_roots)

    def _alloc_veb_buffers(node: _TopoNode, h: int, parent_buf_size: int) -> None:
        if node.leaf_stream is not None or h <= 1:
            return
        top_h = (h + 1) // 2
        bot_h = h - top_h
        # Allocate top subtree buffers first (recursively)
        _alloc_top_buffers(node, top_h)
        # Allocate cut-level buffers of size proportional to (2^h)^{3/4} ~ k^{3/4}..k^{3/2}
        cut_cap = max(4, int(math.ceil((2 ** h) ** 1.5)))
        bot_roots: List[_TopoNode] = []
        _collect_cut_edges(node, 0, top_h, [], bot_roots)
        for br in bot_roots:
            if br.leaf_stream is None and id(br) not in edge_buffers:
                addr = arena_cursor[0]
                arena_cursor[0] += cut_cap
                edge_buffers[id(br)] = _SimCircularBuffer(sim, addr, cut_cap)
            _alloc_veb_buffers(br, bot_h, cut_cap)

    def _alloc_top_buffers(node: _TopoNode, h_lim: int) -> None:
        if node.leaf_stream is not None or h_lim <= 1:
            return
        top_h = (h_lim + 1) // 2
        bot_h = h_lim - top_h
        _alloc_top_buffers(node, top_h)
        cut_cap = max(4, int(math.ceil((2 ** h_lim) ** 1.5)))
        bot_roots: List[_TopoNode] = []
        _collect_cut_edges(node, 0, top_h, [], bot_roots)
        for br in bot_roots:
            if br.leaf_stream is None and id(br) not in edge_buffers:
                addr = arena_cursor[0]
                arena_cursor[0] += cut_cap
                edge_buffers[id(br)] = _SimCircularBuffer(sim, addr, cut_cap)
            _alloc_top_buffers(br, bot_h)

    _alloc_veb_buffers(topo_root, topo_root.height + 1, out_buf.capacity)

    # Materialize _BinaryMergeNode objects bottom-up
    def _materialize(node: _TopoNode, target_buf: _SimCircularBuffer) -> _BinaryMergeNode:
        def _resolve_child(ch: _TopoNode) -> Tuple[Any, Optional[_BinaryMergeNode]]:
            if ch.leaf_stream is not None:
                return ch.leaf_stream, None
            buf = edge_buffers.get(id(ch))
            if buf is None:
                cap = max(4, 2 ** max(2, ch.height + 1))
                buf = _SimCircularBuffer(sim, arena_cursor[0], cap)
                arena_cursor[0] += cap
                edge_buffers[id(ch)] = buf
            prod = _materialize(ch, buf)
            return buf, prod

        l_src, l_prod = _resolve_child(node.left)
        r_src, r_prod = _resolve_child(node.right)
        return _BinaryMergeNode(l_src, r_src, l_prod, r_prod, target_buf)

    return _materialize(topo_root, out_buf)


def cache_oblivious_funnelsort(
    sim: IdealCacheSimulator,
    base_addr: int,
    length: int,
    scratch_base: int,
    base_threshold: int = 16,
) -> None:
    """
    Cache-oblivious k-Funnelsort operating on [base_addr, base_addr + length)
    inside IdealCacheSimulator WITHOUT knowing M or B.

    Uses k = max(2, floor(n^{1/3})) recursive subarrays merged by a recursive
    binary k-funnel tree with vEB-ordered edge buffers.
    """
    arena_cursor = [scratch_base]

    def _insertion_sort(start: int, n: int) -> None:
        for i in range(1, n):
            key = sim.read(start + i)
            j = i - 1
            while j >= 0:
                val = sim.read(start + j)
                if val > key:
                    sim.write(start + j + 1, val)
                    j -= 1
                else:
                    break
            sim.write(start + j + 1, key)

    def _sort(start: int, n: int) -> None:
        if n <= 1:
            return
        if n <= base_threshold:
            _insertion_sort(start, n)
            return

        k = max(2, int(round(n ** (1.0 / 3.0))))
        if k > n:
            k = n

        # Partition into k contiguous subarrays and recursively sort each
        streams: List[_StreamSlice] = []
        offset = 0
        for part_idx in range(k):
            part_len = (n - offset) // (k - part_idx)
            if part_len > 0:
                _sort(start + offset, part_len)
                streams.append(_StreamSlice(sim, start + offset, part_len))
                offset += part_len

        if len(streams) == 1:
            return

        # Copy sorted subarrays into contiguous temporary run space so out-of-place
        # funnel output writes cleanly back to [start, start + n).
        run_copy_base = arena_cursor[0]
        arena_cursor[0] += n
        copied_streams: List[_StreamSlice] = []
        pos = 0
        for st in streams:
            for i in range(st.length):
                sim.write(run_copy_base + pos + i, sim.read(st.base_addr + i))
            copied_streams.append(_StreamSlice(sim, run_copy_base + pos, st.length))
            pos += st.length

        out_buf_cap = max(4, min(n, int(math.ceil(n ** (2.0 / 3.0)))))
        out_buf_addr = arena_cursor[0]
        arena_cursor[0] += out_buf_cap
        out_buf = _SimCircularBuffer(sim, out_buf_addr, out_buf_cap)

        root_merger = _build_k_funnel_tree(sim, copied_streams, out_buf, arena_cursor)
        written = 0
        while written < n:
            if out_buf.is_empty():
                root_merger.fill()
            while not out_buf.is_empty() and written < n:
                sim.write(start + written, out_buf.pop())
                written += 1

    _sort(base_addr, length)


# ---------------------------------------------------------------------------
# 5. Self-Verification Suite
# ---------------------------------------------------------------------------

def run_self_tests() -> None:
    # 1. Work-Span DAG & Brent's Theorem
    red_dag = build_parallel_reduction_dag(16)
    for P in (1, 2, 4, 8, 16):
        res = simulate_brent_schedule(red_dag, P)
        assert res["work"] == 31  # 16 leaves + 15 internal additions
        assert res["span"] == 5   # 1 leaf level + 4 reduction levels
        assert res["level_steps"] <= res["brent_bound_tight"]
        assert res["greedy_steps"] <= res["brent_bound_tight"]

    # Arbitrary irregular DAG
    irreg = WorkSpanDAG()
    irreg.add_task("A", cost=3)
    irreg.add_task("B", cost=2)
    irreg.add_task("C", deps=("A",), cost=2)
    irreg.add_task("D", deps=("A", "B"), cost=4)
    irreg.add_task("E", deps=("C", "D"), cost=1)
    res_irreg = simulate_brent_schedule(irreg, 3)
    assert res_irreg["work"] == 12
    assert res_irreg["span"] == 8  # A(3) -> D(4) -> E(1)
    assert res_irreg["level_steps"] <= res_irreg["brent_bound_tight"]

    # 2. Blelloch Scan & Wyllie Pointer Jumping
    arr = [3, 1, 7, 0, 4, 1, 6, 3, 2, 5]
    excl, scan_stats = blelloch_exclusive_scan(arr)
    expected_excl = [0, 3, 4, 11, 11, 15, 16, 22, 25, 27]
    assert excl == expected_excl
    assert scan_stats["padded_len"] == 16
    assert scan_stats["span_steps"] == 2 * 4  # 2 * log2(16)

    incl, _ = blelloch_inclusive_scan(arr)
    assert incl == [3, 4, 11, 11, 15, 16, 22, 25, 27, 32]

    # Linked list: 2 -> 0 -> 4 -> 1 -> 3 -> -1
    next_idx = [4, 3, 0, -1, 1]
    dist, lr_stats = parallel_list_ranking(next_idx)
    assert dist == [3, 1, 4, 0, 2]
    assert lr_stats["rounds"] <= 3

    # 3. External-Memory Merge Sort & B-Tree
    rng = random.Random(24)
    data = [rng.randint(0, 10000) for _ in range(250)]
    sorted_ext, ext_stats = external_merge_sort(data, M=32, B=8)
    assert sorted_ext == sorted(data)
    assert ext_stats["k"] == 3  # M//B - 1 = 4 - 1 = 3
    assert ext_stats["total_ios"] > 0

    btree = ExternalBTree(min_degree=4, cache_pages=1)
    keys = list(range(1, 201))
    rng.shuffle(keys)
    for k_val in keys:
        btree.insert(k_val, k_val * 10)
    btree.reset_io_counters()
    assert btree.search(137) == 1370
    assert btree.total_ios <= btree.height()
    assert btree.search(999) is None
    rq = btree.range_query(45, 55)
    assert rq == [(k_val, k_val * 10) for k_val in range(45, 56)]

    # 4. Cache-Oblivious Matrix Transpose vs. Naive Transpose
    rows, cols = 64, 64
    mat = [r * cols + c for r in range(rows) for c in range(cols)]

    sim_naive = IdealCacheSimulator(M=256, B=16)  # 16 lines of 16 words (< 64 rows!)
    sim_naive.alloc_array(0, mat)
    naive_transpose(sim_naive, 0, rows * cols, rows, cols)

    sim_co = IdealCacheSimulator(M=256, B=16)
    sim_co.alloc_array(0, mat)
    cache_oblivious_transpose(sim_co, 0, rows * cols, rows, cols)

    expected_T = [c * cols + r for r in range(rows) for c in range(cols)]
    assert sim_naive.dump_slice(rows * cols, rows * cols) == expected_T
    assert sim_co.dump_slice(rows * cols, rows * cols) == expected_T
    assert sim_co.cache_misses < sim_naive.cache_misses

    # 5. van Emde Boas Static BST Layout vs. BFS Layout
    n_bst = 1023  # height 10 complete BST
    sorted_bst = list(range(n_bst))
    bfs_layout = build_bfs_layout(sorted_bst)
    veb_layout = build_veb_layout(sorted_bst)

    sim_bfs = IdealCacheSimulator(M=120, B=12)  # 10 lines of 4 BST nodes each
    encode_layout_in_sim(sim_bfs, bfs_layout, 0)
    sim_veb = IdealCacheSimulator(M=120, B=12)
    encode_layout_in_sim(sim_veb, veb_layout, 0)

    queries = [rng.randint(0, n_bst - 1) for _ in range(100)]
    for q in queries:
        assert search_static_bst(sim_bfs, bfs_layout, 0, q)
        assert search_static_bst(sim_veb, veb_layout, 0, q)
    assert sim_veb.cache_misses < sim_bfs.cache_misses

    # 6. Cache-Oblivious k-Funnelsort vs. Insertion/Naive Baseline
    n_sort = 240
    unsorted = [rng.randint(0, 5000) for _ in range(n_sort)]
    sim_fs = IdealCacheSimulator(M=128, B=8)
    sim_fs.alloc_array(0, unsorted)
    cache_oblivious_funnelsort(sim_fs, 0, n_sort, scratch_base=n_sort)
    assert sim_fs.dump_slice(0, n_sort) == sorted(unsorted)

    print("ALL BRANCH 24 SELF-TESTS PASSED SUCCESSFULLY.")


if __name__ == "__main__":
    run_self_tests()
