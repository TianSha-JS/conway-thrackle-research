# Edge bounds for thrackles of arbitrary order

**English** · [简体中文](README.zh-CN.md)　|　[Proof](proofs/global.md) · [Premise index](certificates/GLOBAL.md) · [Reproduce](verification/global.md) · [Evidence](RESULTS.md) · [References](REFERENCES.md)

**TianSha**　·　**v1.0**　·　[Source available · MITNC-1.0](LICENSE)

Given a finite simple graph with a standard plane thrackle drawing, how many edges can it have? Write $n$ for vertices, $m$ for edges, and set $\chi=2$ for bipartite graphs, $1$ otherwise. Our argument uses the [stated geometric and computational inputs](proofs/global.md) and gives

$$
\boxed{1347m\le\max\{1347n,\ 1604n-1640\chi\}.}
$$

**If the graph has no simple 12-cycle**, we also obtain

$$
21m\le\max\{21n,\ 25(n-\chi)\}.
$$

For example, with 100 vertices the first bound permits at most 117 edges in a non-bipartite graph and 116 in a bipartite one. The conjecture would allow at most 100. These are upper bounds, with no assertion of attainment. The general conjecture remains open here.

[![How the finite results lead to a global bound](diagrams/global/chain.svg)](diagrams/global/index.html)

**[Explore the offline atlas](diagrams/global/index.html)**　After extraction, open `diagrams/global/index.html` in a browser. Follow the two sides of a twisted band, compress a chain, highlight shared edges, inspect the row counts and compare integer upper bounds. Switch languages at any time. The [dual diagram](diagrams/global/dual.svg) explains how an adjacent pair of faces gives one edge.

## What you can verify

Use a writable extraction and 64-bit Python 3.12. No Git history or earlier download is needed. In the folder containing `reproduce.py`, start with

~~~sh
python -B -S reproduce.py --audit-global
~~~

This checks [39,911 integer rows](certificates/long-faces.csv) and [22 integer partitions of eight](certificates/octagons.csv), then compares the rebuilt atlas. The full table is generated on request. It is not a list of drawings.

| Goal | Command in the repository root |
|---|---|
| Export all rows to a new directory | `python -B -S reproduce.py --audit-global --out runs/global` |
| Also check symbolic arithmetic with Lean 4.36.0 | `python -B -S reproduce.py --audit-global --lean` |
| Also audit the earlier finite inputs, without solving | `python -B -S reproduce.py --audit-global --inputs` |
| Recompute the local finite proofs assuming H16 and W22 | `python -B -S reproduce.py --rebuild-global` |

The last command requires Lean, Lake, a native toolchain, CaDiCaL with textual LRAT output, and sufficient storage for a proof cache. Read the [reproduction guide](verification/global.md) before starting it. The source distribution omits all large proof volumes. The full recomputation has not been timed or run end to end for v1.0.

## How to read the result

- The [written argument](proofs/global.md) explains how the geometric inputs give the arithmetic hypotheses and why the [21-vertex exclusion](THETA21.md) eliminates the error term.
- [Lean](lean/README.md) checks row inequalities, summation, and numerical restoration of leaves and components under explicit hypotheses. The [finite proof checks](verification/global.md) are separate. There is no end-to-end formalization of plane drawings.
- [Filković](https://arxiv.org/abs/2612.39642v1) supplies external lemmas and finite exclusions. [Song](https://hexagonmath.org/2612.11292v1) reports a slightly smaller asymptotic coefficient, $568/477$, by a related approach. We present our derivation of $1604/1347$ without a record or priority claim. See [comparison and scope](REFERENCES.md).

## Earlier results and project information

[21 vertices](THETA21.md) · [20-vertex thetas](THETAS20.md) · [20-vertex atlas](diagrams/20/index.html) · [Bound through 22](BOUND22.md) · [Bipartite through 19](BIPARTITE19.md) · [18 vertices](proofs/eighteen.md) · [17 vertices](proofs/README.md) · [Roadmap](ROADMAP.md) · [Cite](CITATION.cff)

Eleven order-20 bipartite candidates remain outside the finite exclusions in this repository. This release does not provide a classification at order 21.
