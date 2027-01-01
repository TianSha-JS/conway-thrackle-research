# 康威缠绕图猜想 · 两种 20 点三路图的直接排除

[English](THETAS20.md) · **简体中文**　|　[数学证明](proofs/thetas20.zh-CN.md) · [复现指南](verification/order20.zh-CN.md) · [29 个分片](certificates/THETAS20.md) · [核验记录](RESULTS20.zh-CN.md)

**TianSha**　·　**v0.8**　·　[源码可用 · MITNC-1.0](LICENSE)

**Θ(3,7,11) 和 Θ(3,9,9) 都没有平面缠绕画法。** 三路图由连接相同两端的三条路组成，括号内是各路边数。两项计算机辅助证明直接处理原图，不依赖低阶边数上界或 W22。

| 编号 | 构型 | 必要状态 | 对称合并后 | 最终分片 | 历史 LRAT 回放动作 |
|---|---|---:|---:|---:|---:|
| [20-T06](diagrams/20/t_3_7_11.svg) | Θ(3,7,11) | 978 | 489 | 18 | 76,183,619 |
| [20-T07](diagrams/20/t_3_9_9.svg) | Θ(3,9,9) | 978 | 251 | 11 | 42,375,233 |

## 只下载这份源码，怎样复现

将仓库完整解压到可写目录，在含 `reproduce.py` 的根目录运行。无需旧版本、私有目录或原始证明分卷。先用 **64 位 Python 3.12** 和标准库核对输入。

~~~sh
python -B -S reproduce.py --audit20
~~~

程序重新生成两份基础公式和 29 份实际输入，检查两极状态、对称、区间覆盖、物理子句及 SHA-256。看到 `AUDIT 20 PASS` 只代表输入审计通过。

**复现两图的完整计算**还需 Lean 4.36.0、Lake、原生编译工具及支持文本 LRAT 的 CaDiCaL，建议 2.1.2。使用全新解压目录，执行下列命令。它包含上述输入检查。

~~~sh
python -B -S reproduce.py --thetas20
~~~

程序逐片求解，再由仓库里的 Lean 编译检查器逐份回放。要求退出码为 0，末行含 `THETAS 20 PASS` 和 `29/29 proofs`。新证明缓存到 `proof-cache/`，再次运行仍要重新回放。参见[安装、单图或单片复现、缓存和失败处理](verification/order20.zh-CN.md)。

**资源与验收范围。** 历史 29 份证明压缩后合计约 19.47 GB，检查器报告的回放时间相加约 55 分钟，另需求解、压缩和临时文件空间。完整重算建议预留数十 GB 可用空间。新环境的耗时和峰值内存尚无实测。本版源码验收重建了全部输入，编译了检查器，未重新求解或回放 29 份证明。几何到布尔条件的推导仍需阅读[书面证明](proofs/thetas20.zh-CN.md)。

## 19 种候选的范围

[![19 种二分候选核心，6 项 W22，2 项 LRAT，11 项本版未排除](diagrams/20/index.svg)](diagrams/20/index.svg)

[离线交互式图册](diagrams/20/index.html) · [19 项清单](certificates/CASES20.md) · [分类证明](proofs/twenty.zh-CN.md) · [分类复现](verification/census20.zh-CN.md) · [JSON](certificates/L20b.json)

解压后用浏览器打开 `diagrams/20/index.html`，无需服务器。筛选“直接排除”，点击“两极六边”查看编码所用的边，再选择整图、两图或任一最终分片获取命令。图册只显示命令。实际验证在终端运行。图仅表示连接关系，旋转次序以表格为准。

`python -B -S reproduce.py --classify20` 可单独重建 v0.7 的分类和更新后的图册。固定 20 点、21 边、连通二分、最小度至少 2、无四圈，按同构恰有 10 种三路图和 9 种哑铃图。6 种可由[倍增与 W22](REFERENCES.zh-CN.md)排除。其余 13 种中，本版直接排除上述 2 种，**还剩 5 种三路图、6 种哑铃图，共 11 种**。本版没有完成全部 20 点二分图的验证。

## 早期结果及引用

[17 点](proofs/README.zh-CN.md) · [18 点](proofs/eighteen.zh-CN.md) · [19 点二分图](BIPARTITE19.zh-CN.md) · [19 点图册](diagrams/19/index.html) · [至多 22 点边数上界](BOUND22.zh-CN.md) · [Lean](lean/README.md) · [引用](CITATION.cff)
