"""Order 19. Fresh proofs by default, optional read-only input from a local archive."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from algorithms.bipartite19 import two_color
from algorithms.dumbbells19 import IDS as D_IDS, SUPPORT as D_SUPPORT
from algorithms.graphs import parse
from algorithms.guards import ready
from algorithms.poles19 import bind_prefix, coverage, shard
from algorithms.theta19 import BRIDGE, IDS, SUPPORT, THETAS, windows

from .__main__ import fresh
from .assets import key_of
from .classification import verify
from .cross19 import cross_records
from .dumbbells import dependencies
from .formula import four_input, generate
from .integrity import check_package
from .ledgers import ROOT, check_census, require
from .levels import check18, check_lower
from .proof import replay, sources, unpack

CERT = ROOT / "certificates"
PINS = {
    "thetas19.json": "2f3c29a82fd8dfd1bb16df50dc5c367736e495216e19c3ae6bc9dca895474837",
    "poles19.json": "60ad3f9ab4f6deda0d3cfde6cf602d0c8f99a03a9bb998b3d5bc58f4f6d32066",
}
STEPS = (21437103, 41730557, 18385948, 15257147)


def load(name):
    data = (CERT / name).read_bytes()
    require(sha256(data).hexdigest() == PINS[name], "digest mismatch: " + name)
    return json.loads(data)


def inventory(census, lower17, rows, poles):
    """Tie all 21 target inputs to their exact groups, partition and dependencies."""
    theta = {r["case"]: r["id"] for r in census if not r["w22"] and r["case"].startswith("t_")}
    require(theta == IDS and set(poles) == set(THETAS[:3]), "wrong theta roster")
    external = {r["case"] for r in census if r["w22"]}
    require(len(external) == 8 and len(census) == 16 and
            set(IDS) | set(D_IDS) == {r["case"] for r in census} - external, "wrong 8+4+4 split")
    require(len(rows) == len({r["stream"] for r in rows}) == len({r["cnf"] for r in rows}) == 21,
            "missing or duplicate shard")
    require(len({r["lrat"] for r in rows}) == 21, "reused historical proof")
    groups = {}
    for g, name in enumerate(THETAS):
        group = [r for r in rows if r["case"] == name]
        require(len(group) == (6, 10, 4, 1)[g], "wrong number of shards")
        require(sum(r["steps"] for r in group) == STEPS[g], "historical action count")
        for i, r in enumerate(group):
            expected = name if name == BRIDGE else f"{name}-{'f' if g == 2 else 'g'}{i:02d}"
            require(r["stream"] == expected and r["id"] == IDS[name] and
                    (r["n"], r["orbit"], r["alt"]) == (19, 1, True) and
                    r["mode"] == ("poles", "poles", "fan", "bridge")[g] and
                    r["replay"] == "LRAT ACCEPTED" and r["steps"] > 0, expected)
        if name != BRIDGE:
            coverage(parse(name), poles[name], group)
        else:
            require(group[0]["reduction"] == 1190 and group[0]["smaller"] == 17, name)
        groups[name] = group
    require(Counter(w["target"] for w in windows(parse(BRIDGE))) ==
            {SUPPORT[0]: 8, SUPPORT[1]: 6}, "T07 contraction mismatch")
    for name in SUPPORT:
        r = lower17[name]
        require((r["n"], r["orbit"], r["smaller"], r["mode"]) == (17, 1, 0, "full"), name)
    print("THETA INDEX PASS  21 inputs  14 T07 windows  8 + 6 direct reductions", flush=True)
    return groups


def base_cases(levels):
    """Use two-colouring on every lower-order graph. A 3-to-1 splice preserves bipartiteness."""
    base = []
    for level in levels:
        for r in level.values():
            case = parse(r["case"])
            edges, _ = case.make()
            colored = two_color(edges, case.n) is not None
            a, b, *other = case.dims
            even = (a % 2 == b % 2 == other[0] % 2 if case.kind == "t"
                    else a % 2 == 0 and b % 2 == 0)
            require(even == colored, f"parity disagrees with BFS: {case.name}")
            if colored:
                require(not r.get("smaller"), f"unexpected lower-order dependency {case.name}")
                require(r["mode"] != "erase" or case.n == 18, "wrong splice level")
                base.append(r)
    require([r["n"] for r in base] == sorted(r["n"] for r in base), "wrong induction order")
    require(set((*D_SUPPORT, *SUPPORT)) <= {r["case"] for r in base}, "missing support")
    return base


def check_one(row, args, path, folder):
    if args.audit19:
        return 0
    if args.archive:
        proof = unpack(row, folder, args.archive)
        return replay(row, path, proof, args.checker)
    return fresh(row, args, path)


def run19(args):
    ready()
    require(__debug__, "run Python without -O or -OO")
    census = verify()
    lower17, lower18 = check_census(), check18()
    check_package(lower17, lower18)
    dumb = dependencies(census, lower17)
    poles = load("poles19.json")
    groups = inventory(census, lower17, load("thetas19.json"), poles)
    direct = {r["id"]: r["case"] for r in census if r["w22"]}
    all_local = [*D_IDS.values(), *IDS.values()]
    selected = set(all_local)
    partial = args.only
    if partial:
        selected = {partial}
        require(partial in all_local or partial in direct or partial == "base" or
                any(partial == r["stream"] for rows in groups.values() for r in rows),
                "unknown --only ID. See certificates/THETAS19.md")
    include_base = args.independent19 or partial == "base"
    check_direct = [case for idx, case in direct.items()
                    if args.independent19 or idx in selected]
    require(not (args.archive and (include_base or check_direct)),
            "only local historical proofs can be imported")
    targets = [r for k, r in dumb.items() if D_IDS[k] in selected]
    pick = {k: [r for r in v if IDS[k] in selected or r["stream"] in selected]
            for k, v in groups.items()}
    if include_base:
        base = base_cases((check_lower(), lower17, lower18))
    else:
        base = [lower17[k] for k in D_SUPPORT if targets]
        if pick[BRIDGE]:
            base.extend(lower17[k] for k in SUPPORT)
    jobs = base + targets + [r for group in pick.values() for r in group]
    if args.archive:
        for row in jobs:
            sources(row, args.archive)
    todo = len(jobs) + len(check_direct)
    done = {}
    if args.cache_only:
        require(args.cache.is_dir(), "Missing local proof cache")
    print(f"PLAN  {len(base)} lower-order inputs  {todo-len(base)} order-19 inputs", flush=True)
    if not partial:
        require(len(targets) == 4 and sum(map(len, pick.values())) == 21, "incomplete targets")
        require(len(check_direct) == (8 if args.independent19 else 0), "incomplete W22 subset")
    if args.cache:
        print(f"Proof cache: {args.cache}", flush=True)

    def process(row, folder, path):
        key = key_of(row)
        require(key not in done, f"duplicate execution: {key}")
        print(f"[{len(done)+1}/{todo}] {key}  {row['cnf']}", flush=True)
        count = check_one(row, args, path, folder)
        require(args.audit19 or count > 0, f"no proof for {key}")
        done[key] = count

    for row in base + targets:
        ready()
        with TemporaryDirectory(dir=ROOT, prefix=".check19-") as tmp:
            folder = Path(tmp)
            process(row, folder, generate(row, folder))

    for name, rows in pick.items():
        if not rows:
            continue
        with TemporaryDirectory(dir=ROOT, prefix=".check19-") as tmp:
            root = Path(tmp)
            if name == BRIDGE:
                row, = rows
                process(row, root, generate(row, root))
                continue
            meta = poles[name]
            prefix, _ = four_input(parse(name), root, strengthened=True, splice=False, expected=meta)
            bind_prefix(prefix, meta)
            for row in rows:
                with TemporaryDirectory(dir=root) as part:
                    folder = Path(part)
                    path = shard(prefix, folder / "input.cnf", meta, row)
                    process(row, folder, path)

    # Optional alternative to all eight W22 applications. Two inputs also have old digests.
    previous = cross_records()
    for name in check_direct:
        ready()
        with TemporaryDirectory(dir=ROOT, prefix=".check19-") as tmp:
            folder = Path(tmp)
            path, info = four_input(parse(name), folder, strengthened=True,
                                    splice=False, expected=previous.get(name))
            process(dict(case=name, n=19, seed=previous.get(name, {}).get("seed", 0), **info),
                    folder, path)
    require(len(done) == todo > 0, "incomplete plan")
    if args.audit19:
        print(f"AUDIT 19 PASS  {todo} inputs  no solving or proof replay")
    elif partial:
        print(f"PARTIAL PASS  {partial}  {todo} proofs  no full order-19 conclusion")
    elif args.independent19:
        print(f"INDEPENDENT 19 PASS  {len(base)} bipartite inputs through 18  "
              "16/16 order-19 cases checked  no external finite bound used")
    else:
        require(len(done) == 31, "incomplete local run")
        if args.archive:
            require(sum(done.values()) == 124760061, "wrong archival action count")
        print(f"BIPARTITE 19 PASS  31 local proofs  {sum(done.values())} checked actions  "
              "16/16 conditional on H18 and W22")
