"""Two linked poles of Theta(2,10,10). Derive the domain before reading any claims."""
from collections import Counter
from itertools import combinations, product

from .bipartite19 import classify
from .census import reconstruct
from .graphs import parse
from .guards import ready
from .insertion21 import Map
from .poles19 import bit_action, constraints, fields, joint
from .theta19 import actions, paths

CASE = parse("t_2_10_10")
SUPPORT = "t_2_8_10"
H = (0, 1, 2, 11, 12, 21)
NEXT = (3, 10, 13, 20)
PAIR = (-2, 28)
BRANCHES = ("00", "01", "11")
LOCAL = [(0, 1), (1, 2), (0, 3), (4, 2), (0, 5), (6, 2)]
ROT = {0: [0, 2, 4], 2: [1, 5, 3]}


def windows(case):
    """Remove both internal vertices of each actual three-edge segment and trace the result."""
    assert case == CASE
    edges, turns = case.make()
    rows = []
    for arm in paths(case):
        for i, middle, j in zip(arm, arm[1:], arm[2:]):
            u, v = edges[middle]
            x, y = edges[i][0], edges[j][1]
            assert edges[i][1] == u and edges[j][0] == v and len({x, u, v, y}) == 4
            assert all(sum(t in e for e in edges) == 2 for t in (u, v))
            assert all(set(e) != {x, y} for e in edges)
            keep = [k for k in range(22) if k not in (i, middle, j)]
            left = [k for k in range(21) if k not in (u, v)]
            small = [(left.index(a), left.index(b)) for a, b in [edges[k] for k in keep] + [(x, y)]]
            rot = {left.index(k): [keep.index(h) if h in keep else len(keep) for h in ray]
                   for k, ray in turns.items()}
            assert reconstruct(19, small, rot) == (SUPPORT, 1)
            rows.append(dict(triple=[i, middle, j], removed=[u, v], joined=[x, y]))
    assert len(rows) == 16 and len({r["triple"][1] for r in rows}) == 16
    return rows


def signature(p, directions):
    """In each row, signed entries are 1-based LOCAL edge numbers."""
    return tuple(tuple((j + 1) * p.s[i, j] * directions[i] * directions[j]
                       for j in row[::directions[i]]) for i, row in enumerate(p.orders))


def inserted():
    """Grow the six-edge tree by face walks. Keep each completed map live for step seven."""
    m = Map()
    side = (1, 1, 1, -1, 1, -1)

    def grow(i):
        if i == 6:
            p = m.pattern()
            for v, turn in ROT.items():
                ring = p.rot[v]
                start = ring.index(turn[0])
                if ring[start:] + ring[:start] != turn:
                    return
            assert p.genus() == 0
            yield signature(p, side), m
            return
        x, y = LOCAL[i][::side[i]]
        assert y not in m.slots
        first = slot = m.slots[x]
        while True:
            for _ in m.insert(x, y, slot=slot):
                yield from grow(i + 1)
            slot = m.cw[slot]
            if slot == first:
                break

    yield from grow(1)


def value(signed, tag):
    op, i, j, *other = tag
    if op == "s":
        assert (j+1 in signed[i]) != (-j-1 in signed[i])
        return j+1 in signed[i]
    assert op == "o"
    sequence = list(map(abs, signed[i]))
    return sequence.index(j+1) < sequence.index(other[0]+1)


def mapping(labels, tag):
    return (tag[0], *(labels[i] for i in tag[1:]))


def text(bits):
    return "".join("1" if b else "0" for b in bits)


def transform(state, action):
    return tuple(state[i] ^ flip for i, flip in action)


def coverage(meta):
    ready()
    assert __debug__ and CASE.n == 21 and CASE.orbit == 1 and meta["case"] == CASE.name
    edges, turns = CASE.make()
    assert turns == {0: [0, 2, 12], 1: [1, 21, 11]}
    assert tuple(e for a in paths(CASE) for e in (a[0], a[-1])) == H == tuple(meta["labels"])
    assert tuple(i for a in paths(CASE)[1:] for i in (a[1], a[-2])) == NEXT
    rename = {}
    assert [tuple(rename.setdefault(v, len(rename)) for v in edges[i]) for i in H] == LOCAL
    assert {rename[v]: [H.index(e) for e in t] for v, t in turns.items()} == ROT
    target, = (r for r in classify() if r["id"] == "T03")
    assert target["case"] == SUPPORT == meta["support"]["case"]
    assert tuple(target["wedge"]) == (10, 12) and target["w22"]
    tags = list(fields(LOCAL))
    assert list(map(list, tags)) == meta["keys"]
    assert Counter(k[0] for k in tags) == {"s": 8, "o": 14}
    tables = list(constraints(LOCAL, ROT))
    assert len(tables) == 15
    states = set()
    for model in joint(tables, {}):
        bits = tuple(model[t] for t in tags)
        assert model.keys() == set(tags) and bits not in states
        states.add(bits)
    by_word = {}
    for signed, _ in inserted():
        word = tuple(value(signed, tag) for tag in tags)
        assert word not in by_word
        by_word[word] = signed
    assert states == by_word.keys() and len(states) == 52

    physical = [mapping(H, t) for t in tags]
    group = list(actions(CASE))
    transforms = [bit_action(physical, p, m) for p, m in group]
    assert len(set(transforms)) == len(group) == 4
    unseen = states.copy()
    blocks = []
    while unseen:
        rep = min(unseen)
        block = {transform(rep, t) for t in transforms}
        assert rep in block and block <= unseen
        unseen -= block
        blocks.append([text(s) for s in sorted(block)])
    assert Counter(map(len, blocks)) == {4: 12, 2: 2}
    assert [b[0] for b in blocks] == [r["pattern"] for r in meta["representatives"]]

    # The reflection fixes this six-edge state. Its action on the two extra signs
    # (the first is negated) exchanges the bits, so 10 has representative 01.
    s = tuple(b == "1" for b in blocks[9][0])
    reversal, = [(p, m) for p, m in group if p[0] == (1, True) and p[2] == (11, True)]
    assert reversal[1] and transform(s, bit_action(physical, *reversal)) == s
    swap = bit_action([("s", 0, 3), ("s", 1, 10)], *reversal)
    for x, y in product((False, True), repeat=2):
        a, b = transform((not x, y), swap)
        assert (not a, b) == (y, x)
    assert tuple(sorted({min(x+y, y+x) for x, y in product("01", repeat=2)})) == BRANCHES
    return blocks, by_word[s], windows(CASE)
