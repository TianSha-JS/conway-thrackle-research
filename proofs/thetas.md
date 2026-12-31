# Bipartite thrackles on at most 19 vertices

[Home](../README.md) · [简体中文](thetas.zh-CN.md) · [Shard index](../certificates/THETAS19.md) · [Reproduction](../verification/order19.md)

## 1. Claim and premises

Use the [general-position and sphere conventions](README.md) for finite simple graphs. A bipartite plane thrackle on $n\le19$ vertices has $m\le n$ edges. This page describes the computer-assisted argument in the research records and the finite checks needed to reproduce it. An end-to-end run of the new v0.5 driver is pending.

Suppose $m>n$. Take a component of positive excess, retain a spanning tree and two further edges, and repeatedly remove leaves. The core remains bipartite and thrackled with exactly one more edge than vertex. Assuming H18 (only its bipartite part through order 18 is needed), it has 19 vertices and 20 edges. The [census and rotation parity](nineteen.md) leave three wedges, six dumbbells and seven theta graphs.

- [W22 and doubling](../REFERENCES.md) exclude W01–W03, D04, D06 and T01–T03. Historical checks for D06 and T02 overlap these eight.
- The [four other dumbbells](dumbbells.md) require their own formulas and four direct order-17 cases.
- T04–T07 are treated below, without W22. Two direct cases supply the smaller graphs needed by T07.

Under H18, W22 and the geometric implications, successful formula audits and proof checks therefore exclude every one of the 16 candidates. This deduction does not apply to general non-bipartite graphs.

## 2. Endpoint projections for T04, T05 and T06

Orient all three paths from vertex 0 to vertex 1 and number edges from zero in path order. All lengths are even. Fix the rotation at one pole and use the reverse order at the other. On all 20 edges impose the [strengthened four-edge conditions](eighteen.md). The [auditor](../algorithms/audit_cut4.py) checks the physical clauses against independently enumerated rotations. T05 uses a single base prefix before any extra selection constraints.

Keep only the first and last edge of each path. Since each path has length at least four, these edges form two disjoint three-edge stars. There are nine crossing signs between the stars. Along each edge there are three comparisons among the three edges of the opposite star. This gives $9+6\times3=27$ bits.

| Case | Physical edge numbers | Actions | Orbit sizes | Representatives |
|---|---|---:|---|---:|
| T04 | 0,3,4,7,8,19 | 4 | 238 of size 4, 13 of size 2 | 251 |
| T05 | 0,3,4,9,10,19 | 2 | 476 of size 2, 26 of size 1 | 502 |
| T06 | 0,3,4,11,12,19 | 4 | 238 of size 4, 13 of size 2 | 251 |

For each four-edge subset enumerate orders and signs. Trace faces using the endpoint rotations and alternating rays at crossings. Restriction of a genuine drawing stays on the sphere, so it must pass the Euler characteristic test. Joining the 15 tables on common variables gives 978 necessary states per graph. Some locally feasible states might fail to extend to a drawing of the entire graph.

The [coverage procedure](../algorithms/poles19.py) builds the states before comparing with the [saved representatives](../certificates/poles19.json). Permute equal-length paths and optionally reverse all paths together. Induce a vertex bijection from all 20 oriented edges, requiring both pole rotations to be preserved or both reversed. In the latter case mirror the drawing. A mirror, reversal of one edge and exchange of an ordered pair each negate a crossing sign. Order bits also depend on the reading direction and the ordering of the compared labels. Retain the lexicographically least 27-bit word in each orbit. The 26 fixed states of T05 account for the difference between 502 and half of 978.

Each shard has one selector per representative and requires at least one selected state. Compare the original clause body byte for byte, then substitute each representative's 27 physical bits and its one-hot selector assignment into every appended clause. Expand the orbits and check that each original state belongs to exactly one shard. After relabelling, every genuine drawing therefore satisfies some input. All 6, 10 and 4 proofs, respectively, must pass to exclude the three graphs.

## 3. The 14 splice positions of T07

In $\Theta(6,6,8)$ a branch of length $k$ has $k-2$ consecutive triples $x,u,v,y$. The two internal vertices have degree two. The outer vertices are distinct and nonadjacent. Let $p$ be the crossing of the outer arms. Retain $xp,py$, smooth locally at $p$ and remove $u,v$. The two length-six branches give eight occurrences of $\Theta(4,6,8)$. The length-eight branch gives six of $\Theta(6,6,6)$. The [contraction routine](../algorithms/theta19.py) reconstructs vertices, edges and rotations, then traces the resulting paths. Both [L17](../certificates/L17.json) entries use `full`, `smaller=0` and rotation 1.

A successful splice contradicts those direct exclusions. For another edge $e$, let $L_e,R_e$ record proper crossings with the discarded arms $pu,vp$, excluding endpoint contacts. The original two outer edges have $2-[x\in e]-[y\in e]$ proper crossings with $e$. The required count drops by exactly one. A failure is equivalent to $L_e=R_e$. The two retained arcs are simple and met only at $p$, so a small smoothing can avoid all other edges.

The curve $p,u,v,p$ is simple and closed. Edge $e$ crosses the middle edge once, giving $1+L_e+R_e$ crossings with this curve. Hence a failure means the endpoints are on opposite sides. The unused rays at the crossing put $x,y$ on the same side. Assign $u,v$ to that side as well. The failure set is exactly a cut of the original graph. It is nonempty. Every theta edge lies on a cycle, so there are no bridges and the cut has at least two edges.

For each position, use four clauses to define each of 17 failure flags. Add 17 clauses requiring some true flag after any one flag is omitted. This adds $14(4\times17+17)=1190$ clauses. The [splice audit](../algorithms/splice.py) recomputes the required counts using the retained arms. Swapping the length-six paths and simultaneously reversing paths give four transformations with the necessary reflections. The [sign audit](../algorithms/symmetry19.py) verifies that eight selector clauses retain exactly one member of each orbit among 128 seven-bit assignments, leaving 36 representatives. The final input contains 718,056 clauses.

Number the T07 edges from zero in path order. The two length-six paths start with edges 0 and 6 at one shared endpoint and end with edges 5 and 11 at the other. The seven signs in the selector clauses use the edge pairs `(12,19)`, `(0,11)`, `(5,6)`, `(1,7)`, `(4,10)`, `(2,8)` and `(3,9)`. The edges in each pair have disjoint endpoints.

## 4. Replacing both finite premises with computation

`--independent19` enumerates the lower-order lists in two ways, compares BFS two-colouring with cycle parity and solves the bipartite subset in ascending order. Replacing a three-edge path by a single edge preserves opposite endpoint colors. Hence the order-18 splices only require the bipartite bound already checked through order 16. The five order-17 records that require order 15 are outside the bipartite subset. The driver rejects any unexpected smaller-order dependency. The six direct order-17 supports are included here.

For each of the eight order-19 cases assigned to W22, build strengthened four-edge constraints on the original graph. Require independent auditing and an accepted LRAT proof for each. This alternative needs no private proof files. Its total computational feasibility has not been established. A satisfying assignment to necessary conditions would leave the case unresolved, without establishing a drawing.

The [conditional Lean theorem](../lean/MathProof/Thrackle/Thetas.lean) takes the three groups of exclusions as explicit hypotheses. See the [checker boundary](../lean/README.md). The entire geometric derivation has not been formalized.
