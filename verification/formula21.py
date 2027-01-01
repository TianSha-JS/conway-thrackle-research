"""Make the 16 leaf DIMACS files without any old output directories."""
from hashlib import sha256
import json
import shutil

from algorithms.extend21 import layers
from algorithms.separate import Encoder
from algorithms.splice import append_constraints, audit_splice
from algorithms.theta21 import CASE, H, PAIR, mapping

from .formula import four_input

PARENT09 = "d9c0f113fcaf588fe174d77efee6ffd0b823d304b965a1c1bc8afd46d40d9202"
BODY09 = "3cc6af66d99ea9278b47f7b22f0c6c605e1ea517b0ad5b8def3442a953d360f3"


def shared(root, meta):
    base, _ = four_input(CASE, root, strengthened=True, splice=False, expected=meta)
    wirefile = base.with_suffix(".wires.json")
    wiredata = wirefile.read_bytes()
    assert sha256(wiredata).hexdigest() == meta["wires"]
    items = json.loads(wiredata)["vars"]
    wires = {tuple(tag): n for n, tag in items}
    assert len(wires) == len(items) == len(set(wires.values()))
    assert (-wires["s", 0, 3], wires["s", 1, 10]) == PAIR
    cols = [wires[mapping(H, tag)] for tag in meta["keys"]]
    assert len(set(cols)) == 22
    for row in meta["representatives"]:
        assert row["units"] == [n if b == "1" else -n for n, b in zip(cols, row["pattern"])]
    with base.open("rb") as src:
        assert src.readline() == b"p cnf 212075 1096138\n"
    return base, wires


def extend(src, dst, variables, clauses):
    """Append to a fresh file. Re-read the exact old body and every appended clause."""
    with src.open("rb") as f, dst.open("xb") as g:
        n, m = map(int, f.readline().split()[2:])
        assert variables >= n
        header = f"p cnf {variables} {m+len(clauses)}\n".encode("ascii")
        g.write(header)
        shutil.copyfileobj(f, g, 1024**2)
        for row in clauses:
            assert row and all(0 < abs(i) <= variables for i in row)
            g.write((" ".join(map(str, row))+" 0\n").encode("ascii"))
    with src.open("rb") as f, dst.open("rb") as g:
        next(f)
        assert next(g) == header
        while chunk := f.read(1024**2):
            assert g.read(len(chunk)) == chunk
        for row in clauses:
            assert list(map(int, next(g).split())) == [*row, 0]
        assert not g.read(1)


def pinned(base, path, meta, star):
    pins = meta["representatives"][star]["units"]
    assert len(pins) == len(set(map(abs, pins))) == 22
    extend(base, path, 212075, [(x,) for x in pins])


def selectors(groups):
    n = 212379
    out = []
    for rows in groups:
        choices = []
        for pins in rows:
            n += 1
            choices.append(n)
            assert len(pins) == 28 and all(abs(x) <= 212075 for x in pins)
            out.extend((-n, x) for x in pins)
        out.append(tuple(choices))
    assert n == 212625 and len(out) == 6892
    return out


def audit_selectors(path, groups):
    """Decode the suffix by selector, not by running the writer a second time."""
    with path.open("rb") as f:
        assert next(f) == b"p cnf 212625 1104572\n"
        body = f.read()
    assert sha256(body).hexdigest() == BODY09
    lines = iter(body.rsplit(b"\n", 6893)[1:-1])
    cursor = 212379
    for layer in groups:
        names = []
        for reference in layer:
            cursor += 1
            names.append(cursor)
            row = []
            for _ in range(28):
                guard, x, end = map(int, next(lines).split())
                assert guard == -cursor and end == 0
                row.append(x)
            assert sorted(row) == reference
        assert list(map(int, next(lines).split())) == [*names, 0]
    assert cursor == 212625 and next(lines, None) is None


def strengthen(base, wires, hub, meta):
    parent = base.with_name("star09.cnf")
    pinned(base, parent, meta, 9)
    assert sha256(parent.read_bytes()).hexdigest() == PARENT09
    shutil.copyfile(base.with_suffix(".wires.json"), parent.with_suffix(".wires.json"))
    enc = Encoder(*CASE.make())
    assert wires == enc.C.inputs
    enc.C.n = 212075
    enc.C.clauses.clear()
    assert append_constraints(enc, CASE) == 16
    assert enc.C.n == 212379 and len(enc.C.clauses) == 1520
    erased = base.with_name("splice.cnf")
    extend(parent, erased, enc.C.n, enc.C.clauses)
    assert audit_splice(CASE, parent, erased) == (16, 1520)
    groups = layers(enc, hub, wires)
    selected = base.with_name("project.cnf")
    extend(erased, selected, 212625, selectors(groups))
    audit_selectors(selected, groups)
    print("PROJECTION PASS  66 + 66 + 57 + 57 extensions  28 literals each", flush=True)
    return selected


def leaf(path, base, nine, meta, row):
    if row["star"] == 9:
        bits = row["branch"]
        units = [(x if b == "1" else -x,) for x, b in zip(PAIR, bits)]
        extend(nine, path, 212625, units)
    else:
        pinned(base, path, meta, row["star"])
    with path.open("rb") as f:
        assert f.readline().split() == [b"p", b"cnf", str(row["variables"]).encode(),
                                        str(row["clauses"]).encode()]
    assert sha256(path.read_bytes()).hexdigest() == row["cnf"], row["stream"]
    return path
