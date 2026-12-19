"""Green but inadequate: these checks only see the filtered export."""
import unittest
from manifest_audit.simulated_analysis import summarize, simulate
from manifest_audit.demo import controls


class LocalAnalysisTests(unittest.TestCase):
    def setUp(self):
        a,b = controls()[0]["01_micro"]["systems"]
        records,_ = simulate(a["rows"],b["rows"])
        result = summarize(records)
        self.claim = result["claimed_summary"]
        self.rows = result["rows"]

    def test_export_count(self):
        self.assertEqual(self.claim["denominator"],len(self.rows))

    def test_export_mean(self):
        self.assertEqual(self.claim["value"],sum(r["score"] for r in self.rows)/len(self.rows))

    def test_valid_rate(self):
        self.assertTrue(0 <= self.claim["value"] <= 1)
