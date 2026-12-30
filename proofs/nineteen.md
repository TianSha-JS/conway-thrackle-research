# Why there are exactly 16 bipartite cores

[Home](../README.md) · [简体中文](nineteen.zh-CN.md) · [16 cases](../certificates/CASES19.md) · [Reproduction guide](../verification/README.md)

## 1. Objects being classified

In a plane thrackle each pair of edges meets exactly once. Adjacent edges meet only at the common endpoint. Independent edges cross properly once. All graphs here are finite and simple. See [§§1–2 of the order-17 argument](README.md) for general position, parity on the sphere and exclusion of a four-cycle.

**Classification claim.** Consider connected bipartite graphs of minimum degree at least two with 19 vertices and 20 edges. Exclude four-cycles and impose the necessary parity conditions on cyclic orders at branch vertices. Up to relabeling and global reflection there are exactly **16 candidate cores**. A case records an abstract graph with one admissible rotation representative. It specifies neither all crossing orders nor the existence of a thrackle drawing.

**Connection to the conjecture.** If there are more edges than vertices, some connected component has the same property. Retain a spanning tree of that component and two other edges. Delete leaves with their incident edges until none remain. The resulting connected bipartite core has exactly one more edge than vertices. Given the [bound through order 18](eighteen.md), a bipartite counterexample of order at most 19 must yield such a core of order exactly 19. Counting the cores of this order does not require recomputing smaller orders.

## 2. Three possible shapes

The degree sum gives

$$
\sum_v(\deg v-2)=2m-2n=2.
$$

All summands are nonnegative. There is one degree-four vertex or two degree-three vertices. All other vertices have degree two. Trace maximal chains through degree-two vertices.

* **W, a wedge.** At the unique degree-four vertex the four ends pair into two returning chains. Both cycle lengths $p,q$ are even and at least six. Set $p\le q$ and $p+q=20$.
* **D, a dumbbell.** The number of chains joining the degree-three vertices is odd. If there is one, each end has a cycle. Write $\ell>0$ for the length of the joining path. Then $p+q+\ell=20$ with the same restrictions on the cycles as above. Hence $\ell$ is even.
* **Θ, a theta graph.** Three joining chains share only the two poles. Sort their lengths $a\le b\le c$. Each pair sums to an even cycle length, so all have the same parity. Their sum is 20, so all three are even. The shortest cycle must satisfy $a+b\ge6$.

The abstract graph recovers these lengths from its maximal chains. The shared vertex in W, the bridges in D and the three paths in Θ distinguish the families. Sorting removes repetitions within each family.

| Family | Enumeration by hand | Count |
|---|---|---:|
| W | The pairs are $(6,14),(8,12),(10,10)$ | 3 |
| D | For $p=6$, take $q=6,8,10,12$. For $p=8$, take $q=8,10$. Larger values leave no positive joining path. | 6 |
| Θ | For $a=2$ take $b=4,6,8$. For $a=4$ take $b=4,6,8$. For $a=6$ take $b=6$. Set $c=20-a-b$. | 7 |

This gives $3+6+7=16$. For example, the two cycles of $D(8,10,2)$ have 18 vertices together and the connecting path adds one internal vertex. In $\Theta(2,6,12)$ there are $1+5+11=17$ internal vertices besides the two poles. Both graphs have 20 edges.

### Checking the 64 parent candidates

The direct count above suffices. For a cross-check the program first drops the bipartite requirement, applies the [general core restrictions](README.md) and then colors the vertices. The 64 candidates already satisfy basic necessary conditions. This count concerns cores only.

| Family | Conditions before two-coloring | Candidates | Bipartite |
|---|---|---:|---:|
| W | $3\le p\le q$, neither cycle of length 4, $p+q=20$ | 7 | 3 |
| D | $3\le p\le q$, neither cycle of length 4, $p+q<20$, at least one even cycle | 27 | 6 |
| Θ | $1\le a\le b\le c$, $b\ge2$, $a+b+c=20$, no pair summing to 4 | 30 | 7 |
| **Total** | | **64** | **16** |

The two cycles in D are vertex-disjoint. If both were odd they would cross an odd number of times, contradicting closed-curve parity. For shorter cycle lengths $p=3,5,6,7,8,9$ there are respectively $6,5,8,3,4,1$ dumbbells. In Θ the restriction $b\ge2$ prevents parallel edges. For shortest path lengths $a=1,2,3,4,5,6$ the counts are $7,7,6,5,3,2$ respectively.

## 3. One rotation bit per tuple

Degree-two vertices give no choice. Cyclic orders are read counterclockwise up to cyclic shifts. Reflection reverses all orders at once.

* In W there are $pq-4$ proper crossings away from the shared vertex, an even number. Alternating rays would add one crossing when reconnecting each cycle in a small disk, contradicting the even parity of two closed curves. The rays of each cycle must be adjacent, recorded as $r=0$.
* In D we can read the two cycles independently in either direction and fix both degree-three orders, recorded as $r=0$.
* Direct the three paths of Θ from the same pole to the other. The first two form an even cycle. The third path crosses it $c(a+b)-4$ times away from the endpoints, giving the same winding parity in its two endpoint sectors. Following the first path, the color on the left of the cycle changes $a(a+b-3)$ times, also even. The sectors must lie on the same side. The [rotation argument](README.md) therefore gives opposite orders at the two poles, recorded as $r=1$.

The [diagrams](../certificates/CASES19.md) color the part containing vertex 0 teal (A) and the other part amber (B). Rings mark vertices of degree above two. The left and right cycles of W and D have lengths $p,q$. The horizontal bridge in D has length $\ell$. In Θ the middle, upper and lower paths have lengths $a,b,c$ respectively. The figures convey incidence and cyclic order only.

## 4. Literature reductions and two local checks

The census is complete before applying this step. We now record the exclusions covered in this release.

Use [Filković's W22 result and doubling lemmas](../REFERENCES.md). The target is a wedge of even cycles of length at least six and total length at most 22. W uses $(p,q)$ directly. For D, doubling the joining path gives $(p+2\ell,q)$ and sum $20+\ell$. For Θ, doubling the shortest path gives $(a+b,a+c)$ and sum $20+a$. The pairs retain construction order.

* All three wedges qualify.
* For D only $\ell=2$ qualifies, giving D04 and D06.
* For Θ only $a=2$ qualifies, giving T01, T02 and T03.

Eight cases meet the literature conditions. Version 0.3 only listed the other eight. Version 0.4 [checks the four remaining dumbbells](dumbbells.md). **D06 and T02 already belong to those first eight.** There are local computations for these two original graphs independent of W22. Strengthened four-edge projections give necessary clauses. The audit checks the clauses written to disk, and a Lean-built executable checks an LRAT derivation of the empty clause. See [§3 of the order-18 argument](eighteen.md) and [checker notes](../lean/README.md). Checking numbers does not establish the geometric doubling lemmas. The census does not replay the cited author's certificates.

## 5. Scope of verification

The [classifier](../algorithms/bipartite19.py) enumerates even length partitions directly. Another route compares two general enumerations of the 64 candidates, reconstructs chains from actual edge lists and uses breadth-first two-coloring. All 16 survivors must agree with the even partitions. The [auditor](../verification/classification.py) compares the JSON, table, figures and roster in the Lean source.

[Nineteen.lean](../lean/MathProof/Thrackle/Nineteen.lean) proves the membership equivalence, distinctness, counts and numerical reduction conditions. Its final theorem `afterW22` explicitly assumes the eight exclusions. The geometric passage to parameters requires human review. The release does not establish the general conjecture or exclude every candidate of order 19.

The [v0.5 argument](thetas.md) covers T04–T07 and states how to combine all 16 cases with the lower-order bound.
