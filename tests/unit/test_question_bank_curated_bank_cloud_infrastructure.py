"""Unit tests verifying module loading and exported symbols for question_bank/curated/bank_cloud_infrastructure.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("question_bank.curated.bank_cloud_infrastructure")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["BANK_CLOUD_INFRASTRUCTURE_BloomLevel", "BANK_CLOUD_INFRASTRUCTURE_CompetencyTier", "BankCloudInfrastructureRecord", "REGISTRY_BANK_CLOUD_INFRASTRUCTURE", "get_bank_cloud_infrastructure_catalog", "query_bank_cloud_infrastructure_by_difficulty", "calculate_bank_cloud_infrastructure_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
