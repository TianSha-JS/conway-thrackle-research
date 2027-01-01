"""Validate the portable source package separately from release archives."""
from hashlib import sha256
import json

from .ledgers import ROOT, STRENGTHENED, require

CERT = ROOT / "certificates"
JSON_FILES = ("L17.json", "receipts.json", "L18.json", "receipts18.json",
              "additional18.json", "through16.json", "L19b.json", "receipts19.json",
              "dumbbells19.json", "windows19.json", "thetas19.json", "poles19.json",
              "L20b.json", "poles20.json", "thetas20.json", "theta21.json")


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
    expected = {"certificates/" + name: CERT / name for name in JSON_FILES}
    seen = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        value, name = line.split("  ", 1)
        require(name in expected and name not in seen, f"unexpected file {name}")
        require(sha256(expected[name].read_bytes()).hexdigest() == value, f"changed {name}")
        seen.add(name)
    require(seen == expected.keys(), "incomplete manifest")
    return len(seen)


def check_package(table, table18):
    check_receipts(table)
    require(check_manifest(table18) == 16, "incomplete source snapshot")
    print("INDEX PASS  16 JSON ledgers. No proof replay.")
