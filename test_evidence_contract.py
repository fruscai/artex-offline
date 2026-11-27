from pathlib import Path
from unittest import TestCase

from evidence_contract import verify


class TestSyntheticContract(TestCase):
    def setUp(self):
        self.valid = (Path(__file__).with_name("fixtures") / "valid_receipt.txt").read_text()

    def test_exact_receipt(self):
        self.assertTrue(verify(self.valid))

    def test_missing_or_duplicate_claim(self):
        first, second = self.valid.splitlines()
        self.assertFalse(verify(first))
        self.assertFalse(verify(self.valid + second + "\n"))

    def test_changed_reference(self):
        self.assertFalse(verify(self.valid.replace(".txt:2", ".txt:3")))

    def test_unsupported_claim(self):
        self.assertFalse(verify(self.valid.replace("The label is present.", "The label is perfect.")))

    def test_empty_or_malformed(self):
        self.assertFalse(verify(""))
        self.assertFalse(verify("shape-review | evidence missing"))


if __name__ == "__main__":
    import unittest

    unittest.main()
