# 任意规模缠绕图的全局边数上界

[English](README.md) · **简体中文**　|　[数学证明](proofs/global.zh-CN.md) · [前提索引](certificates/GLOBAL.md) · [复现指南](verification/global.zh-CN.md) · [核验记录](RESULTS.zh-CN.md) · [参考文献](REFERENCES.zh-CN.md)

**TianSha**　·　**v1.0**　·　[源码可用 · MITNC-1.0](LICENSE)

一张可以按标准规则在平面上缠绕画出的有限简单图，最多能有多少条边？记顶点数为 $n$，边数为 $m$。二分图取 $\chi=2$，其余图取 $\chi=1$。在[列明的几何与计算前提](proofs/global.zh-CN.md)下，本项目得到

$$
\boxed{1347m\le\max\{1347n,\ 1604n-1640\chi\}.}
$$

**如果图中没有十二边简单圈**，还有另一条上界

$$
21m\le\max\{21n,\ 25(n-\chi)\}.
$$

例如，100 个顶点的非二分图按第一式最多允许 117 条边，二分图最多允许 116 条。康威猜想要求至多 100 条。这些上限未必能达到，一般猜想仍未解决。

[![有限排除如何给出全局边数上界](diagrams/global/chain.svg)](diagrams/global/index.html)

**[打开双语离线图册](diagrams/global/index.html)**　解压后用浏览器打开 `diagrams/global/index.html`。可追踪扇区两侧、切换压缩前后的二度链、高亮十二边面共路、查看逐面计数表和比较整数上界。另附[对偶图示意](diagrams/global/dual.svg)，说明两个相邻面如何对应一条对偶边。

## 只下载源码可以验证什么

使用 64 位 Python 3.12，解压到可写目录。无需 Git 历史或下载旧版。在包含 `reproduce.py` 的目录中先运行

~~~sh
python -B -S reproduce.py --audit-global
~~~

程序重建并检查 [39,911 行整数条件](certificates/long-faces.csv)和[八的 22 种整数分拆](certificates/octagons.csv)，再逐字节核对离线图册。可按需导出全部行。这里的行是算术条件，未必对应真实画法。

| 目标 | 在仓库根目录运行 |
|---|---|
| 将全部行导出到新的目录 | `python -B -S reproduce.py --audit-global --out runs/global` |
| 另用 Lean 4.36.0 检查所有长度的符号算术证明 | `python -B -S reproduce.py --audit-global --lean` |
| 另审计既有有限图输入，不求解 | `python -B -S reproduce.py --audit-global --inputs` |
| 接受 H16、W22，重新验证本项目有限计算 | `python -B -S reproduce.py --rebuild-global` |

最后一条命令需要 Lean、Lake、原生编译工具、可输出文本 LRAT 的 CaDiCaL 和充足的证明缓存空间。运行前请先阅读[复现指南](verification/global.zh-CN.md)。源码包不含大型原始证明分卷。v1.0 尚未实测整条有限计算重算流程和总耗时。

## 如何判断验证范围

- [书面证明](proofs/global.zh-CN.md)解释真实画法如何给出整数条件，以及 [21 点三路图排除](THETA21.zh-CN.md)为何消去误差项。
- [Lean](lean/README.md) 在显式前提下核验逐面不等式、求和、添回叶子和合并分量的数值推论。[有限图证明](verification/global.zh-CN.md)另行验证，几何画法尚无端到端形式化证明。
- 本项目引用 [Filković](https://arxiv.org/abs/2612.39642v1) 的引理及有限排除。[Song](https://hexagonmath.org/2612.11292v1) 的相关预印本报告了略小的渐近系数 $568/477$。本版展示 $1604/1347$ 的推导与核验方法，不主张纪录或优先权。详见[文献比较](REFERENCES.zh-CN.md)。

## 前序成果和项目信息

[21 点专题](THETA21.zh-CN.md) · [20 点三路图](THETAS20.zh-CN.md) · [20 点图册](diagrams/20/index.html) · [至多 22 点边数界](BOUND22.zh-CN.md) · [19 点二分图](BIPARTITE19.zh-CN.md) · [18 点](proofs/eighteen.zh-CN.md) · [17 点](proofs/README.zh-CN.md) · [版本计划](ROADMAP.md) · [引用](CITATION.cff)

20 点二分候选仍有 11 种未由本仓库的有限排除路线处理。本版未完成 21 点图的完整分类。
