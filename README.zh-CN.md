# 康威缠绕图猜想 · 四种 19 点哑铃图的排除验证

[English](README.md) · **简体中文**　|　[数学论证](proofs/dumbbells.zh-CN.md) · [复现指南](verification/README.zh-CN.md) · [八份证明](certificates/DUMBBELLS19.md) · [核验记录](RESULTS.zh-CN.md)

**TianSha**　·　**v0.4**　·　[源码可用 · MITNC-1.0](LICENSE)

在平面缠绕画法中，相邻边只在公共端点相遇，其他每对边恰好横穿一次。v0.4 给出四种 **19 点、20 边**哑铃图不能这样画的计算机辅助证明。这里 $D(p,q,k)$ 表示两个不共点的圈，圈长分别为 $p,q$，中间用一条长为 $k$ 的路连接。长度均按边计。

| v0.3 编号 | 构型与示意图 | 需要核验的 17 点短图 | 目标证明的 LRAT 动作数 |
|---|---|---|---:|
| D01 | [D(6,6,8)](diagrams/19/d_6_6_8.svg) | D(6,6,6) | 2,684,129 |
| D02 | [D(6,8,6)](diagrams/19/d_6_8_6.svg) | D(6,6,6)、D(6,8,4) | 2,695,379 |
| D03 | [D(6,10,4)](diagrams/19/d_6_10_4.svg) | D(6,8,4)、D(6,10,2) | 2,630,343 |
| D05 | [D(8,8,4)](diagrams/19/d_8_8_4.svg) | D(6,8,4)、D(8,8,2) | 2,758,911 |

## 一条命令核验四项

完整下载并解压本版仓库。准备好 **64 位 Python 3.12** 和 **[Lean 4.36.0（含 Lake）](https://github.com/leanprover/lean4/releases/tag/v4.36.0)**，确保终端能运行 `lake`。在含有 `reproduce.py` 的可写目录运行

~~~sh
python -B reproduce.py --dumbbells19
~~~

工具链装好后可以离线运行。只用 Python 和 Lean 标准库，无需另取原始证明、下载旧版本、安装 SAT 求解器或运行整个 17 点、18 点实验。**无参数运行只会复现分类。**

先检查四份 17 点证明，再检查四份 19 点证明。确认进程正常退出，退出码为 0，且最后一行为

~~~text
DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879 checked actions
~~~

下载约 **2.92 GB**。装好工具后，建议预留 **10 GB** 空间用于压缩包、解压、编译与逐项临时文件。建议使用现代 64 位处理器、8 至 16 GB 内存和固态硬盘，无需独立显卡。这是规划建议，未测最低配置。在 Windows 11、Ryzen 9 9950X3D、32 GB 内存、NVMe 固态硬盘的参考机上，干净副本实测 **4 分 55 秒**，含编译、公式审计和回放，不含下载和安装工具。详见[核验记录](RESULTS.zh-CN.md)。[复现指南](verification/README.zh-CN.md)另列出逐项检查、故障排查和重新求解的命令。

## 为什么八份证明就够了

![D01 的两个六圈与八边连接路，圈上的点按二分组着色](diagrams/19/d_6_6_8.svg)

以 D01 为例，若能把连续三条边剪接成一条边并保持缠绕条件，就会得到更短的图。剪接任一六圈会得到不可能存在的四圈，剪接中间的连接路会得到 D(6,6,6)。因此原图的每个剪接位置都必须出现至少一处相交次数错误。上图仅表示连接关系。

四种图共 [56 个剪接位置](certificates/windows19.json)。其中 16 个产生四圈，可用闭曲线交点的奇偶性排除。其余 40 个只会得到表中的四种 17 点短图。仓库附带它们的直接证明和四份目标证明。程序重建逻辑公式，核对剪接及对称性条件，再由源码编译出的检查器逐步验证每份 LRAT 推导直至得到空子句。

这四项不依赖文献归约 W22 或整个低阶结论。[几何到逻辑公式的论证](proofs/dumbbells.zh-CN.md)仍需人工审阅。[Lean 的检查范围](lean/README.md)包括离散参数定理和证明检查器的核心逻辑，未覆盖全部几何推导。

## 在 16 项分类中的位置

[逐案清单](certificates/CASES19.md) · [总图](diagrams/19/index.svg) · [离线筛选图册](diagrams/19/index.html) · [分类论证](proofs/nineteen.zh-CN.md)

[W22 文献归约](REFERENCES.zh-CN.md)覆盖八项，其中包括另外两个哑铃图 D04 和 D06。连同本版四项，16 个二分候选中共覆盖 **12 项**，包括全部六个哑铃图。D06 和 T02 的旧交叉核验均已计入 W22。T04 至 T07 四个三路图在本版仍只列出。因此本版未证明所有 19 点二分图都满足猜想，也未解决一般猜想。

| 其他用途 | 在根目录运行 |
|---|---|
| 只复现 16 项分类与图册，用 Python 标准库 | `python -B reproduce.py --classify19` |
| 导出到新目录 | `python -B reproduce.py --classify19 --out runs/census19` |
| 仅重建和审计八份公式 | `python -B -m verification audit --dumbbells19` |
| 可选，用 CaDiCaL 2.1.2 重新求解并回放八份证明 | `python -B reproduce.py --fresh-dumbbells19 --cache proof-cache` |

保留 [v0.2 的 18 点论证](proofs/eighteen.zh-CN.md)和 [v0.1 的 17 点论证](proofs/README.zh-CN.md)，以及各自的[复现流程](verification/README.zh-CN.md)。这两条完整低阶路线需要另外运行。

## 署名与许可

引用请注明 **TianSha，Conway Thrackle Research — Four 19-Vertex Dumbbells，v0.4，2026** 及所用构型编号。见 [CITATION.cff](CITATION.cff)。研究整理、编程和文稿使用了 AI 辅助，包括 Codex。未经同行评议，不主张优先权。

自有代码、文稿和数据沿用 [MITNC-1.0（No Claude）](LICENSE)。因许可对使用者有限制，本项目标为源码可用。以英文许可全文为准。
