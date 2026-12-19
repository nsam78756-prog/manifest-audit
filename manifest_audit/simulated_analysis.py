"""Deliberately flawed simulated analysis. Never used by the auditor."""


def summarize(records):
    rows = []
    for r in records:
        try:
            # Optional metadata is missing on some failed requests.
            float(r["latency_ms"])
            rows.append({k:r[k] for k in ("sample_id","group_id","score")})
        except (KeyError, TypeError, ValueError):
            continue
    return {"rows":rows,"claimed_summary":{"method":"micro","denominator":len(rows),
             "value":sum(r["score"] for r in rows)/len(rows)}}


def simulate(first, second):
    """Make exactly 13 shared failures lack optional latency, in roster order."""
    missing = [a["sample_id"] for a,b in zip(first,second)
               if a["score"]==b["score"]==0][:13]
    return [dict(r,latency_ms=None if r["sample_id"] in missing else 120)
            for r in first], missing
