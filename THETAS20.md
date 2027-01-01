# Conway’s thrackle conjecture · Two direct exclusions on 20 vertices

**English** · [简体中文](THETAS20.zh-CN.md)　|　[Proof](proofs/thetas20.md) · [Reproduction](verification/order20.md) · [29 shards](certificates/THETAS20.md) · [Evidence](RESULTS20.md)

**TianSha**　·　**v0.8**　·　[Source available · MITNC-1.0](LICENSE)

**Neither Θ(3,7,11) nor Θ(3,9,9) admits a plane thrackle drawing.** A theta consists of three internally disjoint paths between the same two vertices. The parameters count edges. Both computer-assisted proofs work directly on the graph, independently of smaller-order bounds and W22.

| ID | Graph | Necessary states | Symmetry orbits | Final shards | Historical LRAT actions |
|---|---|---:|---:|---:|---:|
| [20-T06](diagrams/20/t_3_7_11.svg) | Θ(3,7,11) | 978 | 489 | 18 | 76,183,619 |
| [20-T07](diagrams/20/t_3_9_9.svg) | Θ(3,9,9) | 978 | 251 | 11 | 42,375,233 |

## Reproduce from this source archive

Extract the full repository into a writable directory. Start in the folder containing `reproduce.py`. No previous release, private directory or archived proof volumes are required. Start with **64-bit Python 3.12** and the standard library.

~~~sh
python -B -S reproduce.py --audit20
~~~

This rebuilds two base formulas and 29 physical inputs, checking pole states, symmetries, coverage, clauses and SHA-256 digests. `AUDIT 20 PASS` confirms the input audit only.

**To reproduce both complete computations**, also install Lean 4.36.0, Lake, native build tools and a text-LRAT capable CaDiCaL, preferably 2.1.2. In a clean extraction run the following command. It includes the input checks.

~~~sh
python -B -S reproduce.py --thetas20
~~~

Each solver proof is replayed by the compiled Lean checker in this repository. Require exit code zero and a final line containing `THETAS 20 PASS` and `29/29 proofs`. New proofs are cached in `proof-cache/` and replayed again on every reuse. See [installation, single graphs, shards, caching and recovery](verification/order20.md).

**Resources and validation.** The 29 historical proofs occupied about 19.47 GB compressed. Reported replay times sum to about 55 minutes, excluding solving and compression. Allow tens of GB of free space including temporary files. Fresh end-to-end time and peak memory are unmeasured. Source validation rebuilt all inputs and compiled the checker. It did not rerun the 29 solves or proof replays. The geometric implications require the [written argument](proofs/thetas20.md).

## Where the 19 candidates stand

[![19 bipartite cores, six W22 targets, two direct LRAT exclusions and eleven remaining cases](diagrams/20/index.svg)](diagrams/20/index.svg)

[Offline atlas](diagrams/20/index.html) · [19 cases](certificates/CASES20.md) · [Classification proof](proofs/twenty.md) · [Census guide](verification/census20.md) · [JSON](certificates/L20b.json)

Open `diagrams/20/index.html` locally after extraction. The atlas works without a server. Filter by “Direct exclusions”, highlight “Six pole edges” and choose either graph, both graphs or a final shard to see the corresponding command. Run the command in a terminal. The diagrams show connectivity only. Use the table for required rotations.

Run `python -B -S reproduce.py --classify20` separately to regenerate the v0.7 census and updated atlas. Connected bipartite graphs on 20 vertices with 21 edges, minimum degree at least two and no 4-cycle give exactly ten thetas and nine dumbbells up to isomorphism. [Doubling and W22](REFERENCES.md) exclude six. The two direct proofs cover two of the other thirteen. **Eleven remain in this release, five thetas and six dumbbells.** The full bipartite case at order 20 remains open here.

## Earlier results and citation

[Order 17](proofs/README.md) · [Order 18](proofs/eighteen.md) · [Bipartite order 19](BIPARTITE19.md) · [Order-19 atlas](diagrams/19/index.html) · [Edge bound through order 22](BOUND22.md) · [Lean](lean/README.md) · [Citation](CITATION.cff)
