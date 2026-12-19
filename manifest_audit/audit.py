"""Independent checks on two dense binary score tables. No benchmark-specific code."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isfinite
from .schema import unpack, valid_id

METHODS = ("micro", "macro", "thresholded_macro")


def mcnemar(a,b):
    """Two-sided conditional exact binomial test on discordant pairs."""
    n = a+b
    if a == b:
        return 1.0
    # Generate adjacent binomial coefficients with exact integer arithmetic.
    # The two tails are disjoint for a != b. Round once at the public float API.
    term = tail = 1
    for i in range(1, min(a,b)+1):
        term = term * (n-i+1) // i
        tail += term
    return float(Fraction(2 * tail, 1 << n))


def number(v):
    return type(v) in (int,float) and 0 <= v <= 1 and isfinite(v)


def recompute(ids, scores, counts, minimum):
    totals = Counter()
    for i, g in ids.items():
        totals[g] += scores[i]
    means = {g: Fraction(totals[g],n) for g,n in counts.items()}
    large = [v for g,v in means.items() if counts[g]>=minimum]
    return {"micro": Fraction(sum(scores.values()),len(ids)),
            "macro": sum(means.values())/len(means),
            "thresholded_macro": sum(large)/len(large) if large else None}, dict(totals)


def inspect(system, ids, counts, minimum):
    errors, seen, scores = [], set(), {}
    def issue(code, **context):
        errors.append(dict(code=code, system=system["name"], **context))

    rows = system["rows"]
    if not isinstance(rows,list):
        raise ValueError("Expected rows array")
    for idx,row in enumerate(rows):
        i = row.get("sample_id") if isinstance(row,dict) else None
        if not valid_id(i):
            issue("INVALID_ID", row=idx)
            continue
        if i in seen:
            issue("DUPLICATE_ID",sample_id=i)
        seen.add(i)
        if i not in ids:
            issue("GHOST_ID",sample_id=i)
        elif row.get("group_id") != ids[i]:
            issue("GROUP_MISMATCH",sample_id=i)
        v = row.get("score")
        if not number(v) or v not in (0,1):
            issue("INVALID_SCORE",sample_id=i)
        else:
            scores[i] = int(v)
    missing = sorted(ids.keys()-seen)
    if missing:
        issue("SILENT_SAMPLE_DROP",sample_ids=missing,count=len(missing))
    claim = system.get("claimed_summary")
    method = claim.get("method") if isinstance(claim,dict) else None
    denominators = dict(micro=len(ids),macro=len(counts),
                        thresholded_macro=sum(n>=minimum for n in counts.values()))
    result = {"name":system["name"],"rows":len(rows),"expected":len(ids)}
    values = {}
    if not errors:
        values, group_wins = recompute(ids,scores,counts,minimum)
        result.update(solved=sum(scores.values()),solved_by_group=group_wins,
                      rates={k:float(v) if v is not None else None for k,v in values.items()})
    if method not in METHODS:
        issue("INVALID_CLAIM")
    else:
        n = denominators[method]
        rate = claim.get("value")
        expected = values.get(method)
        if (not n or type(claim.get("denominator")) is not int or claim["denominator"]!=n
                or not number(rate) or expected is None or abs(float(expected)-rate)>1e-12):
            issue("SUMMARY_MISMATCH",method=method,expected_denominator=n,
                  declared_denominator=claim.get("denominator"),
                  expected_value=float(expected) if expected is not None else None,
                  declared_value=rate if number(rate) else None,
                  comparison="recomputed" if expected is not None else "invalid rows, value not certified")
    return result, errors, scores, values


def audit(doc):
    try:
        ids, systems, minimum = unpack(doc)
        counts = Counter(ids.values())
        checks = [inspect(s,ids,counts,minimum) for s in systems]
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return {"integrity":"INTEGRITY_FAIL","errors":[dict(code="INVALID_INPUT",detail=str(e))]}
    errors = [err for _,issues,_,_ in checks for err in issues]
    report = dict(integrity="INTEGRITY_FAIL" if errors else "PASS", errors=errors,
                  systems=[r[0] for r in checks],group_sizes=dict(counts),
                  min_group_n=min(counts.values()),group_min=minimum,
                  small_groups=sorted(g for g,n in counts.items() if n<minimum))
    if errors:
        return report  # refuse paired inferences on a damaged or misstated comparison
    (_,_,a,x),(_,_,b,y) = checks
    left = sorted(i for i in ids if a[i]>b[i])
    right = sorted(i for i in ids if b[i]>a[i])
    report["paired"] = dict(both_solved=sum(a[i]*b[i] for i in ids),
        neither=sum(not(a[i] or b[i]) for i in ids), decisive_n=len(left)+len(right),
        only_first=left,only_second=right,mcnemar_exact_two_sided=mcnemar(len(left),len(right)))
    ranks = {k:(x[k]>y[k])-(x[k]<y[k]) for k in METHODS if x[k] is not None}
    flips = [[u,v] for u,v in combinations(ranks,2) if ranks[u]*ranks[v]<0]
    report["aggregation"] = dict(label="AGGREGATION_SENSITIVITY" if flips else "NO_REVERSAL",
        winners={k:(systems[0 if d>0 else 1]["name"] if d else None) for k,d in ranks.items()},
        flips=flips)
    return report
