# Why the 18-vertex verification suffices

[Home](../README.md) · [简体中文](eighteen.zh-CN.md) · [17-vertex argument](README.md) · [54 cases](../certificates/CASES18.md)

Write $H_j$ for the assertion $m\le n$ for finite simple plane thrackles on at most $j$ vertices. All lengths below count edges. We use the drawing conventions and general-position reduction in [§1 of the earlier argument](README.md).

## 1. One induction, two ways to check it

If a component has more edges than vertices, keep a spanning tree plus two edges and repeatedly discard leaves. The result is a connected simple thrackle of minimum degree two on some $r$ vertices and $r+1$ edges. Its total degree above two is two. Following its maximal degree-two chains gives two cycles sharing a vertex ($W$), two disjoint cycles joined by a positive-length path ($D$), or three internally disjoint paths with the same ends ($\Theta$). The parity arguments for a four-cycle and two vertex-disjoint odd cycles, and the rotation proof in [§§1–2](README.md), are independent of the size.

For the **historical route**, start with the cited $H_{16}$, then use the 49 exclusions at order 17. Thus any remaining core has 18 vertices. At 18, combine the 51 historical local checks with the three applications of doubling in §4.

For the **standalone computation**, start with simple graphs on at most four vertices. The same reduction would give a core, yet the allowed list is empty for each of these orders. Starting at five, independently enumerate and check every order in increasing order. The 188 inputs through 16 use only four-edge restrictions. At 17, five of the 49 formulas use $H_{15}$, now provided by the earlier levels. At 18, eight of the 54 formulas use $H_{16}$, also earlier. The three cited cases are now computed as well. An accepted run on **all 291** formulas therefore needs neither the external finite bound nor the external doubling exclusions. No instance assumes its own conclusion. The mathematical implications from drawings are still reviewed on paper.

## 2. The exact roster

Set the sum of the lengths to 19. At a degree-two vertex there is only one cyclic order. Reflection and relabeling allow one representative of the admissible rotations.

| Core | Conditions | Rotation bit | Count |
|---|---|---:|---:|
| $W(p,q)$ | $3\le p\le q$, neither length 4 | $pq\bmod 2$ | 6 |
| $D(p,q,l)$ | Same cycle restrictions, $pq$ even, $l\ge1$ | 0 | 21 |
| $\Theta(a,b,c)$ | $1\le a\le b\le c$, $b\ge2$, no pair sums to 4 | $1-((ab+bc+ca)\bmod2)$ | 27 |

For $W$, the $pq-4$ crossings away from the common vertex determine whether a local perturbation there must add one intersection. For $D$, reverse each cycle independently to fix the two rotations. For $\Theta$, choose two paths of the same parity. The third path crosses their even cycle an even number of times away from its ends. Tracking winding parity along the first path gives the bit above, including when one path has length one.

[Two Python enumerations](../algorithms/census.py) are compared, including a backwards walk along the physical chains. [Roster.lean](../lean/MathProof/Thrackle/Roster.lean) proves the arithmetic characterization for arbitrary order and checks the 17- and 18-vertex lists. The implication from the geometry to that characterization is a separate argument.

## 3. From a drawing to the clauses

Four-edge blocks use the contact order and oriented crossing signs of each edge. Restricting a drawing to any four labels gives a spherical rotation system. The [auditor](../algorithms/audit_cut4.py) checks the actual clauses on all such local assignments by enumerating rotations, walking face boundaries, testing Euler characteristic and evaluating gates. The order prefix uses transitivity. Both the ordinary and strengthened recipes require only this necessary direction. [Details for the four-edge and 17-vertex separation encodings](README.md).

### Three-edge splice

Take a simple path $x,u,v,y$ with edges $a,b,c$, degree-two internal vertices and no existing edge $xy$. Let $p$ be the crossing of $a,c$. Join the retained portions $xp,py$ inside a small disk around $p$. These portions meet only at $p$, so this gives a simple new edge. The change removes two vertices and two edges.

For each other edge $h$, let $L_h,R_h$ indicate proper crossings on the discarded portions $pu,vp$. Endpoint contacts count as zero. Before splicing, $h$ crosses the two arms $2-[x\in h]-[y\in h]$ times. Afterwards the required count is $1-[x\in h]-[y\in h]$. Exactly one crossing must disappear. The error flag is true precisely when $L_h=R_h$.

The curve $puvp$ is simple. Edge $h$ crosses its middle edge once, so the crossing parity is the parity of $1+L_h+R_h$. Thus an error means the endpoints of $h$ lie on opposite sides. At $p$ the unused rays lie on the same side, so $x,y$ lie on that same side. Put $u,v$ on this side in the vertex partition. The flags now describe an edge cut. If empty, the spliced graph has 16 vertices and 17 edges, contrary to $H_{16}$. In a theta graph every edge belongs to a cycle, so this cut has at least two edges. For a dumbbell require only one.

[splice.py](../algorithms/splice.py) appends four clauses for each equality flag and the nonempty or size-at-least-two condition. The audit reads the saved base clauses byte for byte and independently derives the required number of **retained** crossings. It checks both truth values of each fresh flag for every assignment to the relevant input comparisons. Each historical splice case has 13 windows, 16 other edges per window and 1,040 appended clauses. In the additional cases, the two dumbbells have 13 and 14 windows, with 845 and 910 clauses respectively. The extra theta has 13 windows.

## 4. Three historical citations with a second route

The [original ledger](../certificates/L18.json) cites [Filković, Theorem 1.1(b) and Lemmas 4.2–4.3](../REFERENCES.md) for three cases. Doubling the short theta branch gives lengths $a+b,a+c$. Doubling the path toward the first dumbbell cycle gives $p+2l,q$.

| Case | Doubled wedge | New solver input |
|---|---|---|
| `t_3_3_13` | $C_6\vee C_{16}$ | theta splice |
| `d_6_10_3` | $C_{12}\vee C_{10}$ | dumbbell splice |
| `d_8_10_1` | $C_{10}\vee C_{10}$ | dumbbell splice |

The lengths are even, at least six, and sum to at most 22. [Bipartite.lean](../lean/MathProof/Thrackle/Bipartite.lean) checks the relevant arithmetic and the 14-entry bipartite sublist. The topological doubling lemma and the cited exclusions remain external on this route. The [additional input index](../certificates/additional18.json) is separate. Each of these three can instead be presented to the same solver and checker as §3, with no imported proof file.

## 5. Acceptance

A real drawing gives a satisfying assignment. An LRAT derivation of the empty clause contradicts this. Each solver call must return status 20 and the independently compiled [Lean checker](../lean/README.md) must accept the corresponding proof on a byte-checked formula. A hash, a SAT solver status alone, or successful formula auditing alone cannot finish this last step. If all cases pass, the core argument gives $H_{18}$. No claim about larger orders follows.
