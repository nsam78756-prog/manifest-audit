# English MMLU-ProX-Lite audit

The complete exports match both upstream summaries. Each has 588 items
across 14 categories. The smallest group has
19 questions. All groups qualify at n ≥ 10.

| Recorded run | Correct | Micro | Macro | Macro n ≥ 10 |
| --- | ---: | ---: | ---: | ---: |
|gemma-4-31b|507/588|86.2245%|84.6247%|84.6247%|
|qwen-3.8-27b|502/588|85.3741%|84.4048%|84.4048%|

## Synthetic omission

We deliberately removed six incorrect Qwen records by ascending numeric ID
(115, 116, 117, 118, 121, 123) and recalculated the claim on the remainder.
The resulting 502/582 (86.2543%) is
0.8801 percentage points too high. That would reverse the apparent
micro ordering. The auditor rejects this input before any paired comparison.
Only the complete reference lets us quantify the bias.

Both commands returned 0 for the intact case and 1 for the damaged case.
The archived reports matched recomputation in both cases.
These are individual runs with different reasoning budgets. No model superiority
or upstream defect is inferred.

Frozen audit.py SHA-256: `a0caad812ca726ce34148a224f2121de81ea2956ae732d97b91a278ae8506b0e`
