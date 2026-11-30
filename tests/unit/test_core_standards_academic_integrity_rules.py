"""Unit tests verifying module loading and exported symbols for core/standards/academic_integrity_rules.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("core.standards.academic_integrity_rules")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["ACADEMIC_INTEGRITY_RULES_BloomLevel", "ACADEMIC_INTEGRITY_RULES_CompetencyTier", "AcademicIntegrityRulesRecord", "REGISTRY_ACADEMIC_INTEGRITY_RULES", "get_academic_integrity_rules_catalog", "query_academic_integrity_rules_by_difficulty", "calculate_academic_integrity_rules_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
