"""Rebuild two-star projections, orbits and the physical T04–T06 selector clauses."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
import shutil

from .audit_four import spherical
from .guards import ready
from .theta19 import THETAS, actions, paths


def fields(edges):
    for i, e in enumerate(edges):
        independent = [j for j, f in enumerate(edges) if set(e).isdisjoint(f)]
        for j in independent:
            if i < j:
                yield "s", i, j
        for j, k in combinations(independent, 2):
            yield "o", i, j, k


def constraints(edges, turns):
    """Each bit of mask is a spherical rotation system of this four-edge subset."""
    for ids in combinations(range(6), 4):
        renumber = {}
        sub = tuple(tuple(renumber.setdefault(v, len(renumber)) for v in edges[i]) for i in ids)
        rots = tuple((renumber[u], tuple(ids.index(i) for i in ray if i in ids))
                     for u, ray in turns.items() if sum(i in ids for i in ray) > 2)
        mask, table = spherical(sub, rots)
        columns = [((tag[0], *(ids[j] for j in tag[1:])), table.get(tag, 0))
                   for tag in fields(sub)]
        assert mask and columns
        yield mask, columns


def joint(tables, bits):
    """Intersect the 15 tables, propagate forced columns, then branch on BOTH values."""
    while True:
        pending = []
        counts = Counter()
        before = len(bits)
        for mask, cols in tables:
            free = []
            for key, positive in cols:
                if key in bits:
                    mask &= positive if bits[key] else ~positive
                else:
                    free.append((key, positive))
            if not mask:
                return
            keep = []
            for key, positive in free:
                if not (mask & positive) or not (mask & ~positive):
                    bits[key] = bool(mask & positive)
                else:
                    counts[key] += 1
                    keep.append((key, positive))
            if keep:
                pending.append((mask, keep))
        if not pending:
            yield bits
            return
        tables = pending
        if len(bits) == before:
            break
    key = counts.most_common(1)[0][0]
    for value in (False, True):
        yield from joint(tables, {**bits, key: value})


def bit_action(keys, perm, mirror):
    """Orientation reversal negates comparisons. Swap of a signed pair negates its sign."""
    image = {}
    for old, (kind, i, j, *rest) in enumerate(keys):
        (u, r), (v, s) = perm[i], perm[j]
        if kind == "s":
            target = ("s", min(u, v), max(u, v))
            flip = mirror ^ r ^ s ^ (u > v)
        else:
            w = perm[rest[0]][0]
            target = ("o", u, min(v, w), max(v, w))
            flip = r ^ (v > w)
        assert target not in image
        image[target] = (old, flip)
    assert set(image) == set(keys)
    return tuple(image[k] for k in keys)


def reconstruct_blocks(case, meta, group_order):
    """Shared by orders 19 and 20. The published strings are comparison data only."""
    assert __debug__ and case.name == meta["case"]
    graph, turns = case.make()
    ids = [e for path in paths(case) for e in (path[0], path[-1])]
    local = [graph[i] for i in ids]
    rotations = {u: [ids.index(i) for i in ray] for u, ray in turns.items()}
    tags = list(fields(local))
    keys = [(kind, *(ids[i] for i in ij)) for kind, *ij in tags]
    assert ids == meta["labels"] and list(map(list, keys)) == meta["keys"]
    assert len(keys) == len(set(meta["indices"])) == 27
    assert Counter(k[0] for k in keys) == {"s": 9, "o": 18}
    tables = list(constraints(local, rotations))
    assert len(tables) == 15
    states = set()
    for model in joint(tables, {}):
        ready()
        assert set(model) == set(tags)
        state = tuple(model[t] for t in tags)
        assert state not in states
        states.add(state)
    assert len(states) == 978
    transforms = [bit_action(keys, p, m) for p, m in actions(case)]
    assert len(set(transforms)) == len(transforms) == group_order
    covered = set()
    blocks = {}
    for state in sorted(states):
        orbit = {tuple(state[i] ^ flip for i, flip in action) for action in transforms}
        assert state in orbit and orbit <= states
        rep = "".join("1" if v else "0" for v in min(orbit))
        if rep in blocks:
            assert orbit == blocks[rep]
        else:
            assert covered.isdisjoint(orbit)
            blocks[rep] = orbit
            covered.update(orbit)
    assert covered == states and sorted(blocks) == meta["states"]
    return states, blocks


def coverage(case, meta, rows):
    assert case.name in THETAS[:3]
    order = 2 if case.name == THETAS[1] else 4
    states, blocks = reconstruct_blocks(case, meta, order)
    distribution = Counter(map(len, blocks.values()))
    assert distribution == ({1: 26, 2: 476} if order == 2 else {2: 13, 4: 238})
    assert len(rows) == len(meta["slices"]) == dict(zip(THETAS, (6, 10, 4)))[case.name]
    # Every original (unquotiented) state must occur in exactly one actual shard.
    owners = Counter()
    cursor = 0
    for n, row in enumerate(rows):
        lo, hi = meta["slices"][n]
        assert row["case"] == case.name and row["slice"] == [n, lo, hi]
        assert cursor == lo < hi <= len(blocks)
        physical = [s for key in meta["states"][lo:hi] for s in blocks[key]]
        assert len(physical) == row["states"]
        owners.update(physical)
        cursor = hi
    assert cursor == len(blocks) and owners == Counter(states)
    print(f"ORBIT COVER PASS  {case.name}  {len(states)} states  {len(blocks)} orbits  "
          f"{len(rows)} shards", flush=True)
    return distribution


def clauses(n, indices, states):
    selectors = list(range(n + 1, n + 1 + len(states)))
    assert states and len(indices) == 27
    yield selectors
    for j, var in enumerate(indices):
        yes = [x for x, state in zip(selectors, states) if state[j] == "1"]
        no = [x for x, state in zip(selectors, states) if state[j] == "0"]
        if not yes or not no:
            yield [var if yes else -var]
            continue
        for x in yes:
            yield [-x, var]
        for x in no:
            yield [-x, -var]
        yield [-var, *yes]
        yield [var, *no]


def check_suffix(prefix, final, meta, row, states):
    """By substitution, every assigned representative extends to the exact DIMACS file."""
    n = meta["variables"]
    h = len(states)
    full = (1 << h) - 1
    truth = {k: sum((s[j] == "1") << i for i, s in enumerate(states))
             for j, k in enumerate(meta["indices"])}
    assert len(truth) == 27 and min(truth) > 1 and max(truth) <= n
    truth.update({n + i + 1: 1 << i for i in range(h)})
    with prefix.open("rb") as before, final.open("rb") as after:
        assert before.readline() == f"p cnf {n} {meta['clauses']}\n".encode()
        assert row["variables"] == n + h
        assert after.readline() == f"p cnf {n+h} {row['clauses']}\n".encode()
        while block := before.read(1 << 20):
            assert after.read(len(block)) == block
        count = 0
        for line in after:
            *lits, end = map(int, line.split())
            assert lits and end == 0
            satisfied = 0
            for x in lits:
                satisfied |= truth[abs(x)] ^ (full if x < 0 else 0)
            assert satisfied == full
            count += 1
        assert count and count + meta["clauses"] == row["clauses"]


def bind_prefix(prefix, meta):
    wires = prefix.with_suffix(".wires.json").read_bytes()
    assert sha256(wires).hexdigest() == meta["wires"]
    items = json.loads(wires)["vars"]
    lookup = {tuple(k): i for i, k in items}
    assert len(lookup) == len(items)
    assert [lookup[tuple(key)] for key in meta["keys"]] == meta["indices"]
    assert sha256(prefix.read_bytes()).hexdigest() == meta["cnf"]


def shard(prefix, final, meta, row):
    ready()
    _, lo, hi = row["slice"]
    states = meta["states"][lo:hi]
    suffix = list(clauses(meta["variables"], meta["indices"], states))
    n = meta["variables"] + len(states)
    m = meta["clauses"] + len(suffix)
    with prefix.open("rb") as src, final.open("xb") as dst:
        next(src)
        dst.write(f"p cnf {n} {m}\n".encode())
        shutil.copyfileobj(src, dst, 1 << 20)
        for clause in suffix:
            dst.write((" ".join(map(str, clause)) + " 0\n").encode("ascii"))
    check_suffix(prefix, final, meta, row, states)
    assert sha256(final.read_bytes()).hexdigest() == row["cnf"]
    print(f"SHARD PASS  {row['stream']}  [{lo},{hi})  {row['states']} raw states", flush=True)
    return final
