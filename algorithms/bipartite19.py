"""Reconstruct the 19-vertex bipartite core census without reading any answers."""
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement

from .graphs import listing
from .census import census, reconstruct
from .guards import ready


def even_parameters():
    """Enumerate even-length decompositions of 20, independently of listing()."""
    keys = set()
    for p in range(6, 15, 2):
        for q in range(p, 21 - p, 2):
            l = 20 - p - q
            keys.add(f"w_{p}_{q}" if not l else f"d_{p}_{q}_{l}")
    for a, b, c in combinations_with_replacement(range(2, 17, 2), 3):
        if a + b + c == 20 and a + b >= 6:
            keys.add(f"t_{a}_{b}_{c}")
    return keys


def two_color(edges, n=19):
    """BFS on a simple connected graph. Root vertex 0 is in part A."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n) or u == v or v in adj[u]:
            raise ValueError("bad vertex or repeated edge")
        adj[u].add(v)
        adj[v].add(u)
    color = {0: 0}
    conflict = False
    queue = deque([0])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in color:
                color[v] = 1 - color[u]
                queue.append(v)
            elif color[v] == color[u]:
                conflict = True
    if len(color) != n:
        raise ValueError("disconnected core")
    if conflict:
        return None
    return [[v for v in range(n) if color[v] == i] for i in (0, 1)]


def wedge_lengths(case):
    """Keep the order of the two lobes used in the doubling formula."""
    p, q, *last = case.dims
    if case.kind == "w":
        return [p, q]
    if case.kind == "d":
        return [p + 2 * last[0], q]
    return [p + q, p + last[0]]


def classify():
    """Filter 64 rotation-tagged candidates by their actual adjacency lists."""
    ready()
    cases = list(listing(19))
    ids = {g.name for g in cases}
    if len(cases) != 64 or len(ids) != 64 or ids != census(19):
        raise ValueError("two enumerations of the parent set disagree")
    rows = []
    counts = Counter()
    for g in sorted(cases, key=lambda x: ("wdt".index(x.kind), x.dims)):
        ready()
        edges, rotations = g.make()
        if reconstruct(19, edges, rotations) != (g.name, g.orbit):
            raise ValueError(f"chain reconstruction failed for {g.name}")
        parts = two_color(edges)
        lengths = (sorted(i + j for i, j in combinations(g.dims, 2))
                   if g.kind == "t" else list(g.dims[:2]))
        if (parts is not None) != all(i % 2 == 0 for i in lengths):
            raise ValueError(f"cycle parity differs from BFS for {g.name}")
        if parts is None:
            continue
        counts[g.kind] += 1
        target = wedge_lengths(g)
        if min(target) < 6 or any(k % 2 for k in target):
            raise ValueError(f"invalid wedge for {g.name}")
        rows.append(dict(
            id=f"{g.kind.upper()}{counts[g.kind]:02d}", case=g.name,
            n=19, m=20, orbit=g.orbit, lengths=list(g.dims), cycles=lengths,
            edges=[list(e) for e in edges],
            rotations={str(u): seq for u, seq in rotations.items()},
            parts=parts, wedge=target, w22=(sum(target) <= 22)))
    if counts != {"w": 3, "d": 6, "t": 7} or {r["case"] for r in rows} != even_parameters():
        raise ValueError("the even partitions do not match the bipartite cores")
    if sum(r["w22"] for r in rows) != 8:
        raise ValueError("wrong number of W22 targets")
    return rows
