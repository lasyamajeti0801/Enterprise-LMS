"""Unit tests verifying module loading and exported symbols for analytics/benchmarks/benchmark_attendance_impact.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("analytics.benchmarks.benchmark_attendance_impact")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["BENCHMARK_ATTENDANCE_IMPACT_BloomLevel", "BENCHMARK_ATTENDANCE_IMPACT_CompetencyTier", "BenchmarkAttendanceImpactRecord", "REGISTRY_BENCHMARK_ATTENDANCE_IMPACT", "get_benchmark_attendance_impact_catalog", "query_benchmark_attendance_impact_by_difficulty", "calculate_benchmark_attendance_impact_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
