"""Tests for the ECC-adapted repository quality audit."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ecc_quality_check", ROOT / "scripts" / "ecc_quality_check.py"
)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class ECCQualityTests(unittest.TestCase):
    def test_audit_passes_for_current_repository(self):
        self.assertEqual(AUDIT.main(), 0)


if __name__ == "__main__":
    unittest.main()
