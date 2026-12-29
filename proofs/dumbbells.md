# Why four 19-vertex dumbbells admit no thrackle drawing

[Home](../README.md) · [简体中文](dumbbells.zh-CN.md) · [Eight proofs](../certificates/DUMBBELLS19.md) · [Reproduction](../verification/README.md)

## 1. Claim and assumptions

Let $D(p,q,k)$ consist of disjoint simple cycles of lengths $p,q$ joined by a path of length $k$ whose internal vertices avoid both cycles. Lengths count edges. The graph has $p+q+k-1$ vertices and $p+q+k$ edges.

**Computer-assisted claim.** None of $D(6,6,8)$, $D(6,8,6)$, $D(6,10,4)$ and $D(8,8,4)$ admits a plane thrackle drawing. Graphs are finite and simple. Edges are simple arcs. Adjacent edges meet only at their shared endpoint and independent edges cross properly once. Multiple crossings can be separated in small disks and the drawing viewed on the oriented sphere. See [§1 of the order-17 argument](README.md).

D04 and D06, the other two dumbbells in the [classification](nineteen.md), retain their W22 literature reductions. The four cases proved here do not require W22. The original computations used the bound $H_{17}$ through 17 vertices to exclude the shortened graphs. Here we check the particular graphs that can arise. Neither the full $H_{17}$ nor an order-18 bound is assumed.

## 2. A worked example

![D01 has two 6-cycles and an 8-edge path](../diagrams/19/d_6_6_8.svg)

In D01 the three maximal chains have lengths 6, 8 and 6. Choose three consecutive edges with both internal vertices of degree two. A chain of length $h$ offers $h-2$ positions. Each 6-cycle offers four, all leading to a 4-cycle. The joining path offers six and all six lead to $D(6,6,6)$. This gives fourteen positions. The diagram labels vertices and illustrates adjacency only.

In general both branch vertices have degree three, so all three edges must lie on the same chain. A cycle has length at least six and the joining path has length at least four. The outer endpoints are distinct and nonadjacent. Each of the four graphs therefore has

$$
(p-2)+(q-2)+(k-2)=14
$$

positions. Entries count positions with the indicated result.

| Input | Contains C4 | $D(6,6,6)$ | $D(6,8,4)$ | $D(6,10,2)$ | $D(8,8,2)$ |
|---|---:|---:|---:|---:|---:|
| [D01](../diagrams/19/d_6_6_8.svg) | 8 | 6 | 0 | 0 | 0 |
| [D02](../diagrams/19/d_6_8_6.svg) | 4 | 6 | 4 | 0 | 0 |
| [D03](../diagrams/19/d_6_10_4.svg) | 4 | 0 | 8 | 2 | 0 |
| [D05](../diagrams/19/d_8_8_4.svg) | 0 | 0 | 12 | 0 | 2 |
| **Total** | **16** | **12** | **24** | **2** | **2** |

The [enumerator](../algorithms/dumbbells19.py) selects triples from the edge list, removes both internal vertices and joins the outer endpoints. It finds the path between degree-three vertices, removes its edges and traces the two cycles that remain. The three recovered lengths must agree with independently subtracting two from the appropriate chain. The [56 records](../certificates/windows19.json) include the vertices removed, edge IDs and replacement edge. Cycle lengths are sorted.

**Excluding the shorter graphs.** In a 4-cycle the two pairs of opposite edges each cross once. Reading the crossings along the cycle gives $abab$. Smoothing at the first crossing to close the two subwalks gives two closed curves crossing each other only once, contradicting intersection parity on the sphere. The [four bundled order-17 proofs](../certificates/DUMBBELLS19.md) exclude all other outcomes directly. $D(6,6,6)$ uses four-edge conditions. The other three use triangle separation with four-edge checks. All four have `smaller=0` in [L17](../certificates/L17.json) and use no reduction to order 15. See [§3 at order 17](README.md).

## 3. A necessary condition at each position

Write $a,b,c$ for the edges along such a path $x,u,v,y$. In a hypothetical drawing, $a,c$ meet once at a point $z$. Remove $u,v$ and the three edges, retaining $xz,zy$ and joining them in a small disk about $z$ to make an edge $xy$. The retained pieces meet only at $z$ and the disk contains no other edge. The replacement is simple. Its meetings with the remaining edges depend only on the interior crossings on those two pieces and on shared endpoints.

For each of the other seventeen edges $h$, let $r_h$ be its number of interior crossings with the retained pieces. Ignore shared endpoints. The required count $t_h$ is zero if $h$ is incident to $x$ or $y$ and one otherwise. Set

$$
e_h=[r_h\ne t_h].
$$

If all $e_h$ vanish, the shorter drawing is a thrackle, contradicting §2. At least one flag must be true at each position. A dumbbell has bridges, so we do not impose a two-error minimum.

The [encoder](../algorithms/splice.py) uses the encounter orders on the two old arms. It adds four defining clauses per error flag and one disjunction of all seventeen flags. This adds $14\times17=238$ variables and $14(4\times17+1)=966$ clauses per graph. The independent audit reads the retained pieces from their outer endpoints. For every assignment to the relevant order bits and each proposed value of the error flag, it checks the equivalence with the actual serialized clauses. It also matches the exact triples against the graph contractions of §2.

## 4. Four-edge prefix and symmetries

The two cycles can be numbered independently in either direction. This fixes the counterclockwise orders at both branch vertices, giving rotation bit zero. The encoding records crossing signs and the encounter order along directed edges. Restricting a real drawing to four edges produces a spherical drawing and must satisfy the corresponding local conditions. See [§3 at order 18](eighteen.md). The [auditor](../algorithms/audit_cut4.py) recomputes local rotations and truth tables for the strengthened four-edge clauses.

To choose representatives, reverse both cycles simultaneously and mirror the drawing when required. For equal cycle lengths one can also swap the cycles and reverse the joining path. The transformed drawing must satisfy all preceding necessary conditions. The selector fixes the sign between the first and last edges of the joining path to positive. For equal lengths it also compares signs between corresponding cycle edges with their reversed counterparts and chooses one order at the first difference.

The [symmetry audit](../algorithms/symmetry19.py) reconstructs the vertex bijection from oriented edge images and checks that both branch rotations are preserved or both reversed. Each of reflection, reversal of one edge and exchanging the order of two edge labels flips the sign. The audit enumerates every assignment on the sign bits actually used by the final clauses. It verifies that exactly one sign vector in each orbit satisfies the clauses. This uniqueness concerns the selected bits, without claiming uniqueness of a drawing.

| Graph | Sign bits | Assignments | Transformations | Representatives | Selector clauses |
|---|---:|---:|---:|---:|---:|
| D01 | 7 | 128 | 4 | 36 | 8 |
| D02 | 1 | 2 | 2 | 1 | 1 |
| D03 | 1 | 2 | 2 | 1 | 1 |
| D05 | 9 | 512 | 4 | 136 | 16 |

## 5. From clauses to exclusions

If a thrackle drawing existed, some equivalent labeling would satisfy the full formula. For each target we rebuild the input, check the digests of the prefix, variable map, splice formula and final formula, and audit the physical clauses. The checker compiled from the included sources takes that same DIMACS input and the decompressed LRAT proof. It round-trips the formula byte for byte and checks the derivation of the empty clause. This contradicts satisfiability. Each supporting graph is independently excluded first by the same certificate procedure. This gives the four conclusions of §1.

The [Lean parameter file](../lean/MathProof/Thrackle/Dumbbells.lean) checks the lists, four smaller cases, counts and conditional coverage. The [trust notes](../lean/README.md) separate stream-checker soundness, compiled execution and the human geometric argument. The entire passage from geometry to SAT has not been formalized in Lean. With W22, the four remaining cases listed in this version are theta graphs. No exclusions for those four are claimed here.
