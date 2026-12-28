# Conway's thrackle conjecture · Classifying 19-vertex bipartite cores

**English** · [简体中文](README.zh-CN.md)　|　[16 cases](certificates/CASES19.md) · [Argument](proofs/nineteen.md) · [Reproduction](verification/README.md) · [Results](RESULTS.md)

**TianSha**　·　**v0.3**　·　[Source available · MITNC-1.0](LICENSE)

If every two edges of a graph drawn in the plane meet exactly once, can it have more edges than vertices? Conway conjectured that it cannot. Given the bound through 18 vertices, a 19-vertex bipartite counterexample must contain a core with 19 vertices and 20 edges.

This release gives the **complete candidate list** for those cores. Of 64 general candidates, exactly **16** admit a two-coloring of the vertices with differently colored ends on every edge. Cases are classified by adjacency and the permitted cyclic orders at branch vertices.

| Family | Candidates | W22 literature reductions | Additional local LRAT checks within W22 |
|---|---:|---:|---:|
| W · Wedge | 3 | 3 | 0 |
| D · Dumbbell | 6 | 2 | 1 |
| Θ · Theta graph | 7 | 3 | 1 |
| **Total** | **16** | **8** | **2** |

**Counting candidates and excluding drawings are separate steps.** The two local checks overlap the eight literature reductions. This release lists the other eight without excluding them. It does not establish the conjecture for all 19-vertex bipartite graphs.

## Reproduce the classification

Download and extract the full repository. Run the following from its root with **Python 3.12**. The classifier uses only the standard library. It needs no network, third-party packages, Lean installation, SAT solver or additional proof files.

~~~sh
python -B reproduce.py --classify19
~~~

The run took about 0.1 seconds including export on the reference PC. Allow a few seconds on an ordinary computer. Expect a zero exit code and this final line.

~~~text
CLASSIFICATION 19 PASS  64 candidates  16 bipartite  W=3 D=6 Theta=7
~~~

The program reconstructs candidates, checks adjacency by two-coloring and reverse chain walks, and compares them with an independent enumeration of even partitions. It then checks the [JSON census](certificates/L19b.json), every diagram, the case table and the roster in the Lean source. Reading the source is separate from the optional kernel check.

| Goal | Command from the repository root |
|---|---|
| Export the rebuilt tables, diagrams and offline gallery to a new directory | `python -B reproduce.py --classify19 --out runs/census19` |
| Additionally check the roster and parameter theorems in Lean 4.36.0 | `python -B reproduce.py --classify19 --lean` |
| Rebuild and audit both cross-check formulas using only Python | `python -B -m verification audit --case d_8_10_2 t_2_6_12` |
| Optional long run with CaDiCaL and Lean to generate and check two fresh proofs | `python -B reproduce.py --cross19 --cache proof-cache` |

Running `python -B reproduce.py` without arguments now defaults to the quick classification. Use `--through 18` explicitly for the earlier full computation. See the [reproduction guide](verification/README.md) for requirements, timings and troubleshooting.

## Atlas of all 16 cases

[Numbered SVGs](certificates/CASES19.md) · [Overview](diagrams/19/index.svg) · [Offline gallery](diagrams/19/index.html)

Open `diagrams/19/index.html` locally to filter by family or evidence and expand a card for its vertex sets and cycle lengths. Teal and amber denote parts A and B. Rings mark degree-three and degree-four vertices. One segment represents one edge. **The figures show adjacency and rotation only. They do not depict thrackle drawings.**

![Three wedges, six dumbbells and seven theta graphs on 19 vertices](diagrams/19/index.svg)

In [T02 · Θ(2,6,12)](diagrams/19/t_2_6_12.svg), for example, the middle, upper and lower paths have 2, 6 and 12 edges. There are $1+5+11=17$ internal vertices plus the two poles. This example has both a W22 reduction and a local computation. [Why the list has exactly 16 entries](proofs/nineteen.md)

## Evidence, assumptions and earlier versions

- **v0.3** counts the 16 candidates without using W22 to exclude any. The eight literature reductions use the [even-wedge result and doubling lemmas](REFERENCES.md). The two local computations can be regenerated separately. See [scope and tests](RESULTS.md).
- **v0.2** retains the [order-18 argument](proofs/eighteen.md), [54 cases](certificates/CASES18.md) and [complete W(6,13) example](certificates/w_6_13/README.md).
- **v0.1** retains the [order-17 argument](proofs/README.md), [49 cases](certificates/CASES.md) and [complete D(6,6,6) example](certificates/d_6_6_6/README.md). These two older multipart examples account for most of the download.

## Citation and license

Please cite **TianSha, Conway Thrackle Research — Classification of 19-Vertex Bipartite Cores, v0.3, 2026** and identify the case IDs used. [CITATION.cff](CITATION.cff) records version 0.3.0. AI tools including Codex assisted with research organization, programming and writing. This work has not been peer reviewed. No priority claim is made.

Original code, text and data retain the [MITNC-1.0 (No Claude) license](LICENSE). Its restrictions on users make this a source-available distribution. The full English license governs.
