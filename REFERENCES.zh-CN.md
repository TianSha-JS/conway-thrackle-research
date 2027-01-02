# 参考文献与证明依赖

[English](REFERENCES.md) · [首页](README.zh-CN.md) · [数学证明](proofs/global.zh-CN.md)

## v1.0 · 几何前提与相关工作

[全局上界证明](proofs/global.zh-CN.md)引用 Ivan Filković 的 [6n/5 上界预印本第 1 版](https://arxiv.org/pdf/2612.39642v1)。定理 1.1(a,b) 提供 H16、W22，引理 4.2–4.3 用于倍增，引理 4.4–4.5 给出奇偶嵌入和离圈返回距离，命题 4.6 用于不相交、间距和共边上限。H16 适用于至多 16 个顶点。W22 排除只共一点且圈长之和至多 22 的两个偶圈。标准路线保留这些几何和外部计算前提。计算器中的 $6/5$ 只作首项参考，具体常数及顶点数门槛见原文。

[H18](proofs/eighteen.zh-CN.md) 用于一般图，[B19](proofs/thetas.zh-CN.md) 限于二分图。三张三路图的排除见 [20 点证明](proofs/thetas20.zh-CN.md)和 [21 点证明](proofs/theta21.zh-CN.md)。相关输入与证明可按[复现指南](verification/global.zh-CN.md)检查。持续集成只自动核对输入、程序和算术推论。

**相关工作，2027 年 1 月 2 日核对。** Xidan Song 于 2026 年 12 月 29 日发布的 [568/477 上界预印本](https://hexagonmath.org/2612.11292v1)及[归档](https://doi.org/10.5281/zenodo.25752803)。其摘要也报告了 $\Theta(2,10,10)$ 和 $\Theta(3,7,11)$ 的排除，给出的渐近系数 $568/477$ 略小于本项目的 $1604/1347$。这里仅比较系数。本项目不以 Song 的结论为证明前提，未复核其计算，不主张优先权或最优性。[MathWorld 综述](https://mathworld.wolfram.com/ConwayThrackleConjecture.html)也收录了这项工作。

**范围限制。** 十边面与十四边面共用两条连续边涉及 $\Theta(2,8,12)$，有别于已处理的两个十二边面。本版没有将前一种共路计数置零，也不主张一般情形有 $63/53$ 的上界。

## v0.9 · 一张 21 点三路图，两条路线

[Θ(2,10,10)](proofs/theta21.zh-CN.md) 在标准路线中只需 19 点二分结论中的 [T03](certificates/CASES19.md)。Θ(2,8,10) 使用 [Ivan Filković，arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1) 定理 1.1(b) 及引理 4.2、4.3 中三路图的倍增归约和 W22，得到圈长 10 和 12。此路线只核对适用参数，引用外部结论。

[独立路线](verification/README.zh-CN.md)先要求 T03 的四边直接公式有通过回放的证明，再验证 [16 份目标输入](certificates/THETA21.md)。直接验证失败时不会改用文献结论。两条路线都依赖书面几何论证、Python 程序、编译和回放环境。历史 16 份回执对应第一条路线。

## v0.8 的两项直接证明

[两种奇长三路图](proofs/thetas20.zh-CN.md)用到本仓库中的球面奇偶性和四边论证。[29 个输入](certificates/THETAS20.md)不依赖低阶上界或 W22。外部编译和求解工具见[复现指南](verification/order20.zh-CN.md)。排除每张图均要求该图全部最终区间的 LRAT 证明通过回放。

## 分类与前序结论

[固定点数的分类](proofs/twenty.zh-CN.md)用到度数计数、极大链、二分性和[旋转奇偶论证](proofs/README.zh-CN.md)。生成 19 项清单无需低阶计算结论。把至多 20 点的假想反例归入本层时才用到 [19 点二分结论](proofs/thetas.zh-CN.md)，并用 [22 点上界](proofs/bound22.zh-CN.md)限制原图边数。

**六项条件排除**引用 Ivan Filković 的 [arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1) 定理 1.1(b) 和引理 4.2、4.3。[逐项表](certificates/CASES20.md)给出两个目标圈长。程序复核数值条件，未回放外部证明库。这六项与两项直接排除互不重叠。

[首页](README.zh-CN.md) · [English](REFERENCES.md) · [19 点论证](proofs/nineteen.zh-CN.md) · [18 点论证](proofs/eighteen.zh-CN.md) · [17 点论证](proofs/README.zh-CN.md)

## v0.6 的一般边数上界

[证明](proofs/bound22.zh-CN.md)使用一般图的 H18 及 [D05](proofs/dumbbells.zh-CN.md)、[T06](proofs/thetas.zh-CN.md) 的排除。删去最长链后可能得到非二分图，故需要一般图的 18 点结论。四圈排除见 [17 点证明](proofs/README.zh-CN.md)的奇偶性论证。

- `--original22` 沿用 Filković 的 H16 及 [18 点第 4 节](proofs/eighteen.zh-CN.md)的三次 W22 倍增归约。W22 限制两个偶圈的长度之和。本文的 22 点上界限制一般图的顶点数。
- `--independent22` 用 188 项低阶计算及 3 项额外的 18 点计算替代上述有限结果。图形归约、次序与交号子句的几何必要性、分类覆盖仍须审阅。详见[输入对应表](certificates/BOUND22.md)。

## v0.5 的完整二分分类

[四个三路图](proofs/thetas.zh-CN.md)的本地计算只需另核 [L17](certificates/L17.json) 中的两个短图。原合并论证需至多 18 点结论及以下 W22 的八项归约。另一条 `--independent19` 路线尝试直接求解所需的低阶二分子集和八项原图，尚待整套实测。

## v0.4 的四个哑铃图

[本版论证](proofs/dumbbells.zh-CN.md)逐项核对缩短后的图。17 点只需[四份直接证明](certificates/DUMBBELLS19.md)，其余缩短均产生四圈。D01、D02、D03、D05 不依赖至多 17 点的完整结论或 W22。v0.4 合计覆盖 12 项时，其中八项仍使用 W22。

## 早期结果与工具

- Ivan Filković，[康威缠绕图猜想的 5n/4 上界](https://arxiv.org/abs/2612.01414)，arXiv:2612.01414，2026 年。定理 1.1 是至多 16 点的外部前提，包含五个算例所需的 15 点情形。画法约定和奇偶性另见定义 2.1 与引理 3.3。[作者的实现](https://github.com/trivial-si/ctc/tree/80fed7267f0df626ac98b610164c63117e195310) 可用于比较图的标号。
- Ivan Filković，[arXiv:2612.39642v1](https://arxiv.org/abs/2612.39642v1)，2026 年。W22 使用定理 1.1(b) 和引理 4.2、4.3。[19 点论证第 4 节](proofs/nineteen.zh-CN.md)说明八项如何归约，[逐案表](certificates/CASES19.md)列出圈长。[18 点论证第 4 节](proofs/eighteen.zh-CN.md)给出原有三项的参数。单独列出 16 项候选无需接受 W22 的排除结论。
- Grace Misereh 与 Yuri Nikolayevsky，[含标准星形圈的缠绕图](https://dmtcs.episciences.org/articles/4534/download#page=4)，第 2.1 节引理 1。这里仅引用三边路缩短的背景，[数学论证第 3 节](proofs/README.zh-CN.md) 直接说明本版用到的特例。
- 原证明使用 [CaDiCaL](https://github.com/arminbiere/cadical) 输出文本 LRAT。检查器使用 [Lean 4](https://github.com/leanprover/lean4) 标准库。本版未打包求解器二进制和外部源码树。

以上两项外部计算结论用于解释原研究。运行 `reproduce.py --through 18` 时，程序为这些情况直接生成公式和证明，不读取他人的证书。本项目不主张优先权。
