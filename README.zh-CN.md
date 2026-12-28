# 康威缠绕图猜想 · 19 点二分核心的完整分类

[English](README.md) · **简体中文**　|　[16 项清单](certificates/CASES19.md) · [数学论证](proofs/nineteen.zh-CN.md) · [复现指南](verification/README.zh-CN.md) · [核验记录](RESULTS.zh-CN.md)

**TianSha**　·　**v0.3**　·　[源码可用 · MITNC-1.0](LICENSE)

如果把一个有限简单图画在平面上，让每两条边恰好相遇一次，它的边数会超过顶点数吗？康威猜想答案是否定的。假设至多 18 点的结论成立，一个 19 点二分反例就必须含有一种 19 点、20 边的核心。

本版给出这类核心的**完整候选清单**。64 个一般候选中，恰有 **16 个**能用两种颜色给顶点着色，并使每条边的两个端点颜色不同。分类按图的连接关系和分支点处允许的环绕次序进行。

| 构型 | 候选数 | 可用 W22 文献归约 | 其中另有本地 LRAT 核验 |
|---|---:|---:|---:|
| W · 共点双圈 | 3 | 3 | 0 |
| D · 哑铃图 | 6 | 2 | 1 |
| Θ · 三路图 | 7 | 3 | 1 |
| **合计** | **16** | **8** | **2** |

**分类和排除是两个问题。** 两项本地核验已包含在八项文献归约中。其余八项在本版仅列出。本版没有证明所有 19 点二分图都满足猜想。

## 一条命令复现分类

完整下载仓库并解压。在项目根目录使用 **Python 3.12** 运行下列命令。只用标准库，无需联网、安装第三方包、编译 Lean、运行求解器或另取证明文件。

~~~sh
python -B reproduce.py --classify19
~~~

参考机上连同导出文件约需 0.1 秒，普通电脑也可先按几秒钟估计。正常退出时末行应为

~~~text
CLASSIFICATION 19 PASS  64 candidates  16 bipartite  W=3 D=6 Theta=7
~~~

程序从长度和边表重建候选，逐图做二着色和反向核图，再与直接枚举偶数分拆的结果比对。随后核对 [JSON 清单](certificates/L19b.json)、所有插图、逐案表及 Lean 源码中的名单。这里读的是 Lean 文本，另可选择内核检查。

| 想做什么 | 在仓库根目录运行 |
|---|---|
| 把新生成的清单、图表和离线图册保存到一个新目录 | `python -B reproduce.py --classify19 --out runs/census19` |
| 再用 Lean 4.36.0 核验清单和参数定理 | `python -B reproduce.py --classify19 --lean` |
| 重新生成并审计两项本地交叉验证的公式，只用 Python | `python -B -m verification audit --case d_8_10_2 t_2_6_12` |
| 可选的长计算，用 CaDiCaL 和 Lean 重算这两份证明 | `python -B reproduce.py --cross19 --cache proof-cache` |

无参数运行 `python -B reproduce.py` 默认执行快速分类。历史的完整低阶计算请显式指定 `--through 18`。各命令的工具要求、耗时和失败排查见[复现指南](verification/README.zh-CN.md)。

## 16 种构型图册

[逐张打开带编号的 SVG](certificates/CASES19.md) · [总图](diagrams/19/index.svg) · [离线筛选图册](diagrams/19/index.html)

解压后双击 `diagrams/19/index.html` 可按类型或核验方式筛选，展开卡片查看两组顶点和圈长。蓝绿点为 A 组，琥珀点为 B 组，外圈标出三度或四度点。每条线段表示一条边。**这些图只展示连接和环绕次序，不能当作满足缠绕条件的实际画法。**

![19 点二分图的 3 个共点双圈、6 个哑铃和 7 个三路候选](diagrams/19/index.svg)

例如 [T02 · Θ(2,6,12)](diagrams/19/t_2_6_12.svg) 的中、上、下三条路分别有 2、6、12 条边。两个端点之外有 $1+5+11=17$ 个内点，共 19 点。该图既满足 W22 的倍增条件，也有本地计算证据。[为什么只剩这 16 种](proofs/nineteen.zh-CN.md)

## 证据、前提和历史版本

- **v0.3** 的 16 项分类无需借用 W22 的排除结论。把其中八项判为不可画，使用[外部文献](REFERENCES.zh-CN.md)中的偶长共点双圈定理及倍增引理。两项交叉验证可从仓库另行重算。见[实测与证据边界](RESULTS.zh-CN.md)。
- **v0.2** 的 [18 点论证](proofs/eighteen.zh-CN.md)、[54 项清单](certificates/CASES18.md)和 [W(6,13) 完整示例](certificates/w_6_13/README.md)全部保留。
- **v0.1** 的 [17 点论证](proofs/README.zh-CN.md)、[49 项清单](certificates/CASES.md)和 [D(6,6,6) 完整示例](certificates/d_6_6_6/README.md)全部保留。两份既有分卷示例占本仓库绝大部分体积。

## 署名与许可

引用时请注明 **TianSha, Conway Thrackle Research — Classification of 19-Vertex Bipartite Cores, v0.3, 2026** 及使用的构型编号。[CITATION.cff](CITATION.cff) 使用版本 0.3.0。研究整理、编程和文稿使用了 AI 辅助，包括 Codex。未经同行评议，不主张优先权。

自有代码、文稿及数据沿用 [MITNC-1.0（No Claude）](LICENSE)。因其中的使用者限制，本仓库标为源码可用。以英文许可全文为准。
