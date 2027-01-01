"""Star 09: require each of four seven-edge projections separately.
The fixed-face builder and incremental insertion auditor compare complete signed rows.
"""
from itertools import combinations

from .patterns import Pattern
from .theta21 import H, NEXT, LOCAL, ROT, inserted, signature, value


def ribbon(edges, signed):
    return Pattern(edges, [[abs(v)-1 for v in row] for row in signed],
                   {(i, abs(v)-1): 1 if v > 0 else -1
                    for i, row in enumerate(signed) for v in row}, ROT)


def walk_layer(hub, h):
    """Route an outward leaf through previously unvisited required edge labels."""
    faces = list(ribbon(LOCAL, hub).faces())
    owner = {dart: i for i, face in enumerate(faces) for dart in face}
    start = owner[h, 0 if h % 2 else len(hub[h]), 1 if h % 2 else -1]

    def walk(face, needed):
        if not needed:
            yield ()
            return
        for i, k, sign in faces[face]:
            if i in needed:
                for rest in walk(owner[i, k, -sign], needed - {i}):
                    yield ((i, k, sign),) + rest

    for route in walk(start, set(range(6)) - {h}):
        rows = [list(row) for row in hub] + [[]]
        for i, k, sign in route:
            rows[i].insert(k, -7 * sign)
            rows[6].append(sign * (i+1))
        # A dual-face walk can revisit a face with interleaved endpoints.
        # Keep exactly the spherical completions of the signed rotation system.
        if ribbon(LOCAL + [(h+1, 7)], rows).genus() == 0:
            yield rows


def literal_row(encoder, h, rows):
    """The new path edge at the far pole has the reverse graph orientation."""
    ids = H + (NEXT[h-2],)
    side = (1,)*6 + ((-1)**h,)
    found = set()
    for i, row in enumerate(rows):
        seq = [abs(v)-1 for v in row]
        for j, v in zip(seq, row):
            if 6 in (i, j):
                found.add(side[i]*side[j]*(1 if v > 0 else -1)*encoder.s[ids[i], ids[j]])
        for j, k in combinations(seq, 2):
            if 6 in (i, j, k):
                found.add(side[i]*encoder.less[ids[i], ids[j], ids[k]])
    assert len(set(map(abs, found))) == len(found) == 28
    return sorted(found)


def independent_layers(hub, wires):
    """Rebuild from a single segment. Read literals from serialized CNF wire names."""
    out = [[] for _ in NEXT]
    matches = 0
    for base, mesh in inserted():
        if base != hub:
            continue
        matches += 1
        for k, extra in enumerate(NEXT):
            labels = H + (extra,)
            columns = [(n, (tag[0], *(labels.index(i) for i in tag[1:])))
                       for tag, n in wires.items()
                       if extra in tag[1:] and set(tag[1:]) <= set(labels)]
            assert len(columns) == 28
            for _ in mesh.insert(k+3, 7):
                p = mesh.pattern()
                assert p.genus() == 0
                z = signature(p, (1, 1, 1, -1, 1, -1, (-1)**k))
                out[k].append(sorted(n if value(z, t) else -n for n, t in columns))
    assert matches == 1
    return [sorted(layer) for layer in out]


def layers(encoder, hub, wires):
    result = [sorted(literal_row(encoder, h, row) for row in walk_layer(hub, h))
              for h in range(2, 6)]
    assert list(map(len, result)) == [66, 66, 57, 57]
    assert all(len(set(map(tuple, layer))) == len(layer) for layer in result)
    assert result == independent_layers(hub, wires)
    return result
