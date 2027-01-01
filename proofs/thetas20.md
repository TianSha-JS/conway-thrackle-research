# Direct exclusions of two odd thetas on 20 vertices

[Home](../README.md) · [简体中文](thetas20.zh-CN.md) · [Reproduction](../verification/order20.md) · [Shards](../certificates/THETAS20.md) · [Offline atlas](../diagrams/20/index.html)

**Claim.** Three internally disjoint paths of lengths $(3,7,11)$ or $(3,9,9)$ between two common poles cannot form a plane thrackle. We use finite simple graphs drawn with simple arcs. Adjacent edges meet only at their shared endpoint and independent edges cross exactly once. See the [general position and sphere conventions](README.md).

Assume a drawing exists. After relabelling and possibly reflecting it, the drawing supplies a satisfying assignment to at least one final Boolean formula. Checking an unsatisfiability proof for every such formula excludes the graph. Neither direct exclusion requires smaller-order edge bounds, doubling or W22.

## 1. Why one pair of rotations suffices

Orient paths $a,b,c$ from vertex 0 to vertex 1. Number edges 0 through 20 in path order. The vertex count is $2+(a-1)+(b-1)+(c-1)=20$. Traverse the even cycle $K$ forward along the first path and backward along the second. Self-intersections are allowed. Outside small endpoint disks, the third path crosses $K$ exactly $c(a+b)-4$ times, subtracting the four incident pairs. This is even, so its two end sectors have the same winding parity with respect to $K$.

Immediately to the left of the traversal, winding parity changes at each crossing visit. The first path has $a(a+b-3)$ such visits, counting both visits to a self-crossing when appropriate. In both cases this number is odd. The end sectors of the third path must therefore be on opposite local sides of the oriented cycle. The incoming and outgoing branches of the cycle exchange roles at the poles, so the cyclic orders by path name agree. Fix a global reflection to obtain the following counterclockwise edge IDs, rotation bit zero.

| ID | Crossings of third path with K | Left-side flips | Pole 0 | Pole 1 |
|---|---:|---:|---|---|
| [20-T06](../diagrams/20/t_3_7_11.svg) | $11×10-4=106$ | $3×7=21$ | 0, 3, 10 | 2, 9, 20 |
| [20-T07](../diagrams/20/t_3_9_9.svg) | $9×12-4=104$ | $3×9=27$ | 0, 3, 12 | 2, 11, 20 |

The atlas shows connectivity only. Use the rotations above even when a crossing-free schematic displays different local orders.

## 2. Necessity of each base formula

Assign a crossing sign to each pair of independent directed edges. Record comparisons between crossings along an edge. Genuine orders satisfy transitivity. Evaluate auxiliary variables from their gate definitions. Every four-edge subset of the 21 edges inherits a spherical drawing. Replacing crossings by vertices gives alternating rays there and a connected planarization since every pair of edges meets.

The [independent enumerator](../algorithms/audit_four.py) tries signs and orders, traces faces under the prescribed rotations and keeps assignments with $V-E+F=2$. In particular every genuine restriction survives. The [clause auditor](../algorithms/audit_cut4.py) reads the physical DIMACS file and wire map. It checks the initial constant and order clauses, then checks the clauses for each group on the corresponding spherical assignments. Each graph has 32,641 initial clauses and $\binom{21}{4}=5985$ groups. Only the implication from a drawing to a satisfying assignment is needed.

| ID | Variables | Clauses | Base DIMACS SHA-256 |
|---|---:|---:|---|
| 20-T06 | 170,599 | 891,752 | `e179193d4d2e1eed12476cd88094bfb341ad62dbdad4c67f4803a3a419e5fbab` |
| 20-T07 | 170,597 | 891,754 | `64f56343d608d985ac2184b93d887d3989e8c4c179283469f7f38522a3c22042` |

## 3. From six edges to 978 necessary states

Select “Six pole edges” in the atlas. Take the first and last edge of each path in turn. Every path has at least three edges, so any two selected edges from opposite poles have disjoint endpoints. There are $3×3=9$ signs and $\binom{3}{2}=3$ comparisons on each of the six edges between crossings with the opposite star, giving 27 bits.

There are 15 four-edge subsets of the six. Each table uses its own columns. Identify equal columns across tables and discard incompatible rows. Fix values forced by the remaining rows and branch on both values of a free column. A branch fails only when a table empties. No drawing can be lost. Each graph gives 978 distinct bit strings. These are necessary states with no guarantee that they extend to drawings.

## 4. Why symmetry reduction is valid

Both graphs allow exchanging the poles while reversing every path. In 20-T07 the two paths of length nine may also be exchanged. The [action generator](../algorithms/theta19.py) checks the maps on all 21 edges and 20 vertices. If both endpoint rotations reverse, apply a global reflection. A sign flips for a reflection, for reversing either edge and for swapping the ordered pair, with flips combined modulo two. A comparison flips for reversing its carrier or swapping the order of the compared labels.

The [state checker](../algorithms/poles19.py) acts on the actual 27 column names. It verifies closure, chooses the lexicographically least string in each orbit and checks that the orbits partition the state set.

| Graph | Group order | Distribution | Representatives |
|---|---:|---|---:|
| 20-T06 | 2 | 489 orbits of size two, no singletons | 489 |
| 20-T07 | 4 | 13 orbits of size two, 238 of size four | 251 |

The transformation applies to the entire hypothetical drawing. The transformed drawing must again satisfy all the necessary conditions of section 2. This justifies using representatives without assuming that every SAT assignment comes from a drawing.

## 5. From the partition to physical inputs

Sort representatives and index from zero. For $N$ representatives and $k$ initial groups the boundaries are $\lfloor iN/k\rfloor$. For 20-T06 take $k=12$ and bisect groups 1, 3, 4, 5, 7 and 11. For 20-T07 take $k=8$ and bisect groups 2, 4 and 5. Round the midpoint down. Only final intervals count. For example, in 20-T06 the intervals $[163,183)$ and $[183,203)$ replace their parent $[163,203)$. This gives 18 plus 11 shards.

The [coverage checker](../algorithms/poles20.py) expands all representatives back to the original states and requires exactly one shard and representative index per state. It also compares a digest of each 978-entry ownership map against the historical record. The digest uses SHA-256 of compact JSON with sorted bit-string keys and values `[shard suffix, representative index]`. The [shard table](../certificates/THETAS20.md) lists every interval and input identifier.

Retain all base clauses and give each representative in the interval one selector. Require at least one selector. Fix constant columns by unit clauses. For a mixed column, each selector implies the appropriate bit and each bit value must have a supporting selector. A drawing matching a representative can set just its selector true. The checker binds the 27 columns to the wire map, compares the base clauses byte for byte and substitutes this assignment for **every representative** into every physical added clause. It checks the DIMACS header and complete digest as well. Thus a drawing implies satisfiability in at least one shard.

## 6. Final step and limits of formalization

Generate text LRAT with CaDiCaL per shard. The [checker in this repository](../lean/README.md) reads the audited formula, checks its canonical byte representation and replays the proof to contradiction. Every shard must pass. Historical replays used 76,183,619 and 42,375,233 actions respectively. The [receipts](../certificates/thetas20.json) provide comparisons. The `--thetas20` route requires actual accepted proofs for all selected inputs. The `--audit20` route stops at the input checks.

The [discrete Lean theorems](../lean/MathProof/Thrackle/OddThetas.lean) verify endpoints and counts and provide a conditional implication after the six W22 exclusions. They take the two direct exclusions as explicit hypotheses. The geometric implications, Python computations and coverage, and execution of the compiled checker are separate checks. The geometric theorem has not been fully formalized.

Combining the [census](twenty.md) and the six literature reductions with these proofs leaves 20-T04, 20-T05, 20-T08 through 20-T10 and 20-D04 through 20-D09. This release makes no claim about realizability of those eleven cases.
