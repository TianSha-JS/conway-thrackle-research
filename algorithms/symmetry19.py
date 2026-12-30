"""Order-19 dumbbells and T07. Emit the original sign selectors and check all their orbits."""
from itertools import product
import json
from .dumbbells19 import TARGETS
from .theta19 import BRIDGE, actions as theta_actions


def selectors(case, inputs):
    p, q, k = case.dims
    if case.name == BRIDGE:
        assert (p, q, k) == (6, 6, 8)
        yield (inputs["s", 12, 19],)
        # The first edges of the two short paths share a vertex. Pair each
        # first edge with the opposite path's last edge, as in the archived CNF.
        pairs = [(inputs["s", 0, 11], -inputs["s", 5, 6]),
                 (inputs["s", 1, 7], -inputs["s", 4, 10]),
                 (inputs["s", 2, 8], -inputs["s", 3, 9])]
    else:
        assert case.name in TARGETS
        right = p + k
        yield (inputs["s", p, right - 1],)
        if p != q:
            return
        pairs = [(inputs["s", i, right+i], inputs["s", p-1-i, right+p-1-i])
                 for i in range(p//2)]
    for j, (u, v) in enumerate(pairs):
        for signs in product((1, -1), repeat=j):
            # If earlier pairs agree, prohibit (-,+) at this position.
            yield (u, -v, *(d*x for pair, d in zip(pairs, signs) for x in pair))


def edge_actions(case):
    """Construct the group on oriented chains, verify incidence and both rotations."""
    if case.name == BRIDGE:
        yield from theta_actions(case)
        return
    p, q, k = case.dims
    edges, rotations = case.make()
    for back, swap in product((0, 1), range(1 + (p == q))):
        starts = (p+k, p, 0) if swap else (0, p, p+k)
        action = [(base + (size-1-i if reverse else i), reverse)
                  for base, size, reverse in zip(starts, (p, k, q), (back, swap, back))
                  for i in range(size)]
        assert sorted(a for a, _ in action) == list(range(20))
        vertices = {}
        for (x, y), (a, reverse) in zip(edges, action):
            u, v = edges[a]
            if reverse:
                u, v = v, u
            assert vertices.setdefault(x, u) == u and vertices.setdefault(y, v) == v
        assert set(vertices) == set(vertices.values()) == set(range(19))
        mirrors = set()
        for v, cycle in rotations.items():
            seq = rotations[vertices[v]]
            a, b, c = (seq.index(action[i][0]) for i in cycle)
            assert {a, b, c} == {0, 1, 2}
            mirrors.add((b - a) % 3 != 1)
        mirror, = mirrors
        yield action, mirror


def audit_orbits(case, keys, clauses):
    """Check the read-back clauses, independently of the selector builder."""
    edges, _ = case.make()
    used = sorted({abs(x) for row in clauses for x in row})
    assert 1 <= len(used) <= 9
    signs = {i: tuple(label[1:]) for i, label in keys if i in used and label[0] == "s"}
    assert set(signs) == set(used)
    lookup = {pair: i for i, pair in signs.items()}
    assert len(lookup) == len(used)
    assert all(a < b and set(edges[a]).isdisjoint(edges[b]) for a, b in lookup)
    transforms = []
    for action, mirror in edge_actions(case):
        mapping = {}
        for i, (a, b) in signs.items():
            (f, rev1), (g, rev2) = action[a], action[b]
            j = lookup[min(f, g), max(f, g)]
            mapping[j] = (i, mirror ^ rev1 ^ rev2 ^ (f > g))
        assert set(mapping) == set(used)
        transforms.append([mapping[i] for i in used])

    def allowed(bits):
        values = dict(zip(used, bits))
        return all(any(values[abs(i)] == (i > 0) for i in clause) for clause in clauses)

    reps = set()
    for bits in product((0, 1), repeat=len(used)):
        values = dict(zip(used, bits))
        orbit = {tuple(values[i] ^ neg for i, neg in tr) for tr in transforms}
        assert bits in orbit
        rep, = [r for r in orbit if allowed(r)]
        reps.add(rep)
    return dict(bits=len(used), trials=2**len(used), group=len(transforms),
                kept=len(reps), select=len(clauses))


def audit_selector(case, wires, middle, final, row):
    with middle.open("rb") as before, final.open("rb") as after:
        a, b = before.readline().split(), after.readline().split()
        assert a[:3] == b[:3] == [b"p", b"cnf", str(row["variables"]).encode()]
        while block := before.read(1 << 18):
            assert after.read(len(block)) == block
        clauses = []
        for line in after:
            *lits, end = map(int, line.split())
            assert lits and end == 0 and all(1 < abs(x) <= row["variables"] for x in lits)
            clauses.append(lits)
    assert int(a[3]) + len(clauses) == int(b[3]) == row["clauses"]
    info = audit_orbits(case, json.loads(wires.read_bytes())["vars"], clauses)
    assert all(row[k] == v for k, v in info.items())
    print(f"ORBIT PASS  {case.name}  {info['trials']} assignments  {info['kept']} representatives")
