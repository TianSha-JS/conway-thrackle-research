"""Regenerate and semantically audit the exact DIMACS input for a 17-vertex case."""
import gc
import json
from pathlib import Path

from algorithms.advanced import add_reduction, audit_plus, encodelist
from algorithms.audit_cut4 import audit as audit_four
from algorithms.cut4 import cut4
from algorithms.graphs import parse
from algorithms.guards import ready
from algorithms.local4 import add4
from algorithms.run_alt import alt
from algorithms.separate import Encoder
from .ledgers import STRENGTHENED, require


def generate(row, directory: Path, *, audit=True):
    ready()
    case = parse(row["case"])
    edges, rotations = case.make()
    mode = row["mode"]
    path = directory / "input.cnf"
    require(not path.exists(), f"refusing to replace {path}")
    extra = {}
    if mode == "full":
        encoder = Encoder(edges, rotations)
        (alt if case.name in STRENGTHENED else cut4)(encoder, "full")
        wire_file = path.with_suffix(".wires.json")
        with wire_file.open("x", encoding="ascii") as out:
            json.dump({"vars": [(n, k) for k, n in encoder.C.inputs.items()],
                       "gates": encoder.C.instructions, "blocks": encoder.blocks},
                      out, separators=(",", ":"))
    else:
        family = {"rich810": "rich", "all612": "all"}.get(mode, mode)
        encoder = encodelist(edges, rotations, family)
        if mode != "all612":
            add4(encoder)
        if row["smaller"] == 15:
            extra["reduction"] = add_reduction(encoder)
            require(extra["reduction"], "missing reduction clauses")
    require(len(encoder.C.clauses) == row["clauses"], f"{case.name}: clause count")
    require(encoder.C.save(path) == row["cnf"], f"{case.name}: DIMACS digest mismatch")
    print(f"CNF PASS  {case.name}  {row['clauses']} clauses  SHA-256 {row['cnf']}", flush=True)
    if audit:
        ready()
        if mode == "full":
            del encoder
            gc.collect()
            audit_four(case, path)
        else:
            # The auditor needs wire definitions and block boundaries only.
            # It reads each clause back from the physical DIMACS file.
            encoder.C.clauses.clear()
            gc.collect()
            audit_plus(path, edges, rotations, encoder, extra)
    return path
