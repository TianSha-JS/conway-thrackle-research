"""Order 20, excess one. No ledgers, graphics, external proofs or solver imports."""
from collections import Counter
from itertools import combinations

from .bipartite19 import two_color
from .census import census, reconstruct
from .graphs import listing
from .guards import ready


def partitions():
    """Direct route. The shortest cycle has length at least six."""
    keys = set()
    for a in range(1, 21 // 3 + 1, 2):
        for b in range(max(a, 6 - a), (21 - a) // 2 + 1, 2):
            keys.add(f"t_{a}_{b}_{21 - a - b}")
    for length in range(1, 21 - 12 + 1, 2):
        for p in range(6, (21 - length) // 2 + 1, 2):
            keys.add(f"d_{p}_{21 - length - p}_{length}")
    return keys


def display_order(g):
    if g.kind == "t":
        return (0, *g.dims)
    p, q, length = g.dims
    return (1, length, p, q)


def adjacency_route():
    """Start from the general census. Recover chains before checking colors."""
    ready()
    if not __debug__:
        raise ValueError("Run without -O or -OO. Chain checks require assertions.")
    cases = list(listing(20))
    names = {g.name for g in cases}
    if len(cases) != 71 or len(cases) != len(names) or names != census(20):
        raise ValueError("the general core enumerations disagree or repeat a case")
    retained = []
    for g in cases:
        ready()
        edges, rotations = g.make()
        if reconstruct(20, edges, rotations) != (g.name, g.orbit):
            raise ValueError(f"chain reconstruction failed for {g.name}")
        parts = two_color(edges, n=20)
        cycles = (sorted(a + b for a, b in combinations(g.dims, 2))
                  if g.kind == "t" else list(g.dims[:2]))
        if (parts is not None) != all(k % 2 == 0 for k in cycles):
            raise ValueError(f"coloring disagrees with cycle parity for {g.name}")
        if parts is not None:
            retained.append((g, edges, rotations, parts, cycles))
    return len(cases), retained


def classify():
    """Identify the full set first. Apply the separate length test afterwards."""
    direct = partitions()
    parent_count, graphs = adjacency_route()
    if len(graphs) != len(direct) or {g.name for g, *_ in graphs} != direct:
        raise ValueError("odd partitions and the colored graphs differ")
    counts = Counter()
    rows = []
    for g, edges, rotations, parts, cycles in sorted(graphs, key=lambda item: display_order(item[0])):
        counts[g.kind] += 1
        p, q, h = g.dims
        lobes = [p + q, p + h] if g.kind == "t" else [p + 2*h, q]
        if g.orbit or min(lobes) < 6 or any(x % 2 for x in lobes):
            raise ValueError(f"inconsistent rotation or lobe lengths for {g.name}")
        rows.append(dict(id=f"20-{g.kind.upper()}{counts[g.kind]:02d}", case=g.name,
                         n=20, m=21, orbit=g.orbit, lengths=list(g.dims), cycles=cycles,
                         edges=[list(e) for e in edges],
                         rotations={str(u): seq for u, seq in rotations.items()},
                         parts=parts, wedge=lobes, w22=(sum(lobes) <= 22)))
    if counts != {"t": 10, "d": 9}:
        raise ValueError(f"unexpected families: {counts}")
    return parent_count, rows
