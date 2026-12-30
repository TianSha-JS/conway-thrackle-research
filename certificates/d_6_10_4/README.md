# D03 · D(6,10,4) · 19 vertices / 19 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [19 · JSON](../dumbbells19.json) · [Diagram / 示意图](../../diagrams/19/d_6_10_4.svg)

The strengthened four-edge formula includes 14 splice windows and symmetry selection. Replay of this case alone assumes its shortened targets have been excluded.

本项使用加强四边式，另有 14 个剪接位置和对称选择。单独核验此项时，缩短所得图的排除仍是前提。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 717,643 |
| LRAT actions / 动作 | 2,630,343 |
| Raw proof bytes / 原证明字节 | 927,672,421 |
| Input SHA-256 | `a5b99e7038a524ccda960f43b07514531deeed231f9f995d08533c74dbfa70ae` |
| LRAT SHA-256 | `d37545872b67c00e64c77ef3af6147074a2eb8721c7820c4e1a4d366c6eda5e0` |
| Gzip SHA-256 | `7b22e224fdde3cca1478680fa29d178a524abb16cd685253be0c8a3a83e118df` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_6_10_4
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
