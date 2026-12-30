# D02 · D(6,8,6) · 19 vertices / 19 点

[Inputs / 八份输入](../DUMBBELLS19.md) · [Checksums / 记录摘要](../../SHA256SUMS) · [19 · JSON](../dumbbells19.json) · [Diagram / 示意图](../../diagrams/19/d_6_8_6.svg)

The strengthened four-edge formula includes 14 splice windows and symmetry selection. Replay of this case alone assumes its shortened targets have been excluded.

本项使用加强四边式，另有 14 个剪接位置和对称选择。单独核验此项时，缩短所得图的排除仍是前提。

| Measure / 指标 | Historical / 历史记录 |
|---|---:|
| Clauses / 子句 | 717,561 |
| LRAT actions / 动作 | 2,695,379 |
| Raw proof bytes / 原证明字节 | 832,617,536 |
| Input SHA-256 | `24168e41c50ace21e0f0c4ee2d61415ec132f029dfc320f9e72118665fcf5deb` |
| LRAT SHA-256 | `bd7ffe3a8419f1ef1bae4bb8a7520db264dccfb3fa615196e75a123b855950a9` |
| Gzip SHA-256 | `3e023df192633f498fd5b78927a112c668e4d5863e80fae97803a681bda5ded7` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅重算本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification solve --case d_6_8_6
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
