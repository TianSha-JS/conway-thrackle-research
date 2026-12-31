"""Order-20 odd thetas. Derive the accepted leaf intervals and expand their orbits."""
from collections import Counter
from hashlib import sha256
import json

from .poles19 import reconstruct_blocks

# Graph ID, symmetry order, representative count, initial groups, bisected groups.
PLAN = {
    "t_3_7_11": ("20-T06", 2, 489, 12, (1, 3, 4, 5, 7, 11)),
    "t_3_9_9": ("20-T07", 4, 251, 8, (2, 4, 5)),
}


def partition(name):
    """Half-open intervals. A split parent contributes no proof of its own."""
    code, _, total, groups, split = PLAN[name]
    bounds = [i * total // groups for i in range(groups + 1)]
    parents = list(map(list, zip(bounds, bounds[1:])))
    leaves = []
    for g, (a, b) in enumerate(parents):
        mid = (a + b) // 2
        pieces = [("b27", a, mid), ("c27", mid, b)] if g in split else [("a", a, b)]
        for suffix, lo, hi in pieces:
            leaves.append((f"{code}-g{g:02d}_{suffix}", [g, lo, hi]))
    return parents, leaves


def bitstring(bits):
    return "".join("1" if bit else "0" for bit in bits)


def coverage(case, record, meta, rows):
    assert __debug__ and case.name in PLAN and case.n == 20 and case.orbit == 0
    code, order, total, _, _ = PLAN[case.name]
    edges, turns = case.make()
    assert (record["case"], record["id"], record["orbit"]) == (case.name, code, 0)
    assert meta["id"] == code and meta["case"] == case.name
    assert list(map(list, edges)) == record["edges"]
    assert {str(k): v for k, v in turns.items()} == meta["rotation"] == record["rotations"]
    assert all(set(edges[i]).isdisjoint(edges[j]) for i in turns[0] for j in turns[1])
    a, b, c = case.dims
    assert c * (a+b) - 4 in (104, 106) and (a * (a+b-3)) % 2 == 1
    parents, leaves = partition(case.name)
    assert parents == meta["parent_slices"]
    assert [(r["stream"], r["slice"]) for r in rows] == leaves
    states, blocks = reconstruct_blocks(case, meta, order)
    reps = sorted(blocks)
    assert len(reps) == total and len(states) == 978
    sizes = [len(blocks[k]) for k in reps]
    assert sizes == meta["sizes"]
    assert Counter(sizes) == ({2: 489} if order == 2 else {2: 13, 4: 238})
    # Recover ownership in the original, unquotiented state space.
    owner = {}
    cursor = 0
    for row in rows:
        g, lo, hi = row["slice"]
        assert parents[g][0] <= lo == cursor < hi <= parents[g][1]
        assert row["case"] == case.name and row["id"] == code
        assert row["variables"] == meta["variables"] + hi - lo
        before = len(owner)
        for j in range(lo, hi):
            for state in blocks[reps[j]]:
                key = bitstring(state)
                assert key not in owner
                owner[key] = [row["stream"].removeprefix(code + "-"), j]
        assert len(owner) - before == row["states"]
        cursor = hi
    assert cursor == total and set(owner) == {bitstring(s) for s in states}
    payload = json.dumps(owner, sort_keys=True, separators=(",", ":")).encode("ascii")
    assert sha256(payload).hexdigest() == meta["owner_sha256"]
    print(f"ORBIT COVER PASS  {code}  978 states  {total} orbits  "
          f"{len(parents)} parents  {len(rows)} leaves", flush=True)
    return owner
