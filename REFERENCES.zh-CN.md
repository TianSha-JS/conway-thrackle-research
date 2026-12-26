# 17 点验证的文献与依赖

[首页](README.zh-CN.md) · [English](REFERENCES.md) · [数学论证](proofs/README.zh-CN.md)

- Ivan Filković，[康威缠绕图猜想的 5n/4 上界](https://arxiv.org/abs/2612.01414)，arXiv:2612.01414，2026 年。定理 1.1 是至多 16 点的外部前提，包含五个算例所需的 15 点情形。画法约定和奇偶性另见定义 2.1 与引理 3.3。[作者的实现](https://github.com/trivial-si/ctc/tree/80fed7267f0df626ac98b610164c63117e195310) 可用于比较图的标号。
- Grace Misereh 与 Yuri Nikolayevsky，[含标准星形圈的缠绕图](https://dmtcs.episciences.org/articles/4534/download#page=4)，第 2.1 节引理 1。这里仅引用三边路缩短的背景，[数学论证第 3 节](proofs/README.zh-CN.md) 直接说明本版用到的特例。
- 原证明使用 [CaDiCaL](https://github.com/arminbiere/cadical) 输出文本 LRAT。检查器使用 [Lean 4](https://github.com/leanprover/lean4) 标准库。本版未打包求解器二进制和外部源码树。

本页只列 v0.1 需要的来源，不主张每个算例都是首次由本项目排除。
