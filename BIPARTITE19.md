# v0.5 · Bipartite graphs through 19 vertices

**English** · [简体中文](BIPARTITE19.zh-CN.md)　|　[16 cases](certificates/CASES19.md) · [Argument](proofs/thetas.md) · [Reproduction](verification/order19.md) · [Evidence](RESULTS.md)

[v0.6](BOUND22.md) · **TianSha**　·　**v0.5**　·　[Source available · MITNC-1.0](LICENSE)

In a plane thrackle, adjacent edges meet only at their common endpoint and independent edges cross exactly once. Under the premises below, the computer-assisted argument gives **at most as many edges as vertices in every finite simple bipartite thrackle on at most 19 vertices**. Non-bipartite graphs of order 19 lie outside this conclusion. The general conjecture remains open.

**Source distribution.** This version ships the enumeration, formula generators, auditors, checker, historical digests and offline diagrams. You can generate proofs locally without earlier downloads, LRAT volumes or private files.

**Release checks.** The classification, both input audits (31 and 100 inputs), Lean build and 75 tests passed. The two audits overlap. The historical proofs were checked individually during research. The v0.5 release checks did not run a SAT solver or replay LRAT proofs.

## The 16 candidates

| Basis for exclusion | IDs | Count |
|---|---|---:|
| [W22 and doubling lemmas](REFERENCES.md) | W01–W03, D04, D06, T01–T03 | 8 |
| [v0.4 dumbbells](proofs/dumbbells.md) | D01, D02, D03, D05 | 4 |
| [v0.5 theta graphs](proofs/thetas.md) | T04, T05, T06, T07 | 4 |

These groups are disjoint. Two historical cross-checks, D06 and T02, already belong to the first group. The conclusion **through** order 19 also uses the bipartite bound through order 18, called H18 here. The [independent route](verification/order19.md) targets all relevant cases directly.

[Overview](diagrams/19/index.svg) · [Filterable offline gallery](diagrams/19/index.html) · [Derivation of the 16 candidates](proofs/nineteen.md)

## Four theta graphs added in this version

![T05 with paths of lengths 4, 6 and 10 between two poles](diagrams/19/t_4_6_10.svg)

$\Theta(a,b,c)$ consists of three internally disjoint paths between the same poles. Lengths count edges. The diagrams show abstract adjacency, the two color classes and vertex numbers. They make no claim about crossing orders.

| Graph | Coverage | Target inputs | Historical LRAT actions |
|---|---|---:|---:|
| [T04 · Θ(4,4,12)](diagrams/19/t_4_4_12.svg) | 978 states, 251 orbits | 6 | 21,437,103 |
| [T05 · Θ(4,6,10)](diagrams/19/t_4_6_10.svg) | 978 states, 502 orbits | 10 | 41,730,557 |
| [T06 · Θ(4,8,8)](diagrams/19/t_4_8_8.svg) | 978 states, 251 orbits | 4 | 18,385,948 |
| [T07 · Θ(6,6,8)](diagrams/19/t_6_6_8.svg) | 14 splice positions, 36 sign representatives | 1 | 15,257,147 |

T07 also requires two direct order-17 inputs. The other three are direct exclusions. The [shard index](certificates/THETAS19.md) lists the individual cases. Historical action counts include deletions. Fresh proofs may have other lengths.

## Reproduce locally

Use a writable copy of the repository and **64-bit Python 3.12**. Run from its root. Classification and formula audits use only the standard library and do not start a solver.

~~~sh
python -B reproduce.py --classify19
python -B reproduce.py --audit19
~~~

Solving also needs **[Lean 4.36.0 with Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0)** and **[CaDiCaL 2.1.2](https://github.com/arminbiere/cadical)**. Once installed, the tools can run offline. No proof downloads are required. Choose one route.

**Reproduce the original argument.** Assume H18 and the cited W22 result. Solve six support inputs, four dumbbell inputs and 21 theta inputs. Each proof must pass independent LRAT replay.

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache
~~~

**Recompute all bipartite candidates.** Start with smaller orders and solve all eight W22 cases directly as well. This more expensive route has no completed end-to-end run on record. Any unresolved input leaves the independent verification incomplete.

~~~sh
python -B reproduce.py --independent19 --cache proof-cache
~~~

Try `python -B reproduce.py --bipartite19 --only t_4_4_12-g03` first. Plan for a modern 64-bit CPU, 16–32 GB of RAM and at least 60 GB of free SSD space for the original route. For the independent route allow 150 GB or more and monitor usage. Budget hours to days. Minimum requirements are unmeasured. Repeat with the same cache after interruption. Every cached proof is rechecked. See the [commands, expected output and troubleshooting](verification/order19.md).

## Evidence and scope

- [Records](RESULTS.md) and [SHA256SUMS](SHA256SUMS) identify historical inputs and data. Classification and digest checks alone establish no UNSAT result.
- [Lean](lean/README.md) addresses discrete inventories, conditional implications and the core checker logic. Review of the geometric implications, implementation and execution environment remains necessary.
- The [order-17](proofs/README.md), [order-18](proofs/eighteen.md) and [dumbbell records](certificates/DUMBBELLS19.md) remain available. See [CITATION.cff](CITATION.cff) for attribution.
