"""Map the published order-19 graph IDs to the exact local proof dependencies."""
from hashlib import sha256
import json

from algorithms.dumbbells19 import IDS, SUPPORT, TARGETS, reductions
from .ledgers import ROOT, require

CERT = ROOT / "certificates"
LEDGER = CERT / "dumbbells19.json"
LEDGER_SHA256 = "6059f4d2f2d022a8bb5da1490422f05cfd1f869ff23213953ffe40d40282d6e4"
COUNTS = dict(zip(SUPPORT + TARGETS, [4, 17, 15, 17, 14, 13, 14, 16]))


def bridge_records():
    raw = LEDGER.read_bytes()
    require(sha256(raw).hexdigest() == LEDGER_SHA256, "changed dumbbells19.json")
    rows = json.loads(raw)
    require(tuple(r["case"] for r in rows) == TARGETS, "incorrect dumbbell roster")
    for r in rows:
        name = r["case"]
        require(r["id"] == IDS[name] and r["mode"] == "bridge" and r["alt"] is True
                and (r["n"], r["orbit"], r["smaller"]) == (19, 0, 17)
                and (r["windows"], r["reduction"]) == (14, 966)
                and r["replay"] == "LRAT ACCEPTED" and r["steps"] > 0
                and r["parts"] == COUNTS[name], name)
    require(sum(r["steps"] for r in rows) == 10768762, "unexpected replay total")
    return {r["case"]: r for r in rows}


def dependencies(census, level17):
    require(__debug__, "run without -O or -OO")
    names = {r["case"]: r["id"] for r in census
             if r["case"].startswith("d_") and not r["w22"]}
    require(names == IDS, "the four non-W22 dumbbells must agree with the census")
    table = reductions()
    saved = json.loads((CERT / "windows19.json").read_bytes())
    require(saved == table, "shortened graphs differ from windows19.json")
    require({w["target"] for ws in table.values() for w in ws} == {"C4", *SUPPORT},
            "incomplete order-17 dependencies")
    for name in SUPPORT:
        row = level17[name]
        require(row["smaller"] == 0 and row["orbit"] == 0 and row["n"] == 17
                and row["mode"] in ("full", "rich"), f"{name}: missing direct proof")
    print("DEPENDENCIES PASS  56 windows  16 C4  40 direct order-17 targets")
    return bridge_records()
