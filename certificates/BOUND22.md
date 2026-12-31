# v0.6 · Dependencies and vertex maps / 依赖和顶点对应

[Proof](../proofs/bound22.md) · [数学证明](../proofs/bound22.zh-CN.md) · [Reproduction](../verification/bound22.md) · [复现](../verification/bound22.zh-CN.md)

## From the illustrations to the formula inputs / 从示意图到求解输入

The images below are listed in the vertex order **0 through 18** of [Case.make()](../algorithms/graphs.py). A, B, C, D are labels in the 22-vertex diagrams. The program applies each map to all 20 edges and compares unordered endpoint pairs.

下表按 [Case.make()](../algorithms/graphs.py) 中的顶点 **0 到 18** 顺序给出它们在 22 点示意图中的编号。程序把双射逐边应用到 20 条边上，核对无向端点对。

| Type / 类型 | Deleted path / 删除的链 | Images in order / 依次对应 |
|---|---|---|
| [T06](../diagrams/22/k4-t06.svg) | A–01–02–03–B | C D 16 17 18 06 05 04 A 07 08 09 12 11 10 B 13 14 15 |
| [D05](../diagrams/22/double-d05.svg) | B–16–17–18–D | A 01 02 03 B 06 05 04 13 14 15 C 07 08 09 D 12 11 10 |

## Formula coverage / 公式覆盖

| Stage / 层次 | Independent / 独立 | Original / 原论证 | Data / 清单 |
|---|---:|---:|---|
| ≤16 | 188 | H16 | [through16.json](through16.json) |
| 17 | 49 | 49 | [L17.json](L17.json) · [receipts.json](receipts.json) |
| 18 | 54 | 51 + W22 | [L18.json](L18.json) · [additional18.json](additional18.json) · [receipts18.json](receipts18.json) |
| D05 | 1 | 1 | [dumbbells19.json](dumbbells19.json) · [windows19.json](windows19.json) |
| T06 | 4 | 4 | [thetas19.json](thetas19.json) · [poles19.json](poles19.json) |
| **Inputs / 输入数** | **296** | **105** | [SHA-256](../SHA256SUMS) |

Both routes cover S02 and S04 within the 49 inputs. The three extra order-18 inputs are `t_3_3_13`, `d_6_10_3` and `d_8_10_1`. See [the sources](../REFERENCES.md) for H16 and W22.

两条路线都在 49 项中处理 S02 和 S04。18 点补算的三项为 `t_3_3_13`、`d_6_10_3`、`d_8_10_1`。H16 和 W22 的含义见[文献](../REFERENCES.zh-CN.md)。

| Last five inputs / 最后五项 | Representatives / 代表区间 | Raw states / 原状态 | Clauses / 子句 | Historical LRAT actions / 历史动作 |
|---|---:|---:|---:|---:|
| `d_8_8_4` | — | — | 717,578 | 2,758,911 |
| `t_4_8_8-f00` | [0, 62) | 248 | 718,295 | 5,203,319 |
| `t_4_8_8-f01` | [62, 125) | 250 | 718,444 | 6,118,030 |
| `t_4_8_8-f02` | [125, 188) | 238 | 718,508 | 4,323,750 |
| `t_4_8_8-f03` | [188, 251) | 242 | 718,636 | 2,740,849 |

These counts describe the historical checks. A new proof may have a different length. Source archives contain no proof volumes. The [driver](../verification/bound22.py) rebuilds inputs, then requires an accepted proof per input in either solve mode.

这些动作数来自历史核验，新证明可以有不同长度。源码包不含证明分卷。[驱动程序](../verification/bound22.py)重建输入，两个求解模式均要求逐份证明通过检查。
