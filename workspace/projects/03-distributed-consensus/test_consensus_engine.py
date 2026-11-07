"""
Unit Test Suite for Fault-Tolerant Distributed Consensus Engine
==============================================================

Validates:
1. Leader election in healthy 5-node cluster
2. Key-Value state machine replication and quorum commit
3. 3-vs-2 asymmetric network partition:
   - Majority partition (3 nodes) continues committing
   - Minority partition (2 nodes) cannot commit
4. Partition healing: log reconciliation and state machine convergence
5. Continuous adherence to Raft safety invariants
"""

import pathlib
import random
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from consensus_engine import RaftConsensusCluster


class TestConsensusEngine(unittest.TestCase):

    def setUp(self):
        random.seed(42)

    def test_leader_election(self):
        """Verify that an initial 5-node cluster elects exactly one leader."""
        cluster = RaftConsensusCluster(num_nodes=5, drop_rate=0.0)
        leader_id = cluster.run_until_leader(max_ticks=80)
        self.assertIsNotNone(leader_id, "Cluster failed to elect a leader.")
        leader = cluster.get_leader()
        self.assertIsNotNone(leader)
        self.assertEqual(leader.node_id, leader_id)
        self.assertTrue(cluster.verify_safety_invariants())

    def test_state_machine_replication(self):
        """Verify transaction commit and state machine application across healthy cluster."""
        cluster = RaftConsensusCluster(num_nodes=5, drop_rate=0.0)
        leader_id = cluster.run_until_leader(max_ticks=80)
        self.assertIsNotNone(leader_id)

        # Submit SET transactions
        ok1 = cluster.execute_transaction("SET", "cluster_name", "alpha")
        self.assertTrue(ok1)
        cluster.run_ticks(30)

        ok2 = cluster.execute_transaction("SET", "max_capacity", 1024)
        self.assertTrue(ok2)
        cluster.run_ticks(30)

        # Verify all nodes applied committed entries to their KV store
        for node in cluster.nodes:
            self.assertEqual(node.kv_store.get("cluster_name"), "alpha")
            self.assertEqual(node.kv_store.get("max_capacity"), 1024)

        self.assertTrue(cluster.verify_safety_invariants())

    def test_three_vs_two_partition_and_healing(self):
        """Verify 3-vs-2 partition behavior and subsequent healing reconciliation."""
        cluster = RaftConsensusCluster(num_nodes=5, drop_rate=0.0)
        cluster.run_until_leader(max_ticks=80)
        cluster.execute_transaction("SET", "initial_key", "v0")
        cluster.run_ticks(30)

        # Partition: Majority {0, 1, 2} vs Minority {3, 4}
        cluster.network.set_partition([{0, 1, 2}, {3, 4}])

        # Run ticks so majority group elects or maintains leader
        cluster.run_ticks(60)

        # Write to majority partition
        majority_leader = None
        for nid in [0, 1, 2]:
            if cluster.nodes[nid].role == "LEADER":
                majority_leader = cluster.nodes[nid]
                break

        # If no leader yet in majority, run more ticks
        if majority_leader is None:
            cluster.run_ticks(50)
            for nid in [0, 1, 2]:
                if cluster.nodes[nid].role == "LEADER":
                    majority_leader = cluster.nodes[nid]
                    break

        self.assertIsNotNone(majority_leader, "Majority partition {0, 1, 2} must elect a leader.")

        # Commit transaction in majority partition
        cluster.execute_transaction("SET", "majority_key", "v_majority")
        cluster.run_ticks(40)

        # Verify majority committed the write
        for nid in [0, 1, 2]:
            self.assertEqual(cluster.nodes[nid].kv_store.get("majority_key"), "v_majority")

        # Verify minority DID NOT commit the write
        for nid in [3, 4]:
            self.assertNotIn("majority_key", cluster.nodes[nid].kv_store)

        # Heal network partition
        cluster.network.heal()
        # Run ticks to allow heartbeat and AppendEntries catch-up
        cluster.run_ticks(80)

        # Verify all 5 nodes have converged to identical state machine contents
        for node in cluster.nodes:
            self.assertEqual(
                node.kv_store.get("majority_key"),
                "v_majority",
                f"Node {node.node_id} failed to catch up after partition heal.",
            )

        self.assertTrue(cluster.verify_safety_invariants())


if __name__ == "__main__":
    unittest.main()
