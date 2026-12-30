# S04 · D(8,8,2) · 17 vertices / 17 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [17 · JSON](../L17.json)

Direct triangle-separation proof with four-edge checks. This support case uses no smaller-order hypothesis.

本项使用三角分离及四边条件直接排除，无需引用更小规模结论。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 1,001,968 |
| LRAT actions / 动作 | 2,563,216 |
| Raw proof bytes / 原证明字节 | 1,065,876,612 |
| Input SHA-256 | `2773c1a90abac74ef102c3a915f01cbc9bc117983f9ac5fc7ecb531f7176b2d4` |
| LRAT SHA-256 | `5a9c0042788a6ab6f4ec48a48a4b8b18a8db368a15630b0fc99d41a9758bb6a2` |
| Gzip SHA-256 | `fb645685bdeae0dd073e368097eb42bd412323d5f2c91a4747ef39e43afc8b27` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_8_8_2
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
