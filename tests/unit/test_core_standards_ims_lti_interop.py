"""Unit tests verifying module loading and exported symbols for core/standards/ims_lti_interop.py."""

import importlib
import importlib.util
import os
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

MODULE = importlib.import_module("core.standards.ims_lti_interop")


class TestModuleExports(unittest.TestCase):
    """Verify module structure and exported definitions."""

    EXPECTED_SYMBOLS = ["IMS_LTI_INTEROP_BloomLevel", "IMS_LTI_INTEROP_CompetencyTier", "ImsLtiInteropRecord", "REGISTRY_IMS_LTI_INTEROP", "get_ims_lti_interop_catalog", "query_ims_lti_interop_by_difficulty", "calculate_ims_lti_interop_total_weight"]

    def test_module_loaded(self):
        self.assertIsNotNone(MODULE)

    def test_expected_symbols_present(self):
        for name in self.EXPECTED_SYMBOLS:
            self.assertTrue(hasattr(MODULE, name), f"Missing expected symbol: {name}")


if __name__ == "__main__":
    unittest.main()
