# From a drawing to the two bounds · 从画法到两条边数界

[Proof](../proofs/global.md) · [中文证明](../proofs/global.zh-CN.md) · [Run](../verification/global.md) · [复现指南](../verification/global.zh-CN.md)

Each line below identifies what must be checked. The rows of a census count appearances, so a walk visiting a vertex twice can contribute twice. The supplied integer table does not encode a drawing.

下表列出各处应当核对的依据。面边界按出现次数计，同一个点在闭走上出现两次可以计两次。整数表中的一行不能代表一张真实画法。

| Object / 对象 | Dependency / 依据 | What to check / 核对内容 |
|---|---|---|
| Face model / 面模型 | [Filković v1](https://arxiv.org/pdf/2612.39642v1), Lemma 2.2, §4 | Polygonal reduction, Euler relation, minimum face lengths and excursions / 折线一般位置、欧拉关系、面长与首次返回 |
| H18 | [17](../proofs/README.md), [18](../proofs/eighteen.md) | The historical route uses H16 and three W22 reductions / 原论证采用 H16 与三项 W22 归约 |
| B19 | [16 cases](CASES19.md), [dumbbells](DUMBBELLS19.md), [thetas](THETAS19.md) | 8 via W22, 4 dumbbells and 4 thetas / 八项借助 W22，另有四个哑铃图和四个三路图 |
| 20-T06 | [Θ(3,7,11)](THETAS20.md) | Exclude three shared edges of faces of lengths 14 and 10 / 排除十四边面与十边面共路长三 |
| 20-T07 | [Θ(3,9,9)](THETAS20.md) | Exclude three shared edges of two 12-faces / 排除两个十二边面共路长三 |
| 21 vertices / 点 | [Θ(2,10,10)](THETA21.md) | 16 leaves, using the 19-vertex T03 in the standard route. This sets $x=0$ / 标准路线 16 片，引用十九点 T03，令 $x=0$ |
| Local conditions / 逐面条件 | [§2](../proofs/global.md), [`Good`](../lean/MathProof/Thrackle/Suppressed.lean) | Segment caps, two lower bounds on gaps and the 16-face correction / 段长上限、两组间距下界及十六边面修正 |
| Global data / 全局计数 | [§§3–5](../proofs/global.zh-CN.md), [`Census`](../lean/MathProof/Thrackle/Suppressed.lean) | Euler, three sums, side counts, dual bound, switches and corners / 欧拉关系、三项求和、两侧计数、对偶界、切换与角数 |
| Components / 分量 | [§6](../proofs/global.md), [`Assembly`](../lean/MathProof/Thrackle/Global.lean) | Nonnegative vertex counts, core correction, leaf restoration and addition / 点数非负、核心校正、添叶和合并 |

## How the proof supplies `Census` · 计数前提从何而来

Each item names fields in [`Suppressed.lean`](../lean/MathProof/Thrackle/Suppressed.lean). Section numbers refer to the [proof](../proofs/global.md). The finite table alone cannot provide this data.

下列字段均来自 [`Suppressed.lean`](../lean/MathProof/Thrackle/Suppressed.lean)，章节号对应[中文证明](../proofs/global.zh-CN.md)。单靠有限表格不能得到这些前提。

| Fields / 字段 | Argument | 论证 |
|---|---|---|
| `euler`, `ok` | §2 and §5 give Euler's relation, segment caps, gap costs and the 16-face correction. | 第 2、5 节给出欧拉关系、段长上限、间距和十六边面修正。 |
| `edges`, `degree` | §3 counts original sides of 12-faces and degrees after suppression, equation (2). | 第 3 节式 (2) 分别统计十二边面的原边和压缩后的度数。 |
| `lengths`, `changes` | §§3–4 count consecutive sides and switches at a vertex. | 第 3、4 节统计相邻两边形成的角及顶点处的切换。 |
| `trim`, `local12` | §4 deletes low-degree vertices of the simple dual subgraph and bounds each 12-face's contribution. | 第 4 节在简单对偶子图中删去低度点，估计每张十二边面的贡献。 |
| `weight`, `mass`, `oct` | §5 sums $W,N$ by short-face length and proves $\sum R\ge0$ octagon by octagon. | 第 5 节按短面长度统计 $W,N$，逐个八边面证明返还量之和非负。 |

The final step uses $x=0$ for the main bound and $u=0$ for the special bound. Section 6 explains `Assembly` for both. 主界使用 $x=0$，特例使用 $u=0$。第 6 节解释如何分别提供 `Assembly`。

## How to read a row · 如何阅读一行

Take a 14-face with three segments of length two facing decagons and no sides facing 12-faces. In the exported CSV look for a row beginning `14,-,-,2+2+2,0,`. Then $g=8$, $s=3$, $p=q=0$, $W=8$, $N=192$, $R=0$. The first margin is $771\cdot8-49\cdot192+1080\cdot3=0$. The second is $24\cdot8-192=0$. This shows equality in a relaxed arithmetic test only.

考虑十四边面，对十边面有三段各长二，没有边面对十二边面。可在全表中搜索 `14,-,-,2+2+2,0,`。代入得到 $g=8$，$s=3$，$p=q=0$，$W=8$，$N=192$，$R=0$。两个余量均为零，只说明这组放宽的算术条件可以取等。

| $d$ | Rows / 行数 | Min. main / 主式最小余量 | Min. no 12 / 特例最小余量 | Main equalities / 主式取等行 |
|---:|---:|---:|---:|---:|
|14|86|0|0|2|
|16|546|0|30|2|
|18|1,481|4,260|225|0|
|20|3,207|3,860|200|0|
|22|5,887|8,460|360|0|
|24|10,468|16,800|660|0|
|26|18,236|23,040|870|0|

[Summary CSV](long-faces.csv) · [Octagon partitions / 八的分拆](octagons.csv) · [Full-table hash / 全表摘要](rows.sha256)

Rebuild all 39,911 rows locally. Use a new output path. 在仓库根目录执行下列命令，目标目录须不存在。

~~~sh
python -B -S reproduce.py --audit-global --out runs/global
~~~
