#!/usr/bin/env python3
"""
Unit tests for dispatch-pacing-engine.
"""

import unittest
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dispatch_pacing import (
    RiderRequest,
    DriverSupply,
    FleetCampaign,
    BipartiteMinCostMatcher,
    DualBudgetPacer,
    BatchDispatchEngine
)

class TestDispatchPacing(unittest.TestCase):
    def test_hungarian_matching_optimality(self):
        # 3 riders, 3 drivers with known costs
        cost_matrix = [
            [10.0, 5.0, 8.0],
            [9.0, 8.0, 1.0],
            [4.0, 12.0, 7.0]
        ]
        matcher = BipartiteMinCostMatcher(cost_matrix)
        total_cost, pairs = matcher.solve()
        # Optimal: Rider 0 -> Driver 1 ($5), Rider 1 -> Driver 2 ($1), Rider 2 -> Driver 0 ($4) = $10
        self.assertAlmostEqual(total_cost, 10.0)
        self.assertEqual(len(pairs), 3)

    def test_dual_pacing_multiplier_decay(self):
        campaigns = {
            "fleet_alpha": FleetCampaign(campaign_id="fleet_alpha", total_budget=100.0, spent_budget=0.0)
        }
        pacer = DualBudgetPacer(campaigns)
        # At 0% spend: psi(0) = 1 - e^(-1) ~ 0.632
        m0 = pacer.get_pacing_multiplier("fleet_alpha")
        self.assertAlmostEqual(m0, 1.0 - 1.0 / 2.718281828, places=2)

        # At 100% spend: psi(1) = 1 - e^(0) = 0.0
        pacer.record_spend("fleet_alpha", 100.0)
        m1 = pacer.get_pacing_multiplier("fleet_alpha")
        self.assertAlmostEqual(m1, 0.0, places=4)

    def test_batch_dispatch_cohort(self):
        pacer = DualBudgetPacer({
            "fleet_1": FleetCampaign("fleet_1", 50.0, 0.0)
        })
        engine = BatchDispatchEngine(pacer)
        riders = [
            RiderRequest("r1", 40.7128, -74.0060, 0.0),
            RiderRequest("r2", 40.7200, -74.0100, 1.0)
        ]
        drivers = [
            DriverSupply("d1", 40.7130, -74.0062, "fleet_1"),
            DriverSupply("d2", 40.7210, -74.0105, "fleet_1")
        ]
        matches = engine.match_cohort(riders, drivers)
        self.assertEqual(len(matches), 2)
        # Verify spend was recorded
        self.assertGreater(pacer.campaigns["fleet_1"].spent_budget, 0.0)

if __name__ == "__main__":
    unittest.main()
