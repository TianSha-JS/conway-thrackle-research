# 康威缠绕图猜想 · 至多 18 点的验证

[English](README.md) · **简体中文**　|　[结果和核验范围](RESULTS.zh-CN.md) · [54 项清单](certificates/CASES18.md) · [数学论证](proofs/eighteen.zh-CN.md) · [复现指南](verification/README.zh-CN.md)

**TianSha**　·　**v0.2**　·　[源码可用 · MITNC-1.0](LICENSE)

在平面上画一个有限简单图，要求每两条边恰好相遇一次。相邻边只在公共端点相遇，其他边恰好横穿一次。康威猜想这样的图总有 $m\le n$，即边数不超过顶点数。

本版整理了**至多 18 个顶点**的计算机辅助论证，保留 v0.1 的 [17 点验证](proofs/README.zh-CN.md)。原研究使用文献中的小规模结论和三项倍增排除。v0.2 还提供一条独立计算路径，可以从小到大生成和检查全部证明。一般猜想仍未解决。

## 只下载仓库就能复现吗？

**仓库提供从头计算所需的全部研究输入，无需向作者索取证明文件。** 独立路线已实测至 14 点，完整 291 项重算仍待验收。 请完整下载并解压仓库，保留两个示例的全部 14 个分卷。另需安装 Python 3.12、[Lean 4.36.0 和 Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) 以及可输出文本 LRAT 的 [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2)。无需安装 Python 第三方库。已装好工具链后，核验过程不下载研究数据。

在仓库根目录运行。下面四个命令可分别使用。

| 想做什么 | 命令 | 成功标志 |
|---|---|---|
| 核对清单、历史记录和分卷，只需 Python | `python -B -m verification` | `INDEX PASS` |
| 编译检查器，回放随附的 18 点 [W(6,13)](certificates/w_6_13/README.md)，无需求解器 | `python -B reproduce.py --sample` | `REPLAY PASS  1 proof  2538184 checked actions` |
| 按原研究重算 100 项，引用[文献中的 H16 与 W22](REFERENCES.zh-CN.md) | `python -B reproduce.py --original` | `ORIGINAL COMPUTATIONS PASS  49 + 51 proofs` |
| **从头验证至多 18 点** | `python -B reproduce.py --through 18` | **`THROUGH 18 PASS  291 proofs`** |

最后一条命令按序独立生成公式，核对摘要和几何条件，运行求解器，最后逐份用 Lean 编译的程序检查证明。只在全部通过后打印总成功标志。新证明的动作数可以与历史记录不同。数学归约仍需人工审阅。

如果计划分多次运行，可从第一次起使用以下命令。再次运行会重新审计输入和回放缓存中的证明，节省已完成项目的求解时间。

~~~sh
python -B reproduce.py --through 18 --cache proof-cache
~~~

**本版实测范围。** [打包核验记录](RESULTS.zh-CN.md)单列了已运行的输入审计、样例回放与小规模重算。尚未在本次打包中从头求解全部 291 项。下表中的新输入不能当作已经验收的新证明。

## 为什么是 291 项？

| 范围 | 算例 | 逐层计算的依据 |
|---|---:|---|
| [至多 16 点](certificates/through16.json) | 188 | 逐阶取核，使用四边必要条件。至多四点没有候选核心 |
| [17 点](certificates/CASES.md) | 49 | 五项缩短使用已检查的至多 15 点结论 |
| [18 点](certificates/CASES18.md) | 54 | 6 个共点双圈、21 个哑铃、27 个三路图。八项剪接使用已检查的至多 16 点结论 |

只计算 18 点这一层可运行 `python -B -m verification solve --all`。这会重新求解全部 54 项，其中八项以至多 16 点结论为前提。要连同所有小规模前提一起计算，请用上面的 `--through 18`。

原来的 [54 项清单](certificates/L18.json)中，46 项直接排除、5 项剪接排除、3 项引用文献。51 项历史证明共 303,115,933 个 LRAT 动作。v0.2 保留这份清单，另为三项引用补充[可求解的独立输入](certificates/additional18.json)。本仓库随附两份完整证明，其余项目可重新生成。逐字节核对其他历史原件仍需另备原档案。

## 时间和配置

**建议先用 `python -B reproduce.py --through 10` 试跑 28 项。** 完整计算按多天安排。参考机器运行 64 位 Windows 11，AMD Ryzen 9 9950X3D（16 核 32 线程），32 GB 内存，NVMe 固态硬盘。默认逐案处理，主要使用单核，无需独立显卡。

- 18 点的 51 项历史记录合计求解约 **98 小时**，证明回放约 **2 小时 36 分**。单案求解约 20 分钟至 6 小时 32 分。
- 再加 17 点原研究约 20 小时，这两部分按顺序合计约 **5 天**。完整运行另需 188 项低阶计算、3 项新增计算、编译及输入审计。上述数字来自不同批次，不能保证新机器的耗时。
- 建议现代 64 位处理器、16 GB 或更多内存、固态硬盘。默认完成一项就清理其临时输入和证明，建议装好工具后先留 30 GB 以上空闲空间。使用 `--cache` 会持续增加占用，建议预留 150 GB 以上并监控。仅原 18 点的 51 份压缩证明合计已达 49.73 GB。这些是规划建议，未测最低配置或峰值上限。

详见[安装、分层复现、缓存及排错](verification/README.zh-CN.md)和 [Lean 核验边界](lean/README.md)。

## 署名与许可

引用时请注明 **TianSha, Conway Thrackle Research — Verification through 18 Vertices, v0.2, 2026** 及所用算例。[CITATION.cff](CITATION.cff) 使用版本号 0.2.0。研究整理、编程和文字工作使用了 AI 辅助，包括 Codex。结果未经同行评议，不主张优先权。[文献和依赖](REFERENCES.zh-CN.md)

自有代码、文稿及数据沿用 [MITNC-1.0（No Claude）](LICENSE)。因其中的使用者限制，本仓库标为源码可用。条款以英文许可全文为准。
