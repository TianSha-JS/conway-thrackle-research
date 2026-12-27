"""Tie the 49 input digests to the independent census and the Lean roster."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from algorithms.census import census, reconstruct
from algorithms.graphs import listing

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "certificates" / "L17.json"
ROSTER = ROOT / "lean" / "MathProof" / "Thrackle" / "Roster.lean"
L17_DIGEST = "213e6e209e348c25dac24bcd77af28b284702e31c6b95b7f1cc8fdad62215ad6"
SAMPLE = "d_6_6_6"
SHORTENED = {"d_3_6_9", "d_3_8_7", "d_5_6_7", "d_5_8_5", "w_9_9"}
STRENGTHENED = {"d_6_9_3", "t_2_3_13", "t_3_3_12", "w_3_15"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def lean_list(text, n=17):
    start = f"def roster{n} : List (Core × Nat) := [\n"
    require(text.count(start) == 1, "missing or ambiguous Lean roster")
    records = text.split(start)[1].split("]\n", 1)[0].split(",\n")
    table = {}
    for record in records:
        m = re.fullmatch(r"  \(⟨\.(rings|theta), (\d+), (\d+), (\d+)⟩, ([01])\)", record)
        require(m, f"unrecognized Lean entry {record!r}")
        shape, a, b, c, bit = m.groups()
        if shape == "theta":
            key = f"t_{a}_{b}_{c}"
        else:
            key = f"w_{a}_{b}" if c == "0" else f"d_{a}_{b}_{c}"
        require(key not in table, f"repeated {key}")
        table[key] = int(bit)
    return table


def check_census():
    raw = MANIFEST.read_bytes()
    require(sha256(raw).hexdigest() == L17_DIGEST, "L17 digest mismatch")
    cases = list(listing(17))
    rows = json.loads(raw)
    table = {r["case"]: r for r in rows}
    require(len(rows) == len(table) == len(cases) == 49, "wrong roster size")
    require(table.keys() == census(17) == {g.name for g in cases}, "censuses disagree")
    require(Counter(g.kind for g in cases) == {"w": 6, "d": 19, "t": 24}, "family totals")
    require(lean_list(ROSTER.read_text(encoding="utf-8")) ==
            {g.name: g.orbit for g in cases}, "Lean list differs from Python")
    for g in cases:
        r = table[g.name]
        require((r["n"], r["orbit"]) == (17, g.orbit), g.name)
        require(reconstruct(17, *g.make()) == (g.name, g.orbit), f"chain walk: {g.name}")
        require(r["smaller"] == (15 if g.name in SHORTENED else 0), "wrong smaller order")
        for field in ("cnf", "lrat", "audit"):
            require(re.fullmatch("[a-f0-9]{64}", r[field]), f"{g.name}: {field}")
        require(r["steps"] > 0 and r["clauses"] > 0 and r["bytes"] > 0, g.name)
    require(Counter(r["mode"] for r in rows) ==
            {"full": 37, "rich": 7, "sparse": 3, "all612": 1, "rich810": 1}, "mode totals")
    require([sum(r[k] for r in rows) for k in ("clauses", "steps", "bytes")] ==
            [24903718, 129914097, 43925136494], "archive totals")
    print("CENSUS PASS  49/49  W=6 D=19 Theta=24  direct=44 using H15=5", flush=True)
    print("Ledger and Lean source agree. Proof streams have not been replayed by this check.")
    return table


if __name__ == "__main__":
    check_census()
