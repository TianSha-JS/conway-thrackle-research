"""Check the global edge bounds and finite thrackle results (Python 3.12)."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

from algorithms.guards import ready

ROOT = Path(__file__).resolve().parent
LEAN = ROOT / "lean"
BIN = LEAN / ".lake" / "build" / "bin"
SUFFIX = ".exe" if sys.platform == "win32" else ""


def run(*cmd, cwd=LEAN):
    ready()
    print("+", *(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def find_solver(requested):
    if requested:
        path = shutil.which(requested)
        if path:
            return Path(path).resolve()
        raise SystemExit("Cannot run the supplied --solver. Check the executable path.")
    candidate = shutil.which("cadical")
    if candidate:
        return Path(candidate).resolve()
    # Some Lean toolchains already ship a compatible executable.
    prefix = subprocess.check_output(["lake", "env", "lean", "--print-prefix"],
                                     cwd=LEAN, text=True).strip()
    bundled = Path(prefix) / "bin" / ("cadical" + SUFFIX)
    if bundled.is_file():
        return bundled
    raise SystemExit("CaDiCaL not found. Install 2.1.2 or pass --solver PATH.")


def global_route(args, parser):
    """Keep input audits, theorem checking and actual proof runs distinct."""
    if args.audit19 or args.only is not None or args.archive or args.cache_only:
        parser.error("global modes require complete stages, without archives or --only")
    if args.audit_global and (args.solver is not None or args.cache is not None):
        parser.error("--audit-global cannot solve or read a proof cache")
    if args.rebuild_global and (args.inputs or args.out or args.lean):
        parser.error("--rebuild-global already includes Lean and finite proof runs")
    if args.out is not None and args.out.exists():
        parser.error("--out requires a new directory")
    from verification.global_bound import verify
    verify(args.out)
    if args.lean or args.rebuild_global:
        if not shutil.which("lake"):
            parser.error("Lake missing. Install Lean 4.36.0 and Lake.")
        run("lake", "build", "MathProof", *(["replay"] if args.rebuild_global else []))
        run("lake", "env", "lean", "Check.lean")
        print("GLOBAL LEAN PASS  arithmetic with explicit census and assembly hypotheses")
    base = [sys.executable, "-B", "-S", str(ROOT / "reproduce.py")]
    if args.inputs:
        for mode in ("--audit22", "--audit19", "--audit20", "--audit21"):
            run(*base, mode, cwd=ROOT)
        print("GLOBAL INPUTS PASS  overlapping audits  no proof replay")
    if args.rebuild_global:
        solver = find_solver(args.solver)
        cache = (args.cache or (ROOT / "proof-cache")).resolve()
        for mode in ("--original", "--bipartite19", "--thetas20", "--theta21"):
            run(*base, mode, "--solver", str(solver), "--cache", str(cache), cwd=ROOT)
        print("GLOBAL FINITE PASS  H16, W22 and written geometric arguments remain external")
    else:
        print("GLOBAL AUDIT PASS  no solving or proof replay")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--audit-global", action="store_true",
                       help="audit row inequalities, octagons and atlas, no proof search")
    scope.add_argument("--rebuild-global", action="store_true",
                       help="solve and replay the local finite inputs, assuming H16 and W22")
    parser.add_argument("--inputs", action="store_true",
                        help="with --audit-global, also run 22/19/20/21 input audits")
    scope.add_argument("--audit21", action="store_true",
                       help="audit 16 Theta(2,10,10) inputs and direct T03 without solving")
    scope.add_argument("--theta21", action="store_true",
                       help="solve and replay 16 Theta(2,10,10) leaves assuming doubling + W22")
    scope.add_argument("--independent21", action="store_true",
                       help="solve and replay direct T03 before the 16 Theta(2,10,10) leaves")
    scope.add_argument("--audit20", action="store_true",
                       help="rebuild the two order-20 theta inputs and their 29 shards without solving")
    scope.add_argument("--thetas20", action="store_true",
                       help="solve and replay the 29 shards of 20-T06 and 20-T07")
    scope.add_argument("--classify20", action="store_true",
                       help="classify 19 bipartite cores on 20 vertices and check the offline atlas")
    scope.add_argument("--classify22", action="store_true",
                       help="recover the two extrema, four diagrams and order-19 subgraphs")
    scope.add_argument("--audit22", action="store_true",
                       help="audit all 296 inputs for the independent bound, without solving")
    scope.add_argument("--independent22", action="store_true",
                       help="solve and replay general H18, D05 and all of T06 (296 inputs)")
    scope.add_argument("--original22", action="store_true",
                       help="solve and replay the 105 inputs in the H16 + W22 route")
    scope.add_argument("--bipartite19", action="store_true",
                       help="solve 31 inputs and check the 8 + 4 + 4 split under H18 and W22")
    scope.add_argument("--independent19", action="store_true",
                       help="also solve smaller bipartite cores and all eight W22 cases directly")
    parser.add_argument("--audit19", action="store_true",
                        help="audit order-19 inputs and coverage only, no proof search")
    parser.add_argument("--only", metavar="ID",
                        help="21-Sxx[-yy], T03, or graph/shard with --thetas20/--audit20 or --bipartite19/--audit19 (also base at 19)")
    parser.add_argument("--archive", type=Path, help="optional local historical proofs, read only")
    parser.add_argument("--cache-only", action="store_true",
                        help="replay previously generated proofs in --cache, fail if missing")
    scope.add_argument("--classify19", action="store_true",
                       help="rebuild the 16-core classification and all figures (default)")
    scope.add_argument("--dumbbells19", action="store_true",
                       help="replay eight historical proofs from --archive DIR")
    scope.add_argument("--fresh-dumbbells19", action="store_true",
                       help="solve and replay the same eight cases from scratch (CaDiCaL + Lean)")
    scope.add_argument("--cross19", action="store_true",
                       help="solve and replay only the two overlapping W22 checks")
    parser.add_argument("--out", type=Path, help="export a classification or global tables to a new folder")
    parser.add_argument("--lean", action="store_true", help="also compile the associated Lean theorems")
    scope.add_argument("--sample", action="store_true", help="replay w_6_13 from --archive DIR")
    scope.add_argument("--original", action="store_true",
                       help="regenerate the original 49 + 51 proofs, assuming H16 and W22")
    scope.add_argument("--through", metavar="N", choices=range(5, 19), type=int,
                       help="solve and replay every core through N (5 to 18)")
    parser.add_argument("--solver", help="explicit path to CaDiCaL")
    parser.add_argument("--cache", type=Path, help="save proofs after replay, recheck them on restart")
    args = parser.parse_args()
    if args.audit_global or args.rebuild_global:
        return global_route(args, parser)
    if args.inputs:
        parser.error("--inputs requires --audit-global")
    target21 = args.theta21 or args.independent21
    if args.audit21 or target21:
        if args.audit19 or args.out or args.lean or args.archive:
            parser.error("order 21 rejects --audit19, --out, --lean and --archive")
        if args.cache_only and (not args.cache or args.solver is not None):
            parser.error("--cache-only requires --cache DIR without --solver")
        from verification.order21 import load, plan, run21
        try:
            plan(load(), args)
        except (ValueError, AssertionError, RuntimeError) as exc:
            parser.error(str(exc))
        if args.audit21:
            if args.cache or args.cache_only or args.solver is not None:
                parser.error("--audit21 accepts only --only ID")
            run21(args)
            return
    if args.audit20 or args.thetas20:
        if args.audit19 or args.out or args.lean or args.archive:
            parser.error("order-20 exclusions do not accept --audit19, --archive, --lean or --out")
        if args.cache_only and (not args.cache or args.solver is not None):
            parser.error("--cache-only requires --cache DIR without --solver")
        if args.audit20:
            if args.cache or args.cache_only or args.solver is not None:
                parser.error("--audit20 accepts only --only ID")
            from verification.order20 import run20
            run20(args)
            return
    if args.classify20 and (args.audit19 or args.only is not None or args.archive is not None
                            or args.cache is not None or args.cache_only or args.solver is not None):
        parser.error("--classify20 accepts only --out DIR and --lean")
    bound = args.independent22 or args.original22
    if bound or args.classify22 or args.audit22:
        if args.audit19 or args.only is not None or args.archive is not None:
            parser.error("order 22 requires a complete route, without --only, --audit19 or --archive")
        if not args.classify22 and (args.out or args.lean):
            parser.error("--out and --lean require a classification")
        if not bound and (args.cache or args.cache_only or args.solver):
            parser.error("no proof options in a classification or input audit")
        if args.cache_only and (not args.cache or args.solver):
            parser.error("--cache-only requires --cache DIR without --solver")
        if args.audit22:
            from verification.bound22 import run22
            run22(args)
            return
    new = args.bipartite19 or args.independent19 or args.audit19
    legacy = any((args.sample, args.original, args.through, args.cross19,
                  args.dumbbells19, args.fresh_dumbbells19))
    if args.audit19 and (legacy or args.classify19 or args.cache or args.solver or args.archive):
        parser.error("--audit19 is for checking new inputs without solver or archives")
    if args.only and not args.thetas20 and not target21 and (not new or args.independent19):
        parser.error("use --only with --bipartite19 or --audit19")
    if args.cache_only and not bound and not args.thetas20 and not target21 and (not new or not args.cache or args.solver or args.audit19 or args.archive):
        parser.error("--cache-only requires an order-19 run with --cache DIR and no solver or archive")
    if (args.dumbbells19 or args.sample) and not args.archive:
        parser.error("This source distribution ships no proofs. Supply --archive DIR or choose a fresh solve.")
    if args.archive:
        if not (args.bipartite19 or args.dumbbells19 or args.sample) or args.solver or args.cache:
            parser.error("archive mode needs --bipartite19, --dumbbells19 or --sample and no solver or cache")
        args.archive = args.archive.resolve()
        if not args.archive.is_dir():
            parser.error("missing archive directory")
    classifying = not new and not legacy and not bound and not args.thetas20 and not target21
    if not classifying and (args.out or args.lean):
        parser.error("--out and --lean apply only to the classification")
    if classifying:
        if args.solver or args.cache:
            parser.error("Choose --fresh-dumbbells19, --cross19, --original or --through N for solving")
        if args.out is not None and args.out.exists():
            parser.error("--out requires a new directory")
        if args.classify20:
            from verification.twenty import verify as classify
            classify(args.out)
        elif args.classify22:
            from verification.extremes import verify as classify
            classify(args.out)
        else:
            from verification.classification import verify as classify
            classify(args.out, verbose=True)
        if not args.lean:
            return
    if (args.sample or args.dumbbells19) and (args.solver or args.cache):
        parser.error("archived replay uses neither solver nor cache")
    if args.audit19:
        from verification.order19 import run19
        run19(args)
        return
    if not shutil.which("lake"):
        parser.error("Lake missing. Install Lean 4.36.0 and Lake, then retry.")
    ready()
    if classifying:
        run("lake", "build", "MathProof")
        run("lake", "env", "lean", "Check.lean")
        if args.classify20:
            print("LEAN CLASSIFICATION 20 PASS  inventory20  member20  split20  afterW22  "
                  "partition20  intervals20  afterDirect")
        elif args.classify22:
            print("LEAN CLASSIFICATION 22 PASS  tight22  cubic22  exclude22")
        else:
            print("LEAN CLASSIFICATION 19 PASS  inventory19  member19  split19  afterW22")
        return
    run("lake", "build", "MathProof", "replay")
    run("lake", "env", "lean", "Check.lean")
    checker = BIN / ("replay" + SUFFIX)
    if not checker.is_file():
        raise SystemExit("No Lean checker in lean/.lake/build/bin after build")

    if new or bound or args.thetas20 or target21:
        args.checker = checker
        if not args.archive and not args.cache_only:
            args.solver = find_solver(args.solver)
            run(args.solver, "--version", cwd=ROOT)
            if args.cache is None:
                args.cache = ROOT / "proof-cache"
        if args.cache:
            args.cache = args.cache.resolve()
        if target21:
            run21(args)
        elif args.thetas20:
            from verification.order20 import run20
            run20(args)
        elif bound:
            from verification.bound22 import run22
            run22(args)
        else:
            from verification.order19 import run19
            run19(args)
        return

    def verify(*action):
        run(sys.executable, "-B", "-u", "-m", "verification", *action,
            "--checker", checker, cwd=ROOT)

    if args.dumbbells19:
        verify("replay", "--dumbbells19", *(("--archive", args.archive) if args.archive else ()))
        return
    if args.sample:
        verify("replay", "--case", "w_6_13", *(("--archive", args.archive) if args.archive else ()))
        return
    solver = find_solver(args.solver)
    run(solver, "--version", cwd=ROOT)
    options = ["--solver", str(solver)]
    if args.cache:
        options.extend(("--cache", str(args.cache.resolve())))
    if args.fresh_dumbbells19:
        verify("solve", "--dumbbells19", *options)
        return
    if args.cross19:
        verify("solve", "--case", "d_8_10_2", "t_2_6_12", *options)
        print("CROSS-CHECK 19 PASS  2 proofs within the W22 subset")
        return
    if args.original:
        print("Original route assumes H16 and W22. No historical proof files needed.", flush=True)
        verify("solve", "--level", "17", "--all", *options)
        verify("solve", "--historical", *options)
        print("ORIGINAL COMPUTATIONS PASS  49 + 51 proofs  H16 and W22 remain external")
        return
    verify("solve", "--through", str(args.through or 18), *options)


if __name__ == "__main__":
    main()
