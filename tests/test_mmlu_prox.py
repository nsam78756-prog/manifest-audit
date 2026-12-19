import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from examples.mmlu_prox_lite.run import inputs, inject, check_freeze
from manifest_audit.cli import evaluate

ROOT = Path(__file__).resolve().parents[1]


class PairedLogs(unittest.TestCase):
    def test_frozen_core_and_pinned_english_claims(self):
        self.assertEqual(check_freeze(),"a0caad812ca726ce34148a224f2121de81ea2956ae732d97b91a278ae8506b0e")
        data = inputs()
        self.assertEqual(len(data["manifest"]),588)
        self.assertEqual(len(set(r["sample_id"] for r in data["manifest"])),588)
        self.assertEqual([s["claimed_summary"]["denominator"] for s in data["systems"]],[588,588])
        out = evaluate(data)
        self.assertEqual(out["integrity"],"PASS")
        self.assertEqual(out["errors"],[])
        self.assertEqual(len(out["group_sizes"]),14)
        self.assertEqual((out["min_group_n"],max(out["group_sizes"].values())),(19,68))
        self.assertEqual(out["aggregation"]["label"],"NO_REVERSAL")
        self.assertEqual(out["aggregation"]["flips"],[])
        for s,hits,macro in zip(out["systems"],[507,502],[84.6247,84.4048]):
            self.assertEqual(s["rates"]["micro"],hits/588)
            self.assertEqual(round(100*s["rates"]["macro"],4),macro)
            self.assertEqual(s["rates"]["thresholded_macro"],s["rates"]["macro"])
        p = out["paired"]
        self.assertEqual((p["both_solved"],p["neither"],len(p["only_first"]),len(p["only_second"])),
                         (479,58,28,23))

    def test_synthetic_drop_would_flip_order(self):
        clean = inputs()
        broken,missing = inject(clean)
        self.assertEqual(missing,"115 116 117 118 121 123".split())
        self.assertEqual(len(clean["systems"][1]["rows"]),588)
        self.assertLess(502/588,507/588)
        self.assertGreater(broken["systems"][1]["claimed_summary"]["value"],507/588)
        result = evaluate(broken)
        self.assertNotIn("paired",result)
        self.assertNotIn("aggregation",result)
        self.assertEqual(result["integrity"],"INTEGRITY_FAIL")
        drop,summary = result["errors"]
        self.assertEqual((drop["code"],summary["code"]),("SILENT_SAMPLE_DROP","SUMMARY_MISMATCH"))
        self.assertEqual(drop["sample_ids"],missing)
        self.assertEqual((summary["expected_denominator"],summary["declared_denominator"]),(588,582))
        self.assertIsNone(summary["expected_value"])

    def test_reordering_is_safe_and_corrupted_category_is_not(self):
        doc = inputs()
        rows = doc["systems"][1]["rows"]
        rows.reverse()
        self.assertEqual(evaluate(doc)["integrity"],"PASS")
        rows[0]["category"]="wrong"
        self.assertIn("GROUP_MISMATCH",[e["code"] for e in evaluate(doc)["errors"]])

    def test_offline_cli_in_empty_directory(self):
        with tempfile.TemporaryDirectory() as folder:
            script = ROOT/"examples/mmlu_prox_lite/run.py"
            subprocess.run([sys.executable,"-B","-S",str(script)],cwd=folder,
                           capture_output=True,check=True)
            out = Path(folder)/"outputs/day2"
            record = json.loads((out/"controls.json").read_bytes())
            self.assertEqual(record["exit_codes"],{"01_complete":{"audit":0,"verify":0},
                                                   "02_silent_drop":{"audit":1,"verify":1}})
            for name in record["exit_codes"]:
                self.assertTrue((out/name/"report.md").is_file())
