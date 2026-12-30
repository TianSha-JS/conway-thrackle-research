"""Count chains, enumerate labelled multiplicities, then exhibit actual subgraphs.

The multigraph is only a counting device. Comparisons with the order-19
catalogue use all twenty *original* edges, never smoothed edges.
"""
from collections import Counter
from itertools import combinations, permutations, product

from .graphs import parse

BRANCH = "ABCD"
PAIRS = tuple("".join(p) for p in combinations(BRANCH, 2))
# Columns of the two illustrations. The deletion index is zero-based.
PLATES = {
    "k4": (PAIRS, 0, "T06", "t_4_8_8"),
    "double": (("AB", "AB", "CD", "CD", "AC", "BD"), 5, "D05", "d_8_8_4"),
}


def parameters():
    """(m, longest chain, number of chains) after H18, before any case split."""
    return [(m, length, b + 2)
            for m in range(3, 25) for length in range(1, m + 1) for b in range(1, 5)
            if m - length >= 20 and m <= (b + 2) * length]


def cubic():
    """Loops have already been ruled out by the four-cycle obstruction."""
    for mult in product(range(4), repeat=len(PAIRS)):
        if any(sum(k for e, k in zip(PAIRS, mult) if v in e) != 3 for v in BRANCH):
            continue
        seen = {"A"}
        for _ in range(3):
            for pair, count in zip(PAIRS, mult):
                if count and seen.intersection(pair):
                    seen.update(pair)
        if len(seen) == 4:
            yield mult


def canonical(mult):
    """Try all 24 relabellings of the four branch vertices."""
    table = dict(zip(PAIRS, mult, strict=True))
    return min(tuple(table["".join(sorted(e))] for e in combinations(perm, 2))
               for perm in permutations(BRANCH))


def edge(a, b):
    return tuple(sorted((a, b)))


def segments(paths):
    return [edge(a, b) for p in paths for a, b in zip(p, p[1:])]


def expand(pairs):
    return [(a, *(f"{3*i+j:02d}" for j in (1, 2, 3)), b)
            for i, (a, b) in enumerate(pairs)]


def order19_labels(paths, graph):
    """In order of vertices 0..18 in graphs.Case.make()."""
    # In K4 label the three paths C-D, C-A-D, C-B-D.
    # In the other case walk A-B-A, A-C, C-D-C.
    a, b, c, d, e, f = paths
    if graph == "T06":
        return ["C", "D", *f[1:-1], *b[-2::-1], *c[1:-1], *d[-2::-1], *e[1:-1]]
    if graph == "D05":
        return ["A", *a[1:], *b[-2:0:-1], *e[1:], *c[1:], *d[-2:0:-1]]
    raise ValueError("unknown witness")


def witness(paths, drop, graph, name):
    if len(paths) != 6 or any(len(p) != 5 for p in paths):
        raise ValueError("each of the six chains must have four edges")
    full = segments(paths)
    degree = Counter(v for s in full for v in s)
    if (len(set(full)) != 24 or any(u == v for u, v in full)
            or degree != Counter({**dict.fromkeys(BRANCH, 3),
                                  **{f"{i:02d}": 2 for i in range(1, 19)}})):
        raise ValueError("expected a simple 22-vertex subdivision")
    remaining = set(full) - set(segments([paths[drop]]))
    names = order19_labels(paths, graph)
    target = parse(name)
    mapped = {edge(names[x], names[y]) for x, y in target.make()[0]}
    if (len(names) != len(set(names)) or len(names) != target.n or target.n != 19
            or set(names) != set(degree) - set(paths[drop][1:-1])
            or len(remaining) != 20 or mapped != remaining):
        raise ValueError("deletion does not give the claimed order-19 subgraph")
    return names


def classify(plates=PLATES):
    if parameters() != [(24, 4, 6)]:
        raise ValueError("unexpected chain bounds")
    classes = Counter(canonical(v) for v in cubic())
    diagrams = {}
    for plate, (pairs, drop, idx, name) in plates.items():
        mult = tuple(pairs.count(pair) for pair in PAIRS)
        key = canonical(mult)
        if key not in classes or sum(mult) != 6:
            raise ValueError("unclassified or repeated representative")
        paths = expand(pairs)
        mapping = witness(paths, drop, idx, name)
        diagrams[plate] = dict(paths=paths, deletion=drop, id=idx, case=name,
                               multiplicities=mult, labelled=classes.pop(key), image=mapping)
    if classes or {d["id"]: d["case"] for d in diagrams.values()} != {
            "T06": "t_4_8_8", "D05": "d_8_8_4"}:
        raise ValueError("incomplete classification")
    return diagrams
