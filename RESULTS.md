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
