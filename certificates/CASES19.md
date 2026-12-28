# 19 vertices · 19 点二分候选核心

[Atlas / 总图](../diagrams/19/index.svg) · [Offline gallery / 离线图册](../diagrams/19/index.html) · [JSON](L19b.json)

Select a graph for a numbered SVG. A and B are the two vertex classes. Lengths count edges. The last column marks two additional computations inside the eight W22 rows.

点击图名查看带顶点编号的单图。A、B 两组数是二分组的点数，长度按边计。最右列标出的两项均已计入 W22 的八项。

W22 uses the cited even-wedge theorem, directly for W or after doubling for D and Θ. A dash means this release supplies no exclusion for that row. The prospective lobe lengths are shown even above the cutoff.

W22 表示引用偶长共点双圈定理，W 直接适用，D、Θ 先倍增。即使超过上限也列出目标圈长。横线表示本版没有通过该栏方法排除该项。

| ID | Graph / 图 | Case / 编号 | A · B | r | Lobes / 圈长 | Sum / 和 | W22 | LRAT |
|:---|:---|:---|:---:|---:|:---:|---:|:---:|:---:|
| W01 | [W(6, 14)](../diagrams/19/w_6_14.svg) | `w_6_14` | 9 · 10 | 0 | 6, 14 | 20 | W22 | — |
| W02 | [W(8, 12)](../diagrams/19/w_8_12.svg) | `w_8_12` | 9 · 10 | 0 | 8, 12 | 20 | W22 | — |
| W03 | [W(10, 10)](../diagrams/19/w_10_10.svg) | `w_10_10` | 9 · 10 | 0 | 10, 10 | 20 | W22 | — |
| D01 | [D(6, 6, 8)](../diagrams/19/d_6_6_8.svg) | `d_6_6_8` | 9 · 10 | 0 | 22, 6 | 28 | — | — |
| D02 | [D(6, 8, 6)](../diagrams/19/d_6_8_6.svg) | `d_6_8_6` | 9 · 10 | 0 | 18, 8 | 26 | — | — |
| D03 | [D(6, 10, 4)](../diagrams/19/d_6_10_4.svg) | `d_6_10_4` | 9 · 10 | 0 | 14, 10 | 24 | — | — |
| D04 | [D(6, 12, 2)](../diagrams/19/d_6_12_2.svg) | `d_6_12_2` | 9 · 10 | 0 | 10, 12 | 22 | W22 | — |
| D05 | [D(8, 8, 4)](../diagrams/19/d_8_8_4.svg) | `d_8_8_4` | 9 · 10 | 0 | 16, 8 | 24 | — | — |
| D06 | [D(8, 10, 2)](../diagrams/19/d_8_10_2.svg) | `d_8_10_2` | 9 · 10 | 0 | 12, 10 | 22 | W22 | LRAT |
| T01 | [Θ(2, 4, 14)](../diagrams/19/t_2_4_14.svg) | `t_2_4_14` | 9 · 10 | 1 | 6, 16 | 22 | W22 | — |
| T02 | [Θ(2, 6, 12)](../diagrams/19/t_2_6_12.svg) | `t_2_6_12` | 9 · 10 | 1 | 8, 14 | 22 | W22 | LRAT |
| T03 | [Θ(2, 8, 10)](../diagrams/19/t_2_8_10.svg) | `t_2_8_10` | 9 · 10 | 1 | 10, 12 | 22 | W22 | — |
| T04 | [Θ(4, 4, 12)](../diagrams/19/t_4_4_12.svg) | `t_4_4_12` | 9 · 10 | 1 | 8, 16 | 24 | — | — |
| T05 | [Θ(4, 6, 10)](../diagrams/19/t_4_6_10.svg) | `t_4_6_10` | 9 · 10 | 1 | 10, 14 | 24 | — | — |
| T06 | [Θ(4, 8, 8)](../diagrams/19/t_4_8_8.svg) | `t_4_8_8` | 9 · 10 | 1 | 12, 12 | 24 | — | — |
| T07 | [Θ(6, 6, 8)](../diagrams/19/t_6_6_8.svg) | `t_6_6_8` | 9 · 10 | 1 | 12, 14 | 26 | — | — |

The two LRAT files can be regenerated with CaDiCaL. Only receipts are included for order 19. See `proofs/nineteen.md` in the repository for the argument.

两份 LRAT 可用 CaDiCaL 重算。19 点部分只附历史核验摘录。几何前提见仓库中的 `proofs/nineteen.zh-CN.md`。
