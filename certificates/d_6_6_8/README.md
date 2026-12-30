# D01 · D(6,6,8) · 19 vertices / 19 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [19 · JSON](../dumbbells19.json) · [Diagram / 示意图](../../diagrams/19/d_6_6_8.svg)

The strengthened four-edge formula includes 14 splice windows and symmetry selection. Replay of this case alone assumes its shortened targets have been excluded.

本项使用加强四边式，另有 14 个剪接位置和对称选择。单独核验此项时，缩短所得图的排除仍是前提。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 717,486 |
| LRAT actions / 动作 | 2,684,129 |
| Raw proof bytes / 原证明字节 | 918,734,805 |
| Input SHA-256 | `927f342408c374504bb417c21478352503e2bece5144472412c3a80ef213df5a` |
| LRAT SHA-256 | `2f041549ee419d2cd3634e8a362a49a013ffcc5e89c822322c9ec3a8fe9f2811` |
| Gzip SHA-256 | `5776b21778607ecaac7816a9ba4769e0b2f2211789b9431444c9c0c0bd434b6c` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_6_6_8
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
