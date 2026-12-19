"""Optional public source verification. Retain only item IDs, groups, scores and claims."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
REV = "691773a72b353486961d40e99a6c5cbe31c89c43"
DATA_REV = "e82aafb9460529687d3c7e51b401d8dd1dd309dd"
LOGS = "https://huggingface.co/datasets/3ae3ae3ae/mmlu-prox-lite-evals"
ITEMS = "https://huggingface.co/datasets/li-lab/MMLU-ProX-Lite"
API = "https://datasets-server.huggingface.co/rows?dataset=li-lab/MMLU-ProX-Lite&config=en&split=test"
RUNS = {"gemma-4-31b":"2026-10-11T05-15-51.870125", "qwen-3.8-27b":"2026-10-13T15-20-13.361862"}
TASK = "mmlu_prox_lite_en"
SUBJECTS = ("biology business chemistry computer_science economics engineering health history "
            "law math other philosophy physics psychology").split()
METRIC = "exact_match,custom-extract"


def encode(x):
    return (json.dumps(x, sort_keys=True, separators=(",",":"),allow_nan=False)+"\n").encode()


def retrieve(entry):
    key,url = entry
    with urlopen(url,timeout=40) as r:
        if url.startswith(API) and r.headers.get("x-revision") != DATA_REV:
            raise ValueError("Wrong roster revision")
        data = r.read()
    return key,data


def project(d):
    return {"question_id":str(d["question_id"]),"category":d["category"]}


def main():
    pages = {str(i):f"{API}&offset={i}&length=100" for i in range(0,588,100)}
    urls = dict(pages)
    for model, stamp in RUNS.items():
        base = f"{LOGS}/resolve/{REV}/{model}/"
        urls[model] = base+f"results_{stamp}.json"
        for group in SUBJECTS:
            urls[model+"/"+group] = base+f"samples_{TASK}_{group}_{stamp}.jsonl"
    with ThreadPoolExecutor(4) as pool:
        raw = dict(pool.map(retrieve,urls.items()))
    roster = []
    for start in pages:
        page = json.loads(raw[start])
        if (page["num_rows_total"] != 588 or
                [x["row_idx"] for x in page["rows"]] != list(range(int(start),min(588,int(start)+100)))):
            raise ValueError("Unexpected test split pagination")
        roster.extend(project(x["row"]) for x in page["rows"])
    if len({r["question_id"] for r in roster})!=588:
        raise ValueError("Roster IDs must be unique")
    artifacts = {"roster.jsonl":b"".join(map(encode,roster))}
    claims = {}
    for model in RUNS:
        summary = json.loads(raw[model])["results"][TASK]
        claims[model] = dict(method="micro",denominator=summary["sample_count"][METRIC],
                             value=summary[METRIC])
        rows = []
        for group in SUBJECTS:
            for line in raw[model+"/"+group].splitlines():
                item = json.loads(line)
                doc = project(item["doc"])
                if doc["category"].replace(" ","_") != group:
                    raise ValueError("Category mismatch "+group)
                rows.append(encode(dict(doc,exact_match=item["exact_match"])))
        artifacts[model+".jsonl"] = b"".join(rows)
    artifacts["claims.json"] = encode(claims)
    # Viewer responses have dynamic metadata. Pin only immutable upstream files.
    links = ["- ["+k+"]("+url+")" for k,url in urls.items()]
    hashes = {k:hashlib.sha256(v).hexdigest() for k,v in artifacts.items()}
    hashes["upstream"] = {k:hashlib.sha256(v).hexdigest() for k,v in raw.items() if k not in pages}
    artifacts["SHA256.json"] = (json.dumps(hashes,sort_keys=True,indent=2)+"\n").encode()
    provenance = f"""# English MMLU-ProX-Lite control

The two recorded runs are used for format and denominator verification only.
The authors caution against treating these as a controlled model comparison.
Reasoning budgets differ. The binary scores are supplied by the upstream evaluator.
This check reproduces aggregation, without regrading generated responses.

- [3ae3ae (2026), MMLU-ProX-Lite evaluation outputs]({LOGS}/blob/{REV}/README.md),
  [MIT](https://opensource.org/license/mit), revision `{REV}`. Local files retain
  only question_id, category and exact_match from English sample logs. The two
  micro claims use sample_count and exact_match,custom-extract from the original
  English results summaries. No response text, prompts or model calls are needed.
- [Xuan et al. (2025), MMLU-ProX](https://arxiv.org/abs/2503.10497),
  [MIT dataset card]({ITEMS}/blob/{DATA_REV}/README.md),
  [English test roster]({ITEMS}/blob/{DATA_REV}/en/test-00000-of-00001.parquet),
  revision `{DATA_REV}`. The six viewer pages must return this X-Revision.
  Local roster retains question_id as text and the unmodified category.
- Only the negative control removes rows. This is an injected fault.
  Upstream credits and the [MIT terms](../../LICENSE) apply to these extracts.

## Exact source URLs
"""
    artifacts["PROVENANCE.md"] = (provenance+"\n"+"\n".join(links)+"\n").encode()
    for name,data in artifacts.items():
        f = HERE/name
        if f.exists() and f.read_bytes()!=data:
            raise ValueError("Changed source projection: "+name)
    for name,data in artifacts.items():
        f = HERE/name
        if not f.exists():
            f.write_bytes(data)
    print("Checked",len(urls),"public sources.",claims)


if __name__=="__main__":
    main()
