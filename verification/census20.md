# v0.8 · Reproduce the complete candidate census at order 20

[Home](../README.md) · [简体中文](census20.zh-CN.md) · [Proof](../proofs/twenty.md) · [19 cases](../certificates/CASES20.md) · [Measurements](../RESULTS.md)

## 1. Setup

Extract the complete source ZIP into a separate directory. Open a terminal at the root containing `reproduce.py`. Use 64-bit Python 3.12 with the standard library. Substitute `python3` where necessary. Preserve the directory structure and keep assertions enabled. Avoid `-O`, `-OO` and `PYTHONOPTIMIZE`.

Classification, rendering and comparison work offline. They require no Python packages, CaDiCaL, Lean, Git history, previous release, external certificate or private directory. For viewing alone, open [diagrams/20/index.html](../diagrams/20/index.html) locally in a browser. No server is required. With JavaScript disabled, use the [static overview](../diagrams/20/index.svg) and [individual figures](../certificates/CASES20.md).

## 2. One-command verification

~~~sh
python -B -S reproduce.py --classify20
~~~

`-B` prevents bytecode writes and `-S` skips site initialization. This mode reads the package without writing results. Specify `--classify20` explicitly. For compatibility the no-argument command still selects order 19. Require exit code zero and the following final lines.

~~~text
PARTITIONS + BFS PASS  71 general candidates, 19 bipartite
ATLAS PASS  19 numbered SVGs, 1 overview, offline HTML, Markdown and JSON
W22 TEST  6 targets, 13 outside. External reduction assumed. No proof replay.
ATLAS LABELS  6 W22 + 2 direct + 11 remaining. For the direct proofs run --thetas20.
CLASSIFICATION 20 PASS  n=20 m=21 Theta=10 D=9 W=0 total=19
~~~

One route enumerates lengths directly. The other builds the general candidates, reconstructs maximal chains and tests bipartiteness by breadth-first search. The verifier compares every key, rotation, part and doubling target. It checks rendered segments, colors, labels and branch markers, compares all 23 rebuilt files and reads the Lean source roster. This step does not compile Lean, solve formulas or replay proofs.

## 3. Export and blind reconstruction

The two commands below can be used independently. Use a new output name for each run. Existing directories will be refused.

~~~sh
python -B -S reproduce.py --classify20 --out runs/census20
python -B -S -m verification.twenty runs/blind20
~~~

The first command compares against the package before exporting. The second builds the results from the generators and HTML template without reading published tables, figures, Lean files, checksums or proofs. This allows a separate reconstruction even if the reference outputs are missing. Expect `EXPORTED  23 files` from the second command. Both use the same output layout.

| Output | Contents |
|---|---|
| `certificates/L20b.json` | 19 records and totals |
| `certificates/CASES20.md` | Bilingual table with diagram links |
| `diagrams/20/t_*.svg`, `d_*.svg` | Ten thetas and nine dumbbells |
| `diagrams/20/index.svg` | Static overview |
| `diagrams/20/index.html` | Self-contained offline atlas |

For an automatic comparison, first create `runs/census20` as above. The next command performs a fresh blind export and only then compares the two directories. Expect MATCH  23 files byte for byte.

~~~sh
python -B -S -m verification.twenty runs/compare20 --compare runs/census20
~~~

Vertices run from 0 to 19 and edges from 0 to 20. In the JSON, `edges[i]` gives the endpoints of edge i. The `rotations` field gives counterclockwise edge IDs by branch vertex. The first of the two `parts` contains vertex 0. The `cycles` field lists original cycle lengths, `wedge` lists doubled target lengths and `w22` records the numerical test. The atlas marks the direct exclusions 20-T06 and 20-T07. The generator uses the public partition recipe for the menus. Both stay in the census. See the [separate proof run](order20.md).

## 4. Optional formal checks and regression tests

~~~sh
python -B -S reproduce.py --classify20 --lean
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

The first command needs [Lean 4.36.0 and Lake](../lean/README.md) installed in advance. Acquiring the toolchain may require internet access. It builds the mathematical library and prints the classification and partition statements and their axiom dependencies. The last line starts with `LEAN CLASSIFICATION 20 PASS`. The second command checks all 16 JSON digests and the historical ledgers. The third runs the regression tests, using mocks for solver and replay orchestration. None of these commands solves research instances.

In v0.7 on Windows with Python 3.12.9 and shared limits of 25% CPU and 8 GiB committed memory, a classification with export took about 0.08 seconds and peaked near 17 MiB of committed memory. A check including Lean took about 5 seconds and peaked near 2.4 GiB. These are individual observations excluding installation. The Python census needs no dedicated GPU or large-memory machine.

## 5. Scope and troubleshooting

- On a mismatch, check the extracted directory structure, Python version and possible mixing of releases. A root-level `STOP` file interrupts verification. Preserve any failed run and use a clean extraction for comparison.
- If only the Lean step fails, check that `lake` is on PATH and that the version pinned by [lean-toolchain](../lean/lean-toolchain) is installed. The Python census can run separately.
- The full census has 19 candidates. Six qualify for the literature reduction. Thirteen lie outside it. The geometric doubling lemmas and W22 require the [cited sources](../REFERENCES.md). These commands do not decide realizability for the 13.
- For the earlier computations see [v0.5 and older versions](order19.md) and [v0.6](bound22.md). Their separate solver routes have higher resource requirements.
