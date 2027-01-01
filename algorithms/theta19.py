"""Reconstruct the three theta paths, their symmetries and the T07 splices."""
from collections import Counter
from itertools import permutations

from .census import reconstruct
from .graphs import parse

THETAS = ("t_4_4_12", "t_4_6_10", "t_4_8_8", "t_6_6_8")
IDS = dict(zip(THETAS, ("T04", "T05", "T06", "T07")))
SUPPORT = ("t_4_6_8", "t_6_6_6")
BRIDGE = THETAS[-1]


def paths(case):
    """Trace forward from each outgoing ray. Reject unused edges or a cycle."""
    edges, turns = case.make()
    assert ((case.name in (*THETAS, "t_2_10_10") and case.orbit == 1) or
            (case.name in ("t_3_7_11", "t_3_9_9") and case.orbit == 0))
    unused = set(range(len(edges)))
    result = []
    for start in turns[0]:
        arm = []
        i = start
        while True:
            unused.remove(i)
            arm.append(i)
            v = edges[i][1]
            if v == 1:
                break
            i, = [j for j in unused if edges[j][0] == v]
        result.append(arm)
    assert not unused and tuple(map(len, result)) == case.dims
    return result


def actions(case):
    """Return permutations on all oriented edges with a common mirror bit."""
    edges, turns = case.make()
    chains = paths(case)
    for order in permutations(chains):
        if tuple(map(len, order)) != case.dims:
            continue
        for rev in (False, True):
            perm = [i for arm in order for i in (arm[::-1] if rev else arm)]
            assert sorted(perm) == list(range(len(edges)))
            vertex = {}
            for (u, v), j in zip(edges, perm):
                a, b = edges[j][::-1] if rev else edges[j]
                assert vertex.setdefault(u, a) == a and vertex.setdefault(v, b) == b
            assert set(vertex) == set(vertex.values()) == set(range(case.n))
            flips = set()
            for v, cycle in turns.items():
                target = turns[vertex[v]]
                a, b, c = (target.index(perm[i]) for i in cycle)
                assert {a, b, c} == {0, 1, 2}
                flips.add((b - a) % 3 != 1)
            mirror, = flips
            yield [(i, rev) for i in perm], mirror


def windows(case):
    """Physically remove the two internal vertices, relabel, re-trace the graph."""
    assert case.name == BRIDGE
    edges, turns = case.make()
    found = []
    for arm, size in zip(paths(case), case.dims):
        for i, mid, j in zip(arm, arm[1:], arm[2:]):
            u, v = edges[mid]
            x, y = edges[i][0], edges[j][1]
            assert edges[i][1] == u and edges[j][0] == v
            assert len({x, u, v, y}) == 4
            assert all(set(e) != {x, y} for e in edges)
            assert all(sum(t in e for e in edges) == 2 for t in (u, v))
            remaining = [k for k in range(20) if k not in (i, mid, j)]
            vertices = [k for k in range(19) if k not in (u, v)]
            joined = [edges[k] for k in remaining] + [(x, y)]
            smaller = [(vertices.index(a), vertices.index(b)) for a, b in joined]
            rotation = {vertices.index(k): [remaining.index(h) if h in remaining else 17
                                             for h in rays] for k, rays in turns.items()}
            target, orbit = reconstruct(17, smaller, rotation)
            assert target == SUPPORT[0 if size == 6 else 1] and orbit == 1
            found.append(dict(triple=[i, mid, j], removed=[u, v], joined=[x, y], target=target))
    assert Counter(w["target"] for w in found) == {SUPPORT[0]: 8, SUPPORT[1]: 6}
    return found
