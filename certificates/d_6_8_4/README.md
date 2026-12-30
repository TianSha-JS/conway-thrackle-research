# S02 · D(6,8,4) · 17 vertices / 17 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [17 · JSON](../L17.json)

Direct triangle-separation proof with four-edge checks. This support case uses no smaller-order hypothesis.

本项使用三角分离及四边条件直接排除，无需引用更小规模结论。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 1,008,136 |
| LRAT actions / 动作 | 2,672,361 |
| Raw proof bytes / 原证明字节 | 1,073,790,827 |
| Input SHA-256 | `e943c30757a70680e7a8931cd936ffadd0e55892d6599eb165258a26d15fb0dc` |
| LRAT SHA-256 | `06b2ef516356d2294e41f6861368e5633211cb8cc6d84d10fbc6239639d6f9ab` |
| Gzip SHA-256 | `b0bde84e16cf29de59cb6c97722326e0f02d8b7ed83b93fa86a92568d4152928` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_6_8_4
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
