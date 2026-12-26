# 康威缠绕图猜想 · 17 点验证

[English](README.md) · **简体中文**　|　[验证结果](RESULTS.zh-CN.md) · [49 项逐案表](certificates/CASES.md) · [数学论证](proofs/README.zh-CN.md) · [复现指南](verification/README.zh-CN.md)

**TianSha**　·　**v0.1**　·　[源码可用 · MITNC-1.0](LICENSE)

在平面上画一个有限简单图，边可以弯曲，要求每两条边恰好相遇一次。相邻边只在公共端点相遇，其他边恰好横穿一次。康威猜想这样的图总有 $m\le n$，其中 $m$ 是边数，$n$ 是顶点数。

**本版只处理 17 个顶点。** 引用 [Filković 的 16 点结论](https://arxiv.org/abs/2612.01414)，再结合这里的数学归约、编码审计与 49 份历史证明回放，可得至多 17 点时 $m\le n$。一般猜想仍未解决。

![三种候选图的连接关系，每张图有 17 个点和 18 条边](proofs/cores.svg)

图中展示的是抽象连接关系。大圆点表示分支点。三类图各举一例，下方数字是该类在清单中所占的项数。这些示意图没有按缠绕规则绘制。

## 这个版本提供什么

| 层次 | 覆盖范围 | 能在本仓库检查什么 |
|---|---|---|
| 候选与输入 | 6 个共点双圈、19 个哑铃图、24 个三路图 | 从图重建全部 49 份公式，逐条审查子句 |
| 原研究记录 | 49 项均有接受记录，共 129,914,097 个 LRAT 动作 | [原清单](certificates/L17.json)、[复核记录摘录](certificates/receipts.json)和 SHA-256 |
| 随附证明 | [D(6,6,6)](certificates/d_6_6_6/README.md) | 从 17 点图到空子句，完整回放 967,806 个动作 |
| 全部回放 | 49 份原证明展开后共 43,925,136,494 字节 | 另备其余证明流，或用 CaDiCaL 从头生成、再由 Lean 检查 |

**只下载本版并安装公开工具，就可以复现全部 49 项计算。** 下方的快速入门检查随附的一案。完整复现请使用后文的 `solve --all`。

## 从这里开始

在独立副本根目录使用 Python 3.12，标准库即可。第一条检查清单和文件完整性，第二条审查一个实际的 17 点输入。

~~~sh
python -B -m verification
python -B -m verification audit --case d_6_6_6
~~~

安装 [Lean 4.36.0 和 Lake](lean/README.md) 后，用下列命令自动拼接随附的四个文件，核对原证明摘要，再回放整份证明。无需安装求解器。

~~~sh
python -B -m verification replay
~~~

预期最后一行为 `REPLAY PASS  1 proof  967806 checked actions`。更多命令见[单案、全部输入和全部证明的复现指南](verification/README.zh-CN.md)。

## 没有另外 48 份原证明，能否独立复现？

**可以。** 下载完整的 v0.1，保留随附的四个分卷，安装公开工具后即可从头生成并检查全部 49 份新证明。无需向作者索取文件。若要逐字节回放原档案中的证明，`replay --all` 则需要另外 48 份原件。

从仓库根目录开始。使用 Python 3.12、[Lean 4.36.0 与 Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) 和 [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2)。确保终端能找到 `python`、`lake` 和 `cadical`，求解器须支持 `--lrat --no-binary`。

~~~sh
cd lean
lake build
lake env lean Check.lean
lake build replay
cd ..
python -B -m verification solve --all
~~~

前几步构建并检查 [Lean 清单和回放器](lean/README.md)。最后一条命令逐案重建公式，与原清单比对 SHA-256，审查子句，再调用 CaDiCaL 求解和 Lean 回放。命令均正常退出且末行出现 `SOLVE PASS  49 proofs` 才算全部通过。新证明的字节和动作数可以不同。

这里独立复现的是 **17 点这一层的计算**。至多 16 点仍引用 [Filković 定理 1.1](https://arxiv.org/abs/2612.01414)，从图到公式的[数学归约](proofs/README.zh-CN.md)仍需人工审阅。

## 要多久，需要什么电脑？

**同级机器建议预留一天。** 参考机器为 Windows 11 64 位，AMD Ryzen 9 9950X3D（16 核 32 线程）、32 GB 内存、NVMe 固态硬盘。v0.1 按顺序一次处理一案，主要看单核性能，无需独立显卡。

| 步骤 | 49 项合计 | 数据来源 |
|---|---:|---|
| 重建公式和审计子句 | 约 8 分钟 | v0.1 本地分两批实测 |
| CaDiCaL 重新求解 | 约 19 小时 10 分钟 | 49 份原始求解日志的实际用时之和 |
| Lean 回放证明 | 约 42 分钟 | [49 项历史回放时间](certificates/receipts.json)之和 |
| **顺序完成整层** | **约 20 小时** | 以上分项估算，不含安装和首次编译 |

这次打包没有把 `solve --all` 从头连续跑完。原求解日志来自不同批次，单案求解用时约 4.5 至 77 分钟。处理器、同时运行的任务、求解器构建和参数都会影响耗时。

- 建议使用**现代 64 位四核或以上处理器、16 GB 内存和固态硬盘**。这是留有余量的建议，未测最低配置。
- 装好工具后，建议再留 **10 GB 磁盘空间**。程序默认每案完成即清理临时文件。历史最大单份证明约 2.66 GB。若在完整命令后加 `--out runs/full` 保留全部结果，建议留 60 GB 以上，历史证明展开合计约 43.9 GB。
- 要**在自己的电脑上估时**，可先运行 `python -B -m verification solve --case t_1_6_11`。该案的历史求解和回放合计约 18 分钟，接近中位数。若本机用时 27 分钟，可粗估整层约需 30 小时。单案估算仅供安排时间。

## 怎样审阅

1. 读[数学论证](proofs/README.zh-CN.md)，检查为什么只剩 49 项，以及每个图为什么只需一个旋转代表。
2. 对照[算法入口](algorithms/README.md)和[逐案表](certificates/CASES.md)，查看 37 项四边审计、12 项分离条件审计，以及其中依赖较小阶数的五项。
3. 查看 [Lean 包](lean/README.md)中清单定理与检查器可靠性定理的前提。拓扑归约、物理输入和编译执行仍需单独审阅。[文献与依赖](REFERENCES.zh-CN.md)

## 署名与许可

请引用 **TianSha，Conway Thrackle Research — Verification at 17 Vertices，v0.1，2026**，并注明算例编号。[CITATION.cff](CITATION.cff) 使用对应版本号 0.1.0。研究整理、编程和文字工作使用了 AI 辅助，包括 Codex。本版未经同行评议，不主张优先权。

自有代码、文稿及数据采用 [MITNC-1.0（No Claude）](LICENSE)，使用[上游 1.0 模板](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)，仅替换版权署名。该许可排除特定主体，按 [OSI 定义第 5 条](https://opensource.org/osd) 标为**源码可用**。第 2(c) 条允许独立第三方为自身非 Anthropic 目的选择工具。实际条款以英文许可全文为准。
