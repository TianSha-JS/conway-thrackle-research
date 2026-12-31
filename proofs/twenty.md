# Why there are exactly 19 candidate bipartite cores at order 20

[Home](../README.md) · [简体中文](twenty.zh-CN.md) · [Case table](../certificates/CASES20.md) · [Reproduction](../verification/census20.md)

## 1. Scope

**Proposition.** Let $G$ be a finite simple connected bipartite graph with 20 vertices, 21 edges, minimum degree at least two and no 4-cycle. Up to isomorphism, retaining a representative of the branch rotations allowed by the thrackle parity conditions up to global reflection, there are exactly **10 thetas and 9 dumbbells**.

A rotation is the cyclic order of the incident edges at a vertex. A representative records a necessary condition. Its existence says nothing about whether every independent pair of edges can cross exactly once while adjacent edges meet only at their common endpoint. The census does not enumerate crossing orders.

**Why these hypotheses?** In a bipartite counterexample on at most 20 vertices, some connected component has more edges than vertices. Keep a spanning tree and two additional edges, then repeatedly remove a leaf and its incident edge. Each deletion removes one vertex and one edge. The resulting connected bipartite core has $m=n+1$ and minimum degree at least two. Restricting a thrackle drawing to a subgraph preserves the thrackle property. The [4-cycle argument](README.md) gives the last restriction.

Assume the [bipartite result through order 19](thetas.md) with its stated premises. The core must then have 20 vertices. By the [general edge bound through order 22](bound22.md), the original graph has at most 21 edges and hence already equals this core. The earlier results explain why this census applies to a hypothetical counterexample. The enumeration at fixed order stands on its own.

## 2. Exhaustion of shapes

The degree sum gives

$$
\sum_{v\in V(G)}(\deg v-2)=2m-2n=2.
$$

The summands are nonnegative. There is one degree-four vertex or there are two degree-three vertices. All other vertices have degree two. Follow each branch end through degree-two vertices until reaching a branch vertex, possibly the starting vertex. Connectivity precludes a separate cycle of degree-two vertices. These maximal chains partition the edges.

- **W · two cycles meeting at a vertex.** The four ends at the sole branch vertex form two cycles. Both lengths are even, so their sum cannot be 21. There are no such candidates.
- **D · dumbbell.** With two degree-three vertices each returning chain uses two ends at its vertex, leaving an odd number of chains between the vertices. If there is one connecting path, each end also carries a cycle. Write $p\le q$ for the two cycle lengths and $\ell$ for the connector length. Both cycles are even, and simplicity and the absence of a 4-cycle give $p,q\ge6$. Since $p+q+\ell=21$, the connector has positive odd length.
- **Θ · theta.** If there are three connecting paths, their interiors are pairwise disjoint. Write $a\le b\le c$ for their lengths. All pair sums are even, so the lengths have the same parity. Their sum is 21, hence all are odd. The condition $a+b\ge6$ also prevents two parallel paths of length one.

Conversely, constructing the chains of the stated lengths yields a simple connected graph with minimum degree two. The vertex counts are $2+(a-1)+(b-1)+(c-1)=20$ and $p+q+(\ell-1)=20$, respectively. All simple cycles are even and have length at least six. A dumbbell has a bridge and a theta has none. Adjacency recovers the maximal chain lengths. Sorting removes the choices of names for the three paths or for the two cycles.

## 3. A hand enumeration

All lengths count **edges**. For a theta, fix the odd number $a\le7$, take odd $b$ in the interval $\max(a,6-a)\le b\le\lfloor(21-a)/2\rfloor$, and set $c=21-a-b$.

| Shortest path $a$ | Choices for $b$ | IDs | Count |
|---:|:---|:---|---:|
| 1 | 5, 7, 9 | 20-T01 through 03 | 3 |
| 3 | 3, 5, 7, 9 | 20-T04 through 07 | 4 |
| 5 | 5, 7 | 20-T08 through 09 | 2 |
| 7 | 7 | 20-T10 | 1 |

For a dumbbell, fix the odd number $\ell\le9$, take even $p$ with $6\le p\le\lfloor(21-\ell)/2\rfloor$, and set $q=21-\ell-p$.

| Connector $\ell$ | Choices for $p$ | IDs | Count |
|---:|:---|:---|---:|
| 1 | 6, 8, 10 | 20-D01 through 03 | 3 |
| 3 | 6, 8 | 20-D04 through 05 | 2 |
| 5 | 6, 8 | 20-D06 through 07 | 2 |
| 7 | 6 | 20-D08 | 1 |
| 9 | 6 | 20-D09 | 1 |

This gives $10+9=19$ distinct graphs. In both families a path of length one consists of a single edge with no interior vertex. Compare the following cases.

| [20-T01 · Θ(1,5,15)](../diagrams/20/t_1_5_15.svg) | [20-D01 · D(6,14,1)](../diagrams/20/d_6_14_1.svg) |
|:---:|:---:|
| ![A single edge in the middle](../diagrams/20/t_1_5_15.svg) | ![A single edge between cycles](../diagrams/20/d_6_14_1.svg) |

## 4. Rotations and schematic diagrams

There is only one cyclic order at a degree-two vertex. In a dumbbell each cycle can be relabelled in reverse independently. This normalizes the rotations at the two branch vertices to bit zero.

Direct the theta paths from vertex 0 to vertex 1. Use global reflection to fix the first rotation. Traverse the first path forward and the second backward, forming the even cycle $K$. Outside the end neighborhoods the third path crosses $K$ exactly $c(a+b)-4$ times. This number is even, so the two end sectors have the same winding parity relative to $K$. The color just left of the traversal changes $a(a+b-3)$ times along the first path, counting both visits at a self-crossing. Here $a$ is odd, so this number is odd. The two sectors of the third path are consequently on opposite local sides of the traversal. Thus the counterclockwise path orders at the two poles **agree**, giving bit zero. See the [rotation parity argument](README.md) and the [even-path case at order 19](nineteen.md).

For example [20-T07](../diagrams/20/t_3_9_9.svg) has lengths 3, 9, 9. Numbering edges from zero in path order, the two rotations are $(0,3,12)$ and $(2,11,20)$. They list the paths in the same order.

The diagrams show connectivity only. The colors show the bipartition and rings mark degree-three vertices. Read $a,b,c$ on the middle, upper and lower paths, or $p,q,\ell$ on the left cycle, right cycle and connector. Use the printed counterclockwise edge IDs or the atlas details for rotations. Angles in the schematic do not encode them.

## 5. Six additional conditional exclusions

The classification is complete at this point. Now invoke [Filković's doubling lemmas and W22](../REFERENCES.md). W22 excludes a thrackle consisting of two even cycles meeting at just one vertex, each of length at least six, with **sum of lengths** at most 22.

- For Θ, doubling the shortest path gives lobes $(a+b,a+c)$ of total length $21+a$. Only $a=1$ meets the bound, giving 20-T01, 02 and 03.
- For D, doubling the connector gives $(p+2\ell,q)$ of total length $21+\ell$. Only $\ell=1$ meets the bound, giving 20-D01, 02 and 03.

The resulting pairs in construction order are $(6,16),(8,14),(10,12)$ and $(8,14),(10,12),(12,10)$. Distinct inputs can have the same unordered target. The doubling lemmas supply the geometric implication from a hypothetical drawing to a drawing of the target. Arithmetic checks alone cannot establish that implication.

This leaves **seven thetas and six dumbbells** outside the reduction. The [direct proofs for 20-T06 and 20-T07](thetas20.md) cover two of those thirteen. Combining both routes leaves **five thetas and six dumbbells** in v0.8. Neither direct result enters the enumeration.

## 6. Independent checks

The [two enumeration routes](../algorithms/bipartite20.py) start from §3 and from the general core census respectively. The second route generates 71 cases under the [general necessary conditions](README.md), compares with ordered compositions, recovers maximal chains from the actual edges and tests bipartiteness by breadth-first search. The resulting 19 keys must agree exactly with the direct enumeration. The parent count of 71 already incorporates necessary filters.

[Lean](../lean/MathProof/Thrackle/Twenty.lean) checks the parameter equivalence, rotation bits, absence of duplicates, counts and six targets. Its final theorem takes doubling and W22 as explicit hypotheses. The reduction from drawings to parameters, closed-curve parity and earlier results require the written arguments. The [verifier](../verification/twenty.py) also compares the JSON, case table, diagrams and offline atlas against a fresh reconstruction.
