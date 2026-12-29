"""Enumerate the 56 actual smoothings and identify all smaller graphs."""
from collections import Counter, deque

from .graphs import parse

SUPPORT = ("d_6_6_6", "d_6_8_4", "d_6_10_2", "d_8_8_2")
TARGETS = ("d_6_6_8", "d_6_8_6", "d_6_10_4", "d_8_8_4")
IDS = dict(zip(TARGETS, ("D01", "D02", "D03", "D05")))


def shortened(edges):
    """Recover the cycle lengths by removing the unique path between branches."""
    adj = {}
    for a, b in edges:
        assert a != b and b not in adj.get(a, ())
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    assert len(edges) == 18 and Counter(map(len, adj.values())) == {2: 15, 3: 2}
    x, y = sorted(u for u in adj if len(adj[u]) == 3)
    previous = {x: None}
    queue = deque([x])
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if u not in previous:
                previous[u] = v
                queue.append(u)
    assert len(previous) == 17
    path = [y]
    while path[-1] != x:
        path.append(previous[path[-1]])
    for u, v in zip(path, path[1:]):
        adj[u].remove(v)
        adj[v].remove(u)
    assert all(not adj[v] for v in path[1:-1])

    def cycle(start):
        component = {start}
        todo = [start]
        while todo:
            v = todo.pop()
            assert len(adj[v]) == 2
            for u in adj[v] - component:
                component.add(u)
                todo.append(u)
        return component

    a, b = cycle(x), cycle(y)
    assert not a & b and a | b | set(path) == set(adj)
    return (*sorted((len(a), len(b))), len(path) - 1)


def windows(case):
    """Compare contraction of each physical triple with the chain-length rule."""
    assert case.name in TARGETS
    edges, _ = case.make()
    p, q, k = case.dims
    by_mid = {}
    for i, (base, length) in enumerate(((0, p), (p, k), (p + k, q))):
        for mid in range(base + 1, base + length - 1):
            dims = [p, k, q]
            dims[i] -= 2
            by_mid[mid] = (*sorted((dims[0], dims[2])), dims[1])
    result = []
    for mid, (u, v) in enumerate(edges):
        other = [[j for j, e in enumerate(edges) if j != mid and z in e] for z in (u, v)]
        if any(len(ls) != 1 for ls in other):
            continue
        (i,), (j,) = other
        x, = set(edges[i]) - {u}
        y, = set(edges[j]) - {v}
        assert len({x, u, v, y}) == 4 and not any(set(e) == {x, y} for e in edges)
        rest = [e for a, e in enumerate(edges) if a not in (i, mid, j)]
        a, b, c = shortened(rest + [(x, y)])
        assert by_mid.pop(mid) == (a, b, c) and (i, j) == (mid - 1, mid + 1)
        target = "C4" if 4 in (a, b) else f"d_{a}_{b}_{c}"
        assert target == "C4" or target in SUPPORT
        result.append(dict(triple=[i, mid, j], removed=[u, v], joined=[x, y],
                           lengths=[a, b, c], target=target))
    assert len(result) == 14 and not by_mid
    return result


def reductions():
    table = {name: windows(parse(name)) for name in TARGETS}
    totals = Counter(w["target"] for group in table.values() for w in group)
    assert totals == {"C4": 16, **dict(zip(SUPPORT, [12, 24, 2, 2]))}
    return table
