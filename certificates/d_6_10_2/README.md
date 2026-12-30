# S03 · D(6,10,2) · 17 vertices / 17 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [17 · JSON](../L17.json)

Direct triangle-separation proof with four-edge checks. This support case uses no smaller-order hypothesis.

本项使用三角分离及四边条件直接排除，无需引用更小规模结论。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 1,014,690 |
| LRAT actions / 动作 | 2,610,734 |
| Raw proof bytes / 原证明字节 | 916,916,173 |
| Input SHA-256 | `7ecc4f19000d8bc8e7401566a1295a3a75eea5d624be2024494b5037358ec959` |
| LRAT SHA-256 | `82660fcfb72806cd20cf7a71f24394a8cab336c042676490221713ac485b07cc` |
| Gzip SHA-256 | `bf007692bfb9219e76a4d31029ebe8e72ec05212a214726b5f57372078631d44` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_6_10_2
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
