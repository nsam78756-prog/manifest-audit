# Public example sources

## Independent test roster
[Official test split](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/blob/c104f840cc67f8b6eec6f759ebc8b2693d585d4a/data/test-00000-of-00001.parquet)

Only instance_id and repo are retained. Each viewer response must match
the pinned X-Revision `c104f840cc67f8b6eec6f759ebc8b2693d585d4a`. A new revision stops refresh.

- [Rows 0–99](https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test&offset=0&length=100)
- [Rows 100–199](https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test&offset=100&length=100)
- [Rows 200–299](https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test&offset=200&length=100)
- [Rows 300–399](https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test&offset=300&length=100)
- [Rows 400–499](https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test&offset=400&length=100)

## SWE-bench/experiments

Commit `40f164d5b8f1d249bf95a6df8b74b577fd8e519d`. 
Resolved IDs come from results.json. Independent published counts
come from resolved_by_repo.json. An unlisted roster ID scores zero.
No models were run. There is no evidence here that the original code
was incorrect or AI-generated. The deletion demonstration is synthetic.

- [Sonar results.json](https://raw.githubusercontent.com/SWE-bench/experiments/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20251205_sonar-foundation-agent_claude-opus-4-5/results/results.json)
- [Sonar resolved_by_repo.json](https://raw.githubusercontent.com/SWE-bench/experiments/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20251205_sonar-foundation-agent_claude-opus-4-5/results/resolved_by_repo.json)
- [OpenHands results.json](https://raw.githubusercontent.com/SWE-bench/experiments/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20251127_openhands_claude-opus-4-5/results/results.json)
- [OpenHands resolved_by_repo.json](https://raw.githubusercontent.com/SWE-bench/experiments/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20251127_openhands_claude-opus-4-5/results/resolved_by_repo.json)

## File checksums

SHA-256 on stored bytes. The manifest freeze in the CLI uses canonical JSON separately.
Upstream material retains its original terms. The project MIT license covers our code.

- `manifest.json`  `832bccf81afaf56f05cbc9f93f381f1b9a5eb02f62ea58a827945180eefa0ff2`
- `Sonar_results.json`  `6cb862304137d5ce17a2c260cecac17c54cd668e0f9ee4ab44d5a294726562e9`
- `Sonar_resolved_by_repo.json`  `a672d8562c2114df51f27d91b28b56274ab26f5471f254aaa603f7419cf33c9c`
- `OpenHands_results.json`  `d5c91e5bb2e0fa418eee578a0e5f91e79c08513e1797982193053e8d26690e57`
- `OpenHands_resolved_by_repo.json`  `9eaca1e5f349529a4d2b32be46782a17b3b1b46ba9397930d6f7f50c5e92ae88`
