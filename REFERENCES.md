# References and dependencies

[简体中文](REFERENCES.zh-CN.md) · [Home](README.md) · [Proof](proofs/global.md)

## v1.0 · Geometric inputs and comparison

The [global proof](proofs/global.md) uses Ivan Filković, [*Conway's thrackle conjecture: an upper bound of 6n/5*, v1](https://arxiv.org/pdf/2612.39642v1), Theorem 1.1(a,b) for H16 and W22, Lemmas 4.2–4.3 for doubling, Lemmas 4.4–4.5 for the parity embedding and excursions, and Proposition 4.6 for disjointness, spacing and shared-side bounds. H16 concerns order at most 16. W22 excludes two even cycles meeting at just one vertex when their lengths sum to at most 22. These geometric inputs and external results remain cited premises of the standard route. The coefficient $6/5$ in the calculator is only a reference slope. See the preprint for its additive terms and size thresholds.

[H18](proofs/eighteen.md) is needed for general graphs. [B19](proofs/thetas.md) is restricted to bipartite ones. See the [20-vertex](proofs/thetas20.md) and [21-vertex](proofs/theta21.md) reductions for the three finite theta exclusions. [Reproduce the local calculations](verification/global.md) to check their inputs and proofs. The CI workflow checks inputs and arithmetic only.

**Related work, checked 2 January 2027.** Xidan Song, [*A 568/477 upper bound for thrackles via cycle overlaps and dual cuts*](https://hexagonmath.org/2612.11292v1), 29 December 2026, [archive](https://doi.org/10.5281/zenodo.25752803). The abstract reports exclusions of $\Theta(2,10,10)$ and $\Theta(3,7,11)$ and a leading coefficient $568/477$. It is slightly smaller than $1604/1347$. This compares slopes only. We do not use Song's theorem as a premise or claim priority, optimality, or verification of that work. The [MathWorld overview](https://mathworld.wolfram.com/ConwayThrackleConjecture.html) also lists this preprint.

**Scope.** The two-edge overlap of a 10-face and a 14-face involves $\Theta(2,8,12)$, distinct from the excluded pair of 12-faces. We do not set the former count to zero or claim a general $63/53$ bound.

## v0.9 · One 21-vertex theta, two routes

The standard route for [Θ(2,10,10)](proofs/theta21.md) needs only the [T03](certificates/CASES19.md) instance of the earlier bipartite result. The reduction of Θ(2,8,10) uses the theta doubling lemma and the even-wedge exclusion W22 in [Ivan Filković, arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1), Theorem 1.1(b) and the reductions in Lemmas 4.2–4.3. The resulting lengths are 10 and 12. Only the numerical applicability is checked here. This route accepts the external result as cited.

The [independent route](verification/README.md) requires an accepted direct T03 proof for the four-edge formula, then all [16 leaves](certificates/THETA21.md). It never substitutes the external result for a failed direct computation. Both routes rely on the written geometry, Python code, compiler and replay runtime. The original 16 receipts cover the first route.

## v0.8 · Two direct proofs

The [two odd thetas](proofs/thetas20.md) require the sphere parity and four-edge argument given in this repository. Their [29 inputs](certificates/THETAS20.md) use no lower-order bound or W22. The [reproduction guide](verification/order20.md) lists the external build and SAT tools. The proof of each exclusion uses an accepted LRAT trace for every final interval.

## Classification and previous results

The [fixed-order classification](proofs/twenty.md) uses degree counting, chain lengths, bipartiteness and the [parity argument](proofs/README.md). Its 19 entries can be regenerated without any earlier computational bound. The application to hypothetical counterexamples on at most 20 vertices uses the [order-19 bipartite result](proofs/thetas.md) and, for the original graph’s edge count, the [bound through order 22](proofs/bound22.md).

For the **six conditional exclusions**, the argument uses Ivan Filković, [arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1), Theorem 1.1(b) and Lemmas 4.2–4.3. The [table](certificates/CASES20.md) records the lobe lengths. The command checks the numerical hypotheses and does not replay the external proof library. The six cases are disjoint from the two direct proofs.

[Home](README.md) · [简体中文](REFERENCES.zh-CN.md) · [Order 19](proofs/nineteen.md) · [Order 18](proofs/eighteen.md) · [Order 17](proofs/README.md)

## v0.6 · General edge bound

The [proof](proofs/bound22.md) uses general H18 plus the direct exclusions of [D05](proofs/dumbbells.md) and [T06](proofs/thetas.md). The order-18 argument uses connected components of arbitrary graphs. A bound restricted to bipartite graphs would leave a gap in the longest-chain deletion. Four-cycle exclusion follows from parity in [the order-17 proof](proofs/README.md).

- `--original22` keeps Filković’s H16 and the three applications of W22 with doubling in [order 18, §4](proofs/eighteen.md). The number in W22 bounds the sum of two even cycle lengths. The order-22 edge bound proved here concerns the number of vertices of an arbitrary graph.
- `--independent22` replaces those finite results with 188 lower-order inputs and three further order-18 inputs. This still requires the geometric arguments for the reductions, the order and crossing-sign clauses and the coverage of all cases. [Input map](certificates/BOUND22.md).

## v0.5 · The complete bipartite split

The [theta argument](proofs/thetas.md) handles four additional cases. Its local computations require only two shorter theta graphs, both in [L17](certificates/L17.json). The original combined argument uses the order-18 bound and the eight W22 reductions below. The alternative `--independent19` attempts every required lower-order bipartite input and all eight reductions' original graphs directly. This route awaits an end-to-end run.

## v0.4 · Four dumbbells

The [argument](proofs/dumbbells.md) checks the exact set of shortened graphs. The only inputs needed from order 17 are [four direct proofs](certificates/DUMBBELLS19.md) from the order-17 ledger. The remaining shortenings give a 4-cycle. Neither the full bound through order 17 nor W22 is needed for D01, D02, D03 or D05. The v0.4 subtotal of 12 used W22 for eight cases.

## Earlier results and tools

- Ivan Filković, [Conway's thrackle conjecture, an upper bound of 5n/4](https://arxiv.org/abs/2612.01414), arXiv:2612.01414, 2026. Theorem 1.1 supplies the external result through 16 vertices, including the 15-vertex input used by five rows. See also Definition 2.1 and Lemma 3.3 for drawing conventions and parity. The [author's implementation](https://github.com/trivial-si/ctc/tree/80fed7267f0df626ac98b610164c63117e195310) is an external reference for the graph labels.
- Ivan Filković, [arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1), 2026. W22 uses Theorem 1.1(b) and Lemmas 4.2 and 4.3. See [§4 at order 19](proofs/nineteen.md) for the eight reductions, the [table](certificates/CASES19.md) for the target lengths and [§4 at order 18](proofs/eighteen.md) for the three earlier cases. Enumerating the 16 candidates is independent of these exclusions.
- Grace Misereh and Yuri Nikolayevsky, [Thrackles containing a standard musquash](https://dmtcs.episciences.org/articles/4534/download#page=4), §2.1, Lemma 1. Background for shortening a three-edge path. This version spells out the required special case in [§3](proofs/README.md).
- The historical proofs use [CaDiCaL](https://github.com/arminbiere/cadical) with text LRAT output. The checker uses the [Lean 4](https://github.com/leanprover/lean4) standard library. Neither solver binaries nor external source trees are redistributed.

The two external computational results explain the historical argument. The command `reproduce.py --through 18` computes these cases directly without reading third-party certificates. No priority claim is made.
