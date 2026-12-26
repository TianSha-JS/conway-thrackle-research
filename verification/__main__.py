"""Verify the 17-vertex census, audit inputs, or replay certified LRAT proofs."""
import argparse
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from .formula import generate
from .integrity import check_package
from .ledgers import SAMPLE, check_census
from .proof import replay, solve, sources, unpack


@contextmanager
def workspace(out, name):
    if out is None:
        with TemporaryDirectory(dir=Path.cwd(), prefix=".check17-") as tmp:
            yield Path(tmp)
    else:
        work = out.resolve() / name
        work.mkdir(parents=True, exist_ok=False)
        yield work


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["census", "generate", "audit", "unpack", "replay", "solve"],
                        nargs="?", default="census")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--case", nargs="+", metavar="ID", help=f"default: {SAMPLE}")
    target.add_argument("--all", action="store_true", help="process all 49 cases sequentially")
    parser.add_argument("--out", type=Path, help="retain output in new case subdirectories")
    parser.add_argument("--archive", type=Path, help="directory of previously checked proofs")
    parser.add_argument("--checker", type=Path, help="compiled replay program, default: lake exe replay")
    parser.add_argument("--solver", help="CaDiCaL executable, default: cadical")
    args = parser.parse_args()
    if args.action == "census" and (args.case or args.all or args.out):
        parser.error("census always checks the complete list and does not write output")
    if args.solver and args.action != "solve":
        parser.error("--solver requires solve")
    if args.checker and args.action not in ("replay", "solve"):
        parser.error("--checker requires replay or solve")
    if args.archive and args.action not in ("replay", "unpack"):
        parser.error("--archive requires replay or unpack")
    if args.archive and not args.archive.is_dir():
        parser.error("archive directory missing")
    if args.checker and not args.checker.is_file():
        parser.error("checker executable missing")
    rows = check_census()
    check_package(rows)
    if args.action == "census":
        return
    names = list(rows) if args.all else (args.case or [SAMPLE])
    if len(names) != len(set(names)) or not set(names) <= rows.keys():
        parser.error("unknown or duplicate case ID")
    if args.action in ("replay", "unpack"):
        missing = []
        for name in names:
            try:
                sources(rows[name], args.archive)
            except FileNotFoundError:
                missing.append(name)
        if missing:
            parser.error(f"{len(missing)} proof(s) missing, first: {missing[0]}. "
                         "Supply --archive or use solve. No cases were processed.")
    if args.out and any((args.out / name).exists() for name in names):
        parser.error("output case directory already exists. Use a new --out destination.")
    actions = 0
    for n, name in enumerate(names, 1):
        row = rows[name]
        print(f"[{n}/{len(names)}] {name}", flush=True)
        with workspace(args.out, name) as work:
            if args.action == "unpack":
                unpack(row, work, args.archive)
                continue
            formula = generate(row, work, audit=args.action != "generate")
            if args.action in ("replay", "solve"):
                historical = args.action == "replay"
                proof = (unpack(row, work, args.archive) if historical
                         else solve(args.solver or "cadical", formula))
                actions += replay(row, formula, proof, args.checker, historical=historical)
    if args.action in ("replay", "solve"):
        noun = "proof" if len(names) == 1 else "proofs"
        print(f"{args.action.upper()} PASS  {len(names)} {noun}  {actions} checked actions")
    else:
        noun = "case" if len(names) == 1 else "cases"
        print(f"{args.action.upper()} PASS  {len(names)} {noun}. No LRAT replay requested.")


if __name__ == "__main__":
    main()
