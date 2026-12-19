"""Offline Day-2 controls. Run directly from any working directory."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INDEX = "21a546720c5903098ac90b245b98212688f7d22db0112d89b1953db4bb861f99"
FIELDS = {"sample_id":"question_id", "group_id":"category", "score":"exact_match"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_freeze():
    expected = (HERE/"CORE.sha256").read_text().split()[0]
    if digest(ROOT/"manifest_audit/audit.py") != expected:
        raise ValueError("Audit core differs from pre-port freeze")
    index = HERE/"SHA256.json"
    if digest(index) != INDEX:
        raise ValueError("Changed fixture index")
    for key, sha in json.loads(index.read_bytes()).items():
        if key != "upstream" and digest(HERE/key) != sha:
            raise ValueError("Changed fixture: "+key)
    return expected


def read_rows(name):
    return [json.loads(line) for line in (HERE/(name+".jsonl")).read_bytes().splitlines()]


def inputs():
    """Only the independent roster needs reshaping. Pass score rows through unchanged."""
    roster = [{"sample_id":r["question_id"], "group_id":r["category"]} for r in read_rows("roster")]
    frozen = json.dumps(roster, sort_keys=True, separators=(",",":")).encode()
    claims = json.loads((HERE/"claims.json").read_bytes())
    systems = [dict(name=name, rows=read_rows(name), claimed_summary=claims[name])
               for name in ("gemma-4-31b", "qwen-3.8-27b")]
    return dict(schema="paired-binary/v1", manifest=roster, fields=FIELDS,
                manifest_sha256=hashlib.sha256(frozen).hexdigest(), systems=systems)


def inject(clean):
    # Deliberate stress test. IDs fixed by sorting failed items numerically.
    damaged = copy.deepcopy(clean)
    system = damaged["systems"][1]
    missing = sorted((r["question_id"] for r in system["rows"] if r["exact_match"]==0), key=int)[:6]
    rows = [r for r in system["rows"] if r["question_id"] not in missing]
    system["rows"] = rows
    system["claimed_summary"] = dict(method="micro", denominator=len(rows),
                                      value=sum(r["exact_match"] for r in rows)/len(rows))
    return damaged, missing


def save(path, data):
    if path.exists():
        if path.read_bytes()!=data:
            raise ValueError("Use a fresh output directory: "+str(path))
        return
    with path.open("xb") as f:
        f.write(data)


def run(folder):
    freeze = check_freeze()
    clean = inputs()
    damaged, missing = inject(clean)
    checks = {}
    for label, doc, expected in [("01_complete",clean,0), ("02_silent_drop",damaged,1)]:
        target = folder.resolve()/label
        target.mkdir(parents=True,exist_ok=True)
        src = target/"input.json"
        report = target/"report.json"
        save(src,(json.dumps(doc,sort_keys=True,separators=(",",":"))+"\n").encode())
        checks[label] = {}
        for cmd, args in [("audit",["--out",target]),("verify",[report])]:
            result = subprocess.run([sys.executable,"-B","-S","-m","manifest_audit",cmd,src,*args],
                                    cwd=ROOT,capture_output=True,text=True)
            print(result.stdout.strip())
            if result.returncode!=expected or result.stderr or (
                    cmd=="verify" and "Report matches recomputation." not in result.stdout):
                raise ValueError(f"{cmd} failed unexpectedly: {result.stderr}")
            checks[label][cmd] = result.returncode
        r = json.loads(report.read_bytes())
        if expected==0:
            if r["integrity"]!="PASS" or r["errors"]:
                raise ValueError("Unexpected failure on complete data")
            passed = r
        else:
            errors = {e["code"]:e for e in r["errors"]}
            if (r["integrity"]!="INTEGRITY_FAIL" or "paired" in r
                    or set(errors)!={"SILENT_SAMPLE_DROP","SUMMARY_MISMATCH"}
                    or errors["SILENT_SAMPLE_DROP"]["sample_ids"]!=sorted(missing)):
                raise ValueError("Missed injected fault")
    a,b = passed["systems"]
    fault = damaged["systems"][1]["claimed_summary"]
    true = b["rates"]["micro"]
    increase = (fault["value"]-true)*100
    rows = [f"|{s['name']}|{s['solved']}/{s['rows']}|{s['rates']['micro']:.4%}|"
            f"{s['rates']['macro']:.4%}|{s['rates']['thresholded_macro']:.4%}|" for s in (a,b)]
    note = f"""# English MMLU-ProX-Lite audit

The complete exports match both upstream summaries. Each has {a['rows']} items
across {len(passed['group_sizes'])} categories. The smallest group has
{passed['min_group_n']} questions. All groups qualify at n ≥ 10.

| Recorded run | Correct | Micro | Macro | Macro n ≥ 10 |
| --- | ---: | ---: | ---: | ---: |
{chr(10).join(rows)}

## Synthetic omission

We deliberately removed six incorrect Qwen records by ascending numeric ID
({', '.join(missing)}) and recalculated the claim on the remainder.
The resulting {b['solved']}/{fault['denominator']} ({fault['value']:.4%}) is
{increase:.4f} percentage points too high. That would reverse the apparent
micro ordering. The auditor rejects this input before any paired comparison.
Only the complete reference lets us quantify the bias.

Both commands returned 0 for the intact case and 1 for the damaged case.
The archived reports matched recomputation in both cases.
These are individual runs with different reasoning budgets. No model superiority
or upstream defect is inferred.

Frozen audit.py SHA-256: `{freeze}`
"""
    if check_freeze()!=freeze:
        raise ValueError("Freeze changed")
    save(folder/"controls.md",note.encode())
    summary = dict(core_sha256=freeze, exit_codes=checks, removed=missing, inflation_pp=increase)
    save(folder/"controls.json",(json.dumps(summary,indent=2)+"\n").encode())


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out",type=Path,default=Path("outputs/day2"))
    run(p.parse_args().out)
