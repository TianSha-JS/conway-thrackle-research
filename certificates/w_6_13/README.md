# W(6,13) · 18 vertices, 19 edges · 18 点 19 边

[Reproduction](../../verification/README.md) · [复现](../../verification/README.zh-CN.md) · [L18](../L18.json) · [SHA-256](../../SHA256SUMS)

A 6-cycle and a 13-cycle share one vertex. Their 78 edge pairs across cycles include four endpoint contacts. The 74 proper crossings are even, so the two pairs of rays at the shared vertex cannot alternate. This is rotation 0. This formula uses strengthened four-edge projections without a smaller-order hypothesis.

一个六圈与一个十三圈共用一个顶点。两圈之间的 78 对边中，4 对相遇在公共端点，剩下 74 对正常横穿。横穿次数为偶数，公共点处的两对射线不能交替，旋转号取 0。此公式使用加强四边投影，无需小规模结论。

~~~sh
python -B reproduce.py --sample
~~~

| Measure 指标 | Expected 预期 |
|---|---:|
| CNF clauses 子句 | 562,325 |
| Gzip bytes 压缩字节 | 247,676,210 |
| LRAT bytes 展开字节 | 674,210,814 |
| LRAT actions 动作 | 2,538,184 |

Keep all ten consecutive parts of the same gzip stream in this directory. The driver checks part order, joins them, validates the raw proof digest and runs the Lean checker on a newly generated formula. No solver is needed for this example.

同一份 gzip 数据按顺序分成十卷，全部保留在本目录。程序核对顺序，自动拼接，校验展开后的证明摘要，并把新生成的公式交给 Lean 检查器。此例无需求解器。
