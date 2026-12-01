"""Unit tests verifying module loading and exported symbols for core/standards/microcredential_framework.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("core.standards.microcredential_framework")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["MICROCREDENTIAL_FRAMEWORK_BloomLevel", "MICROCREDENTIAL_FRAMEWORK_CompetencyTier", "MicrocredentialFrameworkRecord", "REGISTRY_MICROCREDENTIAL_FRAMEWORK", "get_microcredential_framework_catalog", "query_microcredential_framework_by_difficulty", "calculate_microcredential_framework_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
