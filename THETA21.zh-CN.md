# 康威缠绕图猜想 · 排除 21 点三路图 Θ(2,10,10)

[English](THETA21.md) · [v1.0 首页](README.zh-CN.md) · **简体中文**　|　[数学证明](proofs/theta21.zh-CN.md) · [复现指南](verification/README.zh-CN.md) · [分片清单](certificates/THETA21.md) · [核验记录](RESULTS.zh-CN.md)

**TianSha**　·　**v0.9**　·　[源码可用 · MITNC-1.0](LICENSE)

**Θ(2,10,10) 不存在标准平面缠绕画法。** 这张二分图有 21 个顶点和 22 条边。三条路连接同一对端点，长度分别为 2、10、10。历史计算机辅助证明通过倍增引理和文献结论 W22 排除一个 19 点子问题。仓库也提供直接求解这个子问题的独立路线。

[![21 点构型，标出 0 到 1 的三条路和两个十二圈的共用路径](diagrams/21/t_2_10_10.svg)](diagrams/21/index.html)

**[打开离线交互式图册](diagrams/21/index.html)**　下载并解压仓库后，用浏览器打开 `diagrams/21/index.html`。可高亮路径和十二圈、逐位查看 52 个状态、切换 S09 的子片、演示 16 个缩短窗口。图中数字为点号，可另开边号。示意图仅说明连接关系。

## 只下载源码，怎样复现

用 64 位 Python 3.12，在解压后含 `reproduce.py` 的可写目录运行。不需要私人文件、原始证明分卷、Git 历史或其他版本。计算用到的通用工具需另装。装好后可以离线运行。

**首先检查输入**，只需 Python 标准库。

~~~sh
python -B -S reproduce.py --audit21
~~~

程序从图重建 52 个状态、14 个对称代表、16 份目标输入和一份 T03 支撑输入。看到 `AUDIT 21 PASS  17 inputs` 仅说明输入和覆盖通过审计。**要验证不可满足性，还要选择下面一条路线。**

| 路线 | 在仓库根目录运行 | 需要通过的回放 |
|---|---|---|
| 标准，接受[倍增与 W22](REFERENCES.zh-CN.md) | `python -B -S reproduce.py --theta21` | 16 份目标证明 |
| 独立，不借用外部有限排除结论 | `python -B -S reproduce.py --independent21` | 先直接验证 T03，再验证 16 份目标证明 |

两条路线均需 Lean 4.36.0、Lake、原生编译工具和可输出文本 LRAT 的 CaDiCaL，建议 2.1.2。程序按片求解，用 Lean 编译的检查器回放，并自动缓存通过的证明。成功须退出码为 0，末行分别含 `THETA 21 PASS` 或 `INDEPENDENT 21 PASS`。详见[安装、分片、缓存、耗时及排错](verification/README.zh-CN.md)。

**复现范围。** 历史 16 份回放共 102,331,212 个动作。v0.9 源码验收重建了全部 17 份输入，没有重新求解或回放真实证明。独立路线的 19 点 Θ(2,8,10)（T03）尚无直接求解并回放成功的记录，完整重算用时未知。读者可以先单独检查 T03。几何到布尔条件的推导见[书面证明](proofs/theta21.zh-CN.md)。

## 为什么只有 16 份证明

六条关键边给出 52 个必要状态，对称合并后得到 14 个代表。其中 13 个各有一份直接证明。第 09 类需要额外的缩短条件和七边投影，再分成 00、01、11 三片。10 由 01 代表。S09 本身不另计。参阅[全部状态及分片表](certificates/THETA21.md)和[机器可读记录](certificates/theta21.json)。

本版只排除这一张图。20 点二分候选中仍有 11 种未由已发布路线排除。全部 21 点图和一般猜想仍未解决。

## 前序结果

[20 点两种三路图](THETAS20.zh-CN.md) · [20 点离线图册](diagrams/20/index.html) · [20 点分类](verification/census20.zh-CN.md) · [至多 22 点边数界](BOUND22.zh-CN.md) · [19 点二分图](BIPARTITE19.zh-CN.md) · [19 点图册](diagrams/19/index.html) · [18 点](proofs/eighteen.zh-CN.md) · [17 点](proofs/README.zh-CN.md) · [Lean](lean/README.md) · [引用](CITATION.cff)
