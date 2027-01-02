# A global edge bound for thrackles

[简体中文](global.zh-CN.md) · [Reproduction](../verification/global.md) · [Assumptions and related work](../REFERENCES.md) · [Atlas](../diagrams/global/index.html) · [Premise index](../certificates/GLOBAL.md)

## 1. Statement, conventions and inputs

Let $G$ be a finite simple graph admitting a standard thrackle drawing in the plane. By [Filković, Lemma 2.2](https://arxiv.org/pdf/2612.39642v1) we may take simple polygonal arcs in general position without triple crossings. Adjacent edges meet only at their common endpoint and each independent pair crosses properly once. Write $n=|V|$, $m=|E|$. Put $\chi=2$ for a bipartite graph and $\chi=1$ otherwise. Under the inputs below we obtain

$$
1347m\le\max\{1347n,1604n-1640\chi\}. \tag{G}
$$

If there is no simple cycle of length twelve, we also obtain

$$
21m\le\max\{21n,25(n-\chi)\}. \tag{C}
$$

Both apply to disconnected graphs. Use the smaller upper bound when both apply. Neither formula proves $m\le n$ in general.

| Input | Role |
|---|---|
| [Filković, arXiv:2612.39642v1](https://arxiv.org/pdf/2612.39642v1), Theorem 1.1 and Lemmas 4.2–4.5, Proposition 4.6 | H16, the exclusion W22 of two even cycles meeting at one vertex with total length at most 22, doubling, parity embedding, short walks and face intersections |
| [H18](eighteen.md), [B19](thetas.md) | At most as many edges as vertices through order 18 in general, through 19 for bipartite graphs |
| [Two order-20 thetas](thetas20.md) | Exclude $\Theta(3,7,11)$ and $\Theta(3,9,9)$ |
| [Order 21](theta21.md) | Exclude $\Theta(2,10,10)$ to remove the last error term in (G) |

Here $\Theta(i,j,k)$ consists of three internally disjoint paths with common ends, lengths measured in edges. We need no classification at order 21 or complete exclusion at order 20. W22 concerns a sum of cycle lengths, distinct from the order-22 vertex bound in [v0.6](bound22.md).

## 2. Faces and short segments

Work first in a connected component of minimum degree at least two with $m>n$, using its own $\chi$. In the parity embedding replace vertices by disks, attach a half-twisted band for each edge in the prescribed rotations and cap each boundary walk with a disk. The surface is a sphere in the bipartite case and a real projective plane otherwise. The faces here are these walks. Crossing points in the drawing are never counted as vertices.

![Two sides of a twisted band](../diagrams/global/sectors.svg)

By the cited face lemmas, $f=m-n+\chi$, the lengths sum to $2m$, every length is even and at least six, and there is no immediate reversal. Faces of length at most 16 trace distinct simple cycles. Two faces of total length at most 22 are vertex-disjoint. An excursion from a $p$-cycle back to it, without internal vertices or edges on it and without backtracking, has length at least $18-p$.

An 18-face is simple as well. A repeated vertex would give connected support of minimum degree two on at most 17 vertices, hence by H18 a single cycle. Repeating that cycle would reuse a sector at a branch vertex. If none exists the entire component is a cycle, contrary to positive excess. The same support argument applies to shorter walks.

Call faces of lengths 6, 8 and 10 short, those of length at least 14 long. Denote the number of 12-faces by $u$. Cut each short face at its vertices of degree at least three. A single cut gives one entire segment. Each segment faces one long face throughout, because internal vertices have degree two and short faces cannot meet either another short face or a 12-face. At a branch vertex the opposite walk must leave the short cycle.

For a long face $F$ of length $d$, write $a,b,c$ for segment counts opposite 6-, 8- and 10-faces and $h,o,t$ for their respective total lengths. Set $s=a+b+c$, $g=d-h-o-t$. Let $A_F$ count original sides facing a 12-face. Then

$$
g\ge6a+4b+2c+A_F,\qquad g\ge9a+5b+c. \tag{1}
$$

Indeed, for distinct short cycles of lengths $p,q$ and a shortest joining path of length $\ell$, B19 gives $p+q+\ell-1\ge20$ and doubling with W22 gives $p+q+2\ell\ge24$. In the order $6,8,10$ the distances are bounded below by

$$
\begin{pmatrix}9&7&5\\7&5&3\\5&3&2\end{pmatrix}.
$$

A gap returning to the same cycle has length at least $18-p$. Each gap therefore pays at least the mean of the weights $9,5,1$ at its ends. This also works with a single returning gap. For the first inequality, a short cycle of length $p$ has distance at least $(12-p)/2$ from any 12-face by disjointness and the same doubling argument. At each end of a gap these initial edges cannot face a 12-face. The two reserves are disjoint by the preceding gap bounds. Sum around the walk, counting occurrences.

**Maximum length of one segment**

| $d$ | 6 | 8 | 10 |
|---:|---:|---:|---:|
|14|0|0|2|
|16|0|3|5|
|18|3|5|7|
|20|5|8|10|
|22 and up|6|8|10|

For $d\le16$ the only possible pairs are $(14,10),(16,8),(16,10)$. Two excursions would use at least $2(18-p)$ sides, leaving no shared edge. Thus a common segment of length $e$ forces a bipartite theta on $d+p-e-1$ vertices. B19 yields $e\le3,3,5$ respectively. In the first pair $e=3$ gives the excluded $\Theta(3,7,11)$. For $d=18,p=6$ use Proposition 4.6. For $d=18,p=8,10$, a segment of length at least $p-2$ leaves at most $20-p<2(18-p)$ other sides, again a single excursion and now a theta on at most 19 vertices. For $d=20$, a whole 6-cycle segment would repeat its attachment vertex. The support has at most 19 vertices, hence exactly 19 by H18 and the support argument. Only that vertex repeats, so the remaining 14 steps form a simple cycle, violating B19. Larger lengths use the entire short-cycle length as a cap.

## 3. Overlaps and suppression

Two 12-faces sharing an edge have only one excursion since two would cost at least twelve steps. Their intersection is one path of length $i$, with no extra shared vertex. Its internal vertices have degree two as both sectors between the path edges are occupied. Its ends are branch vertices. The resulting bipartite theta has $23-i$ vertices. B19 excludes $i\ge4$, and $i=3$ gives the excluded $\Theta(3,9,9)$. Let $E$ count adjacent pairs and $x$ those with $i=2$. Such a pair would give $\Theta(2,10,10)$. We retain $x$ until the last step.

![The two cycles share two consecutive edges](../diagrams/global/overlap.svg)

Suppress each maximal chain with internal degree two and branch vertices at both ends, allowing a return to the same vertex. There is a branch vertex since $m>n$. Write $v',e'$ for the resulting counts and $D=2e'-3v'$ for excess degree over three. Then $e'-v'=f-\chi$ and $2e'+2D=6(f-\chi)$. Faces still follow their original cyclic order.

![Three edges become one compressed segment](../diagrams/global/compress.svg)

Let $K,V$ be sums of compressed lengths over short and long faces respectively. Let $B$ count compressed edges between 12-faces and long faces, and $A=\sum A_F$ their total original length. Double counting gives

$$
12u=A+2E+2x,\qquad V+K+B+2E+2D=6(f-\chi). \tag{2}
$$

On $F$ let $k$ be compressed length and $l$ the number of its compressed sides facing 12-faces. Put $p_F=1$ when $s,l$ are both positive and zero otherwise. Let $z_F$ count corners between consecutive such $l$-sides. In the gaps between short segments, let $h_F$ count gaps containing these sides. Each such gap starts and ends with a side away from 12-faces, since those end sides touch a short face. Thus $k\ge 2s+l+h_F$, $z_F\le l-h_F$ and $p_F\le h_F$. For $s=0$ take $h_F=0$ and count corners by their following side. Consequently $3(s+p_F)+2z_F\le k+l+s$. With $Y=\sum(s+p_F)$, $Z=\sum z_F$ we get $3Y+2Z\le V+B+K$.

## 4. Transitions and the dual

Let $M$ count 12-faces meeting both types of neighbor, long and twelve. Each such face has at least two switches. At a trivalent vertex a switch pairs with a second switch and one long-face corner counted by $Z$. At degree $r\ge4$, mark the sectors belonging to 12-faces in cyclic order. Only the ends of a block of at least two marks can switch. A switch needs exactly one marked neighbor. At degrees four and five at most two switches occur. At higher degrees $r\le2(r-3)$. Counting occurrences also handles repeated visits. Hence $2M\le2Z+2D$.

![An arc through a shared side gives one dual edge](../diagrams/global/dual.svg)

Join the centers of adjacent 12-faces across one chosen shared edge. The arcs can be disjoint except at centers. This gives an embedded simple graph with degrees $r_i$. Every subgraph on $w$ vertices has at most $3w$ edges. To see this, peel vertices of degree below two. For a nonempty remainder with $v$ vertices and $e$ edges, a regular neighborhood has Euler characteristic $v-e$ and at most $2e/3$ boundary circles by simplicity and minimum degree two. Each complementary component has Euler characteristic at most one and has boundary. Thus $\chi\le v-e+2e/3$. Reinsert peeled vertices, each costing at most one edge.

Set $P=\sum_i\max(0,3-r_i)$. Remove all vertices of original degree below three in one round. Charge removed edges to their original degrees and apply the subgraph bound to the rest. Thus $E+P\le3u$. Face $i$ has $A_i\le12-r_i$ original sides facing long faces. For $r_i=0$ use $4A_i\le48\le3\cdot26$. For $r_i,A_i>0$ use $4(12-r_i)\le36+26\max(0,3-r_i)$. Summing gives $4A\le26P+36M$.

Using (2), the corner estimate and transitions gives $6u+6\chi\le A+2x+6(f-u)-3Y-2M$. The dual bound gives $6u\le A+2x-2P$. Take 18 times the former and 13 times the latter, then apply the bound on $4A$ to obtain

$$
186f+108\chi\le294(f-u)+27A-54Y+62x. \tag{3}
$$

## 5. Row inequality and summation

For $d=16$ let $q$ count octagon segments of length three, otherwise put $q=0$. Define

$$
W=10(d-12)-10h-5o-2t,\quad N=120+20h+15o+12t,\quad R=420b-630q.
$$

For every long face we use

$$
49N+540A_F-1080(s+p_F)+R\le771W,\qquad N\le24W. \tag{4}
$$

The integer proofs are [row](../lean/MathProof/Thrackle/Suppressed.lean) and [shortRow](../lean/MathProof/Thrackle/Global.lean). The hypotheses follow from (1), the caps, nonnegativity and $o\le2b+q$ for $d=16$. For a second check, enumerate nondecreasing segment lengths of each type at even $14\le d\le26$, retaining (1) for every integer $A_F\ge0$. This forgets order, permissible because (4) depends only on the multisets. The [39,911 rows](../certificates/long-faces.csv) include relaxations. For $d\ge28$, (1) implies $g\ge3h/2+5o/8+t/10$, hence $W\ge6d-120$. The first left side is at most $5880+980d$ since $R\le420s$ and $h+o+t+A_F\le d$. The second is at most $120+20d$. The lower bounds on the right exceed these at 28 and grow faster.

On one octagon at most two runs of length three face 16-faces. If one or two occur, at least one other run is necessary since three does not divide eight. Thus its total contribution to $R$ is nonnegative. See [all 22 partitions](../certificates/octagons.csv).

To see the two sums, let $f_j$ count faces of length $j$ and let $L$ count long faces. Sum over long faces only. Each short segment has one long face on the other side. Therefore

$$
\sum h=6f_6,\quad \sum o=8f_8,\quad \sum t=10f_{10},\qquad
\sum d=2m-6f_6-8f_8-10f_{10}-12u.
$$

Substituting in $W,N$ and using $f=L+f_6+f_8+f_{10}+u$ gives $\sum W=10(2m-12f)$ and $\sum N=120(f-u)$. Multiply (3) by 20. Its right side becomes $49\sum N+540A-1080Y+1240x$. Apply the first inequality of (4) summed over all long faces and use $\sum R\ge0$. The second inequality below follows by substituting $f=m-n+\chi$ and dividing by 20.

$$
3720f+2160\chi\le7710(2m-12f)+1240x,\qquad
4041m+4920\chi\le4812n+62x.
$$

Now use the [order-21 exclusion](theta21.md) to set $x=0$ and divide by three. Without a simple 12-cycle we have $u=0$. Summing the second inequality of (4) gives $f\le2(2m-12f)$, hence $21m\le25(n-\chi)$.

## 6. Return to all graphs

A component with more edges than vertices retains that excess when leaves are peeled. Its remaining core satisfies the preceding hypotheses. Restoring a leaf increases both counts by one, preserving each linear bound. Other components have $m_i\le n_i$, including isolated vertices. Each positive-excess core has $\chi_i\ge\chi$ since every subgraph of a bipartite graph is bipartite. If at least one such core exists, their total correction is at least $\chi$. The remaining components contribute at most one edge per vertex, below both linear slopes. If there is no such core, use the first term of each maximum. This proves (G) and (C) under the cited inputs.

[Assembly](../lean/MathProof/Thrackle/Global.lean) checks these numerical operations, including nonnegative vertex counts. It takes an assembly of counts and the [Census](../lean/MathProof/Thrackle/Suppressed.lean) witnesses as inputs. The geometric construction, finite refutations and the existence of this assembly for a drawing remain separate obligations. Neither the example census nor a tight row produces a drawing.
