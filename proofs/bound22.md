# An edge bound for thrackles on at most 22 vertices

[Home](../README.md) · [简体中文](bound22.zh-CN.md) · [Reproduction](../verification/bound22.md) · [Dependencies](../certificates/BOUND22.md)

**Theorem.** Let a finite simple graph with $n$ vertices and $m$ edges admit a plane thrackle drawing. If $n\le 22$, then $m\le n+1$. The graph may be disconnected and may contain odd cycles. The argument leaves the case $m=n+1$ open.

## 1. Inputs to the argument

Edges are simple arcs avoiding all other vertices. Adjacent edges meet only at their common endpoint. Every independent pair crosses exactly once. Deleting vertices or edges preserves these conditions. For the treatment of multiple crossings see [the general-position reduction](README.md).

| Fact required | Use | Justification |
|---|---|---|
| General $H_{18}$, meaning $m\le n$ through order 18 | Select a component and delete a chain | [Order 18](eighteen.md), including non-bipartite graphs |
| A four-cycle cannot be drawn | Exclude loops after suppression | [Closed-curve parity](README.md) |
| T06, $\Theta(4,8,8)$, cannot be drawn | Exclude the first shape | [Theta graphs, §2](thetas.md), all four shards |
| D05, $D(8,8,4)$, cannot be drawn | Exclude the second shape | [Dumbbells](dumbbells.md), with two order-17 supports |

In a four-cycle each pair of opposite edges crosses once. The crossings occur in the cyclic order $x,y,x,y$. Reconnect adjacent rays at $x$ to close each of the two walks from $x$ back to $x$. This gives two closed curves crossing just once at $y$, contrary to even intersection parity for closed curves in general position in the plane.

## 2. Find a core with two extra edges

Suppose $m\ge n+2$. The sum over components of their edge counts minus their vertex counts is at least two. By general $H_{18}$, each component with positive difference needs at least 19 vertices. There is room for only one such component, so its difference is at least two.

Keep a spanning tree of this component and any three additional edges. Repeatedly remove a leaf and its incident edge. This preserves connectivity and a difference of two, so the process cannot end at an isolated vertex. Write $n,m$ for the sizes of the resulting core. It has minimum degree at least two and $m=n+2\le24$.

Call a vertex of degree at least three a branch vertex and let $b$ count these vertices. Since

$$
\sum_v(\deg v-2)=2m-2n=4,
$$

we have $1\le b\le4$. From a branch vertex follow a maximal chain through degree-two vertices until reaching a branch vertex, possibly the starting one. The core is connected and has a branch vertex, so these chains partition the edges. Recording each chain as a single edge gives a multigraph, possibly with loops or parallel edges. Suppressing an internal vertex reduces both counts by one, so the number of chains is $k=b+2\le6$. **Suppression is only for counting.** No drawing of the multigraph is assumed.

## 3. All six chains must have length four

Lengths count original edges. Delete the $L$ edges and $L-1$ internal vertices of a longest chain, retaining the endpoints. The count applies even when the endpoints coincide. The remainder is still a thrackle, possibly disconnected, with

$$
(m-L)-\bigl(n-(L-1)\bigr)=1.
$$

General $H_{18}$ forces at least 19 remaining vertices, hence at least 20 remaining edges. Consequently

$$
20+L\le m\le 6L,\qquad m\le24.
$$

The first two bounds give $L\ge4$, while $20+L\le24$ gives $L\le4$. Thus $L=4$, $m=24$ and $n=22$. Attaining 24 edges with at most six chains of length at most four requires exactly six chains, each of length four. We have $b=4$, and all four branch vertices have degree three.

## 4. Only two shapes remain

A loop would lift to a four-cycle, already excluded. A triple edge would use up both endpoint degrees and disconnect the multigraph. Thus the multiplicity of any pair is at most two.

Label the vertices $A,B,C,D$. Write $a,b,c,d,e,f$ for the multiplicities of $AB,AC,AD,BC,BD,CD$, respectively. The degree equations are

$$
a+b+c=a+d+e=b+d+f=c+e+f=3.
$$

Compare the degree sum of any pair with that of the complementary pair. Edges between the two pairs cancel, giving $a=f,\ b=e,\ c=d$. Hence $(a,b,c)$ is either $(1,1,1)$ or a permutation of $(0,1,2)$. Relabelling $B,C,D$ identifies the six labelled possibilities in the second case. Every solid segment in the diagrams is an original edge. The diagrams record adjacency only.

### First shape · Replace every edge of the complete graph by a four-edge path

![First shape with a four-edge chain between each pair of A, B, C, D](../diagrams/22/k4.svg)

Delete the $AB$ chain and internal vertices 01, 02 and 03. The three paths between $C,D$ follow $CD$, $CA+AD$ and $CB+BD$. Their lengths are 4, 8 and 8, and they are internally disjoint. Vertices $A,B$ remain, now of degree two. This is exactly [T06](../diagrams/19/t_4_8_8.svg).

![The dashed AB chain is deleted, leaving three solid paths from C to D](../diagrams/22/k4-t06.svg)

### Second shape · Two doubled pairs and a matching

![Second shape with two chains each for AB and CD and one each for AC and BD](../diagrams/22/double.svg)

Delete the $BD$ chain and internal vertices 16, 17 and 18. Both $AB$ paths form an eight-cycle, and both $CD$ paths form a disjoint eight-cycle. The four-edge path $AC$ joins them. This is exactly [D05](../diagrams/19/d_8_8_4.svg). Vertices $B,D$ remain on their respective cycles.

![The dashed BD chain is deleted, leaving two eight-cycles and their connecting path AC](../diagrams/22/double-d05.svg)

Both operations delete parts of the original graph without creating any new edges. Its drawing would restrict to a drawing of the resulting 19-vertex, 20-edge subgraph. T06 and D05 rule out the respective possibilities, proving $m\le n+1$. Neither a general order-19 bound nor an exhaustive search at orders 20 through 22 is needed.

## 5. From geometry to reproducible checks

1. [Order 17](README.md) explains general position, rotation parity, local planarity and separation. [Order 18](eighteen.md) gives the lower-order induction and three-edge splice. Proceed in increasing order through 188 inputs up to order 16, then 49 at order 17 and 54 at order 18. Each use of a smaller graph is justified by an earlier stage.
2. The [14 splice positions of D05](../certificates/DUMBBELLS19.md) lead to $D(6,8,4)$ twelve times and $D(8,8,2)$ twice. The 49 inputs already include both direct checks. D05 requires one further input.
3. The [T06 projection](thetas.md) groups 978 necessary states into 251 representatives. All four shards are needed to cover the raw states. Any real drawing must satisfy the necessary conditions of the corresponding input, after an allowed relabelling into one of the shards where applicable. Each exclusion requires an independently accepted empty-clause derivation for every relevant input.
4. The [classifier](../algorithms/extremes22.py) tests $4^6$ multiplicity assignments on six pairs, including triple edges before filtering. It checks degrees and connectivity and considers all 24 relabellings. It expands the six chains and checks all 20 remaining edges against the previous cases under the [vertex bijections](../certificates/BOUND22.md). The illustrations impose no rotations. The order-19 results exclude all allowed drawings of each graph.
5. The [Lean module](../lean/MathProof/Thrackle/Bound22.lean) checks the arithmetic, the multiplicity split, roster membership and the conditional conclusion. Read this argument and the linked proofs for the core reduction, the subgraphs and the geometric necessity of the formulas. The [guide](../verification/bound22.md) separates input audits, the original argument and independent recomputation.
