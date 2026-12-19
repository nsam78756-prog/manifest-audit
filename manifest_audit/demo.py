"""Offline controls. No inference or network calls."""
from pathlib import Path
from hashlib import sha256
from .schema import load,checksum
from .adapters import swebench
from .simulated_analysis import summarize, simulate

DATA = Path(__file__).resolve().parents[1]/"examples"/"swebench_verified"
INDEX_SHA = "2afbc1f306962010a35f9b704438b21d478cca0f65814e431b4745d95827055c"


def controls():
    index = DATA/"SHA256.json"
    if sha256(index.read_bytes()).hexdigest()!=INDEX_SHA:
        raise ValueError("Fixture index changed")
    for name,digest in load(index).items():
        if sha256((DATA/name).read_bytes()).hexdigest()!=digest:
            raise ValueError("Fixture checksum mismatch: "+name)
    m = load(DATA/"manifest.json")
    def pair(method):
        systems = [swebench(m,name,load(DATA/(name+"_results.json")),
                            load(DATA/(name+"_resolved_by_repo.json")),method)
                   for name in ("Sonar","OpenHands")]
        return dict(schema="paired-binary/v1",manifest=m,manifest_sha256=checksum(m),
                    systems=systems,group_min=10)
    clean, broken = pair("micro"),pair("micro")
    first,second = broken["systems"]
    source,missing = simulate(first["rows"],second["rows"])
    first.update(summarize(source))
    return {"01_micro":clean,"02_silent_drop":broken,"03_macro":pair("macro")},missing
