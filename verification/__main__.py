"""Audit the order-19 classification and manage the selected LRAT checks."""
import argparse
from contextlib import contextmanager
import gzip
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from algorithms.guards import ready
from .classification import verify as classify19
from algorithms.dumbbells19 import SUPPORT, TARGETS
from .dumbbells import dependencies
from .cross19 import cross_records
from .formula import generate
from .integrity import check_package
from .ledgers import SAMPLE, check_census, require
from .levels import SAMPLE18, check18, check_lower
from .proof import replay, solve, sources, unpack


@contextmanager
def workspace(out, name):
    if out is None:
        with TemporaryDirectory(dir=Path.cwd(), prefix=".check18-") as tmp:
            yield Path(tmp)
    else:
        work = out.resolve() / name
        work.mkdir(parents=True, exist_ok=False)
        yield work


def choose(parser, args, levels):
    all_rows = {k: row for level in levels.values() for k, row in level.items()}
    if args.dumbbells19:
        if args.level:
            parser.error("--dumbbells19 spans two orders. Omit --level.")
        return [all_rows[name] for name in SUPPORT + TARGETS]
    if args.through is not None:
        if args.level or args.action not in ("solve", "generate", "audit"):
            parser.error("--through N is for solve, audit or generate without --level")
        return [r for r in all_rows.values() if r["n"] <= args.through]
    if args.historical:
        if args.level == 17:
            parser.error("--historical selects the 51 local order-18 inputs only")
        return [row for row in levels[18].values() if "lrat" in row]
    level = args.level or 18
    if args.all:
        if level == 18 and args.action in ("replay", "unpack"):
            parser.error("only 51 old 18-vertex proofs exist locally. Use --historical --archive DIR "
                         "for those, or solve --all to compute all 54 without an archive.")
        return list(levels[level].values())
    names = args.case or [SAMPLE18 if level == 18 else SAMPLE]
    available = levels[level] if args.level else all_rows
    if len(names) != len(set(names)) or not set(names) <= available.keys():
        parser.error("unknown, duplicate or out-of-range case ID")
    return [available[name] for name in names]


def copy_blocks(src, dst):
    while chunk := src.read(1 << 20):
        ready()
        dst.write(chunk)


def fresh(row, args, formula):
    """An optional cache saves solving time only. Every reuse needs a new replay."""
    cached = None
    if args.cache:
        folder = args.cache.resolve()
        if not getattr(args, "cache_only", False):
            folder.mkdir(parents=True, exist_ok=True)
        cached = folder / f"{row['case']}-{row['cnf']}.lrat.gz"
    if cached is not None and cached.exists():
        proof = formula.with_name("proof.lrat")
        with gzip.open(cached, "rb") as src, proof.open("xb") as dst:
            copy_blocks(src, dst)
        print(f"CACHE READ  {row['case']}  replay required", flush=True)
    else:
        if getattr(args, "cache_only", False):
            raise FileNotFoundError(f"No cached proof for {row['case']} / {row['cnf']}")
        proof = solve(args.solver or "cadical", formula, row.get("seed", 0))
    actions = replay(row, formula, proof, args.checker, historical=False)
    if cached is not None and not cached.exists():
        with TemporaryDirectory(dir=cached.parent, prefix=".staging-") as tmp:
            part = Path(tmp) / "proof.gz"
            with proof.open("rb") as src, gzip.open(part, "xb", compresslevel=1) as dst:
                copy_blocks(src, dst)
            if not cached.exists():
                part.rename(cached)
        print(f"CACHE SAVED  {row['case']}", flush=True)
    return actions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["census", "generate", "audit", "unpack", "replay", "solve"],
                        nargs="?", default="census")
    parser.add_argument("--level", type=int, choices=[17, 18], help="one order, default 18")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--case", nargs="+", metavar="ID", help="case IDs, default w_6_13 at 18")
    target.add_argument("--dumbbells19", action="store_true",
                        help="four direct order-17 supports, then all four new dumbbells")
    target.add_argument("--all", action="store_true", help="all cases of this one order")
    target.add_argument("--historical", action="store_true", help="the 51 order-18 cases with local records")
    target.add_argument("--through", type=int, choices=range(5, 19), metavar="N",
                        help="all orders through N inclusive, 5 through 18")
    parser.add_argument("--out", type=Path, help="retain work in new case subdirectories")
    parser.add_argument("--archive", type=Path, help="read already archived historical proofs")
    parser.add_argument("--cache", type=Path, help="solve only: store checked proofs and recheck on reuse")
    parser.add_argument("--checker", type=Path, help="compiled replay program, default: lake exe replay")
    parser.add_argument("--solver", help="CaDiCaL executable, default: cadical")
    args = parser.parse_args()
    if args.action == "census" and any((args.case, args.all, args.historical, args.level, args.through, args.out, args.dumbbells19)):
        parser.error("census always checks the complete lists and does not write output")
    if (args.solver or args.cache) and args.action != "solve":
        parser.error("--solver and --cache require solve")
    if args.checker and args.action not in ("replay", "solve"):
        parser.error("--checker requires replay or solve")
    if args.archive and args.action not in ("replay", "unpack"):
        parser.error("--archive requires replay or unpack")
    if args.archive and not args.archive.is_dir():
        parser.error("archive directory missing")
    if args.checker and not args.checker.is_file():
        parser.error("checker executable missing")
    ready()
    census = classify19()
    levels = {16: check_lower(), 17: check_census(), 18: check18(), 19: cross_records()}
    levels[19].update(dependencies(census, levels[17]))
    check_package(levels[17], levels[18])
    if args.action == "census":
        from .twenty import verify as classify20
        classify20()
        print("INDEX PASS  no solving or LRAT replay")
        return
    selected = choose(parser, args, levels)
    require(bool(selected), "empty selection")
    if args.action in ("replay", "unpack"):
        missing = []
        for row in selected:
            try:
                sources(row, args.archive)
            except FileNotFoundError:
                missing.append(row["case"])
        if missing:
            parser.error(f"{len(missing)} proof(s) missing, first: {missing[0]}. "
                         "Supply matching archived proofs or use solve. No cases were processed.")
    if args.out and any((args.out / row["case"]).exists() for row in selected):
        parser.error("output case directory already exists. Use a new --out destination.")
    if args.action == "solve":
        if not shutil.which(args.solver or "cadical"):
            parser.error("CaDiCaL missing. Put cadical on PATH or specify --solver PATH.")
    if args.action in ("replay", "solve") and not args.checker and not shutil.which("lake"):
        parser.error("Lake missing. Build lean/ or specify --checker PATH.")
    if args.dumbbells19:
        print("ORDER 19  checking four direct prerequisites before four new dumbbells")
    elif any(row["mode"] == "bridge" for row in selected):
        print("Individual inputs only. Use --dumbbells19 to check the order-17 prerequisites.")
    elif any(row["n"] == 19 for row in selected):
        print("Order 19: optional local cross-checks only. No new exclusions beyond W22.")
    actions = 0
    support_actions = 0
    for pos, row in enumerate(selected, 1):
        ready()
        name = row["case"]
        print(f"[{pos}/{len(selected)}] {name}  n={row['n']}", flush=True)
        with workspace(args.out, name) as work:
            if args.action == "unpack":
                unpack(row, work, args.archive)
                continue
            formula = generate(row, work, audit=args.action != "generate")
            if args.action == "replay":
                proof = unpack(row, work, args.archive)
                actions += replay(row, formula, proof, args.checker)
            if args.action == "solve":
                actions += fresh(row, args, formula)
        if args.dumbbells19 and pos == len(SUPPORT) and args.action in ("replay", "solve"):
            support_actions = actions
            print(f"SUPPORT PASS  4 proofs  {actions} checked actions", flush=True)
    if args.action in ("replay", "solve"):
        noun = "proof" if len(selected) == 1 else "proofs"
        if args.dumbbells19:
            if args.action == "replay":
                require((support_actions, actions - support_actions) == (8814117, 10768762),
                        "wrong archived action totals")
            print(f"DUMBBELLS 19 PASS  4 support + 4 target proofs  {actions} checked actions")
        elif args.through:
            print(f"THROUGH {args.through} PASS  {len(selected)} {noun}  {actions} checked actions")
        else:
            if args.historical:
                print("Historical subset only. The three W22 citations are not proof streams.")
            if any(r["mode"] == "erase" for r in selected):
                print("Order-18 splice conditions assume H16. Use solve --through 18 to include lower orders.")
            if any(r.get("smaller") == 15 for r in selected):
                print("Order-17 shortening assumes H15. Use solve --through 17 to include lower orders.")
            print(f"{args.action.upper()} PASS  {len(selected)} {noun}  {actions} checked actions")
    else:
        noun = "case" if len(selected) == 1 else "cases"
        print(f"{args.action.upper()} PASS  {len(selected)} {noun}. No LRAT replay requested.")


if __name__ == "__main__":
    main()
