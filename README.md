# Conway’s thrackle conjecture · Candidate bipartite cores on 20 vertices

**English** · [简体中文](README.zh-CN.md)　|　[Classification proof](proofs/twenty.md) · [19 cases](certificates/CASES20.md) · [Reproduction](verification/README.md) · [Evidence](RESULTS.md)

**TianSha**　·　**v0.7**　·　[Source available · MITNC-1.0](LICENSE)

**There are exactly 19 candidate bipartite cores on 20 vertices with 21 edges.** Ten are thetas and nine are dumbbells. The published even-cycle result W22 and the doubling lemmas exclude six. **Thirteen lie outside this reduction. The bipartite case at order 20 remains open in this work.**

[![Overview of 10 thetas and 9 dumbbells. W22 marks the six cases covered by the literature reduction.](diagrams/20/index.svg)](diagrams/20/index.svg)

[Full overview](diagrams/20/index.svg) · [Offline interactive atlas](diagrams/20/index.html) · [Machine-readable census](certificates/L20b.json)

## Reproduce the classification from this repository

Extract the source archive. From the directory containing `reproduce.py`, run the following with **Python 3.12**. Only the standard library is required. This works offline without previous releases, private research files, a SAT solver or proof volumes.

~~~sh
python -B -S reproduce.py --classify20
~~~

The tool reconstructs the census by two methods and compares the edge lists, bipartitions, rotation bits, Lean source roster and all diagrams. Look for the final line

~~~text
CLASSIFICATION 20 PASS  n=20 m=21 Theta=10 D=9 W=0 total=19
~~~

Append `--out runs/census20` to export 23 files into a new directory. With Lean 4.36.0 and Lake installed, add `--lean` to compile the discrete proofs. The [guide](verification/README.md) also gives a command for generation without reading the published answers.

**View the atlas without Python.** Open `diagrams/20/index.html` locally after extraction. This single HTML file contains all the data. GitHub’s file viewer may display the source. Switch languages, filter by family and W22 status, search by ID or lengths, select vertices or paths, inspect counterclockwise edge IDs and save a diagram as SVG. Colors mark the bipartition and rings mark degree-three vertices. The diagrams show connectivity only.

## Scope of the classification

Consider finite simple graphs. In a plane thrackle, adjacent edges meet only at their shared endpoint and independent edges cross exactly once. The [bipartite result through order 19](BIPARTITE19.md) and the [edge bound through order 22](BOUND22.md), with their stated premises, place a hypothetical bipartite counterexample on at most 20 vertices in this census.

We classify connected bipartite graphs on 20 vertices with 21 edges, minimum degree at least two and no 4-cycle, up to isomorphism. Each carries a representative of the branch rotations permitted by parity. At fixed parameters the enumeration is independent of earlier computations and W22.

| Family | Candidates | W22 targets | Outside W22 |
|---|---:|---:|---:|
| Θ · theta | 10 | 3 | 7 |
| D · dumbbell | 9 | 3 | 6 |
| W · two cycles meeting at one vertex | 0 | 0 | 0 |
| **Total** | **19** | **6** | **13** |

The 22 in W22 bounds the sum of two even cycle lengths. The code checks the six target pairs. The geometric doubling lemmas and exclusion theorem are [external](REFERENCES.md). Separate verification of 20-T06 and 20-T07 is planned for v0.8. Both count among the 13 in this release. Candidate status makes no assertion of realizability.

## Earlier results and citation

[Order 17](proofs/README.md) · [Order 18](proofs/eighteen.md) · [Bipartite order 19](BIPARTITE19.md) · [Order-19 atlas](diagrams/19/index.html) · [Edge bound through order 22](BOUND22.md) · [Lean](lean/README.md) · [Citation](CITATION.cff)
