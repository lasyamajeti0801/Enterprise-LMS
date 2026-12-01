"""Unit tests verifying module loading and exported symbols for curriculum/standards/cs2023_devops_ci_cd.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("curriculum.standards.cs2023_devops_ci_cd")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["CS2023_DEVOPS_CI_CD_BloomLevel", "CS2023_DEVOPS_CI_CD_CompetencyTier", "Cs2023DevopsCiCdRecord", "REGISTRY_CS2023_DEVOPS_CI_CD", "get_cs2023_devops_ci_cd_catalog", "query_cs2023_devops_ci_cd_by_difficulty", "calculate_cs2023_devops_ci_cd_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
