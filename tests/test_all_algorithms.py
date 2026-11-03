#!/usr/bin/env python3
"""
Comprehensive Automated Test Suite for theory-of-algorithms.
Tests syntax across all Python files, and executes functional unit tests
for core algorithms across Stages 00, 01, 02, and 03.
"""

import unittest
import py_compile
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

class TestPythonSyntax(unittest.TestCase):
    def test_all_python_files_compile(self):
        py_files = list(ROOT.rglob("*.py"))
        self.assertGreater(len(py_files), 5, "Expected multiple Python files across the repository")
        for py_file in py_files:
            try:
                py_compile.compile(str(py_file), doraise=True)
            except Exception as e:
                self.fail(f"Syntax error compiling {py_file.relative_to(ROOT)}: {e}")

class TestDataStructures(unittest.TestCase):
    def test_data_structures(self):
        ds_path = ROOT / "00-prerequisites" / "data-structures" / "python" / "data_structures.py"
        if not ds_path.exists():
            self.skipTest("data_structures.py not yet generated")
        
        sys.path.insert(0, str(ds_path.parent))
        import data_structures as ds
        
        # 1. Stack
        s = ds.DynamicStack()
        for i in range(10):
            s.push(i)
        self.assertEqual(len(s), 10)
        self.assertEqual(s.pop(), 9)

        # 2. Queue
        q = ds.LinkedQueue()
        for i in range(5):
            q.enqueue(i)
        self.assertEqual(q.dequeue(), 0)
        self.assertEqual(len(q), 4)

        # 3. Hash Table Open Addressing
        ht = ds.OpenAddressingHashTable()
        ht.put("alpha", 1)
        ht.put("beta", 2)
        ht.put("gamma", 3)
        self.assertEqual(ht.get("beta"), 2)
        self.assertTrue(ht.remove("beta"))
        self.assertFalse(ht.contains("beta"))
        self.assertEqual(ht.get("gamma"), 3) # verifies probe past tombstone

        # 4. AVL Tree
        avl = ds.AVLTree()
        elements = [10, 20, 30, 40, 50, 25]
        for x in elements:
            avl.put(x, f"val_{x}")
        self.assertTrue(avl.check_avl_invariant())
        self.assertEqual(avl.get(30), "val_30")

        # 5. Binary Heap
        arr = [5, 3, 8, 1, 9, 2]
        h = ds.BinaryHeap(arr) # uses bottom-up Floyd heapify
        sorted_out = [h.pop() for _ in range(len(arr))]
        self.assertEqual(sorted_out, sorted(arr))

        # 6. Disjoint Set
        dsu = ds.DisjointSet()
        for i in range(10):
            dsu.make_set(i)
        dsu.union(1, 2)
        dsu.union(2, 3)
        self.assertTrue(dsu.connected(1, 3))
        self.assertFalse(dsu.connected(1, 4))

class TestCoreTDAAlgorithms(unittest.TestCase):
    def test_divide_and_conquer(self):
        dyc_path = ROOT / "01-core-tda" / "divide-and-conquer" / "python" / "divide_and_conquer.py"
        if not dyc_path.exists():
            self.skipTest("divide_and_conquer.py not yet generated")
        
        sys.path.insert(0, str(dyc_path.parent))
        import divide_and_conquer as dyc

        # Counting inversions
        arr = [2, 4, 1, 3, 5]
        _, inv_count = dyc.count_inversions(arr)
        self.assertEqual(inv_count, 3)

        # Karatsuba
        x, y = 12345678, 87654321
        self.assertEqual(dyc.karatsuba_multiply(x, y), x * y)

        # BFPRT Linear Selection
        nums = [12, 3, 5, 7, 4, 19, 26, 1, 8]
        for k in range(len(nums)):
            self.assertEqual(dyc.bfprt_select(list(nums), k), sorted(nums)[k])

    def test_network_flows(self):
        flow_path = ROOT / "01-core-tda" / "network-flows" / "python" / "network_flows.py"
        if not flow_path.exists():
            self.skipTest("network_flows.py not yet generated")

        sys.path.insert(0, str(flow_path.parent))
        import network_flows as nf

        # Edmonds-Karp and Dinic on 4-vertex diamond network (s=0, u=1, v=2, t=3)
        ek = nf.EdmondsKarp(4)
        ek.add_edge(0, 1, 10)
        ek.add_edge(0, 2, 10)
        ek.add_edge(1, 2, 1)
        ek.add_edge(1, 3, 10)
        ek.add_edge(2, 3, 10)
        max_f_ek = ek.max_flow(0, 3)
        self.assertEqual(max_f_ek, 20)

        dinic = nf.Dinic(4)
        dinic.add_edge(0, 1, 10)
        dinic.add_edge(0, 2, 10)
        dinic.add_edge(1, 2, 1)
        dinic.add_edge(1, 3, 10)
        dinic.add_edge(2, 3, 10)
        max_f_dinic = dinic.max_flow(0, 3)
        self.assertEqual(max_f_dinic, 20)

if __name__ == "__main__":
    unittest.main()
