# v1.0 · Evidence for the global bounds

[简体中文](RESULTS.zh-CN.md) · [Home](README.md) · [Proof](proofs/global.md) · [Dependencies](certificates/GLOBAL.md) · [Reproduce](verification/global.md)

## What can be checked from the archive

| Check | Evidence and scope |
|---|---|
| Integer enumeration | [Seven even lengths, 14 through 26](certificates/long-faces.csv), with 39,911 rows and four equalities in the main inequality. Every margin is nonnegative. These are relaxed numerical conditions. Realizability is a separate question. |
| Octagons | [All 22 partitions of 8](certificates/octagons.csv), including the least favorable return for segments of length three. |
| All lengths | [The written estimate](proofs/global.md) covers the tail from 28 onwards. The [Lean proof](lean/README.md) treats arbitrary lengths symbolically. Its two final statements assume the corresponding census and component data. |
| Finite inputs | `--audit-global --inputs` reconstructs the four earlier sets of inputs. They overlap. Matching inputs and checking coverage do not prove unsatisfiability. |

A local export from a fresh copy produced a 1,688,154-byte `rows.csv` including its header. Its [SHA-256](certificates/rows.sha256) is over the exact bytes with LF line endings. The [bilingual atlas](diagrams/global/index.html) was regenerated and compared byte for byte. The Lean 4.36.0 check of [16 declarations for this bound](lean/Check.lean) reported only axioms from `propext`, `Classical.choice` and `Quot.sound`.

## Source checks on 2 January 2027

We ran CPython 3.12.9 and Lean 4.36.0 on Windows in separate extractions. All runs shared a 25% CPU and 8 GiB committed-memory budget. Measurements cover one run of the indicated command including child processes. They are examples for planning, not minimum hardware requirements. The Lean toolchain was already installed.

| Command after `python -B -S reproduce.py --audit-global` | Wall time | Peak committed memory |
|---|---:|---:|
| `--out runs/tables` | 0.25 s | 36 MiB |
| `--lean` with a fresh project build | 8.17 s | 3.16 GiB |
| `--inputs` | 631.08 s | 306 MiB |

All four input checks passed in order, reporting 296, 31, 29 and 17 inputs. The last includes a direct T03 input and the 16 final 21-vertex subcases. The source suite passed 138 tests, including a second way of counting rows and tests that simulate the expensive stages. Both languages, all five atlas views and the integer calculator were exercised in a desktop browser and a 390-pixel frame. None of these timings estimates the cost of solving the formulas or checking LRAT proofs.

The source checks did not run a SAT solver or replay historical LRAT proofs. The [recomputation procedure](verification/global.md) retains the cited H16 and W22 results. We have no end-to-end timing for that procedure. The geometric steps connecting a drawing to the census remain in the written proof. The v0.9 record below describes earlier computations.

---

# v0.9 · Evidence for Θ(2,10,10)

[简体中文](RESULTS.zh-CN.md) · [Home](README.md) · [Proof](proofs/theta21.md) · [Run](verification/README.md) · [Receipts](certificates/theta21.json) · [v0.8 and earlier](RESULTS20.md)

## Historical computation · Consolidated 27 December 2026

The historical route used [doubling and W22](REFERENCES.md) for T03. The final audit linked 13 previously accepted replays with the last three, checking 16 distinct inputs and symmetry coverage. The consolidation reused the earlier receipts without repeating those 13 solves.

| Scope | Proofs | Variables per input | Clauses per input | Historical LRAT actions |
|---|---:|---:|---:|---:|
| S00–S08, S10–S13 | 13 | 212,075 | 1,096,160 | 78,364,192 |
| S09-00 | 1 | 212,625 | 1,104,574 | 10,103,099 |
| S09-01 | 1 | 212,625 | 1,104,574 | 9,213,080 |
| S09-11 | 1 | 212,625 | 1,104,574 | 4,650,841 |
| **Total** | **16** | | | **102,331,212** |

The [index](certificates/THETA21.md) lists IDs, seeds, counts, digests and all 52 states. Historical checker times total 3,193,413 ms, about 53.2 minutes. The 15 recorded compressed sizes total 17,792,990,867 bytes. S04 has no compressed size recorded. Its original uncompressed file measured 2,226,845,280 bytes. Original formulas and proofs are excluded from the source tree. Newly generated LRAT may differ and must pass replay.

## v0.9 source acceptance · 1 January 2027

Checks used Python 3.12 and Lean 4.36.0 in a separate extraction without historical proofs as reproduction inputs.

| Check | Result |
|---|---|
| `--audit21` | Both enumerations agreed on all 52 states. There are 14 representatives. All 16 windows reduce to T03. The four seven-edge layers have 66, 66, 57 and 57 rows |
| Comparison | All 16 target SHA-256 digests matched the historical receipts. The separate direct T03 input passed clause audit with 717,202 clauses |
| Exports | Rebuilt the SVG, offline atlas and index. Local browser checks covered both languages, narrow layout, states, shortening and command selection |
| Discrete statements | [Theta21.lean](lean/MathProof/Thrackle/Theta21.lean) compiled with `parameters`, `coverage` and `combine`. The replay executable built successfully |
| Regression | 16 JSON digests matched. 124 tests passed, including mocked route dispatch and failure handling |

**Unverified steps.** Source acceptance involved no solving or real proof replay. An earlier direct attempt on T03 was interrupted. We have no confirmed complete direct T03 replay. End-to-end solve and replay costs on fresh v0.9 installations are unknown for both routes. Input audits, tests, builds and continuous integration supply no refutation certificates. For complete reproduction see [both routes](verification/README.md) and review the geometry.
