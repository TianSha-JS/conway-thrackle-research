"""Strict text-LRAT replay, with an optional fresh CaDiCaL run."""
from hashlib import sha256
import gzip
from pathlib import Path
import re
import shutil
import subprocess

from algorithms.guards import ready
from .integrity import EXAMPLES
from .ledgers import ROOT, require


def sources(row, archive):
    """Accept a flat archive or the two original archival layouts, read-only."""
    name = row["case"]
    if "lrat" not in row:
        raise FileNotFoundError(f"{name}: no historical proof for this recipe. Use solve.")
    if archive is not None:
        for filename in (name + ".lrat.gz", name + ".lrat"):
            path = archive / filename
            if path.is_file():
                return [path]
        native = archive / row["source"]
        native = (native / "proof.lrat.gz" if "gz" in row else native.with_suffix(".lrat"))
        if native.is_file():
            return [native]
    if name in EXAMPLES:
        return list(EXAMPLES[name])
    raise FileNotFoundError(f"{name}: supply --archive with {name}.lrat[.gz] or use solve")


def unpack(row, directory, archive):
    """Copy a proof only inside our own new work directory, validating its content."""
    inputs = sources(row, archive)
    if len(inputs) > 1:
        packed = directory / "input.lrat.gz"
        with packed.open("xb") as dst:
            for part in inputs:
                with part.open("rb") as src:
                    shutil.copyfileobj(src, dst)
    else:
        packed = inputs[0]
    output = directory / "proof.lrat"
    reader = gzip.open if packed.suffix == ".gz" else open
    digest = sha256()
    count = size = 0
    tail = b''
    with reader(packed, "rb") as src, output.open("xb") as dst:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            ready()
            tail = block[-1:]
            size += len(block)
            if "bytes" in row:
                require(size <= row["bytes"], "oversized LRAT stream")
            count += block.count(b"\n")
            digest.update(block)
            dst.write(block)
    require(size == row.get("bytes", size) and digest.hexdigest() == row["lrat"], "wrong LRAT bytes")
    count += int(tail != b"\n")
    require(count == row["steps"], "wrong action count")
    print(f"ARCHIVE PASS  {row['case']}  {size} bytes  {count} actions", flush=True)
    return output


def solve(solver, formula, seed=0):
    """Only exit status 20 is a candidate. The separate replay is mandatory."""
    proof = formula.with_name("proof.lrat")
    require(not proof.exists(), "proof output already exists")
    ready()
    args = [solver, "--lrat", "--no-binary"]
    if seed:
        args.append(f"--seed={seed}")
    args.extend((str(formula), str(proof)))
    with formula.with_name("solver.log").open("xb") as log:
        result = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 20 and proof.is_file(),
            f"solver did not produce an UNSAT proof (exit {result.returncode})")
    return proof


def acceptance(report, clauses, expected_steps=None):
    lines = report.splitlines()
    require(f"CNF verified byte for byte, {clauses} clauses" in lines,
            "missing DIMACS round trip")
    matches = [m for line in lines if (m := re.fullmatch(
        r"LRAT ACCEPTED .+, ([1-9][0-9]*) actions in [0-9]+ ms", line))]
    require(len(matches) == 1, "no unique LRAT acceptance")
    count = int(matches[0].group(1))
    if expected_steps is not None:
        require(count == expected_steps, "replayed action count differs from archive")
    return count


def replay(row, formula, proof, checker=None, *, historical=True):
    ready()
    if checker is None:
        cmd = ["lake", "exe", "replay"]
    else:
        cmd = [str(checker.resolve(strict=True))]
    with formula.open("rb") as src:
        require(sha256(src.read()).hexdigest() == row["cnf"], "formula changed before replay")
    result = subprocess.run(cmd + [str(formula.resolve()), str(proof.resolve())],
                            cwd=ROOT / "lean", stdout=subprocess.PIPE, check=True)
    require(sha256(formula.read_bytes()).hexdigest() == row["cnf"], "formula changed during replay")
    report = result.stdout.decode("utf-8", errors="replace")
    print(report, end="", flush=True)
    count = acceptance(report, row["clauses"], row["steps"] if historical else None)
    with formula.with_name("replay.txt").open("x", encoding="utf-8") as log:
        log.write(report)
    return count
