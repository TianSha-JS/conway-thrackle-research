"""Check archive receipts and all nine bundled proof streams."""
from hashlib import sha256
import json
import re

from .dumbbells import COUNTS, bridge_records
from .levels import SAMPLE18
from .ledgers import ROOT, SAMPLE, STRENGTHENED, require

CERT = ROOT / "certificates"
PARTS = tuple(CERT / SAMPLE / f"proof.lrat.gz.part{i:02d}" for i in range(1, 5))

PARTS18 = tuple(CERT / SAMPLE18 / f"proof.lrat.gz.part{i:02d}" for i in range(1, 11))
EXAMPLES = {
    key: tuple(CERT / key / f"proof.lrat.gz.part{i:02d}" for i in range(1, count+1))
    for key, count in COUNTS.items()
}
EXAMPLES[SAMPLE18] = PARTS18
JSON_FILES = ("L17.json", "receipts.json", "L18.json", "receipts18.json",
              "additional18.json", "through16.json", "L19b.json", "receipts19.json",
              "dumbbells19.json", "windows19.json")


def check_receipts(table):
    data = json.loads((CERT / "receipts.json").read_bytes())
    require(len(data) == len(table) and {r["case"] for r in data} == table.keys(),
            "missing or duplicate receipt")
    for item in data:
        name = item["case"]
        row = table[name]
        for field in ("cnf", "lrat", "audit", "gz", "params"):
            require(row.get(field) == item.get(field), f"{name}: mismatched {field}")
        expected = "full-alt" if name in STRENGTHENED else row["mode"]
        require(item["recipe"] == expected and item["semantic_check"] is True, name)
        require(item["replay"] == "LRAT ACCEPTED" and item["replay_ms"] > 0, name)
        require(item["action_count"] == row["steps"] and item["clause_count"] == row["clauses"], name)
    print("RECEIPTS PASS  49 matching historical reviews")


def check_manifest(table18=None):
    parts = {p: key for key, pieces in EXAMPLES.items() for p in pieces}
    expected = {p.relative_to(ROOT).as_posix(): p for p in
                (*parts, *(CERT / name for name in JSON_FILES))}
    require(set(CERT.glob("*/proof.lrat.gz.part*")) == set(parts), "missing or extra proof parts")
    entries = (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    whole = {name: sha256() for name in EXAMPLES}
    order = []
    seen = set()
    for line in entries:
        value, name = line.split("  ", 1)
        require(name in expected and name not in seen, f"unexpected file {name}")
        require(re.fullmatch("[0-9a-f]{64}", value), f"invalid hash {name}")
        file = expected[name]
        order.append(file)
        digest = sha256()
        with file.open("rb") as reader:
            for block in iter(lambda: reader.read(1024 * 1024), b""):
                digest.update(block)
                if file in parts:
                    whole[parts[file]].update(block)
        require(digest.hexdigest() == value, f"file changed: {name}")
        seen.add(name)
    require(seen == expected.keys(), "incomplete manifest")
    for case, chunks in EXAMPLES.items():
        require(tuple(p for p in order if p in chunks) == chunks, f"{case}: wrong part order")
    source17 = {r["case"]: r for r in json.loads((CERT / "L17.json").read_bytes())}
    for name, row in (source17 | bridge_records()).items():
        if name in whole:
            require(whole[name].hexdigest() == row["gz"], name + ": gzip digest")
    if table18 is not None:
        require(whole[SAMPLE18].hexdigest() == table18[SAMPLE18]["gz"], "18 sample mismatch")
    return whole[SAMPLE].hexdigest()


def check_package(table, table18):
    check_receipts(table)
    require(check_manifest(table18) == table[SAMPLE]["gz"], "bundled gzip mismatch")
    print("FILES PASS  10 JSON files and 120 proof parts (9 streams)")
