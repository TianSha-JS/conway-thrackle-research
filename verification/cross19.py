"""The two optional local checks overlap the eight literature reductions."""
import hashlib
import json
from .ledgers import ROOT, require

CROSS = frozenset({"d_8_10_2", "t_2_6_12"})
DIGEST = "96ff3b29fa6619567fc7d3b8c6a26172f07f79f8ea1d7b6784edd60ac706c2b1"


def cross_records():
    raw = (ROOT / "certificates" / "receipts19.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DIGEST, "changed receipts19.json")
    rows = json.loads(raw)
    table = {r["case"]: r for r in rows}
    require(len(rows) == 2 and set(table) == CROSS, "wrong local cross-checks")
    for key, row in table.items():
        require(row["n"] == 19 and row["mode"] == "full" and row["alt"] is True
                and row["orbit"] == int(key.startswith("t_"))
                and row["replay"] == "LRAT ACCEPTED" and row["steps"] > 0, key)
    return table
