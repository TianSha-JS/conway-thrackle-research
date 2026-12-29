"""Classify the cores or replay the eight proofs for four order-19 dumbbells (Python 3.12)."""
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--classify19", action="store_true",
                       help="rebuild the 16-core classification and all figures (default)")
    scope.add_argument("--dumbbells19", action="store_true",
                       help="audit and replay the four direct supports and four dumbbells (Lean, no solver)")
    scope.add_argument("--fresh-dumbbells19", action="store_true",
                       help="solve and replay the same eight cases from scratch (CaDiCaL + Lean)")
    scope.add_argument("--cross19", action="store_true",
                       help="solve and replay only the two overlapping W22 checks")
    parser.add_argument("--out", type=Path, help="classification only: export to a new folder")
    parser.add_argument("--lean", action="store_true", help="also compile the classification theorems")
    scope.add_argument("--sample", action="store_true", help="replay w_6_13 without a solver")
    scope.add_argument("--original", action="store_true",
                       help="regenerate the original 49 + 51 proofs, assuming H16 and W22")
    scope.add_argument("--through", metavar="N", choices=range(5, 19), type=int,
                       help="solve and replay every core through N (5 to 18)")
    parser.add_argument("--solver", help="explicit path to CaDiCaL")
    parser.add_argument("--cache", type=Path, help="save proofs after replay, recheck them on restart")
    args = parser.parse_args()
    classifying = not any((args.sample, args.original, args.through, args.cross19,
                           args.dumbbells19, args.fresh_dumbbells19))
    if not classifying and (args.out or args.lean):
        parser.error("--out and --lean apply only to the classification")
    if classifying:
        if args.solver or args.cache:
            parser.error("Choose --fresh-dumbbells19, --cross19, --original or --through N for solving")
        if args.out is not None and args.out.exists():
            parser.error("--out requires a new directory")
        from verification.classification import verify as classify
        classify(args.out, verbose=True)
        if not args.lean:
            return
    if (args.sample or args.dumbbells19) and (args.solver or args.cache):
        parser.error("archived replay uses neither solver nor cache")
    if not shutil.which("lake"):
        parser.error("Lake missing. Install Lean 4.36.0 and Lake, then retry.")
    ready()
    if classifying:
        run("lake", "build", "MathProof")
        run("lake", "env", "lean", "Check.lean")
        print("LEAN CLASSIFICATION 19 PASS  inventory19  member19  split19  afterW22")
        return
    run("lake", "build", "MathProof", "replay")
    run("lake", "env", "lean", "Check.lean")
    checker = BIN / ("replay" + SUFFIX)
    if not checker.is_file():
        raise SystemExit("No Lean checker in lean/.lake/build/bin after build")

    def verify(*action):
        run(sys.executable, "-B", "-u", "-m", "verification", *action,
            "--checker", checker, cwd=ROOT)

    if args.dumbbells19:
        verify("replay", "--dumbbells19")
        return
    if args.sample:
        verify("replay", "--case", "w_6_13")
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
