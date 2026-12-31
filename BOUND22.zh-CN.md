# 康威缠绕图猜想 · 至多 22 点的边数上界

[English](BOUND22.md) · **简体中文**　|　[完整证明](proofs/bound22.zh-CN.md) · [复现指南](verification/bound22.zh-CN.md) · [依赖清单](certificates/BOUND22.md) · [核验记录](RESULTS.zh-CN.md)

[v0.7](README.zh-CN.md) · **TianSha**　·　**v0.6**　·　[源码可用 · MITNC-1.0](LICENSE)

**定理**　若一个有限简单图有平面缠绕画法，且顶点数 $n$ 不超过 22，则边数 $m$ 至多比顶点数多一条。

$$
n\le 22\quad\Longrightarrow\quad m\le n+1.
$$

在缠绕画法中，相邻边只在公共端点相遇，独立边正好横穿一次。这个上界对非二分图和不连通图也适用。康威猜想要求 $m\le n$，本版仍允许 $m=n+1$。一般猜想仍未解决。

## 为什么只需看两种形状

如果边数至少多两条，可以取一个无叶的连通核心，把内部只经过二度点的路径逐条计数。删去最长的一条链后，余图仍多一条边。依据[至多 18 点的一般图结论](proofs/eighteen.zh-CN.md)，余图至少有 20 条边。核心至多有 24 条边，分成至多六条链，因此只能是六条链各长四。四个分支点之间只有以下两种连法。

| 22 个顶点，24 条边 | 删除虚线链和三个内点后，19 个顶点，20 条边 |
|:---:|:---:|
| ![完全图的六条边各换成一条四边路](diagrams/22/k4.svg) | ![删去 AB 链得到三路图 T06](diagrams/22/k4-t06.svg) |
| **第一型 · 完全图细分** | 删去 AB，留下 [T06 · Θ(4,8,8)](proofs/thetas.zh-CN.md) |
| ![两对平行边和两条匹配边全部细分](diagrams/22/double.svg) | ![删去 BD 链得到哑铃图 D05](diagrams/22/double-d05.svg) |
| **第二型 · 双平行对** | 删去 BD，留下 [D05 · D(8,8,4)](proofs/dumbbells.zh-CN.md) |

图中只表示连接关系。两次删链都保留端点。任何缠绕画法限制到子图仍然有效，而 T06、D05 已分别被排除。[逐步证明](proofs/bound22.zh-CN.md)附大图，[顶点对应表](certificates/BOUND22.md)可逐边核对。

## 从源码复现

下载这一版源码并解压到独立可写目录。无需旧版、私人文件或原始证明分卷。工具链需要另行安装，装好后可以离线运行。所有命令都从含 `reproduce.py` 的目录开始。

**先看分类和输入。** 使用 64 位 Python 3.12，仅需标准库。第一条命令复原两种构型、两个子图和四张图示。第二条重建并审计全部 296 个公式输入。两条均不求解。

~~~sh
python -B reproduce.py --classify22
python -B reproduce.py --audit22
~~~

**独立重算全部计算前提。** 另需 [Lean 4.36.0 与 Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) 及 [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical)。以下命令编译检查器、重建公式、求解并逐份检查文本 LRAT 证明。

~~~sh
python -B reproduce.py --independent22 --cache proof-cache
~~~

| 验证层次 | 输入数 | 作用 |
|---|---:|---|
| 至多 16 点、17 点、18 点 | 188 + 49 + 54 | 取得一般图的 18 点结论 |
| D05 | 1 | 另用的两个短图已包括在 49 项中 |
| T06 | 4 | 共同覆盖 978 个必要状态 |
| **合计** | **296** | 全部须有检查器接受的证明 |

[复现指南](verification/bound22.zh-CN.md)还提供沿用 H16、W22 文献前提的 105 项重算路线、缓存复查、配置与故障处理。旧版的 `--independent19` 只覆盖二分图，无法单独支撑本页的一般图上界。

**证据范围**　源码验收与历史证明记录分列在[核验记录](RESULTS.zh-CN.md)。输入审计不证明公式不可满足。尚无整套 296 份证明从头重算并全部通过的实测记录。[Lean](lean/README.md)核对离散推论和检查器核心，图形归约和公式的几何必要性需要结合文稿审阅。

## 早期版本与引用

[17 点](proofs/README.zh-CN.md) · [18 点](proofs/eighteen.zh-CN.md) · [19 点二分图与 16 种构型](BIPARTITE19.zh-CN.md) · [离线图册](diagrams/19/index.html) · [文献及依赖](REFERENCES.zh-CN.md) · [引用信息](CITATION.cff)
