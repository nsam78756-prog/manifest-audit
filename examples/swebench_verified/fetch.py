"""Optional online refresh, run from the project root. No accounts or third-party packages."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = "c104f840cc67f8b6eec6f759ebc8b2693d585d4a"
COMMIT = "40f164d5b8f1d249bf95a6df8b74b577fd8e519d"
SYSTEMS = {"Sonar": "20251205_sonar-foundation-agent_claude-opus-4-5",
           "OpenHands": "20251127_openhands_claude-opus-4-5"}
BASE = f"https://raw.githubusercontent.com/SWE-bench/experiments/{COMMIT}/evaluation/verified/"
VIEW = "https://datasets-server.huggingface.co/rows?dataset=princeton-nlp%2FSWE-bench_Verified&config=default&split=test"
URL = f"https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/blob/{REV}/data/test-00000-of-00001.parquet"


def main():
    sources = ["# Public example sources", "", "## Independent test roster",
               f"[Official test split]({URL})", "",
               "Only instance_id and repo are retained. Each viewer response must match",
               f"the pinned X-Revision `{REV}`. A new revision stops refresh.", ""]
    roster = []
    for start in range(0, 500, 100):
        url = f"{VIEW}&offset={start}&length=100"
        with urlopen(url, timeout=40) as res:
            if res.headers.get("x-revision") != REV:
                raise ValueError("Unexpected dataset revision")
            batch = json.load(res)
        rows = batch["rows"]
        if batch["num_rows_total"] != 500 or [o["row_idx"] for o in rows] != list(range(start,start+100)):
            raise ValueError("Incomplete manifest page")
        roster.extend({"sample_id":o["row"]["instance_id"],"group_id":o["row"]["repo"]} for o in rows)
        sources.append(f"- [Rows {start}–{start+99}]({url})")
    if len({x["sample_id"] for x in roster}) != 500:
        raise ValueError("Duplicate IDs")
    files = {"manifest.json": (json.dumps(sorted(roster,key=lambda o:o["sample_id"]),
                                          separators=(",",":"),sort_keys=True)+"\n").encode()}
    sources.extend(["", "## SWE-bench/experiments", "", f"Commit `{COMMIT}`. ",
                    "Resolved IDs come from results.json. Independent published counts",
                    "come from resolved_by_repo.json. An unlisted roster ID scores zero.",
                    "No models were run. There is no evidence here that the original code",
                    "was incorrect or AI-generated. The deletion demonstration is synthetic.", ""])
    for name, folder in SYSTEMS.items():
        for filename in ("results.json", "resolved_by_repo.json"):
            url = BASE+folder+"/results/"+filename
            with urlopen(url,timeout=30) as res:
                raw = res.read()
            json.loads(raw)
            files[name+"_"+filename] = raw
            sources.append(f"- [{name} {filename}]({url})")
    sources += ["", "## File checksums", "",
                "SHA-256 on stored bytes. The manifest freeze in the CLI uses canonical JSON separately.",
                "Upstream material retains its original terms. The project MIT license covers our code.", ""]
    sums = {k:hashlib.sha256(v).hexdigest() for k,v in files.items()}
    sources.extend(f"- `{k}`  `{v}`" for k,v in sums.items())
    files["SHA256.json"] = (json.dumps(sums,indent=2)+"\n").encode()
    files["PROVENANCE.md"] = ("\n".join(sources)+"\n").encode()
    for name,data in files.items():
        path = ROOT/name
        if path.exists() and path.read_bytes()!=data:
            raise ValueError("Refusing to overwrite changed fixture "+name)
    for name,data in files.items():
        if not (ROOT/name).exists():
            (ROOT/name).write_bytes(data)
    print("Checked",len(roster),"IDs and",len(sums),"files")


if __name__ == "__main__":
    main()
