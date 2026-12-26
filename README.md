# Conway Thrackle Research · Verification at 17 Vertices

**English** · [简体中文](README.zh-CN.md)　|　[Results](RESULTS.md) · [49 cases](certificates/CASES.md) · [Mathematical argument](proofs/README.md) · [Reproduction guide](verification/README.md)

**TianSha** · **v0.1** · [Source available · MITNC-1.0](LICENSE)

A thrackle is a drawing of a finite simple graph in the plane where every two edges meet exactly once. Adjacent edges meet only at their common endpoint. Every other pair crosses properly once. Edges may curve. Conway conjectured that the number of edges $m$ never exceeds the number of vertices $n$.

**This version covers the 17-vertex level only.** Combining [Filković's 16-vertex result](https://arxiv.org/abs/2612.01414) with the reduction, encoding audits and 49 historical proof replays gives $m\le n$ through 17 vertices. The unrestricted conjecture remains open in this work.

![Three reduced candidate graphs, each with 17 vertices and 18 edges](proofs/cores.svg)

These are connectivity diagrams. Larger dots mark branch vertices. Each panel shows one example and the number of cases in its family. The diagrams do not satisfy the thrackle drawing rules.

## What is included

| Layer | Scope | What can be checked |
|---|---|---|
| Census and formulas | 6 wedges, 19 dumbbells, 24 theta graphs | Regenerate all 49 inputs from the graphs and audit the clauses |
| Historical evidence | 49 accepted runs, 129,914,097 LRAT actions | [Original ledger](certificates/L17.json), [receipt extracts](certificates/receipts.json) and SHA-256 digests |
| Bundled proof | [D(6,6,6)](certificates/d_6_6_6/README.md) | Replay 967,806 actions from a 17-vertex graph to a checked empty clause |
| Complete replay | 43,925,136,494 bytes of uncompressed archival proofs | Supply the other proof streams or regenerate them with CaDiCaL and check them with Lean |

**You can reproduce all 49 cases from this download and public tools.** The quick start checks the bundled example. For a complete run, follow the instructions below for `solve --all`.

## Quick start

In a standalone copy, run the following commands from the repository root with Python 3.12. The standard library suffices. The first command checks the census and file integrity. The second audits a real 17-vertex input.

~~~sh
python -B -m verification
python -B -m verification audit --case d_6_6_6
~~~

With [Lean 4.36.0 and Lake](lean/README.md) available, the following command automatically joins the four parts, verifies the proof digest and replays the entire bundled proof. No SAT solver is required.

~~~sh
python -B -m verification replay
~~~

The final line should read `REPLAY PASS  1 proof  967806 checked actions`. See the [reproduction guide](verification/README.md) for individual cases, all inputs and the full proof set.

## Can I reproduce all 49 cases without the other 48 original proofs?

**Yes.** Download the complete v0.1 repository, keep all four bundled parts, and install the public tools below. You can generate and verify 49 fresh proofs without requesting files from the author. Replaying the exact historical bytes with `replay --all` requires the other 48 original streams.

Start in the repository root with Python 3.12, [Lean 4.36.0 and Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) and [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2). Make sure `python`, `lake` and `cadical` are on your executable search path. The solver needs `--lrat --no-binary` support.

~~~sh
cd lean
lake build
lake env lean Check.lean
lake build replay
cd ..
python -B -m verification solve --all
~~~

The first steps build and inspect the [Lean roster and checker](lean/README.md). For every case, the last command regenerates the formula, matches its SHA-256 to the ledger, audits the clauses, runs CaDiCaL and verifies the new proof with Lean. Require successful exits and a final line containing `SOLVE PASS  49 proofs`. Fresh proof bytes and action counts may differ from the archive.

This reproduces the **17-vertex computation**. The result through 16 vertices still comes from [Filković, Theorem 1.1](https://arxiv.org/abs/2612.01414). The [mathematical reduction](proofs/README.md) from drawings to formulas still needs human review.

## Runtime and hardware

**Allow a day on a comparable computer.** The reference machine runs 64-bit Windows 11 with an AMD Ryzen 9 9950X3D (16 cores, 32 threads), 32 GB of RAM and an NVMe SSD. v0.1 processes one case at a time, so single-core performance matters. No dedicated GPU is needed.

| Stage | Total for 49 cases | Basis |
|---|---:|---|
| Regenerate and audit formulas | About 8 min | Two measured batches with v0.1 |
| Solve with CaDiCaL | About 19 h 10 min | Sum of elapsed times in the 49 original solver logs |
| Replay proofs with Lean | About 42 min | Sum of [49 archived replay times](certificates/receipts.json) |
| **Full sequential run** | **About 20 h** | Sum of stages, excluding installation and initial compilation |

The estimate combines separate runs. A continuous `solve --all` run was not timed during packaging. Individual historical solves took about 4.5 to 77 minutes. CPU speed, concurrent workloads, solver builds and options can change the total.

- A **modern 64-bit processor with four or more cores, 16 GB of RAM and an SSD** should give useful headroom. Minimum requirements have not been measured.
- Allow **10 GB of free space** after installing the tools. Temporary files are cleared after each case by default. The largest historical proof was about 2.66 GB. To retain everything, append `--out runs/full` to the full command and allow at least 60 GB free. Historical proofs alone occupied about 43.9 GB uncompressed.
- To **estimate the runtime on your computer**, try `python -B -m verification solve --case t_1_6_11` first. Its historical solve and replay took about 18 minutes, close to the median. A 27-minute run on your computer suggests roughly 30 hours for the full set. Treat a one-case projection as a planning aid.

## Review path

1. Read the [mathematical argument](proofs/README.md) for the 49 cases and the single rotation representative per graph.
2. Compare the [code map](algorithms/README.md) and [case table](certificates/CASES.md). There are 37 four-edge audits and 12 separation audits. Five of the latter need a smaller-order result.
3. Inspect the [Lean package](lean/README.md) for census and checker soundness theorems. The topology, physical inputs and compiled execution need separate review. See [references](REFERENCES.md).

## Credit and terms

Cite **TianSha, Conway Thrackle Research — Verification at 17 Vertices, v0.1, 2026** and identify the case used. [CITATION.cff](CITATION.cff) uses the corresponding package version 0.1.0. Research preparation, coding and writing used AI assistance, including Codex. This version has not been peer-reviewed and makes no priority claim.

Original code, writing and data are provided under [MITNC-1.0 (No Claude)](LICENSE) using the [upstream 1.0 template](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE) with the copyright holder replaced. Its exclusion of specific parties places this project in the **source-available** category under [section 5 of the Open Source Definition](https://opensource.org/osd). Section 2(c) allows independent users to choose tools for their own non-Anthropic purposes. The full English license governs.
