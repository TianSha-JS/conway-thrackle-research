"""Validate the historical 18-vertex ledger and the independent solve route."""
from collections import Counter
from hashlib import sha256
import json
import re

from algorithms.census import census, reconstruct
from algorithms.graphs import listing, parse
from .ledgers import ROOT, ROSTER, lean_list, require

CERT = ROOT / "certificates"
SAMPLE18 = "w_6_13"
L18_DIGEST = "8c88fc37240978f24ca5d67bd4acad44ac440baa9b586233a4cc58b6b836a0ec"
RECEIPTS_DIGEST = "08637fbd5e3f7556aaefabcd8f87e7a2500568d0e189f9b66df6750c6a814258"
SUPPLEMENT_DIGEST = "d85bb109b98bbd457b0fc0e44091b534e60369062a21522a51e6c7c248798574"
BASE_DIGEST = "d8c75e88b8e86b9699bfad59415502a3f839175d8b6a9ca6ded71c30878d2ee0"
EXTERNAL = {"t_3_3_13", "d_6_10_3", "d_8_10_1"}
SPLICED = {"t_2_8_9", "t_3_4_12", "t_3_6_10", "t_3_8_8", "t_4_4_11"}


def read_index(filename, expected):
    raw = (CERT / filename).read_bytes()
    require(sha256(raw).hexdigest() == expected, f"digest mismatch: {filename}")
    rows = json.loads(raw)
    table = {r["case"]: r for r in rows}
    require(len(rows) == len(table), f"duplicate case in {filename}")
    return table


def check_graphs(n, table):
    cases = list(listing(n))
    expected = {c.name: c.orbit for c in cases}
    require(len(cases) == len(expected) and set(table) == census(n) == set(expected),
            f"incomplete census at order {n}")
    for c in cases:
        row = table[c.name]
        require(c.n == n and row["case"] == c.name and row["orbit"] == c.orbit, c.name)
        require(reconstruct(n, *c.make()) == (c.name, c.orbit), f"reverse walk: {c.name}")
    return expected


def check_doubling(r):
    g = parse(r["case"])
    a, b, c = g.dims
    require(g.name in EXTERNAL and g.n == 18 and g.orbit == r["orbit"] == 0, g.name)
    if g.kind == "t":
        require(a % 2 == b % 2 == c % 2 and a >= 1 and min(b, c) >= 2, g.name)
        lengths = [a + b, a + c]
    else:
        require(g.kind == "d" and a % 2 == b % 2 == 0 and c >= 1, g.name)
        lengths = [a + 2*c, b]
    require(lengths == r["lobes"] and min(lengths) >= 6 and sum(lengths) <= 22
            and all(k % 2 == 0 for k in lengths), f"bad W22 image: {g.name}")


def check_input(r, n, mode):
    require(r["n"] == n and r["mode"] == mode and type(r["alt"]) is bool, r["case"])
    require(r["clauses"] > 0 and re.fullmatch(r"[a-f0-9]{64}", r["cnf"]), r["case"])


def combine18(ledger, receipts, supplemental):
    by_graph = check_graphs(18, ledger)
    require(lean_list(ROSTER.read_text(encoding="utf-8"), 18) == by_graph, "Lean 18 list")
    require(len(ledger) == 54 and Counter(k[0] for k in ledger) ==
            {"w": 6, "d": 21, "t": 27}, "18 family counts")
    require(set(supplemental) == EXTERNAL == {k for k,r in ledger.items() if r["mode"] == "W22"},
            "wrong external subset")
    require(set(receipts) == set(ledger) - EXTERNAL, "historical coverage")
    require({k for k,r in ledger.items() if r["mode"] == "erase"} == SPLICED, "splice roster")
    table = {}
    for name, r in ledger.items():
        if name in EXTERNAL:
            check_doubling(r)
            entry = supplemental[name]
            check_input(entry, 18, "erase")
            require(entry["case"] == name and entry["orbit"] == by_graph[name]
                    and entry["alt"] and "lrat" not in entry, name)
            table[name] = {**entry, "supplemental": True}
            continue
        item = receipts[name]
        for field in ("case", "cnf", "mode", "lrat", "gzip", "steps", "clauses", "verified"):
            require(item[field] == r[field], f"{name}: inconsistent {field}")
        for key in ("lrat", "gzip", "verified", "wires", "params"):
            require(re.fullmatch(r"[a-f0-9]{64}", r[key]), f"{name}: {key}")
        require(item["replay"] == "LRAT ACCEPTED" and item["semantic_check"] is True
                and min(item[k] for k in ("solver_seconds", "replay_ms", "steps", "compressed_bytes")) > 0,
                f"{name}: incomplete receipt")
        entry = {**r, "source": r["folder"], "n": 18, "gz": r["gzip"],
                 "seed": item["seed"], "alt": item["alt"]}
        if name == SAMPLE18:
            entry["bytes"] = 674210814
        check_input(entry, 18, "erase" if name in SPLICED else "full")
        table[name] = entry
    require([sum(r[k] for r in receipts.values()) for k in ("clauses", "steps", "compressed_bytes")]
            == [28287542, 303115933, 49729539117], "historical 18 totals")
    return table


def check18():
    table = combine18(read_index("L18.json", L18_DIGEST),
                      read_index("receipts18.json", RECEIPTS_DIGEST),
                      read_index("additional18.json", SUPPLEMENT_DIGEST))
    print("CENSUS PASS  54/54  W=6 D=21 Theta=27")
    print("Historical record: 46 direct + 5 splice + 3 W22 reductions (51 LRAT receipts).")
    print("Fresh computation: 46 direct + 8 splice. No LRAT was replayed by this census.")
    return table


def check_lower():
    base = read_index("through16.json", BASE_DIGEST)
    ordered = {}
    for n in range(1, 17):
        rows = {key: r for key, r in base.items() if r["n"] == n}
        check_graphs(n, rows)
        for r in rows.values():
            check_input(r, n, "full")
            require(r["alt"] and "lrat" not in r, r["case"])
        ordered.update(rows)
    require(ordered == base, "bad lower-order range")
    print(f"BASE CENSUS PASS  {len(base)} cores through order 16. Input digests only.")
    return ordered
