# Order 20 · 20 点二分候选核心

[JSON](L20b.json) · [Overview / 总览](../diagrams/20/index.svg) · [Atlas / 离线图册](../diagrams/20/index.html)

Each ID opens a numbered connectivity diagram. Lengths count edges. The last two columns distinguish the numerical W22 test from the direct exclusions.

点击编号打开带顶点号的示意图。长度按边计。最后两列分别记录 W22 数值条件与直接排除结果。

| ID | Graph / 构型 | Key / 键 | Cycles / 圈长 | Doubled / 倍增 | Sum / 和 | W22 | Direct / 直接 |
|:---|:---|:---|:---|:---|---:|:---:|:---:|
| [20-T01](../diagrams/20/t_1_5_15.svg) | Θ(1, 5, 15) | `t_1_5_15` | 6, 16, 20 | 6, 16 | 22 | ✓ | — |
| [20-T02](../diagrams/20/t_1_7_13.svg) | Θ(1, 7, 13) | `t_1_7_13` | 8, 14, 20 | 8, 14 | 22 | ✓ | — |
| [20-T03](../diagrams/20/t_1_9_11.svg) | Θ(1, 9, 11) | `t_1_9_11` | 10, 12, 20 | 10, 12 | 22 | ✓ | — |
| [20-T04](../diagrams/20/t_3_3_15.svg) | Θ(3, 3, 15) | `t_3_3_15` | 6, 18, 18 | 6, 18 | 24 | — | — |
| [20-T05](../diagrams/20/t_3_5_13.svg) | Θ(3, 5, 13) | `t_3_5_13` | 8, 16, 18 | 8, 16 | 24 | — | — |
| [20-T06](../diagrams/20/t_3_7_11.svg) | Θ(3, 7, 11) | `t_3_7_11` | 10, 14, 18 | 10, 14 | 24 | — | [LRAT](THETAS20.md) |
| [20-T07](../diagrams/20/t_3_9_9.svg) | Θ(3, 9, 9) | `t_3_9_9` | 12, 12, 18 | 12, 12 | 24 | — | [LRAT](THETAS20.md) |
| [20-T08](../diagrams/20/t_5_5_11.svg) | Θ(5, 5, 11) | `t_5_5_11` | 10, 16, 16 | 10, 16 | 26 | — | — |
| [20-T09](../diagrams/20/t_5_7_9.svg) | Θ(5, 7, 9) | `t_5_7_9` | 12, 14, 16 | 12, 14 | 26 | — | — |
| [20-T10](../diagrams/20/t_7_7_7.svg) | Θ(7, 7, 7) | `t_7_7_7` | 14, 14, 14 | 14, 14 | 28 | — | — |
| [20-D01](../diagrams/20/d_6_14_1.svg) | D(6, 14, 1) | `d_6_14_1` | 6, 14 | 8, 14 | 22 | ✓ | — |
| [20-D02](../diagrams/20/d_8_12_1.svg) | D(8, 12, 1) | `d_8_12_1` | 8, 12 | 10, 12 | 22 | ✓ | — |
| [20-D03](../diagrams/20/d_10_10_1.svg) | D(10, 10, 1) | `d_10_10_1` | 10, 10 | 12, 10 | 22 | ✓ | — |
| [20-D04](../diagrams/20/d_6_12_3.svg) | D(6, 12, 3) | `d_6_12_3` | 6, 12 | 12, 12 | 24 | — | — |
| [20-D05](../diagrams/20/d_8_10_3.svg) | D(8, 10, 3) | `d_8_10_3` | 8, 10 | 14, 10 | 24 | — | — |
| [20-D06](../diagrams/20/d_6_10_5.svg) | D(6, 10, 5) | `d_6_10_5` | 6, 10 | 16, 10 | 26 | — | — |
| [20-D07](../diagrams/20/d_8_8_5.svg) | D(8, 8, 5) | `d_8_8_5` | 8, 8 | 18, 8 | 26 | — | — |
| [20-D08](../diagrams/20/d_6_8_7.svg) | D(6, 8, 7) | `d_6_8_7` | 6, 8 | 20, 8 | 28 | — | — |
| [20-D09](../diagrams/20/d_6_6_9.svg) | D(6, 6, 9) | `d_6_6_9` | 6, 6 | 24, 6 | 30 | — | — |

All 19 records have 20 vertices, 21 edges, two parts of size 10 and rotation bit 0. A check mark denotes a conditional exclusion using doubling and W22. Two of the other 13 are excluded by direct proof. This leaves five thetas and six dumbbells outside the two routes.

19 项均有 20 个顶点、21 条边，二分组各 10 点，旋转号均为 0。勾号表示借助倍增引理与 W22 可以排除。其余 13 项中有 2 项通过直接证明排除。本版剩余 5 种三路图和 6 种哑铃图。

Rebuild / 重新生成

~~~sh
python -B -S reproduce.py --classify20 --out runs/census20
~~~
