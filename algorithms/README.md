# Graph classification and formula generation · 图的分类与公式生成

## Theta on 21 vertices · 21 点三路图

[theta21.py](theta21.py) reconstructs the 22-bit domain and orbits, checks the S09 reflection and traces each shortening. [insertion21.py](insertion21.py) grows rotation systems segment by segment. [extend21.py](extend21.py) compares two constructions of the four seven-edge projections. [formula21.py](../verification/formula21.py) audits the physical inputs. [atlas21.py](atlas21.py) exports the diagram, offline interface and proof index.

先重建六边的 22 位状态及轨道，再核对 S09 的反向镜像和 16 个窗口。两种方法交叉核对七边扩展。实际公式的生成与审计、图册与表格导出均可从[入口](../verification/order21.py)追踪。参见[数学论证](../proofs/theta21.zh-CN.md)。

## Odd thetas on 20 vertices · 20 点奇长三路图

[poles20.py](poles20.py) constructs the 18 + 11 final intervals and verifies unique ownership after expanding the symmetry orbits. The path and bit actions in [theta19.py](theta19.py) and [poles19.py](poles19.py) work on both orders. [order20.py](../verification/order20.py) binds the audit and replay to each physical input. It uses the strengthened four-edge formulas with no splice or lower-order dependency.

[两极分片](poles20.py)生成 18 加 11 个最终区间，把轨道展开到每个原始状态，核对唯一归属。两种点数共用[路径对称](theta19.py)及[位变换](poles19.py)。[复现入口](../verification/order20.py)将子句审计和证明回放绑定到同一份实际输入。两图均用加强四边条件，无剪接或低阶前提。

## Census · 候选分类

[bipartite20.py](bipartite20.py) compares odd path or connector partitions with the general order-20 census, chain reconstruction and breadth-first coloring. [atlas20.py](atlas20.py) generates SVG panels and embeds them in the [offline template](gallery20.html.in). [twenty.py](../verification/twenty.py) checks coordinates, labeled edges, IDs, the Lean roster and all outputs. The [proof](../proofs/twenty.md) explains why the census is exhaustive.

[20 点分类程序](bipartite20.py)用奇长路或奇长连接路分拆，与一般核心枚举、极大链还原和广度优先二着色交叉核对。[绘图程序](atlas20.py)生成 SVG，再把图和数据写入[离线模板](gallery20.html.in)。[核验程序](../verification/twenty.py)检查坐标、边、编号、Lean 清单及全部生成物。完整性见[分类证明](../proofs/twenty.zh-CN.md)。

[extremes22.py](extremes22.py) checks the order-22 parameters, connected cubic multigraphs and explicit subgraph maps. [atlas22.py](atlas22.py) renders the six original chains for each shape. [extremes.py](../verification/extremes.py) checks endpoints, surviving edges and SVG content. [bound22.py](../verification/bound22.py) orders the proof dependencies.

[22 点分类](extremes22.py)核对数值、连通三正则多重图和子图的具体顶点映射。[绘图程序](atlas22.py)按每型六条原链作图。[图示验证](../verification/extremes.py)核对端点、保留边及 SVG 内容。[上界驱动程序](../verification/bound22.py)按证明依赖安排各项检查。

## Order 19 · 19 点

[Order 19](../proofs/nineteen.md) · [19 点论证](../proofs/nineteen.zh-CN.md) · [Classifier / 分类核验](../verification/classification.py) · [CNF / 公式](../verification/formula.py)

[theta19.py](theta19.py) reconstructs the pole symmetries and the 14 T07 contractions. [poles19.py](poles19.py) joins the 15 four-edge tables, recovers all orbit representatives and checks that the selected representatives satisfy the physical suffix of each shard. [order19.py](../verification/order19.py) orchestrates fresh solves and LRAT replay.

[三路图代码](theta19.py)重建端点对称性及 T07 的 14 次缩短。[端点投影代码](poles19.py)合并 15 组四边表，恢复全部代表，检查各代表对相应分片的实际后缀赋值。[驱动程序](../verification/order19.py)负责重新求解及证明核验。

For order 19, [bipartite19](bipartite19.py) compares integer partitions with two-coloring and reconstruction of the generated graphs. [atlas19](atlas19.py) draws the edges and vertex classes. [gallery19](gallery19.py) embeds the figures in a standalone HTML file. The 16 cases can be generated in memory without reading any published result.

19 点部分用 [bipartite19](bipartite19.py) 比对整数分拆、二着色和逆向核图。[atlas19](atlas19.py) 按边表和二分组绘图。[gallery19](gallery19.py) 将图嵌入独立的 HTML 图册。可以完全不读取已发布的答案，在内存中生成 16 项。

~~~python
from algorithms.bipartite19 import classify
rows = classify()
assert len(rows) == 16
assert sum(row["w22"] for row in rows) == 8
~~~

## Formula generation · 公式生成

These modules are the portable parts of the generators through 18 vertices and their auditors, extended to D01, D02, D03 and D05 and the older D06 and T02 cross-checks at order 19. Imports and entry points have been adapted. The historical formula digest is checked after serialization. No solver is imported by the encoding routines.

这里保留至多 18 点及 19 点 D01、D02、D03、D05 和旧交叉算例 D06、T02 的公式生成与审计所需的模块，调整了导入路径和入口。生成的实际字节要与原清单摘要一致。编码模块不调用求解器。

| Module 模块 | Role 作用 |
|---|---|
| [graphs](graphs.py) · [census](census.py) | Sorted length enumeration, independent ordered compositions and chain reconstruction · 有序参数、另一套分拆枚举与逆向核图 |
| [patterns](patterns.py) · [local4](local4.py) | Signed rotations and clauses projected from small drawings · 交号、轮换和小图投影 |
| [separate](separate.py) | CNF primitives, comparison order and triangle separation · 逻辑门、线序和三角分离 |
| [cut4](cut4.py) · [run_alt](run_alt.py) | Ordinary and strengthened four-edge blocks · 普通与加强四边式 |
| [audit_cut4](audit_cut4.py) · [audit_four](audit_four.py) | Truth tables from a second implementation of spherical rotations · 独立计算球面轮换的真值表 |
| [audit_cnf](audit_cnf.py) · [advanced](advanced.py) | Separation audit, sparse lists and independent shortening checks · 分离条件审计、稀疏列表和缩短子句复查 |
| [splice](splice.py) | Cut constraints and independent retained-arm audit at orders 18 and 19 · 18 和 19 点割条件及保留段审计 |
| [dumbbells19](dumbbells19.py) | Shorten each triple on the actual graph, reconstruct the cycles and link, then compare with length arithmetic · 在边表上逐段剪接，追踪短图的两个圈和连接路，并与长度计算比对 |
| [symmetry19](symmetry19.py) | Build selector clauses and audit every orbit of the selected crossing signs under actual graph symmetries · 生成选择子句，从图的对称变换逐一核验交号轨道 |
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
