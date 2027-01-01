# Conway’s thrackle conjecture · An edge bound through 22 vertices

**English** · [简体中文](BOUND22.zh-CN.md)　|　[Proof](proofs/bound22.md) · [Reproduction](verification/bound22.md) · [Dependencies](certificates/BOUND22.md) · [Evidence](RESULTS.md)

[v0.9](README.md) · **TianSha**　·　**v0.6**　·　[Source available · MITNC-1.0](LICENSE)

**Theorem**　In a finite simple plane thrackle on at most 22 vertices, the number of edges exceeds the number of vertices by at most one.

$$
n\le 22\quad\Longrightarrow\quad m\le n+1.
$$

Here $n$ counts vertices and $m$ counts edges. In a thrackle, adjacent edges meet only at their common endpoint and independent edges cross exactly once. The bound includes non-bipartite and disconnected graphs. Conway’s conjecture asks for $m\le n$. This result leaves $m=n+1$ open. The general conjecture remains unresolved.

## Why only two shapes remain

With at least two extra edges, take a connected leafless core and count the maximal chains through degree-two vertices. Deleting a longest chain leaves one extra edge. By [the general bound through order 18](proofs/eighteen.md) at least 20 edges survive. The core has at most 24 edges and at most six chains. This forces exactly six chains, each four edges long. Only two patterns connect the four branch vertices.

| 22 vertices, 24 edges | Delete the dashed chain and its three internal vertices · 19 vertices, 20 edges |
|:---:|:---:|
| ![Each edge of K4 becomes a path of four edges](diagrams/22/k4.svg) | ![Deleting AB exposes the theta graph T06](diagrams/22/k4-t06.svg) |
| **First shape · Subdivision of K₄** | Delete AB to get [T06 · Θ(4,8,8)](proofs/thetas.md) |
| ![Two doubled pairs and a matching, each edge subdivided](diagrams/22/double.svg) | ![Deleting BD exposes the dumbbell D05](diagrams/22/double-d05.svg) |
| **Second shape · Two doubled pairs** | Delete BD to get [D05 · D(8,8,4)](proofs/dumbbells.md) |

The diagrams show adjacency only. Both endpoints of the deleted chain remain. A thrackle drawing would restrict to a drawing of the indicated subgraph, contradicting the respective exclusions. The [proof](proofs/bound22.md) includes larger figures and the [vertex maps](certificates/BOUND22.md) identify every surviving edge.

## Reproduce from source

Extract this source tree in a writable directory. No older download, private file or original proof volume is needed. Install the tools separately. Once installed they can run offline. Start in the directory containing `reproduce.py`.

**Inspect the classification and inputs.** Use 64-bit Python 3.12 with the standard library. The first command recovers both shapes, both subgraphs and the four diagrams. The second rebuilds and audits all 296 formulas. Neither starts a solver.

~~~sh
python -B reproduce.py --classify22
python -B reproduce.py --audit22
~~~

**Recompute every finite premise.** Add [Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) and [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical). This command builds the checker, regenerates the inputs, solves them and checks each text LRAT proof.

~~~sh
python -B reproduce.py --independent22 --cache proof-cache
~~~

| Stage | Inputs | Purpose |
|---|---:|---|
| Through 16, then 17 and 18 | 188 + 49 + 54 | General order-18 bound |
| D05 | 1 | Both smaller supports already occur among the 49 |
| T06 | 4 | Together cover 978 necessary states |
| **Total** | **296** | Each requires an accepted proof |

The [guide](verification/bound22.md) also explains the 105-input route using H16 and W22 from the literature, cache replay, hardware and troubleshooting. The older `--independent19` command covers bipartite graphs only and cannot supply the general bound through order 18.

**Evidence.** The [records](RESULTS.md) distinguish source checks from historical proofs. Input audits cannot establish unsatisfiability. A successful end-to-end recomputation of all 296 proofs is still unconfirmed. [Lean](lean/README.md) checks discrete implications and the checker core. Review the graph reductions and the geometric necessity of the clauses in the written argument.

## Earlier results and citation

[Order 17](proofs/README.md) · [Order 18](proofs/eighteen.md) · [Bipartite order 19 and the 16 cases](BIPARTITE19.md) · [Offline gallery](diagrams/19/index.html) · [References](REFERENCES.md) · [Citation](CITATION.cff)
