# v0.8 · Evidence for 20-T06 and 20-T07

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Proof](proofs/thetas20.md) · [Reproduction](verification/order20.md) · [29 final intervals](certificates/THETAS20.md)

## Historical proof runs · 27 December 2026

The two closed ledgers report an accepted LRAT proof for each final input. Each row below refers to one complete graph. Superseded parents contribute no proofs.

| Graph | States | Orbits | Proofs | Accepted actions | Compressed bytes | Replay ms |
|---|---:|---:|---:|---:|---:|---:|
| Θ(3,7,11) | 978 | 489 | 18 | 76,183,619 | 12,188,747,420 | 2,087,625 |
| Θ(3,9,9) | 978 | 251 | 11 | 42,375,233 | 7,284,485,640 | 1,238,211 |
| Total across graphs | 1,956 | 740 | 29 | 118,558,852 | 19,473,233,060 | 3,325,836 |

[Public input data](certificates/poles20.json) include SHA-256 identifiers for the original private ledgers and canonical state ownership maps. [Per-shard records](certificates/thetas20.json) give the input and historical LRAT hashes, seeds and counts. The original ledger identifiers document provenance. No original ledger or proof volume is needed to regenerate the inputs and check fresh proofs.

## Local source checks · 31 December 2026

Independent ZIP extractions on Windows used 64-bit Python 3.12.9 and Lean 4.36.0, with shared limits of 25% CPU and 8 GiB committed memory.

| Check | Observation |
|---|---|
| Coverage | 15 four-edge projections of 27 bits per graph. All 978 states per graph had one owner. The maps matched both historical digests |
| Physical formulas | Two strengthened bases with 5,985 groups each. The regenerated base and wire digests matched. Every one of the 29 selector suffixes passed substitution and the final input SHA-256 matched |
| Selected runs | `--audit20 --only 20-T07` checked 11 inputs. Selecting `20-T06-g04_c27` checked one input |
| Census and atlas | 19 entries, six W22 targets, two direct proofs and eleven remaining. All 23 blind exports matched byte for byte. Offline Chrome checked both languages, a narrow viewport, six-edge highlighting and all shard commands |
| Lean | Built `MathProof` and `replay`. `intervals20` has no axiom dependencies. `partition20` and `afterDirect` report `propext`, `Classical.choice` and `Quot.sound` |
| Regression | 15 JSON digests matched. 114 tests passed, including 11 new checks. Solver, replay and cache orchestration used mocks |

One complete input audit took 10.28 seconds and peaked near 175 MiB of committed memory. A separate build took 4.5 seconds and peaked near 2.37 GiB. These observations exclude solving, proof replay and installation.

**No fresh solve or replay of the 29 proofs was performed during source validation.** Reproducing the full computation from this distribution requires `--thetas20`. The [written argument](proofs/thetas20.md) explains what remains outside Lean. Earlier sections below describe the scope of their own versions.

---

# v0.7 · Evidence for the order-20 census

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Proof](proofs/twenty.md) · [Reproduction](verification/census20.md) · [Cases](certificates/CASES20.md)

Local checks on 31 December 2026 used separate source extractions on Windows with 64-bit Python 3.12.9 and Lean 4.36.0. Shared limits were 25% CPU and 8 GiB committed memory.

| Check | Observation |
|---|---|
| Two enumerations | Direct partitions matched every key left after construction, chain reconstruction and coloring of 71 general candidates. Ten thetas, nine dumbbells, zero wedges |
| Literature reduction | Six numerical targets. Seven thetas and six dumbbells remain outside the test, including 20-T06 and 20-T07 in v0.7 |
| Blind generation | A separate copy with 13 Python modules and one HTML template, without reference tables, diagrams, Lean files or proofs, regenerated all 23 outputs byte for byte |
| Atlas | Checked 20 vertices, 21 edges, parts, branch vertices and numbering per panel. Offline Chrome tests covered both languages, desktop and narrow layouts, all 19 selections, filters, search, chain highlighting and vertex adjacency |
| Lean | [Four new theorems](lean/MathProof/Thrackle/Twenty.lean) checked. The inventory and split have no axiom dependencies. Membership and the conditional implication report `propext` and `Quot.sound`. Geometry and the W22 result remain in the written argument and explicit hypotheses |
| Regressions | 103 tests passed, including 15 new ones. All 13 JSON digests matched. The earlier order-19 and order-22 classifications and diagrams were regenerated |

No new SAT solve, historical proof replay or external certificate verification was performed. Completeness concerns the candidate roster under the stated conditions. Earlier checks retain their original dates and scopes below.

---

# The edge bound through order 22 · v0.6 evidence

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Proof](proofs/bound22.md) · [Reproduction](verification/bound22.md) · [Inputs](certificates/BOUND22.md)

## Source checks for this version

On 30 December 2026, source archives were extracted into separate directories on Windows with 64-bit Python 3.12.9 and Lean 4.36.0. Shared limits were 25% CPU and 8 GiB of committed memory.

| Check | Observation |
|---|---|
| Classification and diagrams | 7 labelled assignments in 2 classes, each with 22 vertices and 24 edges. Both deletions match all 20 edges of T06 or D05. Four SVGs regenerated |
| Input audit | 188 + 49 + 54 + 1 + 4 = 296 inputs passed in 388.47 seconds, including the 105 historical-route inputs |
| Coverage | The 14 D05 positions use the two smaller graphs 12 and 2 times. All 978 T06 states were covered by 251 representatives in four shards |
| Lean | The library and text LRAT checker compiled. Six new theorems checked. The last implication retains explicit hypotheses |
| Regression suite | 88 tests passed, including 13 new ones. Solve and replay control flow used simulated calls |

**The 388.47 seconds cover input reconstruction and audit only.** No SAT solver ran and no historical LRAT was replayed during these release checks. There is no recorded end-to-end acceptance of 296 freshly computed proofs. This timing cannot predict solving time.

## Historical evidence and conditional conclusion

The original general H18 argument uses H16, W22 reductions and 49 + 51 historical checks. The two final exclusions use one D05 proof and four T06 proofs. Both order-17 supports of D05 are in the 49. The two subgraphs leave no new order-22 SAT instance. Historical digests help identify inputs but cannot replace proofs. See the [dependencies](REFERENCES.md) and [six Lean statements](lean/MathProof/Thrackle/Bound22.lean).

The sections below retain the evidence for previous versions. The bipartite H18 needed at order 19 is weaker than the general H18 used here.

# Bipartite cores of order 19 · v0.5 evidence

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Argument](proofs/thetas.md) · [Shards](certificates/THETAS19.md) · [Fresh runs](verification/bound22.md)

## Archived research evidence

The table summarizes accepted historical text LRAT records. Each input has a SHA-256 identifier. Action counts include deletions and are unsuitable as a correctness test for a new derivation.

| Purpose | Proofs | Historical actions |
|---|---:|---:|
| Order-17 dumbbell supports | 4 | 8,814,117 |
| D01, D02, D03, D05 | 4 | 10,768,762 |
| Order-17 supports for T07 | 2 | 8,366,427 |
| 20 shards of T04–T06 plus T07 | 21 | 96,810,755 |
| **Eight local exclusions with supports** | **31** | **124,760,061** |

Research records cover T06 on 25 December 2026, T04, T05 and T07 on 26 December, and the two smaller graphs earlier. The [theta ledger](certificates/thetas19.json) identifies inputs, proofs and replay counts. The [pole tables](certificates/poles19.json) provide reference representatives. T04, T05 and T06 each have their own 978 necessary states. The original T07 argument invoked the order-17 bound. The v0.5 source identifies the two smaller inputs and reconstructs their use at each splice.

## Reproduction status for v0.5

- **Historical evidence.** The research runs have receipts for all 31 proofs. The combined argument uses the lower-order bound and W22, accounting for eight local and eight cited exclusions.
- **Source provided.** Reconstruct shards, audit inputs, solve anew, independently check LRAT and reuse checked proofs. Historical proof streams are excluded from this distribution.
- **Local source checks on 2026-12-30.** Python 3.12.9 on Windows rebuilt the 64 candidates, 16 bipartite cores and 21 exported files. All 12 JSON ledgers and 75 tests passed. Lean 4.36.0 built the theorems and checker and ran `Check.lean`. The combined exclusion theorem still assumes the three groups of exclusions.
- **Formula audits.** `--audit19` checked 6 order-17 supports and 25 order-19 inputs. `--independent19 --audit19` checked 67 lower-order inputs and 33 at order 19. All 31 shared inputs matched by ID and SHA-256. The latter audit also checked the eight W22 graphs directly. Only D06 and T02 have direct historical receipts among those eight.
- **Local timings.** The two input audits took 103.08 s and 244.75 s respectively, with some overlap under a shared 25% CPU and 8 GiB commit limit. These times exclude SAT solving and LRAT replay.
- **T07.** A test caught a request for the crossing sign of adjacent edges. The corrected generator rebuilds all 718,056 clauses with the original [recorded digest](certificates/thetas19.json). A regression test covers both endpoints.
- **Proof status.** These checks did not regenerate proofs, replay the 31 historical streams or test a full cache replay. Neither route has a complete v0.5 solve-and-replay run on record. Input audits alone cannot establish unsatisfiability.
- **Scope.** There is no end-to-end formalization of the geometry, general result for non-bipartite graphs of order 19 or solution of the full conjecture.

The remaining sections preserve earlier records. Their commands, proof volumes and timings apply to those versions. Use the guide above for v0.5.

---

## Verification of four 19-vertex dumbbells · v0.4

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Argument](proofs/dumbbells.md) · [Reproduction guide](verification/bound22.md) · [Eight proofs](certificates/DUMBBELLS19.md)

## Full replay on 29 December 2026

The following command ran in a separate copy without previous builds, a solver cache or an external proof directory. The tools were Python 3.12 and Lean 4.36.0.

~~~sh
python -B reproduce.py --dumbbells19
~~~

The process exited with code zero. All eight inputs passed the byte-for-byte check and all eight LRAT derivations were accepted. These two checkpoints appeared in the output.

~~~text
SUPPORT PASS  4 proofs  8814117 checked actions
DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879 checked actions
~~~

| Case | Clauses | LRAT actions including deletions | Checker time |
|---|---:|---:|---:|
| [S01 · D(6,6,6)](certificates/d_6_6_6/README.md) | 350,433 | 967,806 | 7.342 s |
| [S02 · D(6,8,4)](certificates/d_6_8_4/README.md) | 1,008,136 | 2,672,361 | 31.131 s |
| [S03 · D(6,10,2)](certificates/d_6_10_2/README.md) | 1,014,690 | 2,610,734 | 31.324 s |
| [S04 · D(8,8,2)](certificates/d_8_8_2/README.md) | 1,001,968 | 2,563,216 | 35.961 s |
| **Four order-17 prerequisites** | **3,375,227** | **8,814,117** | **105.758 s** |
| [D01 · D(6,6,8)](certificates/d_6_6_8/README.md) | 717,486 | 2,684,129 | 27.504 s |
| [D02 · D(6,8,6)](certificates/d_6_8_6/README.md) | 717,561 | 2,695,379 | 23.254 s |
| [D03 · D(6,10,4)](certificates/d_6_10_4/README.md) | 717,643 | 2,630,343 | 25.583 s |
| [D05 · D(8,8,4)](certificates/d_8_8_4/README.md) | 717,578 | 2,758,911 | 28.792 s |
| **Four order-19 targets** | **2,870,268** | **10,768,762** | **105.133 s** |
| **Total** | **6,245,495** | **19,582,879** | **210.891 s** |

**Total elapsed time was 295.23 seconds, about 4 min 55 s.** This includes the initial build, classification, integrity checks, formula generation and audits, decompression and replay. It excludes downloading, extracting the repository and installing the tools. The table shows time reported by the checker alone. The reference PC used Windows 11, a Ryzen 9 9950X3D (16 cores, 32 threads), 32 GB RAM and NVMe storage. Shared limits were 50% CPU and 15,258 MiB of committed memory. Peak committed memory for this process group was about 1.49 GB. Time and memory use vary by machine.

The eight proofs occupy 2,672,722,262 bytes in 110 parts and expand to 7,022,730,632 bytes. The W(6,13) example from v0.2 is retained. The integrity check covers all ten JSON files and 120 parts in [SHA256SUMS](SHA256SUMS). This command skipped replay of W(6,13).

## Evidence and scope

- Of the [56 checked splice positions](certificates/windows19.json), 16 produce a 4-cycle and 40 produce the four order-17 prerequisites with multiplicities 12, 24, 2 and 2. Each prerequisite has a direct proof independent of smaller cases.
- Each target passed checks of the four-edge prefix, wire map, 966 splice clauses and final formula after symmetry selection. The audits of 128, 2, 2 and 512 sign assignments found 36, 1, 1 and 136 representatives respectively. See the historical hashes for the [targets](certificates/dumbbells19.json) and [prerequisites](certificates/L17.json).
- The [Lean project](lean/README.md) compiled and all 61 Python regression tests passed, including missing files, tampering and simulated failures. These tests are separate from the proof count.
- This run checked the bundled proofs step by step. The eight SAT searches were not repeated. The [geometric derivation of the formulas](proofs/dumbbells.md) needs human review. The four order-19 conclusions themselves are independent of W22. Together with the eight W22 cases they cover 12 candidates. This version leaves T04, T05, T06 and T07 without an exclusion.

---

Earlier records follow. Counts of exports, tests and bundled archives refer to those versions. With the new splice table v0.4 exports 21 files and includes four original order-17 proofs.

## Classification and checks at order 19 · v0.3

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Order 19](proofs/nineteen.md) · [Reproduction guide](verification/bound22.md)

### Checks on 28 December 2026

- **Classification.** Two enumerations agreed on the 64 parent candidates. Chain reconstruction, cyclic orders and graph two-coloring agreed with a separate enumeration of even partitions of 20. The [16 cores](certificates/CASES19.md) consist of 3 wedges, 6 dumbbells and 7 theta graphs. Every core has 19 vertices, 20 edges and parts of sizes 9 and 10.
- **Diagrams and data.** Regenerated 20 files covering the JSON, table, overview, 16 numbered SVGs and offline gallery. The SVG checks read back segment endpoints, vertex colors and cyclic orders at the branch vertices. Classification including export took about 0.1 seconds on the reference PC.
- **Formal checks.** The [standalone Lean 4.36.0 project](lean/README.md) compiled and checked the parameter characterization, complete list, distinctness and W22 arithmetic. All 48 Python tests passed. Some tests inject corrupt inputs or simulate failures. The test count is independent of the proof count.

### Replay of two archived proofs

Rebuilt the strengthened four-edge inputs from the [historical receipts](certificates/receipts19.json), checked their digests and audited the serialized clauses. Verified both the compressed and decompressed proof hashes against the archives and replayed each proof with the Lean checker compiled from this source. Both passed.

| Core | Clauses | LRAT actions including deletions | Checker time in this run | Historical solver time |
|---|---:|---:|---:|---:|
| [D06 · D(8,10,2)](diagrams/19/d_8_10_2.svg) | 716,858 | 7,040,239 | 112.619 s | 9,138 s |
| [T02 · Θ(2,6,12)](diagrams/19/t_2_6_12.svg) | 717,200 | 12,794,220 | 248.130 s | 30,948 s |
| **Total** | **1,434,058** | **19,834,459** | **360.749 s** | **40,086 s** |

This run regenerated the inputs and replayed existing proofs. It did not repeat the two long solver runs. The two order-19 archives occupy about 4.36 GB compressed and are omitted. Classification reads neither archive. The optional `--cross19` route can generate new proofs, which may have different action counts.

**Scope.** Eight cases reduce to the [external even-wedge theorem and doubling lemmas](REFERENCES.md). These include both cases above. No certificates from the external paper were replayed here. In v0.3 the other eight cases were listed without an exclusion. The [argument](proofs/nineteen.md) discusses the geometric reduction and encoding assumptions. The classification requires none of the exclusions.

---

## Appendix · Checks through order 18 recorded for v0.2

[Home](README.md) · [简体中文](RESULTS20.zh-CN.md) · [Argument](proofs/eighteen.md) · [Reproduction guide](verification/bound22.md)

The statement under study is that **a finite simple plane thrackle with at most 18 vertices has at most as many edges as vertices**. The historical computer-assisted argument invokes two external results. Version 0.2 also supplies a computation that can check the premises directly. That second route has not been run to completion here.

### How the historical argument covers order 18

Combine the [bound used for orders through 16](REFERENCES.md) with the [49 cases at order 17](certificates/CASES.md). A remaining counterexample through order 18 reduces to one of [54 cores](certificates/CASES18.md), comprising 6 wedges, 21 dumbbells and 27 theta graphs.

| Historical basis | Cases | Evidence |
|---|---:|---|
| Direct four-edge conditions | 46 | 6 ordinary and 40 strengthened encodings |
| Three-edge path splicing | 5 | The shortened graph uses the bound through 16 |
| Literature reductions by doubling, W22 | 3 | [Three numerical targets and sources](proofs/eighteen.md), no corresponding local historical LRAT streams |
| Total | 54 | [Original ledger](certificates/L18.json) and [51 local receipts](certificates/receipts18.json) |

The 51 historical inputs comprise **28,287,542** clauses. Their replays record **303,115,933** LRAT actions including deletions. Ledgers and receipts provide provenance. They cannot replace proof streams. The complete original [W(6,13)](certificates/w_6_13/README.md) is bundled. New proofs for the other 50 can be generated by solving again.

Order 17 retains the v0.1 [ledger](certificates/L17.json) and [receipts](certificates/receipts.json) with 24,903,718 clauses and 129,914,097 historical actions. There are 37 four-edge cases and 12 separation cases. Five of the latter use the order-15 premise. The original [D(6,6,6)](certificates/d_6_6_6/README.md) is bundled. The remaining 48 can be recomputed.

### Independent computation from the checkout

`python -B reproduce.py --through 18` processes [188 inputs through order 16](certificates/through16.json), 49 at order 17 and 54 at order 18. The three W22 cases `t_3_3_13`, `d_6_10_3` and `d_8_10_1` now have [separate splice inputs](certificates/additional18.json). This makes **29,995,631** clauses at order 18 across 46 direct and 8 splice cases. There are no historical action counts for the three new inputs.

Report full independent computational acceptance only after `THROUGH 18 PASS  291 proofs` and a successful exit. Fresh proofs can differ from the originals. The historical and independent routes handle the same three cases differently. Count those cases once.

### Packaging checks on 27 December 2026

| Check actually performed in a separate copy | Result |
|---|---|
| `lake build MathProof replay` and `lake env lean Check.lean` | Lean 4.36.0 built the rosters, bipartite sublist and replay checker and checked the stated theorems |
| `python -B -m verification audit --through 18` | **291/291** inputs regenerated, digests matched and semantic audits passed in about 448 s. No solving or replay in this step |
| Historical comparison | All 51 order-18 formulas and variable maps matched the archives. Acceptance records and compressed sizes were checked |
| `python -B reproduce.py --through 14 --cache proof-cache` | **113** proofs generated and checked in successive runs from the bottom up, **11,996,989** actions. The last pass replayed all earlier cache entries |
| `python -B -m verification replay --case w_6_13 d_6_6_6` | Both bundled originals passed, **3,505,990** actions in about 41 s |
| Separate spot check of the archived `t_2_8_9` | **5,061,236** actions passed for this splice case. This original is outside the package |
| `python -B -m unittest discover -v` | 32 tests passed. Some simulate subprocesses or the solver path to check control flow only |

**Outstanding checks** include the full independent solve and replay of orders 15 through 18, solving and replaying the three new inputs and replaying every original archive again. Historical receipts, input digests, completed tests and pending computations are distinct. The timings describe the observed runs only.

### What remains open to review

[Core reduction, rotations, splicing and geometric necessity](proofs/eighteen.md) are mathematical arguments. The Python enumeration and audits require code review. [Lean](lean/README.md) checks the parameter lists and soundness of the LRAT checker. Execution also relies on parsing, compilation and the runtime environment. The plane geometry has not been fully formalized in Lean. This result does not cover the general case above order 18.
