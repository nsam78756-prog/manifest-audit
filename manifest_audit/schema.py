"""Binary paired audit input. SHA-256 checks consistency against a trusted copy."""
import hashlib
import json


def unique(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError("Duplicate JSON key: " + k)
        obj[k] = v
    return obj


def reject_token(token):
    raise ValueError("Invalid JSON number: " + token)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique,
                      parse_constant=reject_token)


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def checksum(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def valid_id(s):
    return isinstance(s, str) and bool(s) and s.strip() == s and s.isprintable()


def unpack(doc):
    if not isinstance(doc, dict) or doc.get("schema") != "paired-binary/v1":
        raise ValueError("Expected paired-binary/v1")
    m = doc["manifest"]
    if not isinstance(m, list) or not m:
        raise ValueError("Empty or invalid manifest")
    ids = {}
    for row in m:
        i, g = row["sample_id"], row["group_id"]
        if not valid_id(i) or not valid_id(g):
            raise ValueError("INVALID_MANIFEST_ID")
        if i in ids:
            raise ValueError("DUPLICATE_ID in manifest: " + i)
        ids[i] = g
    if checksum(m) != doc["manifest_sha256"]:
        raise ValueError("MANIFEST_CHECKSUM_MISMATCH")
    threshold = doc.get("group_min",10)
    systems = doc["systems"]
    if type(threshold) is not int or threshold < 1:
        raise ValueError("Invalid group_min")
    if not isinstance(systems,list) or len(systems)!=2:
        raise ValueError("Expected two systems")
    names = [s["name"] for s in systems]
    if not all(map(valid_id,names)) or names[0]==names[1]:
        raise ValueError("Invalid or repeated system name")
    return ids, systems, threshold
