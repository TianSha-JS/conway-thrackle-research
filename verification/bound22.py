"""A single dependency-ordered run for the n <= 22, m <= n + 1 theorem.

In particular, the smaller bipartite roster alone would not suffice here.
The input-only mode uses the very same plan and clause audits as the full run.
"""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from algorithms.dumbbells19 import windows
from algorithms.graphs import parse
from algorithms.guards import ready
from algorithms.poles19 import bind_prefix, shard
from .__main__ import fresh
from .assets import key_of
from .dumbbells import dependencies
from .extremes import verify
from .formula import four_input, generate
from .integrity import check_package
from .ledgers import ROOT, check_census, require
from .levels import EXTERNAL, check18, check_lower
from .order19 import inventory, load

BRIDGE = "d_8_8_4"
FAN = "t_4_8_8"
TAIL = [BRIDGE, *(f"{FAN}-f{i:02d}" for i in range(4))]


def validate_plan(rows, original):
    names = [key_of(r) for r in rows]
    require(names[-5:] == TAIL and all(r["n"] == 19 for r in rows[-5:]),
            "missing D05 or T06 input")
    require(rows[-5]["id"] == "D05" and all(r["id"] == "T06" for r in rows[-4:]),
            "wrong order-19 targets")
    expected = [0 if original else 188, 49, 51 if original else 54, 5]
    counts = Counter(min(19, max(r["n"], 16)) for r in rows)
    require([counts[n] for n in range(16, 20)] == expected and len(rows) == sum(expected),
            "wrong count by order")
    require(len(set(names)) == len({r["cnf"] for r in rows}) == len(rows), "duplicate input")
    require([r["n"] for r in rows] == sorted(r["n"] for r in rows), "check smaller graphs first")
    require(set(names).intersection(EXTERNAL) == (set() if original else EXTERNAL),
            "incorrect treatment of the three W22 cases")
    support = Counter(w["target"] for w in windows(parse(BRIDGE)))
    require(support == {"d_6_8_4": 12, "d_8_8_2": 2} and set(support) <= set(names[:-5]),
            "incomplete D05 reduction")


def plan(census, original):
    lower = {} if original else check_lower()
    level17, level18 = check_census(), check18()
    check_package(level17, level18)
    bridge = dependencies(census, level17)[BRIDGE]
    poles = load("poles19.json")
    groups = inventory(census, level17, load("thetas19.json"), poles)
    rows = [*lower.values(), *level17.values(),
            *(r for r in level18.values() if not original or "lrat" in r),
            bridge, *groups[FAN]]
    validate_plan(rows, original)
    return rows, poles[FAN]


def run22(args):
    ready()
    require(__debug__, "run without -O or -OO")
    rows, meta = plan(verify(), args.original22)
    if args.cache_only:
        require(args.cache.is_dir(), "missing proof cache")
    print(f"PLAN 22  {len(rows) - 5} general lower inputs + D05 + 4 T06 shards", flush=True)
    checked = []

    def process(row, path):
        label = key_of(row)
        print(f"[{len(checked)+1}/{len(rows)}] {label}  {row['cnf']}", flush=True)
        if not args.audit22:
            actions = fresh(row, args, path)
            require(actions > 0, f"no accepted proof for {label}")
        checked.append(label)

    for row in rows[:-4]:
        ready()
        with TemporaryDirectory(dir=ROOT, prefix=".check22-") as temporary:
            process(row, generate(row, Path(temporary)))
    with TemporaryDirectory(dir=ROOT, prefix=".check22-") as temporary:
        root = Path(temporary)
        prefix, _ = four_input(parse(FAN), root, strengthened=True, splice=False, expected=meta)
        bind_prefix(prefix, meta)
        for row in rows[-4:]:
            ready()
            with TemporaryDirectory(dir=root) as part:
                process(row, shard(prefix, Path(part) / "input.cnf", meta, row))

    require(checked == [key_of(r) for r in rows], "incomplete order-22 plan")
    if args.audit22:
        print("AUDIT 22 PASS  296 inputs  no solving or proof replay")
    elif args.original22:
        print("ORIGINAL 22 PASS  105 proofs  H16 and W22 remain external  review geometry")
    else:
        print("INDEPENDENT 22 PASS  296 proofs  general H18 + D05 + T06  review geometry")
