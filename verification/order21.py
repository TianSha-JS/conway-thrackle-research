"""Theta(2,10,10): input audit, W22 route, and direct T03 + 16 route."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from algorithms.graphs import parse
from algorithms.guards import ready
from algorithms.theta21 import BRANCHES, SUPPORT, coverage

from .__main__ import fresh
from .formula import four_input
from .formula21 import shared, strengthen, leaf
from .integrity import check_manifest
from .ledgers import ROOT, require

DIGEST = "de2dd62fbdcd64398cd07c5ffd4432165a6ff5b2110582b0b4b43a89feb2eceb"


def inventory(meta):
    require(__debug__, "run without -O or -OO")
    blocks, hub, windows = coverage(meta)
    rows = meta["receipts"]
    required = [(i, b, f"21-S{i:02}" + ("-"+b if b else ""))
                for i in range(14) for b in (BRANCHES if i == 9 else ("",))]
    require([(r["star"], r["branch"], r["stream"]) for r in rows] == required,
            "expected 13 ordinary stars and exactly 09-00, 09-01, 09-11")
    for k in ("cnf", "lrat"):
        require(len({r[k] for r in rows}) == len(rows) == 16, "repeated digest")
    for r in rows:
        require(r["case"] == meta["case"] and r["steps"] > 0 and r["replay_ms"] > 0
                and 0 <= r["seed"] < 2**31, "invalid receipt")
        require((r["variables"], r["clauses"]) ==
                ((212625, 1104574) if r["branch"] else (212075, 1096160)), "wrong dimensions")
    require(sum(r["steps"] for r in rows) == 102331212 and
            sum(r["steps"] for r in rows if r["branch"]) == 23967020, "wrong historical total")
    return blocks, hub, windows


def load():
    ready()
    require(__debug__, "run without -O or -OO")
    check_manifest()
    data = (ROOT / "certificates" / "theta21.json").read_bytes()
    require(sha256(data).hexdigest() == DIGEST, "changed theta21.json")
    return json.loads(data)


def plan(meta, args):
    all_rows = meta["receipts"]
    ids = {r["stream"] for r in all_rows}
    include = args.audit21 or args.independent21
    if args.only is not None:
        require(args.only in ids or (include and args.only == "T03"),
                "choose an exact leaf ID or use --independent21/--audit21 for T03")
        ids = {args.only}
        include = include and (args.only == "T03" or args.only.startswith("21-S09-"))
    rows = [r for r in all_rows if r["stream"] in ids]
    return include, rows


def finish(args, planned, done):
    require(planned and done.keys() == planned, "incomplete plan")
    if args.audit21:
        return f"AUDIT 21 PASS  {len(done)} inputs  no solving or proof replay"
    require(all(n > 0 for n in done.values()), "every proof needs accepted LRAT")
    if args.only is not None:
        return f"PARTIAL 21 PASS  {args.only}  {len(done)} proofs  selected scope only"
    require(len(done) == 16 + int(args.independent21) and
            ("T03" in done) == args.independent21, "missing dependency or target")
    mode = ("INDEPENDENT 21 PASS  T03 + 16/16 leaves" if args.independent21 else
            "THETA 21 PASS  16/16 leaves  conditional on doubling and W22")
    return f"{mode}  {sum(done.values())} checked actions"


def exports(meta, blocks, windows):
    from algorithms.atlas21 import plate, gallery, index
    return {
        "diagrams/21/t_2_10_10.svg": plate(),
        "diagrams/21/index.html": gallery(meta, blocks, windows),
        "certificates/THETA21.md": index(meta, blocks),
    }


def verify_files(meta, blocks, windows, dest=None):
    files = exports(meta, blocks, windows)
    for rel, data in files.items():
        require((ROOT / rel).read_bytes() == data.encode("utf-8"), "stale export " + rel)
    if dest is not None:
        dest.mkdir(exist_ok=False, parents=True)
        for rel, data in files.items():
            out = dest / rel
            out.parent.mkdir(exist_ok=True, parents=True)
            with out.open("xb") as f:
                f.write(data.encode("utf-8"))
    print("ATLAS 21 PASS  SVG + offline HTML + state and proof index", flush=True)


def run21(args):
    meta = load()
    include, rows = plan(meta, args)
    blocks, hub, windows = inventory(meta)
    verify_files(meta, blocks, windows)
    print("COVER 21 PASS  52 states  14 orbits  16 windows -> T03  10+12=22", flush=True)
    planned = {r["stream"] for r in rows} | ({"T03"} if include else set())
    if args.cache_only:
        require(args.cache.is_dir(), "missing cache directory")
    done = {}

    def accept(key, row, path):
        ready()
        require(key in planned and key not in done, "unknown or repeated job")
        print(f"[{len(done)+1}/{len(planned)}] {key}  {row['cnf']}", flush=True)
        done[key] = 0 if args.audit21 else fresh(row, args, path)
        require(args.audit21 or done[key] > 0, "missing accepted proof: " + key)

    if include:
        support = meta["support"]
        with TemporaryDirectory(dir=ROOT, prefix=".check21-") as tmp:
            path, _ = four_input(parse(SUPPORT), Path(tmp), strengthened=True, splice=False,
                                 expected=support)
            with path.open("rb") as f:
                require(f.readline() == b"p cnf 135505 717202\n", "wrong T03 header")
            accept("T03", support, path)
    if rows:
        with TemporaryDirectory(dir=ROOT, prefix=".check21-") as tmp:
            root = Path(tmp)
            base, wires = shared(root, meta)
            nine = strengthen(base, wires, hub, meta) if any(r["branch"] for r in rows) else None
            for row in rows:
                ready()
                with TemporaryDirectory(dir=root) as folder:
                    path = leaf(Path(folder)/"input.cnf", base, nine, meta, row)
                    accept(row["stream"], row, path)
    print(finish(args, planned, done))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Regenerate the 21-vertex atlas and proof index")
    parser.add_argument("out", type=Path, help="new directory, never overwritten")
    target = parser.parse_args().out
    data = load()
    orbits, _, cuts = inventory(data)
    verify_files(data, orbits, cuts, target)
