# D(6,6,6) · 17 vertices, 18 edges · 17 点 18 边

[Reproduction](../../verification/README.md) · [复现](../../verification/README.zh-CN.md) · [Ledger / 清单](../L17.json)

Two disjoint 6-cycles joined by a 6-edge path have $6+6+5=17$ vertices. This is a direct four-edge audit case with rotation zero. It requires no smaller case within the formula.

两个不共点的六边圈之间用一条六边路连接，共 $6+6+5=17$ 个顶点。它是旋转号为零的四边审计算例，公式本身无需引用较小阶数。

~~~sh
python -B -m verification solve --case d_6_6_6
~~~

| Measure 指标 | Historical 历史记录 |
|---|---:|
| Clauses 子句 | 350,433 |
| Four-edge groups 四边组 | 3,060 |
| Gzip bytes 压缩字节 | 83,209,676 |
| Text LRAT bytes 展开字节 | 224,587,993 |
| Actions 动作 | 967,806 |

The command regenerates the exact formula from the directed graph. Successful acceptance proves unsatisfiability of that formula. The [argument](../../proofs/README.md) explains why a drawing would have to satisfy it.

命令从有向图重建精确公式。检查器接受表明该公式不可满足。[数学论证](../../proofs/README.zh-CN.md) 解释为什么真实画法必然给出满足赋值。

v0.5 ships source only. The proof size and digest refer to a historical run. Fresh proofs must pass the checker. / v0.5 仅发布源码。证明大小与摘要来自历史记录，新生成的证明必须通过检查器。
