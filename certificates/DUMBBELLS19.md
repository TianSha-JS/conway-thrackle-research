# Four dumbbells · 四项哑铃图的证明清单

[English](../README.md) · [中文](../README.zh-CN.md) · [16 cases / 全部构型](CASES19.md) · [Windows / 剪接表](windows19.json) · [Hashes / 摘要](../SHA256SUMS)

Run from the repository root with Python 3.12 and Lean 4.36.0 including Lake. The program checks the four S rows before the four D rows. The S labels in this file identify only the four supporting proofs.

在仓库根目录使用 Python 3.12 和 Lean 4.36.0（含 Lake）。先核对 S 组四个前提，再核对 D 组四个目标。S 编号只在本页用来区分四个前提。

~~~sh
python -B reproduce.py --dumbbells19
~~~

| ID | Case / 算例 | n | Encoding / 编码 | Clauses / 子句 | LRAT actions / 动作 | Parts / 分卷 |
|---|---|---:|---|---:|---:|---:|
| S01 | [d\_6\_6\_6](d_6_6_6/README.md) | 17 | full | 350,433 | 967,806 | 4 |
| S02 | [d\_6\_8\_4](d_6_8_4/README.md) | 17 | rich | 1,008,136 | 2,672,361 | 17 |
| S03 | [d\_6\_10\_2](d_6_10_2/README.md) | 17 | rich | 1,014,690 | 2,610,734 | 15 |
| S04 | [d\_8\_8\_2](d_8_8_2/README.md) | 17 | rich | 1,001,968 | 2,563,216 | 17 |
| D01 | [d\_6\_6\_8](d_6_6_8/README.md) | 19 | bridge | 717,486 | 2,684,129 | 14 |
| D02 | [d\_6\_8\_6](d_6_8_6/README.md) | 19 | bridge | 717,561 | 2,695,379 | 13 |
| D03 | [d\_6\_10\_4](d_6_10_4/README.md) | 19 | bridge | 717,643 | 2,630,343 | 14 |
| D05 | [d\_8\_8\_4](d_8_8_4/README.md) | 19 | bridge | 717,578 | 2,758,911 | 16 |

### Which shorter graph is needed? · 每项用到哪些短图？

Each entry counts positions among the 14 consecutive triples in one dumbbell. C4 is ruled out by closed-curve parity. Other columns refer to the S rows above.

每格是本行 14 个剪接位置中得到相应短图的次数。C4 表示含四圈，用闭曲线交点的奇偶性排除。其余四列对应上表的 S 组证明。

| Case / 算例 | C4 | S01 | S02 | S03 | S04 | Total / 合计 |
|---|---:|---:|---:|---:|---:|---:|
| [D01](../diagrams/19/d_6_6_8.svg) | 8 | 6 | 0 | 0 | 0 | 14 |
| [D02](../diagrams/19/d_6_8_6.svg) | 4 | 6 | 4 | 0 | 0 | 14 |
| [D03](../diagrams/19/d_6_10_4.svg) | 4 | 0 | 8 | 2 | 0 | 14 |
| [D05](../diagrams/19/d_8_8_4.svg) | 0 | 0 | 12 | 0 | 2 | 14 |
| **Total / 合计** | **16** | **12** | **24** | **2** | **2** | **56** |

The [four new records](dumbbells19.json) and [order-17 ledger](L17.json) identify the uncompressed proofs by SHA-256. Together, the eight proofs use **110 ordered parts**. Keep the other ten parts of the earlier W(6,13) example as well. The repository checks all 120 parts before replay.

[本版四项记录](dumbbells19.json)和 [17 点原清单](L17.json)给出各证明展开后的 SHA-256。上述八份证明共 **110 个分卷**。旧版 W(6,13) 示例的另外十卷也要保留，回放前会检查整个仓库的 120 个分卷。

[Mathematical argument](../proofs/dumbbells.md) · [数学论证](../proofs/dumbbells.zh-CN.md) · [Offline gallery / 离线图册](../diagrams/19/index.html)
