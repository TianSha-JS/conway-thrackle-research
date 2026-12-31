# v0.5 · 至多 19 点的二分图

[English](BIPARTITE19.md) · **简体中文**　|　[16 项清单](certificates/CASES19.md) · [数学论证](proofs/thetas.zh-CN.md) · [复现指南](verification/order19.zh-CN.md) · [核验记录](RESULTS.zh-CN.md)

[v0.6](BOUND22.zh-CN.md) · **TianSha**　·　**v0.5**　·　[源码可用 · MITNC-1.0](LICENSE)

在平面缠绕画法中，相邻边只在公共端点相遇，独立边恰好横穿一次。项目的计算机辅助论证在下述前提下得到 **任何至多 19 个顶点的有限简单二分缠绕图，都满足边数不超过顶点数**。结论不涵盖所有 19 点非二分图。一般猜想仍未解决。

**源码版**。v0.5 提供枚举、公式生成与审计程序、证明检查器、历史摘要及离线图册。读者可在本机生成证明，无需旧版本、原始 LRAT 分卷或私人数据。

**发布前检查**。分类重建、两条路线的输入审计、Lean 编译和 75 项测试均已通过。独立路线的 100 个输入已包含常规路线的 31 个。原研究曾逐份核验历史证明。本次 v0.5 验收未运行 SAT 求解，也未回放 LRAT 证明。

## 先看 16 种构型

| 排除依据 | 构型编号 | 数量 |
|---|---|---:|
| [文献 W22 及倍增引理](REFERENCES.zh-CN.md) | W01–W03、D04、D06、T01–T03 | 8 |
| [v0.4 哑铃图](proofs/dumbbells.zh-CN.md) | D01、D02、D03、D05 | 4 |
| [v0.5 三路图](proofs/thetas.zh-CN.md) | T04、T05、T06、T07 | 4 |

这三组互不重复。D06 和 T02 的历史交叉核验已计在第一组。把结论推广到 **至多** 19 点，还要使用至多 18 点的二分图结论（下称 H18）。[独立路线](verification/order19.zh-CN.md)可以自行求解这些外部前提涉及的候选。

[总图](diagrams/19/index.svg) · [离线筛选图册](diagrams/19/index.html) · [为何恰有 16 种](proofs/nineteen.zh-CN.md)

## 本版新增的四个三路图

![T05，长度分别为 4、6、10 的三条路连接同一对端点](diagrams/19/t_4_6_10.svg)

$\Theta(a,b,c)$ 表示同一对端点之间三条内部顶点互不相交的路。长度按边计。图中颜色标出两个顶点组，数字是顶点编号，仅表示连接关系。

| 图 | 覆盖方式 | 目标输入 | 历史 LRAT 动作数 |
|---|---|---:|---:|
| [T04 · Θ(4,4,12)](diagrams/19/t_4_4_12.svg) | 978 种状态归为 251 个代表 | 6 | 21,437,103 |
| [T05 · Θ(4,6,10)](diagrams/19/t_4_6_10.svg) | 978 种状态归为 502 个代表 | 10 | 41,730,557 |
| [T06 · Θ(4,8,8)](diagrams/19/t_4_8_8.svg) | 978 种状态归为 251 个代表 | 4 | 18,385,948 |
| [T07 · Θ(6,6,8)](diagrams/19/t_6_6_8.svg) | 14 个剪接位置、36 个交号代表 | 1 | 15,257,147 |

T07 所需的两个 17 点短图单独求解。其余三项直接排除。[分片清单](certificates/THETAS19.md)列出输入编号和检查方式。历史动作数包含删除操作，新求解的证明长度允许不同。

## 在自己的电脑上复现

在解压后的项目根目录运行。先用 **64 位 Python 3.12** 复现分类及检查输入。这两条命令只用标准库，不求解。

~~~sh
python -B reproduce.py --classify19
python -B reproduce.py --audit19
~~~

求解另需 **[Lean 4.36.0 和 Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0)**、**[CaDiCaL 2.1.2](https://github.com/arminbiere/cadical)**。安装好工具链后可以离线运行。程序不下载证明。以下两种路线任选其一。

**复现原论证**。假定 H18 和文献 W22，依次重算 6 个支撑输入、4 个哑铃图输入和 21 个三路图输入。每份都要通过独立 LRAT 检查器。

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache
~~~

**独立重算全部二分候选**。从低阶开始重算，并直接求解上表中归入 W22 的八项。此路线计算量更大，尚无整套成功运行记录。若任何输入未通过，不能据此宣称独立验证完成。

~~~sh
python -B reproduce.py --independent19 --cache proof-cache
~~~

可先试 `python -B reproduce.py --bipartite19 --only t_4_4_12-g03`。常规路线建议准备现代 64 位处理器、16–32 GB 内存和至少 60 GB 可用 SSD 空间。独立路线建议预留 150 GB 以上并监测余量。按小时至多日规划，未测最低配置。中断后重用同一缓存目录，已保存的证明仍须检查。详见[操作步骤、预期输出与失败处理](verification/order19.zh-CN.md)。

## 如何判断证据

- [历史结果](RESULTS.zh-CN.md)和 [SHA256SUMS](SHA256SUMS)可用于核对输入及记录。仅核对摘要或完成分类不能证明不可满足。
- [Lean](lean/README.md)检查离散清单、带前提的推理和证明检查器核心逻辑。真实画法到布尔公式的必要性、程序实现和运行环境仍需审阅。
- 早期版本的[17 点](proofs/README.zh-CN.md)、[18 点](proofs/eighteen.zh-CN.md)和[哑铃图记录](certificates/DUMBBELLS19.md)保留在项目中。引用请见 [CITATION.cff](CITATION.cff)。
