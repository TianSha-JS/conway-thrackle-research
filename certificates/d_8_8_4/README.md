# D05 · D(8,8,4) · 19 vertices / 19 点

[Proof set / 八份证明](../DUMBBELLS19.md) · [Checksums / 分卷摘要](../../SHA256SUMS) · [19 · JSON](../dumbbells19.json) · [Diagram / 示意图](../../diagrams/19/d_8_8_4.svg)

The strengthened four-edge formula includes 14 splice windows and symmetry selection. Replay of this case alone assumes its shortened targets have been excluded. All 16 numbered files are consecutive parts of one gzip stream. The verifier joins them automatically.

本项使用加强四边式，另有 14 个剪接位置和对称选择。单独核验此项时，缩短所得图的排除仍是前提。 16 个分卷是一个 gzip 流的连续字节段，程序会自动拼接。

| Measure / 指标 | Value / 数值 |
|---|---:|
| Clauses / 子句 | 717,578 |
| LRAT actions / 动作 | 2,758,911 |
| Raw proof bytes / 原证明字节 | 1,062,534,265 |
| Input SHA-256 | `cbcacea2a79247afa7d5c2235737abf7dc579f9fc0154d7258994312e81d5618` |
| LRAT SHA-256 | `9d7ca88e6c16f140ec7a9abe69ec0e0fd35b3e27113586b7799c23590171666e` |
| Gzip SHA-256 | `9c742fc3bda1baf028a12848e521e2c0274b85a8a1dc663ecc4bbdd790c33c6e` |

From the project root, use the first command for this file alone or the second for all dependencies and targets. / 在项目根目录运行。第一条仅回放本项，第二条核验全部前提和目标。

~~~sh
python -B -m verification replay --case d_8_8_4
python -B reproduce.py --dumbbells19
~~~
