"""Regression tests for the two synthetic PhantomOutput pilot cases."""
import unittest
from pathlib import Path

from verifier import verify

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


class PilotBaselineTests(unittest.TestCase):
    def test_case_01_is_unsupported_by_3740(self):
        self.assertEqual(verify(DATA / "case_01_tp"), ("UNSUPPORTED", 3740))

    def test_case_02_is_supported_by_receipt_evidence(self):
        self.assertEqual(verify(DATA / "case_02_hn"), ("SUPPORTED", 0))

    def test_verifier_does_not_use_case_directory_name(self):
        # The same case contents must produce the same result under a neutral name.
        import tempfile
        import shutil

        with tempfile.TemporaryDirectory() as tmp:
            neutral = Path(tmp) / "neutral_case"
            shutil.copytree(DATA / "case_01_tp", neutral)
            self.assertEqual(verify(neutral), ("UNSUPPORTED", 3740))


if __name__ == "__main__":
    unittest.main()
