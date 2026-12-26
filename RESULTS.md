# Verification at 17 vertices · v0.1

[Home](README.md) · [简体中文](RESULTS.zh-CN.md) · [Case index](certificates/CASES.md) · [Reproduction](verification/README.md)

**Claim.** Every finite simple graph on at most 17 vertices admitting a plane thrackle drawing has at most as many edges as vertices.

This is a computer-assisted argument. The result through 16 vertices comes from [Filković, Theorem 1.1](https://arxiv.org/abs/2612.01414). The author's small-order proof library was not replayed here. The 17-vertex level uses the following evidence.

| Step | Material | Obligation |
|---|---|---|
| Reduction to cores | [Argument §§1–2](proofs/README.md) | Graph reduction, general position and crossing parity |
| Exhaustive census | [Python listing](algorithms/graphs.py), [independent chain walk](algorithms/census.py), [Lean roster](lean/MathProof/Thrackle/Roster.lean) | Length conditions and rotation representatives match the graphs |
| Drawing to formula | [Generation and audit](verification/formula.py) | Every real drawing satisfies every physical clause under its induced assignment |
| Formula to contradiction | [Historical ledger](certificates/L17.json), [checker](lean/MathProof/Thrackle/Stream.lean) | Each matching proof derives the empty clause |

## Two ways to count the same cases

The graph families are 6 W, 19 D and 24 Θ. The audit routes are 37 four-edge and 12 triangle separation audits. These classifications partition the same list.

Of the 12 separation cases, `d_3_6_9`, `d_3_8_7`, `d_5_6_7`, `d_5_8_5` and `w_9_9` also use shortening clauses. A successful shortening would produce a 15-vertex counterexample with 16 edges, contrary to the cited result. The other 44 formulas do not need a smaller-order result. The conclusion through 17 vertices still relies on the earlier threshold.

## Archive versus local replay

The historical totals are **24,903,718 clauses and 129,914,097 LRAT actions**. Actions include deletions. They do not count distinct mathematical lemmas. Compiled verification was recorded for all rows. The 49 receipts provide traceability but cannot substitute for missing proof bytes.

The repository regenerates every input and includes an independently replayable D(6,6,6) proof. A complete replay requires 48 additional archived proofs or fresh solver runs. A fresh proof may differ from the archive and must pass the checker in its own right. See [trust boundaries](lean/README.md).

### Local checks for v0.1 · 26 December 2026

All 49 formulas were regenerated and semantically audited in the portable copy, in two disjoint batches of 6 and 43. All 24,903,718 clauses belong to files matching their recorded SHA-256 values. The existing compiled Lean checker also replayed the bundled 967,806-action proof. The other 48 proof replays are historical. The independent Lake build and a full fresh solve were not performed during packaging.
