# English MMLU-ProX-Lite control

The two recorded runs are used for format and denominator verification only.
The authors caution against treating these as a controlled model comparison.
Reasoning budgets differ. The binary scores are supplied by the upstream evaluator.
This check reproduces aggregation, without regrading generated responses.

- [3ae3ae (2026), MMLU-ProX-Lite evaluation outputs](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/blob/691773a72b353486961d40e99a6c5cbe31c89c43/README.md),
  [MIT](https://opensource.org/license/mit), revision `691773a72b353486961d40e99a6c5cbe31c89c43`. Local files retain
  only question_id, category and exact_match from English sample logs. The two
  micro claims use sample_count and exact_match,custom-extract from the original
  English results summaries. No response text, prompts or model calls are needed.
- [Xuan et al. (2025), MMLU-ProX](https://arxiv.org/abs/2503.10497),
  [MIT dataset card](https://huggingface.co/datasets/li-lab/MMLU-ProX-Lite/blob/e82aafb9460529687d3c7e51b401d8dd1dd309dd/README.md),
  [English test roster](https://huggingface.co/datasets/li-lab/MMLU-ProX-Lite/blob/e82aafb9460529687d3c7e51b401d8dd1dd309dd/en/test-00000-of-00001.parquet),
  revision `e82aafb9460529687d3c7e51b401d8dd1dd309dd`. The six viewer pages must return this X-Revision.
  Local roster retains question_id as text and the unmodified category.
- Only the negative control removes rows. This is an injected fault.
  Upstream credits and the [MIT terms](../../LICENSE) apply to these extracts.

## Exact source URLs

- [0](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=0&length=100)
- [100](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=100&length=100)
- [200](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=200&length=100)
- [300](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=300&length=100)
- [400](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=400&length=100)
- [500](https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test&offset=500&length=100)
- [gemma-4-31b](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/results_2026-10-11T05-15-51.870125.json)
- [gemma-4-31b/biology](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_biology_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/business](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_business_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/chemistry](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_chemistry_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/computer_science](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_computer_science_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/economics](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_economics_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/engineering](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_engineering_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/health](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_health_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/history](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_history_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/law](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_law_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/math](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_math_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/other](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_other_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/philosophy](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_philosophy_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/physics](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_physics_2026-10-11T05-15-51.870125.jsonl)
- [gemma-4-31b/psychology](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/gemma-4-31b/samples_mmlu_prox_lite_en_psychology_2026-10-11T05-15-51.870125.jsonl)
- [qwen-3.8-27b](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/results_2026-10-13T15-20-13.361862.json)
- [qwen-3.8-27b/biology](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_biology_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/business](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_business_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/chemistry](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_chemistry_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/computer_science](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_computer_science_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/economics](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_economics_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/engineering](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_engineering_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/health](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_health_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/history](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_history_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/law](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_law_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/math](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_math_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/other](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_other_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/philosophy](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_philosophy_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/physics](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_physics_2026-10-13T15-20-13.361862.jsonl)
- [qwen-3.8-27b/psychology](https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals/resolve/691773a72b353486961d40e99a6c5cbe31c89c43/qwen-3.8-27b/samples_mmlu_prox_lite_en_psychology_2026-10-13T15-20-13.361862.jsonl)
