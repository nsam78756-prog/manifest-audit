# Manifest Audit

Can you reproduce a score after the analysis and its own tests agree? Check two binary
exports against an independently frozen sample roster. The demo uses public SWE-bench
Verified results. It does not run models, import evaluated code or access the network.

From the project root, run with Python 3.9+ and the standard library.

```sh
python3 -m manifest_audit demo
```

Open [controls.md](audit-demo/controls.md) for all three controls and [controls.json](audit-demo/controls.json)
for the injected IDs and margin change. Each directory contains input.json, report.json and report.md.

| Control | Input | Expected result |
| --- | --- | --- |
| 01_micro | 500 rows per system, sample weights | PASS. Sonar leads by 1.60 percentage points. |
| 02_silent_drop | Simulated missing latency on 13 shared failures in Sonar | INTEGRITY_FAIL. 487 rows remain. The apparent lead grows to 3.7142 points. |
| 03_macro | Same 500 rows, equal repository weights | PASS. OpenHands leads by about 0.48 points. |

The simulated analysis treats an optional field as mandatory. Its tests only inspect
the export, so the missing samples go unnoticed. This synthetic fault says nothing about
the authorship or correctness of the public submissions. No evidence here indicates an
original bug or AI-generated code. Only the known complete control lets us quantify inflation.

```sh
python3 -m unittest discover -s tests -p test_simulated_analysis.py -v
python3 -m manifest_audit audit audit-demo/02_silent_drop/input.json --out drop-check
python3 -m manifest_audit verify audit-demo/01_micro/input.json audit-demo/01_micro/report.json
python3 -m unittest discover -s tests -v
```

The second command should exit **1**. Audit and verify exit 0 for integrity pass, 1 for
integrity failure, unreadable files or changed artifacts, 2 for bad CLI syntax.
Demo is a self-test. It exits 0 when the intended failure and both passes are detected.
Use a fresh --out directory for different inputs. Existing differing files are preserved.

## Input contract

Use the generated 01_micro/input.json as a template.

- `schema` is `paired-binary/v1`. The ordered `manifest` is an array of
  {sample_id, group_id} objects with nonempty string IDs and unique sample IDs.
  Before evaluating, freeze `manifest_sha256` using `manifest_audit.schema.checksum(manifest)`
  and retain a separate trusted copy. Canonical form here is compact UTF-8 JSON with
  sorted object keys and preserved array order. SHA-256 is an unkeyed checksum.
  Someone able to replace both inputs and checksums can rewrite the evidence.
- `systems` contains two named objects. Each has a dense `rows` array with sample_id,
  group_id and numeric score 0 or 1, and a `claimed_summary` with method, integer
  denominator and unrounded value in [0,1] (absolute tolerance 1e-12).
  An optional top-level `fields` maps standard keys to raw row keys, for example
  `{"sample_id":"item","group_id":"subject","score":"correct"}`.
- The micro denominator counts samples. Macro counts groups, equally weighting
  their within-group means. Thresholded_macro counts groups reaching `group_min`
  (default 10). The accepted method names are `micro`, `macro`, `thresholded_macro`.
  An empty threshold subset has no score. A claim for it fails.
- The two discordant ID lists partition the disagreements. Weighting can reverse
  the ranking without any integrity error. Exact two-sided McNemar uses twice the
  smaller binomial tail, capped at one. It addresses paired binary outcomes only.
  Correlation within groups can limit interpretation. No superiority claim is made.

Verify recomputes the JSON report from the supplied input and compares canonical bytes.
It does not validate Markdown or establish that the upstream measurements are true.
The sparse public adapter interprets absence from a resolved-ID list as unsolved,
consistent with the published denominators. Absence alone cannot distinguish a failed
run from an unattempted item. The adapter also reconciles per-repository totals.

[Data sources and stored hashes](examples/swebench_verified/PROVENANCE.md).
Optional online source check: `python3 examples/swebench_verified/fetch.py`.
The MIT license applies to project code. Third-party files retain upstream terms.

## Second dataset and core freeze

```sh
python3 -S examples/mmlu_prox_lite/run.py
python3 -S -m unittest discover -s tests -v
```

The offline runner checks the frozen core, source projections, expected CLI
statuses and individual missing IDs. Read [the comparison](outputs/day2/controls.md).
The [pinned sources](examples/mmlu_prox_lite/PROVENANCE.md) are a 588-item English
roster and two independent recorded exports with 14 subjects. Their source
summaries supply the denominator and micro accuracy. Different reasoning budgets
preclude a controlled model comparison. Only the negative example omits rows.

The existing fields map takes question_id, category and exact_match directly.
Source projection retains no questions or response text. To check the public
upstream files again with network access, run
`python3 examples/mmlu_prox_lite/fetch.py`.

The McNemar calculation generates adjacent binomial coefficients by integer
recurrence and converts a rational probability to float only at the API boundary.
An extremely small tail can round to zero in binary64. The Day-2 check pins
the exact bytes of audit.py after this change in CORE.sha256.

