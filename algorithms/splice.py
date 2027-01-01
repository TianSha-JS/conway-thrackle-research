"""Three-edge reduction. The audit is independent of the builder.

At order 18 use H16. At order 19 check every shortened target explicitly.
"""
from itertools import product
import json


def append_constraints(encoder, case):
    """Read each path in the direction of its middle edge."""
    graph = encoder.E
    circuit = encoder.C
    count = 0
    for b, (u, v) in enumerate(graph):
        if len(encoder.at[u]) != 2 or len(encoder.at[v]) != 2:
            continue
        a, c = sum(encoder.at[u]) - b, sum(encoder.at[v]) - b
        x, y = sum(graph[a]) - u, sum(graph[c]) - v
        if x == y or set(encoder.at[x]).intersection(encoder.at[y]):
            continue
        count += 1
        errors = []
        for h in range(len(graph)):
            if h in (a, b, c):
                continue
            left = encoder.before(a, c, h) * (1 if graph[a][1] == u else -1)
            right = encoder.before(c, h, a) * (1 if graph[c][0] == v else -1)
            circuit.n += 1
            j = circuit.n
            # j iff both or neither of the discarded arms meet h.
            circuit.clauses.extend([(left, right, j), (-left, -right, j),
                                    (left, -right, -j), (-left, right, -j)])
            errors.append(j)
        if case.kind == "d":
            circuit.clauses.append(tuple(errors))
        else:
            for j in errors:
                circuit.clauses.append(tuple(i for i in errors if i != j))
    return count


def _bridge_free(edges):
    for skip, (start, end) in enumerate(edges):
        reached = {start}
        for _ in edges:
            for i, edge in enumerate(edges):
                if i != skip and reached.intersection(edge):
                    reached.update(edge)
        if end not in reached:
            return False
    return True


def _header(stream):
    p, cnf, variables, clauses = stream.readline().split()
    assert (p, cnf) == (b"p", b"cnf")
    return int(variables), int(clauses)


def audit_splice(case, prefix, final):
    """Check the exact prefix, then the suffix using RETAINED intersections."""
    edges, _ = case.make()
    assert len(edges) == case.n + 1
    from .theta19 import BRIDGE
    assert (case.n == 18 or (case.n == 19 and (case.kind == "d" or case.name == BRIDGE))
            or case.name == "t_2_10_10")
    triples = []
    assert case.kind in ("t", "d")
    if case.kind == "t":
        assert _bridge_free(edges)
    variables = json.loads(prefix.with_suffix(".wires.json").read_bytes())["vars"]
    inputs = {tuple(label): i for i, label in variables}
    assert len(inputs) == len(variables)
    with prefix.open("rb") as src, final.open("rb") as dst:
        n, m = _header(src)
        total, length = _header(dst)
        while chunk := src.read(262144):
            assert dst.read(len(chunk)) == chunk

        def kept(e, outer, other, junction):
            if set(edges[e]).intersection(edges[other]):
                return -1
            a, b = sorted((other, junction))
            literal = inputs["o", e, a, b]
            return literal if (other < junction) == (edges[e][0] == outer) else -literal

        def clause():
            nonlocal consumed
            *lits, zero = map(int, next(dst).split())
            assert zero == 0 and all(0 < abs(i) <= total for i in lits)
            consumed += 1
            return lits

        consumed = windows = 0
        fresh = n
        for mid, middle in enumerate(edges):
            ends = [[j for j, e in enumerate(edges) if j != mid and v in e] for v in middle]
            if any(len(row) != 1 for row in ends):
                continue
            first, last = [row[0] for row in ends]
            x, y = [next(p for p in edges[j] if p != v)
                    for j, v in zip((first, last), middle)]
            if x == y or any(set(edge) == {x, y} for edge in edges):
                continue
            assert len({x, y, *middle}) == 4
            windows += 1
            triples.append([first, mid, last])
            flags = []
            for h, edge in enumerate(edges):
                if h in (first, mid, last):
                    continue
                fresh += 1
                flags.append(fresh)
                u = kept(first, x, h, last)
                v = kept(last, y, h, first)
                need = int(x not in edge and y not in edge)
                block = [clause() for _ in range(4)]
                keys = sorted({abs(u), abs(v)} - {1})
                assert all(1 < i <= n for i in keys)
                for values in product((False, True), repeat=len(keys)):
                    assignment = {1: True, **dict(zip(keys, values))}

                    def sat(lit):
                        return assignment[abs(lit)] == (lit > 0)

                    error = int(sat(u)) + int(sat(v)) != need
                    for guess in (True, False):
                        assignment[fresh] = guess
                        assert all(abs(j) in assignment for row in block for j in row)
                        assert all(any(map(sat, row)) for row in block) == (error == guess)
            assert len(flags) == case.n - 2
            if case.kind == "t":
                for flag in flags:
                    assert sorted(clause()) == [k for k in flags if k != flag]
            else:
                assert sorted(clause()) == flags
        assert windows > 0 and fresh == total and consumed == length - m and dst.read() == b""
        if case.kind == "t" and case.n == 18:
            assert (windows, consumed) == (13, 1040)
        premise = "H16"
        if case.name == "t_2_10_10":
            from .theta21 import windows as shorten21
            assert triples == [w["triple"] for w in shorten21(case)]
            assert (len(triples), consumed, total - n) == (16, 1520, 304)
            premise = "t_2_8_10 via W22 or a separately replayed direct proof"
        elif case.name == BRIDGE:
            from .theta19 import windows as shorten_theta
            assert triples == [w["triple"] for w in shorten_theta(case)]
            assert (windows, consumed, total - n) == (14, 1190, 238)
            premise = "direct t_4_6_8 and t_6_6_6"
        elif case.n == 19:
            from .dumbbells19 import windows as shorten
            assert triples == [w["triple"] for w in shorten(case)]
            assert (windows, consumed, total - n) == (14, 966, 238)
            premise = "C4 or one of the four order-17 support cases"
        print(f"SPLICE PASS  {case.name}  windows={windows} extra={consumed} requires {premise}", flush=True)
        return windows, consumed
