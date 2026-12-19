import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from manifest_audit.audit import audit,mcnemar
from manifest_audit.cli import evaluate
from manifest_audit.demo import controls
from manifest_audit.schema import checksum,load


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.cases,self.missing = controls()
        self.doc = self.cases["01_micro"]
        self.first = self.doc["systems"][0]
        self.rows = self.first["rows"]

    def fail_code(self,code):
        out = audit(self.doc)
        self.assertEqual(out["integrity"],"INTEGRITY_FAIL")
        self.assertIn(code,[e["code"] for e in out["errors"]])
        self.assertNotIn("paired",out)

    def test_real_counts_and_direction(self):
        r = audit(self.doc)
        self.assertEqual((r["integrity"],r["errors"]),("PASS",[]))
        self.assertEqual((sum(r["group_sizes"].values()),len(r["group_sizes"]),r["min_group_n"]),(500,12,1))
        self.assertEqual(len(r["small_groups"]),3)
        self.assertEqual([s["solved"] for s in r["systems"]],[396,388])
        self.assertEqual([s["rates"]["micro"] for s in r["systems"]],[.792,.776])
        for k,expected in [("macro",[74.13,74.61]),("thresholded_macro",[75.22,74.48])]:
            self.assertEqual([round(100*s["rates"][k],2) for s in r["systems"]],expected)
        self.assertEqual(r["aggregation"]["label"],"AGGREGATION_SENSITIVITY")
        self.assertEqual(r["aggregation"]["flips"],[["micro","macro"],["macro","thresholded_macro"]])
        p = r["paired"]
        self.assertEqual((p["both_solved"],p["neither"],p["decisive_n"]),(374,90,36))
        self.assertEqual((len(p["only_first"]),len(p["only_second"])),(22,14))
        self.assertAlmostEqual(p["mcnemar_exact_two_sided"],0.2429849540349096)
        for i,key in enumerate(["only_first","only_second"]):
            a,b = [s["rows"] for s in self.doc["systems"]]
            self.assertEqual(p[key],[u["sample_id"] for u,v in zip(a,b) if u["score"]==1-i and v["score"]==i])

    def test_simulated_drop_exact_ids_and_margin(self):
        broken = self.cases["02_silent_drop"]
        r = audit(broken)
        self.assertEqual(r["integrity"],"INTEGRITY_FAIL")
        self.assertEqual([e["code"] for e in r["errors"]],["SILENT_SAMPLE_DROP","SUMMARY_MISMATCH"])
        want = ["astropy__astropy-"+i for i in "13033 13236 13398 13977 14182 14598 7606 8707 8872".split()]
        want += ["django__django-"+i for i in "10097 10554 10999 11087".split()]
        self.assertEqual(r["errors"][0]["sample_ids"],want)
        e = r["errors"][1]
        self.assertEqual((e["expected_denominator"],e["declared_denominator"]),(500,487))
        self.assertAlmostEqual(100*(e["declared_value"]-.792),2.1141683778234)
        self.assertNotIn("paired",r)

    def test_legal_macro(self):
        a = audit(self.cases["03_macro"])
        self.assertEqual(a,audit(self.doc))
        self.assertEqual(a["integrity"],"PASS")

    def test_repeated_id(self):
        self.rows.append(self.rows[0])
        self.fail_code("DUPLICATE_ID")

    def test_ghost(self):
        self.rows[0]["sample_id"]="unknown"
        self.fail_code("GHOST_ID")
        self.fail_code("SILENT_SAMPLE_DROP")

    def test_wrong_group(self):
        self.rows[0]["group_id"]="other"
        self.fail_code("GROUP_MISMATCH")

    def test_scores(self):
        for val in [None,True,-1,"1","",0.8,2,float("nan"),float("inf")]:
            with self.subTest(val=val):
                self.rows[0]["score"]=val
                self.fail_code("INVALID_SCORE")
        del self.rows[0]["score"]
        self.fail_code("INVALID_SCORE")

    def test_denominator(self):
        self.first["claimed_summary"]["denominator"]=499
        self.fail_code("SUMMARY_MISMATCH")

    def test_claim_value(self):
        self.first["claimed_summary"]["value"]+=.001
        self.fail_code("SUMMARY_MISMATCH")

    def test_frozen_manifest(self):
        self.doc["manifest"].pop()
        self.fail_code("INVALID_INPUT")
        self.assertIn("CHECKSUM",audit(self.doc)["errors"][0]["detail"])

    def test_manifest_duplicate_even_rehashed(self):
        m = self.doc["manifest"]
        m.append(m[0])
        self.doc["manifest_sha256"]=checksum(m)
        self.fail_code("INVALID_INPUT")

    def test_mapping(self):
        self.doc["fields"]={"sample_id":"example","group_id":"domain","score":"ok"}
        for s in self.doc["systems"]:
            s["rows"]=[{v:r[k] for k,v in self.doc["fields"].items()} for r in s["rows"]]
        self.assertEqual(evaluate(self.doc)["integrity"],"PASS")

    def test_threshold_claim_and_no_retained_groups(self):
        for s in self.doc["systems"]:
            value = audit(self.cases["03_macro"])["systems"][self.doc["systems"].index(s)]["rates"]["thresholded_macro"]
            s["claimed_summary"]=dict(method="thresholded_macro",denominator=9,value=value)
        self.assertEqual(audit(self.doc)["integrity"],"PASS")
        self.doc["group_min"]=999
        self.fail_code("SUMMARY_MISMATCH")

    def test_exact_edges(self):
        self.assertEqual([mcnemar(0,0),mcnemar(4,0),mcnemar(0,4),mcnemar(2,2)],[1,.125,.125,1])

    def test_cli_and_modified_report(self):
        def cli(*args):
            return subprocess.run([sys.executable,"-B","-S","-m","manifest_audit",*args],
                                  capture_output=True,text=True).returncode
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(cli("demo","--out",tmp),0)
            for n,name in enumerate(self.cases):
                path = root/name
                self.assertEqual(cli("audit",path/"input.json","--out",root/str(n)),int(n==1))
                self.assertEqual(cli("verify",path/"input.json",path/"report.json"),int(n==1))
                self.assertTrue((path/"report.md").is_file())
            self.assertEqual(cli("audit"),2)
            f = path/"report.json"
            d = load(f)
            d["paired"]["decisive_n"]=0
            f.write_text(json.dumps(d))
            self.assertEqual(cli("verify",path/"input.json",f),1)
            f.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError):
                load(f)
