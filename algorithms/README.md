# From graph to clauses · 从图到子句

[Argument](../proofs/README.md) · [数学论证](../proofs/README.zh-CN.md) · [Entry point / 入口](../verification/formula.py)

These modules are the portable parts of the generators through 18 vertices and auditors. Imports and entry points have been adapted. The historical formula digest is checked after serialization. No solver is imported by the encoding routines.

这里保留至多 18 点的公式生成与审计所需的模块，调整了导入路径和入口。生成的实际字节要与原清单摘要一致。编码模块不调用求解器。

| Module 模块 | Role 作用 |
|---|---|
| [graphs](graphs.py) · [census](census.py) | Sorted length enumeration, independent ordered compositions and chain reconstruction · 有序参数、另一套分拆枚举与逆向核图 |
| [patterns](patterns.py) · [local4](local4.py) | Signed rotations and clauses projected from small drawings · 交号、轮换和小图投影 |
| [separate](separate.py) | CNF primitives, comparison order and triangle separation · 逻辑门、线序和三角分离 |
| [cut4](cut4.py) · [run_alt](run_alt.py) | Ordinary and strengthened four-edge blocks · 普通与加强四边式 |
| [audit_cut4](audit_cut4.py) · [audit_four](audit_four.py) | Truth tables from a second implementation of spherical rotations · 独立计算球面轮换的真值表 |
| [audit_cnf](audit_cnf.py) · [advanced](advanced.py) | Separation audit, sparse lists and independent shortening checks · 分离条件审计、稀疏列表和缩短子句复查 |
| [splice](splice.py) | Cut constraints and independent retained-arm audit at order 18 · 18 点割条件及保留段审计 |
| [guards](guards.py) | Cooperative stop checkpoints · 协作停止检查点 |

~~~python
from algorithms.graphs import listing, parse
from algorithms.census import reconstruct

assert len(list(listing(17))) == 49
assert len(list(listing(18))) == 54
graph = parse("d_6_6_6")
edges, rotations = graph.make()
assert (graph.n, len(edges)) == (17, 18)
assert reconstruct(17, edges, rotations) == ("d_6_6_6", 0)
~~~

Edge and vertex indices start at zero. Variable 1 is a constant in the Boolean encoding. The remaining input variables identify signs, comparisons and, where applicable, side labels. Auxiliary gates are assigned in dependency order.

边和顶点从零编号。布尔编码中变量 1 是常量。其他输入变量表示交号、相对次序以及部分算例中的侧色。辅助逻辑门按依赖顺序求值。
