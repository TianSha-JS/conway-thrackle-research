# Conway’s thrackle conjecture · Excluding the 21-vertex graph Θ(2,10,10)

**English** · [简体中文](THETA21.zh-CN.md) · [v1.0 home](README.md)　|　[Proof](proofs/theta21.md) · [Reproduce](verification/README.md) · [Proof index](certificates/THETA21.md) · [Evidence](RESULTS.md)

**TianSha**　·　**v0.9**　·　[Source available · MITNC-1.0](LICENSE)

**Θ(2,10,10) has no standard plane thrackle drawing.** This bipartite graph has 21 vertices and 22 edges. Its three internally disjoint paths between the same two vertices have lengths 2, 10 and 10. The historical computer-assisted proof uses doubling and the cited W22 bound for a smaller graph. This repository also provides a route to solve that graph directly.

[![The three paths from vertex 0 to 1 and the shared path of the two 12-cycles](diagrams/21/t_2_10_10.svg)](diagrams/21/index.html)

**[Offline interactive atlas](diagrams/21/index.html)**　Extract the repository and open `diagrams/21/index.html` in a browser. Highlight the paths and cycles, inspect every bit of the 52 states, explore the S09 split and try all 16 shortening windows. Circles show vertex IDs. Edge IDs are optional. The diagram shows incidence only.

## Reproduce from a source download

Run in the writable directory containing `reproduce.py` with 64-bit Python 3.12. The download contains all project-specific sources and data. No earlier releases, Git history, private files or proof volumes are needed. Install the general-purpose tools separately. Once installed, the checks work offline.

**Audit the inputs first** using only the Python standard library.

~~~sh
python -B -S reproduce.py --audit21
~~~

This reconstructs 52 states, 14 symmetry representatives, 16 target inputs and one supporting T03 input. `AUDIT 21 PASS  17 inputs` confirms input and coverage checks. **Choose one route below to establish unsatisfiability.**

| Route | Run from the repository root | Required replays |
|---|---|---|
| Standard, accepting [doubling and W22](REFERENCES.md) | `python -B -S reproduce.py --theta21` | All 16 target proofs |
| Independent of the external finite exclusion | `python -B -S reproduce.py --independent21` | Direct T03 first, then all 16 target proofs |

Both routes need Lean 4.36.0, Lake, native build tools and a text-LRAT capable CaDiCaL, preferably 2.1.2. The driver solves each input, checks its proof with the Lean-built replay executable and caches successful proofs. Require exit status 0 and a final `THETA 21 PASS` or `INDEPENDENT 21 PASS` respectively. See [setup, subsets, caching, resources and troubleshooting](verification/README.md).

**Evidence boundary.** The 16 historical replays total 102,331,212 actions. The v0.9 source checks rebuilt all 17 inputs without solving or replaying real proofs. We have no confirmed direct solve and replay for the 19-vertex Θ(2,8,10) (T03). End-to-end runtime for the independent route is unknown. T03 can be tried separately. Review the [mathematical proof](proofs/theta21.md) for the geometric implications.

## Why 16 proofs?

Six distinguished edges yield 52 necessary states in 14 orbits. Thirteen representatives have one proof each. Star 09 uses extra shortening constraints and seven-edge projections. The final leaves are 00, 01 and 11 because 01 also represents 10. The parent S09 contributes no additional proof. See the [state and proof index](certificates/THETA21.md) and [machine-readable receipts](certificates/theta21.json).

This release excludes one graph. Eleven bipartite candidates at order 20 remain outside the published exclusions. The full order-21 question and the general conjecture remain open here.

## Earlier results

[Two order-20 thetas](THETAS20.md) · [Order-20 atlas](diagrams/20/index.html) · [Order-20 census](verification/census20.md) · [Bound through order 22](BOUND22.md) · [Bipartite order 19](BIPARTITE19.md) · [Order-19 atlas](diagrams/19/index.html) · [Order 18](proofs/eighteen.md) · [Order 17](proofs/README.md) · [Lean](lean/README.md) · [Cite](CITATION.cff)
