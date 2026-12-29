# S03 · D(6,10,2) · 17 vertices / 17 点

[Proof set / 八份证明](../DUMBBELLS19.md) · [Checksums / 分卷摘要](../../SHA256SUMS) · [17 · JSON](../L17.json)

Direct triangle-separation proof with four-edge checks. This support case uses no smaller-order hypothesis. All 15 numbered files are consecutive parts of one gzip stream. The verifier joins them automatically.

本项使用三角分离及四边条件直接排除，无需引用更小规模结论。 15 个分卷是一个 gzip 流的连续字节段，程序会自动拼接。

| Measure / 指标 | Value / 数值 |
|---|---:|
| Clauses / 子句 | 1,014,690 |
| LRAT actions / 动作 | 2,610,734 |
| Raw proof bytes / 原证明字节 | 916,916,173 |
| Input SHA-256 | `7ecc4f19000d8bc8e7401566a1295a3a75eea5d624be2024494b5037358ec959` |
| LRAT SHA-256 | `82660fcfb72806cd20cf7a71f24394a8cab336c042676490221713ac485b07cc` |
| Gzip SHA-256 | `bf007692bfb9219e76a4d31029ebe8e72ec05212a214726b5f57372078631d44` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅回放本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification replay --case d_6_10_2
python -B reproduce.py --dumbbells19
~~~
