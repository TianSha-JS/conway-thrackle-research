"""Integer partitions for the long-face argument. All arithmetic is exact."""
from dataclasses import dataclass
from typing import Iterator

from .guards import ready

CAPS = {14: (0, 0, 2), 16: (0, 3, 5), 18: (3, 5, 7), 20: (5, 8, 10)}
LENGTHS = tuple(range(14, 28, 2))


def pieces(budget: int, cap: int, toll: int, first: int = 1) -> Iterator[tuple[int, ...]]:
    """Unique nondecreasing lists with sum(length + toll) <= budget."""
    yield ()
    for i in range(first, min(cap, budget - toll) + 1):
        for rest in pieces(budget - toll - i, cap, toll, i):
            yield (i,) + rest


@dataclass(frozen=True)
class Row:
    d: int
    hexagons: tuple[int, ...]
    octagons: tuple[int, ...]
    decagons: tuple[int, ...]
    A: int

    def values(self):
        groups = self.hexagons, self.octagons, self.decagons
        a, b, c = map(len, groups)
        h, o, t = map(sum, groups)
        g = self.d - h - o - t
        p = int(self.A > 0 and a+b+c > 0)
        q = self.octagons.count(3) if self.d == 16 else 0
        W = 10*(self.d - 12) - 10*h - 5*o - 2*t
        N = 120 + 20*h + 15*o + 12*t
        R = 420*b - 630*q
        return (g, p, q, W, N, R, 771*W - 49*N - 540*self.A + 1080*(a+b+c+p) - R,
                24*W - N)


def rows(d: int):
    if d not in LENGTHS:
        raise ValueError("expected an even length from 14 through 26")
    ready()
    amax, bmax, cmax = CAPS.get(d, (6, 8, 10))
    for hs in pieces(d, amax, 6):
        rem = d - sum(hs) - 6*len(hs)
        for os in pieces(rem, bmax, 4):
            left = rem - sum(os) - 4*len(os)
            for ts in pieces(left, cmax, 2):
                gap = d - sum(hs) - sum(os) - sum(ts)
                if gap < 9*len(hs) + 5*len(os) + len(ts):
                    continue
                for A in range(left - sum(ts) - 2*len(ts) + 1):
                    yield Row(d, hs, os, ts, A)


def octagons():
    for terms in pieces(8, 8, 0):
        if sum(terms) == 8:
            # Count every 3 as if facing a 16-face, the costliest assignment.
            yield terms, 420*len(terms)-630*terms.count(3)


def ceilings(n: int, bipartite: bool):
    """Integer RHS of the displayed comparisons. No claim of attainment."""
    if type(n) is not int or n < 1 or type(bipartite) is not bool:
        raise ValueError("expected a positive integer and a Boolean")
    chi = 2 if bipartite else 1
    return (6*n//5, max(n, (1604*n - 1640*chi)//1347), max(n, 25*(n-chi)//21), n)
