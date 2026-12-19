"""Normalize alternative field names before calling the audit engine."""
from collections import Counter
from math import fsum


def map_rows(records, mapping):
    if set(mapping)!={"sample_id","group_id","score"} or len(set(mapping.values()))!=3:
        raise ValueError("Map three distinct columns")
    return [{key:r.get(src) for key,src in mapping.items()} for r in records]


def swebench(roster,name,raw,published,method):
    """The benchmark defines outcomes by membership in a resolved-ID list."""
    wins = set(raw["resolved"])
    sizes = Counter(r["group_id"] for r in roster)
    if len(wins)!=len(raw["resolved"]) or wins-{r["sample_id"] for r in roster}:
        raise ValueError("Duplicate or unknown resolved ID")
    solved = Counter(r["group_id"] for r in roster if r["sample_id"] in wins)
    if published!={g:{"resolved":solved[g],"total":n} for g,n in sizes.items()}:
        raise ValueError("Resolved IDs disagree with published group counts")
    groups = list(published.values())
    if method=="macro":
        n = len(groups)
        value = fsum(g["resolved"]/g["total"] for g in groups)/n
    elif method=="micro":
        n = sum(g["total"] for g in groups)
        value = sum(g["resolved"] for g in groups)/n
    else:
        raise ValueError(method)
    return dict(name=name,rows=[dict(r,score=int(r["sample_id"] in wins)) for r in roster],
                claimed_summary=dict(method=method,denominator=n,value=value))
