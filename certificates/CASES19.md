# 19 vertices · 19 点二分候选核心

[Atlas / 总图](../diagrams/19/index.svg) · [Offline gallery / 离线图册](../diagrams/19/index.html) · [JSON](L19b.json)

Click any graph to see its numbered vertices. A and B count vertices in each class. W22 covers eight cases. Two of these also have historical receipts. The remaining eight cases have source recipes.

点击图名查看带编号的单图。A、B 是两组顶点数。文献归约覆盖八项，其中两项另有核验摘录。其余八项由本版源码重建输入并重新求解。

Lengths count edges. Lobes are the prospective wedge lengths even beyond 22. [Thetas / 三路图](THETAS19.md) · [Dumbbells / 哑铃图](DUMBBELLS19.md)

长度按边计。圈长列包括超过 22 的目标。历史回执仅供比较。v0.5 不含大型证明文件。

| ID | Graph / 图 | Case / 编号 | A · B | r | Lobes / 圈长 | Sum / 和 | W22 | LRAT |
|:---|:---|:---|:---:|---:|:---:|---:|:---:|:---:|
| W01 | [W(6, 14)](../diagrams/19/w_6_14.svg) | `w_6_14` | 9 · 10 | 0 | 6, 14 | 20 | W22 | — |
| W02 | [W(8, 12)](../diagrams/19/w_8_12.svg) | `w_8_12` | 9 · 10 | 0 | 8, 12 | 20 | W22 | — |
| W03 | [W(10, 10)](../diagrams/19/w_10_10.svg) | `w_10_10` | 9 · 10 | 0 | 10, 10 | 20 | W22 | — |
| D01 | [D(6, 6, 8)](../diagrams/19/d_6_6_8.svg) | `d_6_6_8` | 9 · 10 | 0 | 22, 6 | 28 | — | Solve / 重算 |
| D02 | [D(6, 8, 6)](../diagrams/19/d_6_8_6.svg) | `d_6_8_6` | 9 · 10 | 0 | 18, 8 | 26 | — | Solve / 重算 |
| D03 | [D(6, 10, 4)](../diagrams/19/d_6_10_4.svg) | `d_6_10_4` | 9 · 10 | 0 | 14, 10 | 24 | — | Solve / 重算 |
| D04 | [D(6, 12, 2)](../diagrams/19/d_6_12_2.svg) | `d_6_12_2` | 9 · 10 | 0 | 10, 12 | 22 | W22 | — |
| D05 | [D(8, 8, 4)](../diagrams/19/d_8_8_4.svg) | `d_8_8_4` | 9 · 10 | 0 | 16, 8 | 24 | — | Solve / 重算 |
| D06 | [D(8, 10, 2)](../diagrams/19/d_8_10_2.svg) | `d_8_10_2` | 9 · 10 | 0 | 12, 10 | 22 | W22 | Receipt / 摘录 |
| T01 | [Θ(2, 4, 14)](../diagrams/19/t_2_4_14.svg) | `t_2_4_14` | 9 · 10 | 1 | 6, 16 | 22 | W22 | — |
| T02 | [Θ(2, 6, 12)](../diagrams/19/t_2_6_12.svg) | `t_2_6_12` | 9 · 10 | 1 | 8, 14 | 22 | W22 | Receipt / 摘录 |
| T03 | [Θ(2, 8, 10)](../diagrams/19/t_2_8_10.svg) | `t_2_8_10` | 9 · 10 | 1 | 10, 12 | 22 | W22 | — |
| T04 | [Θ(4, 4, 12)](../diagrams/19/t_4_4_12.svg) | `t_4_4_12` | 9 · 10 | 1 | 8, 16 | 24 | — | Solve / 重算 |
| T05 | [Θ(4, 6, 10)](../diagrams/19/t_4_6_10.svg) | `t_4_6_10` | 9 · 10 | 1 | 10, 14 | 24 | — | Solve / 重算 |
| T06 | [Θ(4, 8, 8)](../diagrams/19/t_4_8_8.svg) | `t_4_8_8` | 9 · 10 | 1 | 12, 12 | 24 | — | Solve / 重算 |
| T07 | [Θ(6, 6, 8)](../diagrams/19/t_6_6_8.svg) | `t_6_6_8` | 9 · 10 | 1 | 12, 14 | 26 | — | Solve / 重算 |

Local proofs under H18 and W22 / 按 H18 与 W22 前提复现八项

~~~sh
python -B reproduce.py --bipartite19
~~~
