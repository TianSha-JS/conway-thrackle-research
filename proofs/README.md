# The 17-vertex argument

[Home](../README.md) · [简体中文](README.zh-CN.md) · [Cases](../certificates/CASES.md) · [Sources](../REFERENCES.md)

**Claim.** A finite simple graph on at most 17 vertices with a plane thrackle drawing has $m\le n$.

**Historical input H16.** Use [Filković, Theorem 1.1](https://arxiv.org/abs/2612.01414) for at most 16 vertices. H15 below is its restriction to 15 vertices. This chapter treats exactly 17 vertices. The [v0.2 induction](eighteen.md) also provides a solver route through all earlier orders.

## 1. Why there are three families

Vertices are distinct. Edges are simple arcs with no other vertex in their interior. Adjacent edges meet only at their common endpoint. Independent edges cross properly once. At a multiple crossing, separate the branches inside a small disk. Their endpoints on the boundary alternate pairwise, so the boundary order consists of a sequence repeated twice. Chords between the corresponding points cross once per pair. A small generic displacement avoiding triple crossings and a collar reconnecting the original ends preserve the required meetings. Choose disjoint disks for the finitely many crossings. Add a point off the graph to work on an oriented sphere. Cycles in the original graph may self-cross.

Suppose $m>n$. Some connected component has positive excess. Keep a spanning tree plus two further edges in that component. Repeatedly remove a leaf and its incident edge. The difference between edge and vertex counts stays one. Every restriction remains a thrackle. H16 forces the resulting connected core to have 17 vertices and 18 edges. Its minimum degree is at least two and

$$
\sum_v(\deg v-2)=2.
$$

Follow the maximal chains of degree-two internal vertices between branch vertices, allowing a chain to return to its start. A single degree-four vertex gives two cycles at that vertex. With two degree-three vertices there are either one or three chains joining them. One leaves a cycle at each end, three give a theta graph.

![Examples of the three families](cores.svg)

Two closed curves in general position on the sphere intersect evenly, by winding parity. A four-cycle would have crossing word $abab$. At the first crossing, close the two subwalks separately using adjacent rays in a small disk. The resulting closed curves would meet once at the second crossing. This excludes four-cycles. Two vertex-disjoint odd cycles would have an odd number of independent pairs across them, also impossible.

## 2. Parameters and rotations

All lengths count edges and sum to 18. Original vertex rotations are counterclockwise. Degree-two vertices offer no choice. We can relabel paths or reflect the whole drawing before assigning crossing signs.

| Family | Length restrictions | Rotation | Count |
|---|---|---|---:|
| $W(p,q)$ | $3\le p\le q$, neither 4 | $pq\bmod2$ | 6 |
| $D(p,q,\ell)$ | Same cycle restrictions, $pq$ even, joining path $\ell\ge1$ | 0 | 19 |
| $\Theta(a,b,c)$ | $1\le a\le b\le c$, $b\ge2$, no pair sums to 4 | $1-((ab+bc+ca)\bmod2)$ | 24 |

**W.** The two cycles meet $pq-4$ times away from the common vertex. Closing the two pairs of rays locally adds a crossing exactly when the pairs alternate. Even parity forces the displayed bit. Reversing the cycles normalizes the cyclic order within each type.

**D.** The two disjoint cycles cross $pq$ times. Orient each cycle independently to normalize the cyclic orders at the two branch vertices.

**Θ.** Direct all paths between the same ordered ends. Fix the first rotation by reflection. Bit zero means the second rotation agrees, bit one means it reverses. Choose two same-parity paths, temporarily called $a,b$, and traverse their even cycle $K$ forward on $a$ and backward on $b$. The remaining path meets $K$ away from its endpoints $c(a+b)-4$ times, an even number, so its two end sectors have the same winding parity with respect to $K$.

The color just to the left of the traversal changes at each crossing visit. Path $a$ has $a(a+b-3)$ visits, counting both visits to a self-crossing, hence parity $a\bmod 2$. With matching rotations the two sectors occupied by $c$ are on opposite local sides, and with opposite rotations they are on the same local side. Agreement therefore requires exactly that $a$ be odd. Since $a,b$ have the same parity, this is equivalent to $ab+bc+ca$ odd.

[graphs.py](../algorithms/graphs.py) enumerates the sorted lengths. [census.py](../algorithms/census.py) instead starts from ordered compositions and independently walks the degree-two chains to recover the shape, parameters and rotation. [Roster.lean](../lean/MathProof/Thrackle/Roster.lean) proves the arithmetic characterization, reduces the 17-vertex list in the kernel, and transfers an arbitrary per-case property to all permitted parameters. The topological reasoning above supplies the hypotheses.

## 3. Why any drawing would satisfy its formula

Fix the edge orientations. A sign records the orientation of each independent crossing. Positive means the first edge crosses the second from its left side to its right. A comparison records which of two crossings occurs first on a directed edge. Derive auxiliary gate values from earlier wires. A genuine linear order satisfies every transitivity clause. Only the implication **drawing ⇒ satisfying assignment** is used.

### Four-edge route · 37 cases

Each set of four edges inherits signs, orders and endpoint rotations. Even if the underlying graph of those edges is disconnected, its planarization is connected because every pair meets. The [independent enumerator](../algorithms/audit_four.py) tries crossing signs and orders, puts alternating directed rays at crossings according to sign, and traces faces by reversing a half-edge and advancing in the cyclic order. It retains the assignments with $V-E+F=2$. Every restriction of a genuine spherical drawing is retained.

The [clause auditor](../algorithms/audit_cut4.py) reads the physical DIMACS lines and wire descriptions. After the constant and order prefix it evaluates each block on the corresponding spherical assignments, requiring every clause to hold. There are $\binom{18}{4}=3060$ possible four-edge groups. The stronger encoding used for four of these cases goes through the same audit. No converse local-to-global theorem is needed.

### Separation route · 12 cases

Select three edges whose three pairwise contacts are distinct. Their subarcs joining consecutive contacts form a simple closed curve. Its two sides give a bit at each point off the curve. At a vertex on the curve the incoming and outgoing rays determine the sector of every unused ray. In particular, at a crossing where the curve turns, the two unused extensions lie on the same side.

Following another edge changes the bit exactly when crossing one of the selected subarcs. Crossing its extension preserves the bit. Values propagated along two outside edges agree at their common crossing. These facts impose equations on the sign, order and side variables. It is enough to retain any subset of the necessary equations. The [second auditor](../algorithms/audit_cnf.py) checks logical gates by truth tables and geometric consequences using reduced ordered binary decision diagrams. Extra local clauses are checked by the small rotation-system enumeration.

### Shortening in five of the twelve cases

Consider a simple path $x,u,v,y$ with edges $a,b,c$, internal vertices of degree two and no edge $xy$. Write $q=a\cap c$. The segments $qu,uv,vq$ bound a simple closed curve. The remaining arms toward $x,y$ lie on the same side, called outside. Suppose the inside contains no original vertex. Every other edge crosses $b$ exactly once and has both endpoints outside. It crosses the closed curve evenly, so it crosses exactly one of $qu,vq$.

Remove the three sides and join $xq$ to $qy$ in a small disk. An edge independent of $x,y$ retains exactly one of its two crossings with $a,c$. An edge incident to one endpoint loses its unique interior crossing with these two edges and retains just its common endpoint. The new edge is simple and creates no parallel edge. This would leave 15 vertices and 16 edges, contradicting H15.

Thus some off-path vertex must lie inside. [advanced.py](../algorithms/advanced.py) separately enumerates centered paths and checks the appended clauses for each crossing sign. Only the [five marked cases](../certificates/CASES.md) use this inference. This step uses no conclusion at order 17.

## 4. From the ledger to a contradiction

For each permitted graph and rotation the [ledger](../certificates/L17.json) identifies a formula and a corresponding text LRAT refutation by SHA-256. In the original verification the executable checked the canonical input byte for byte and accepted a derivation of the empty clause. [Stream.check_sound](../lean/MathProof/Thrackle/Stream.lean) proves unsatisfiability for accepted action lists. [Replay](../lean/MathProof/Thrackle/Replay.lean) supplies parsing and compiled execution.

Accepting the audited necessity of the clauses and all 49 matching replays contradicts the assignment in §3 for every case in §2. The reduction in §1 gives the claim. A hash alone does not certify a contradiction. See the [reproduction guide](../verification/README.md) for the bundled proof, the other archived streams and fresh solver runs.
