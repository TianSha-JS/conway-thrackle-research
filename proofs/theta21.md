# Excluding Θ(2,10,10) on 21 vertices

[Home](../README.md) · [简体中文](theta21.zh-CN.md) · [Leaves and bit order](../certificates/THETA21.md) · [Atlas](../diagrams/21/index.html) · [Run](../verification/README.md)

**Claim.** The finite simple graph formed by three internally disjoint paths of lengths 2, 10 and 10 between two poles admits no standard plane thrackle drawing. Edges are simple arcs. Adjacent edges meet only at their common endpoint and independent edges cross properly exactly once. Use the [general position and sphere conventions](README.md), with no triple interior intersections.

Suppose a drawing exists. It gives a satisfying assignment for at least one final formula. The computational step refutes each formula. The historical route invokes doubling and W22 in Section 4. The independent route replaces that use by one more direct calculation. The geometric implications below apply to both.

![The paths and their shared short arm](../diagrams/21/t_2_10_10.svg)

## 1. Labels and pole rotations

Orient the paths from vertex 0 to 1. Path A uses edges 0 and 1, B uses 2 through 11, and C uses 12 through 21. There are $2+1+9+9=21$ vertices and 22 edges. The numbers in the diagram are vertex IDs.

Traverse A forward and B backward to obtain an oriented closed curve K. Outside the pole disks C crosses K exactly $10(2+10)-4=116$ times, subtracting the four adjacent pairs. The sectors containing C at the two ends therefore have equal winding parity. Just to the left of K the parity changes at each passage through a self-crossing. Along A there are $2(12-3)=18$ such passages, again even. Thus C lies on the same local side of K at both poles. Since the incoming and outgoing arms of K interchange, the cyclic orders of path names are opposite. Reflect globally if necessary to fix the counterclockwise edge orders at 0 and 1 to $(0,2,12)$ and $(1,21,11)$, respectively. This is rotation bit 1 in [graphs.py](../algorithms/graphs.py).

## 2. Necessary four-edge conditions

For independent oriented edges let $s(i,j)$ be the orientation sign of their tangents at the crossing. Interchanging them negates the sign. When both $j,k$ are independent of $i$, let $o(i,j,k)$ mean that $i$ meets $j$ before $k$. Store the compared pair in increasing order. Actual orders satisfy the transitivity clauses. Evaluate the auxiliary variables by their gate definitions.

Restrict a drawing to any four edges. The planarization is connected because every pair meets. Opposite half-edges alternate at crossings. Tracing faces with the prescribed cyclic orders at original vertices and crossings gives $V-E+F=2$. The [independent enumerator](../algorithms/audit_four.py) tries signs and encounter orders, keeping spherical rows. The [clause auditor](../algorithms/audit_cut4.py) reads the physical DIMACS and wire map, verifies the constant and order clauses, and checks the group clauses against the spherical rows. Only necessity is used. Such rows need not fit together to give a drawing.

| Input | Four-edge groups | Initial clauses | Variables | Clauses |
|---|---:|---:|---:|---:|
| Common 21-vertex formula | 7,315 | 40,801 | 212,075 | 1,096,138 |
| Direct 19-vertex T03 | 4,845 | 25,761 | 135,505 | 717,202 |

## 3. From 52 necessary states to 14 representatives

Take the first and last edges in each path, in the order $H=(0,1,2,11,12,21)$. The two edges of A meet, leaving eight independent pairs between poles. Each short-path edge has one order comparison. Each of the remaining four has three. Together there are 8 signs and 14 comparisons.

The [cover](../algorithms/theta21.py) identifies common columns across the 15 four-edge subsets, propagates forced values and branches on both values of free columns. A branch fails only if a table empties. A separate [face insertion](../algorithms/insertion21.py) starts with one edge of A, adds the other and then the four leaf edges. At each step it visits every starting sector and every possible segment of an outstanding required edge on the current face. Crossing that segment enters the next face. Any actual restriction can retrace its last edge after deletion, giving completeness by induction. Restoring directions and pole rotations, the procedures agree on the entire set of 52 distinct 22-bit words.

Exchange the long paths or reverse all paths, reflecting as needed to restore rotations. The code verifies the vertex bijection on the full graph and the action on signs and comparisons. Reversing an edge reverses its row. Reflection reverses crossing signs. The four transformations give 12 orbits of size four and two of size two. Take each least word in lexicographic order, S00 through S13. Its 22 units bring the common formula to 1,096,160 clauses. For the 13 representatives other than S09, check one refutation each.

## 4. Shortening at S09 and the two routes

Each long path has eight three-edge windows. Write one as $x,u,v,y$ with edges $a,b,c$. Both internal vertices have degree two and there is no edge $xy$. Let $p=a\cap c$. Try keeping $xp,py$, smoothing the join at $p$ and deleting $u,v$. A valid shortening would turn a path of length ten into one of length eight. Reconnecting the endpoints and retracing maximal chains for every window yields Θ(2,8,10), entry [T03](../certificates/CASES19.md).

- **Standard route.** By [doubling and W22](../REFERENCES.md), a drawing of T03 would yield a drawing of two even cycles with exactly one vertex in common, of lengths $2+8=10$ and $2+10=12$. Their sum is 22, covered by the cited theorem. Doubling the original target would instead yield 12 and 12 with sum 24, beyond this bound.
- **Independent route.** Use the direct Section 2 formula for T03 without splicing or lower-order bounds. The parity counts in Section 1 become 96 and 14, so the rotation bit remains 1. An accepted refutation of this formula excludes T03 directly. No historical success is claimed for this step.

Assume T03 excluded by either route. For every other edge $e$ let $L_e,R_e$ indicate interior meetings on the discarded pieces $pu,vp$ respectively. Endpoint contacts do not count. The original interior count is $2-[x\in e]-[y\in e]$ and must fall by exactly one. Thus $e$ is an error precisely when $L_e=R_e$. With no errors the new edge is simple and all required meetings survive, contradicting the exclusion of T03.

The curve $puvp$ is a Jordan curve. Edge $e$ crosses it $1+L_e+R_e$ times, so the errors are exactly the edges joining opposite sides. The retained rays at $p$ lie on the same side and so do $x,y$. Assign $u,v$ to that side. The errors form a nonempty cut of the original graph, which is bridgeless. Hence at least two errors occur in each window. Define 19 flags per window with four clauses each and require at least one true flag after omitting any single flag. This adds 304 variables and 1,520 clauses. The [separate audit](../algorithms/splice.py) recomputes the truth conditions using the retained intersections and checks the absence of bridges.

## 5. Seven-edge projections and three final leaves

Extend S09 separately by each of 3, 10, 13 and 20. From the faces of the fixed six edges enumerate the required segment crossings, reconstruct the rotation systems and retain genus-zero completions. A [second enumeration](../algorithms/extend21.py) starts over with one edge and extends only after recovering S09. Comparing all oriented rows gives 66, 66, 57 and 57 options, with 28 new literals per option. Use one selector per row implying all 28 literals, and require at least one selector in each group. Every drawing has all four projections. Arbitrary choices from different groups need not coexist. This adds 246 variables and 6,892 clauses.

Test positivity of $s(3,0)$ and $-s(10,1)$, corresponding to literals $-2,28$. Simultaneous reversal sends edge $i$ to $1-i,13-i,33-i$ on the respective paths. Composed with a reflection it fixes the 22 S09 units and exchanges the additional bits. Reversing both crossing edges preserves their sign, while reflection negates it. The action is on a hypothetical whole drawing, so all necessary conditions still hold afterwards. Pair 10 is covered by 01. Append the two units for 00, 01 or 11. Each final file has 212,625 variables and 1,104,574 clauses.

## 6. Conclusion and trust boundary

After checking the LRAT refutations of the [13 + 3 leaves](../certificates/THETA21.md), every possible drawing implies a satisfying assignment for a refuted formula, a contradiction. S09 is never counted as an extra leaf. The 16 historical replays use the standard route for T03. See [evidence](../RESULTS.md).

The [Lean statements](../lean/MathProof/Thrackle/Theta21.lean) cover the parameters, orbit arithmetic, dispatch and conditional combination. Geometric necessity and refutation of the physical formulas remain explicit premises of the combination theorem. Review the geometry, Python enumeration and input audit, account for compilation and runtime, and replay the required proofs. There is no end-to-end Lean formalization from the definition of a plane drawing.
