# Conway's thrackle conjecture · Verification through 18 vertices

**English** · [简体中文](README.zh-CN.md)　|　[Results and scope](RESULTS.md) · [54 cases](certificates/CASES18.md) · [Argument](proofs/eighteen.md) · [Reproduction guide](verification/README.md)

**TianSha**　·　**v0.2**　·　[Source available · MITNC-1.0](LICENSE)

In a plane thrackle, every two edges meet exactly once. Adjacent edges meet only at their common vertex. Independent edges cross properly once. Conway conjectured that every finite simple graph with such a drawing has $m\le n$ edges on $n$ vertices.

This release presents a computer-assisted argument **through 18 vertices**, including the [17-vertex work](proofs/README.md) from v0.1. The original argument uses a smaller-order bound from the literature and three doubling reductions. There is also a standalone route that can generate and check proofs in increasing order of graph size. The general conjecture remains open.

## Can I reproduce this from the repository?

**The repository supplies every input for a fresh run. No private proofs are needed.** The independent route has been tested through 14 vertices. The complete 291-proof run remains to be confirmed. Download and extract the entire repository, keeping all 14 parts of both examples. Install Python 3.12, [Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) and [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2) with text LRAT support. Python uses the standard library. Once the toolchain is installed, verification downloads no research data.

Run any of these commands from the repository root.

| Goal | Command | Success marker |
|---|---|---|
| Check lists, historical receipts and parts with Python alone | `python -B -m verification` | `INDEX PASS` |
| Build the checker and replay the bundled 18-vertex [W(6,13)](certificates/w_6_13/README.md) without a solver | `python -B reproduce.py --sample` | `REPLAY PASS  1 proof  2538184 checked actions` |
| Recompute the original 100 cases with [H16 and W22](REFERENCES.md) as external results | `python -B reproduce.py --original` | `ORIGINAL COMPUTATIONS PASS  49 + 51 proofs` |
| **Compute every order through 18 from scratch** | `python -B reproduce.py --through 18` | **`THROUGH 18 PASS  291 proofs`** |

The full run rebuilds each formula, checks its digest and geometric constraints, invokes the solver and replays every proof in a separate executable built from Lean sources. It reports overall success only after all cases pass. Fresh action counts can differ from historical counts. The mathematical reduction still requires human review.

For runs split across sessions, use the following command from the start. Subsequent runs audit the inputs again and replay cached proofs, saving solver time on completed cases.

~~~sh
python -B reproduce.py --through 18 --cache proof-cache
~~~

**What was actually run.** The [packaging checks](RESULTS.md) distinguish input audits, example replays and smaller fresh runs. The entire 291-case solve has not been run during packaging. New input records alone do not establish new refutations.

## Why 291 cases?

| Range | Cases | Independent computation |
|---|---:|---|
| [Through 16](certificates/through16.json) | 188 | Enumerate cores at every order using four-edge conditions. There are no candidates through four vertices. |
| [17 vertices](certificates/CASES.md) | 49 | Five shortening cases use the bound already checked through 15. |
| [18 vertices](certificates/CASES18.md) | 54 | 6 wedges, 21 dumbbells and 27 theta graphs. Eight splice cases use the bound already checked through 16. |

For the 18-vertex layer alone, run `python -B -m verification solve --all`. It computes all 54 cases, eight of which assume the bound through 16. Use `--through 18` above to include all smaller orders.

The [historical 54-case ledger](certificates/L18.json) contains 46 direct cases, 5 splice cases and 3 literature reductions. The 51 historical proofs account for 303,115,933 LRAT actions. v0.2 preserves that ledger and adds [three solver inputs](certificates/additional18.json) for the cited cases. The repository includes two complete example proofs. You can regenerate the others. Byte-for-byte replay of further historical proofs requires those original streams.

## Time and hardware

**Try `python -B reproduce.py --through 10` first for a 28-case test.** Allow multiple days for the full run. The reference system used 64-bit Windows 11, an AMD Ryzen 9 9950X3D (16 cores, 32 threads), 32 GB of RAM and NVMe storage. The default run processes one case at a time, mainly using a single CPU core. A GPU is unnecessary.

- The 51 recorded order-18 jobs took about **98 hours** of solving and **2 h 36 min** of replay in aggregate. Individual solves took about 20 minutes to 6 h 32 min.
- Including about 20 hours from the 17-vertex work gives roughly **five days** for those two historical portions in sequence. Add the 188 lower-order jobs, the 3 new jobs, builds and input audits. These are sums from separate batches. Times on a new machine can differ substantially.
- A modern 64-bit CPU, 16 GB or more RAM and an SSD are recommended. Start with at least 30 GB free after tool installation for default sequential runs. Temporary inputs and proofs are removed after each case. With `--cache`, plan for at least 150 GB and monitor growth. The 51 historical order-18 proofs alone total 49.73 GB compressed. These allowances are estimates, without a tested minimum or peak-space guarantee.

See the [setup, individual runs, caching and troubleshooting guide](verification/README.md) and [Lean trust boundary](lean/README.md).

## Citation and license

Please cite **TianSha, Conway Thrackle Research — Verification through 18 Vertices, v0.2, 2026** and identify the case used. [CITATION.cff](CITATION.cff) records version 0.2.0. AI tools including Codex assisted with research organization, programming and writing. This work has not been peer reviewed. No priority claim is made. [References and dependencies](REFERENCES.md)

Original code, text and data retain the [MITNC-1.0 (No Claude) license](LICENSE). The restrictions on users make this a source-available distribution. The full English license governs.
