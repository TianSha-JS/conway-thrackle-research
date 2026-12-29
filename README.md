# Conway Thrackle Research · Four 19-Vertex Dumbbells

**English** · [简体中文](README.zh-CN.md)　|　[Argument](proofs/dumbbells.md) · [Reproduction guide](verification/README.md) · [Eight proofs](certificates/DUMBBELLS19.md) · [Results](RESULTS.md)

**TianSha**　·　**v0.4**　·　[Source available · MITNC-1.0](LICENSE)

In a plane thrackle, adjacent edges meet only at their common endpoint and every other pair crosses exactly once. This release gives a computer-assisted proof that four dumbbells with **19 vertices and 20 edges** admit no such drawing. In $D(p,q,k)$, two disjoint cycles of lengths $p$ and $q$ are joined by a path of length $k$. All lengths count edges.

| v0.3 ID | Graph and diagram | Required 17-vertex graphs | Target LRAT actions |
|---|---|---|---:|
| D01 | [D(6,6,8)](diagrams/19/d_6_6_8.svg) | D(6,6,6) | 2,684,129 |
| D02 | [D(6,8,6)](diagrams/19/d_6_8_6.svg) | D(6,6,6), D(6,8,4) | 2,695,379 |
| D03 | [D(6,10,4)](diagrams/19/d_6_10_4.svg) | D(6,8,4), D(6,10,2) | 2,630,343 |
| D05 | [D(8,8,4)](diagrams/19/d_8_8_4.svg) | D(6,8,4), D(8,8,2) | 2,758,911 |

## Verify all four cases with one command

Download and extract this entire version. Install **64-bit Python 3.12** and **[Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0)**. Make sure `lake` is on PATH. In the writable directory containing `reproduce.py`, run

~~~sh
python -B reproduce.py --dumbbells19
~~~

After toolchain installation the check works offline. It uses the Python and Lean standard libraries. You need no separate proofs, older checkout, SAT solver or full computation through order 17 or 18. **Running the script without arguments only reproduces the classification.**

The program first checks all four 17-vertex proofs and then all four 19-vertex proofs. Require exit code zero and this final line.

~~~text
DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879 checked actions
~~~

The download is about **2.92 GB**. After installing the tools, allow **10 GB** of free space for the ZIP, extracted files, build and temporary work. A modern 64-bit processor, 8–16 GB of RAM and an SSD are reasonable planning estimates. No dedicated GPU is needed. Minimum requirements have not been measured. A clean run on Windows 11 with a Ryzen 9 9950X3D, 32 GB RAM and NVMe storage took **4 min 55 s** including compilation, formula audits and replay. This excludes download and tool installation. See [measurements](RESULTS.md) and the [guide](verification/README.md) for individual checks, troubleshooting and fresh solving.

## Why eight proofs suffice

![D01 with two 6-cycles, an eight-edge path and vertices colored by bipartition](diagrams/19/d_6_6_8.svg)

Suppose that three consecutive edges in D01 could be replaced by a single edge while preserving a thrackle drawing. Shortening either cycle would produce a forbidden 4-cycle. Shortening the connecting path would give D(6,6,6). Every such replacement must therefore give the wrong crossing count with at least one other edge. The figure illustrates incidence only.

There are [56 possible replacements](certificates/windows19.json) across the four graphs. Sixteen produce a 4-cycle, ruled out by closed-curve parity. The other forty lead to just four distinct 17-vertex graphs. Their direct proofs and the four target proofs are included. The program regenerates the Boolean formulas, checks the splice and symmetry conditions, then builds and runs a checker that verifies each LRAT derivation up to the empty clause.

These four cases are independent of the W22 literature reduction and the full lower-order bounds. The [geometric argument for the encoding](proofs/dumbbells.md) still needs human review. [Lean checks](lean/README.md) discrete parameter results and the core reasoning of the proof checker. The full geometry has yet to be formalized.

## Where the four cases fit

[All 16 cases](certificates/CASES19.md) · [Overview](diagrams/19/index.svg) · [Offline gallery](diagrams/19/index.html) · [Classification argument](proofs/nineteen.md)

The [W22 literature reduction](REFERENCES.md) covers eight cases, including the other two dumbbells D04 and D06. Together with this release, that covers **12 of the 16** bipartite candidates, including all six dumbbells. The older cross-checks D06 and T02 are already counted under W22. The four theta graphs T04–T07 are listed without exclusion here. This release leaves both the full 19-vertex bipartite problem and the general conjecture open.

| Other tasks | Run in the repository root |
|---|---|
| Reproduce just the classification and gallery with the Python standard library | `python -B reproduce.py --classify19` |
| Export to a new directory | `python -B reproduce.py --classify19 --out runs/census19` |
| Regenerate and audit all eight formulas only | `python -B -m verification audit --dumbbells19` |
| Optionally solve all eight from scratch with CaDiCaL 2.1.2 and replay | `python -B reproduce.py --fresh-dumbbells19 --cache proof-cache` |

The [v0.2 order-18 argument](proofs/eighteen.md), [v0.1 order-17 argument](proofs/README.md) and [reproduction instructions](verification/README.md) remain available. The full lower-order computations run separately.

## Credit and license

Cite **TianSha, Conway Thrackle Research — Four 19-Vertex Dumbbells, v0.4, 2026** and identify the cases used. See [CITATION.cff](CITATION.cff). AI tools including Codex assisted with research organization, programming and writing. This work has not undergone peer review and makes no priority claim.

The original code, text and data are source available under [MITNC-1.0 (No Claude)](LICENSE), which restricts eligible users. The English license text governs.
