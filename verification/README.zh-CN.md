# v0.4 复现指南

[首页](../README.zh-CN.md) · [English](README.md) · [核验记录](../RESULTS.zh-CN.md) · [四项论证](../proofs/dumbbells.zh-CN.md) · [八份证明](../certificates/DUMBBELLS19.md)

## 完整核验 D01、D02、D03、D05

1. 将整个仓库解压到可写目录。进入包含 `reproduce.py` 的根目录。保留 `certificates/` 内全部 120 个分卷以及 [SHA256SUMS](../SHA256SUMS)。本路线用其中 110 卷，另十卷是旧版 W(6,13) 示例，完整性检查也会读取。
2. 安装 64 位 Python 3.12 与 [Lean 4.36.0（含 Lake）](https://github.com/leanprover/lean4/releases/tag/v4.36.0)。用 elan 时先运行 `elan toolchain install leanprover/lean4:v4.36.0`。工具链装好后可断网，程序不下载证明或依赖包。不要使用 `-O`、`-OO` 或 `PYTHONOPTIMIZE`。若命令为 `python3`，替换下文的 `python`。
3. 检查版本并启动完整回放。若使用 WSL，全程在同一个 Linux 环境里运行。

~~~sh
python --version
cd lean
lake env lean --version
cd ..
python -B reproduce.py --dumbbells19
~~~

入口会从源码编译检查器，运行 [Check.lean](../lean/Check.lean)，重建 16 项分类及所有剪接位置，检查十份 JSON 和九条压缩证明流。接下来依次验证四个 17 点前提和四个 19 点目标的公式、证明摘要和 LRAT 推导。程序一次只展开一份证明，默认在算例结束后清理临时文件。

| 检查点 | 读法 |
|---|---|
| `DEPENDENCIES PASS  56 windows  16 C4  40 direct order-17 targets` | 每个剪接位置都有对应的短图 |
| `SUPPORT PASS  4 proofs  8814117 checked actions` | 四份直接前提均已通过 |
| 每个目标各有 `SPLICE PASS` 和 `ORBIT PASS` | 已核对剪接子句及对称代表 |
| 八次 `LRAT ACCEPTED` | 检查器逐份接受了证明 |

仅在进程正常退出、退出码为零并看到下列末行后，才算整套计算核验通过。

~~~text
DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879 checked actions
~~~

**需另行阅读的推理。** [数学论证](../proofs/dumbbells.zh-CN.md)解释四圈矛盾、真实画法为何给出满足赋值以及如何利用对称性。核验命令不需要 W22、至多 17 点总界、18 点结果、作者机器的目录或外部证书。关于程序和数学推理的分工，见 [Lean 说明](../lean/README.md)。

### 用时、磁盘及故障定位

[核验记录](../RESULTS.zh-CN.md)给出整套回放的实测时间。仓库约 2.92 GB，八份证明全部展开合计约 7.02 GB。默认逐项处理，在工具链之外建议预留 10 GB 空间，内存建议 8 至 16 GB。若要保留每道题的中间文件，建议预留 20 GB 以上。均为估计，未测最低要求。

| 目的 | 在根目录运行 | 通过时的输出 |
|---|---|---|
| 检查下载与清单 | `python -B -m verification` | `INDEX PASS` |
| 只展开并核对证明摘要和动作数 | `python -B -m verification unpack --dumbbells19` | `UNPACK PASS  8 cases` |
| 只重建公式并审计实际子句 | `python -B -m verification audit --dumbbells19` | `AUDIT PASS  8 cases` |
| 仅排查 D03 | `python -B -m verification replay --case d_6_10_4` | `REPLAY PASS  1 proof` |
| 保留八份输入、证明和回放输出 | `python -B -m verification replay --dumbbells19 --out runs/inspect` | `DUMBBELLS 19 PASS` |

前三项只需 Python，不回放推导。单独运行 `--case` 不会自动核验短图。使用 `--out` 时，各算例子目录必须尚不存在。顶层 `reproduce.py --dumbbells19` 无需附加 `--out`、`--lean`、`--cache` 或 `--solver`，也不接受这些参数。

摘要错、缺卷或遇到 `published output differs` 时，保留失败信息，检查是否完整解压、是否存在换行转换或本地修改。不要改动摘要来绕过报错。若提示找不到 Lake，请先在 `lean/` 中确认工具链版本。若中途结束且无最终成功行，本次验证未完成。重新运行主命令会从头检查八份证明。

### 可选的独立求解

若要自行生成新的证明，另装支持文本 LRAT 的 CaDiCaL 2.1.2，安装方法见下文第 2 节。从空缓存开始运行

~~~sh
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
~~~

此命令重建相同的八个输入，求解并回放新证明。它仍检查仓库文件的完整性。成功时同样会显示 `DUMBBELLS 19 PASS`，新推导的动作数可能不同。历史上仅四个 19 点目标的求解就耗时约 3 小时 45 分钟，尚需加上四个前提的求解、审计及回放。以下 `--cross19` 只处理 W22 中的两个旧交叉算例。

## 从零复现 19 点二分核心分类

下载完整仓库，解压后进入包含 `reproduce.py` 的目录。准备 Python 3.12，保留断言，不使用 `-O` 或 `-OO`。若系统命令是 `python3`，下文相应替换。不需要安装任何 Python 包。第一条命令只读，第二条另存一份完整输出，二选一即可。

~~~sh
python -B reproduce.py --classify19
python -B -S reproduce.py --classify19 --out runs/census19
~~~

`-S` 跳过 Python 的 site 初始化，便于验证只用标准库。默认无参数也运行第一条。程序从整数长度生成候选，不把仓库中的答案作为枚举输入。它将结果与随附的图、表、JSON 和 Lean 清单对照。看到以下末行且退出码为零，分类即完成。

~~~text
CLASSIFICATION 19 PASS  64 candidates  16 bipartite  W=3 D=6 Theta=7
~~~

导出目录必须尚不存在，程序不会覆盖旧结果。新目录里有以下 21 个文件。

| 相对路径 | 用途 |
|---|---|
| `certificates/L19b.json` | 逐图检查边、分支点次序、二分组、圈长和 W22 目标 |
| `certificates/windows19.json` | 四个哑铃图的 56 个剪接位置及对应短图 |
| `certificates/CASES19.md` | 查阅 16 项的参数、编号和证据，并跳转至单图 |
| `diagrams/19/index.html` | 离线筛选图册，点击卡片查看二分组和圈长 |
| `diagrams/19/index.svg` 及 16 张单图 | 总览和带 0 至 18 顶点编号的矢量图 |

遇到 `published output differs` 或校验失败时，先核对文件是否完整、是否改过清单或图。请保留差异，使用解压后的干净副本对照。`--through 19` 不可用。逐层证明的上限仍为 18。

## 分类与旧交叉算例的可选核验

**Lean 参数证明**。按下文第 1 节安装 Lean 4.36.0 和 Lake。在根目录运行

~~~sh
python -B reproduce.py --classify19 --lean
~~~

正常退出并出现 `LEAN CLASSIFICATION 19 PASS` 才代表编译核对成功。单独出现 `CLASSIFICATION 19 PASS` 只说明 Python 核对通过。[几何推导](../proofs/nineteen.zh-CN.md)及 W22 引理仍需人工审阅。

**D06 和 T02 的公式审计**。只用 Python 即可重建两份公式并逐项核对必要条件的编码。期望看到 `AUDIT PASS  2 cases`。这一步不产生证明。

~~~sh
python -B -m verification audit --case d_8_10_2 t_2_6_12
~~~

**D06 和 T02 的独立求解**。按下文第 1、2 节准备 Lean 和 CaDiCaL 2.1.2。缓存可选。空缓存时无需任何私有文件。

~~~sh
python -B reproduce.py --cross19 --cache proof-cache
~~~

成功标记为 `CROSS-CHECK 19 PASS  2 proofs within the W22 subset`。程序会先检查整个仓库，再逐项重建公式、审计、求解并回放证明。新证明的动作数可以和历史数字不同。若仅想用自己持有的原件复核历史记录，请将 `d_8_10_2.lrat.gz` 和 `t_2_6_12.lrat.gz` 放入 `archive/`，另用 `python -B -m verification replay --case d_8_10_2 t_2_6_12 --archive archive`。这两个原件未随附。上述核验全部独立于 16 项分类。

## 分类和旧路线的时间与配置

普通电脑配 Python 即可复现分类。参考机为 64 位 Windows 11、Ryzen 9 9950X3D（16 核 32 线程）、32 GB 内存、NVMe 固态硬盘。分类连同导出实测约 0.1 秒。本版八份哑铃图证明占下载体积的大部分。分类无需独立显卡或大内存。

以下仅涉及长时间求解。按顺序逐项运行，主要用单核。历史用时只作规划参考。

- **v0.3 的 D06 和 T02**。原求解分别约 2 小时 32 分、8 小时 36 分，合计约 11 小时 8 分。v0.3 另从原件回放，两次检查器用时合计约 6 分钟，未计输入审计与解压。
- **至多 18 点**。18 点的 51 项历史求解约 98 小时，回放约 2 小时 36 分。17 点约 20 小时。这两层合计约 5 天。独立逐层路线还需 188 个低阶输入、3 个补充输入、编译和审计。
- **资源建议**。长计算建议使用现代 64 位处理器、至少 16 GB 内存和 SSD。装好工具后先留 30 GB 以上空闲空间。若缓存整个至多 18 点的证明，建议预留 150 GB 以上并监控。这些是建议值，未测最低配置或占用上限。

---

# 至多 18 点复现指南（保留 v0.2 路线）

[首页](../README.zh-CN.md) · [English](README.md) · [核验记录](../RESULTS.zh-CN.md) · [数学论证](../proofs/eighteen.zh-CN.md) · [54 项清单](../certificates/CASES18.md)

从完整仓库根目录运行下列命令。请解压到可写目录，保留本版的 120 个分卷。独立重算不需要作者的私有目录、账号、历史证明或其他版本的仓库。

## 1. 先检查下载和环境

使用 64 位 Python 3.12，标准库即可。如果系统使用 `python3`，请相应替换 `python`。不要使用 `-O`、`-OO` 或 `PYTHONOPTIMIZE`，程序需要断言。

~~~sh
python --version
python -B -m verification
python -B -m unittest discover -v
~~~

`INDEX PASS` 表示两套枚举、边表逆向还原、清单、核验记录、分卷及合并后的压缩流摘要一致。Python 此时只读 Lean 表的文本。测试还会模拟出错的输入、回放失败及缺件。以上步骤不证明公式不可满足。

安装 [Lean 4.36.0（包括 Lake）](https://github.com/leanprover/lean4/releases/tag/v4.36.0)，确保 `lake` 在 PATH 中。使用 [elan](https://github.com/leanprover/elan) 时，可先运行 `elan toolchain install leanprover/lean4:v4.36.0`。项目在 [lean-toolchain](../lean/lean-toolchain) 指定版本，只用 Lean 标准库。首次安装工具可能需要联网。

~~~sh
cd lean
lake env lean --version
cd ..
python -B reproduce.py --sample
~~~

程序编译清单和检查器，运行 [Check.lean](../lean/Check.lean)，重建 W(6,13) 的 562,325 条子句，进行语义审计，合并十个分卷，再核对 674,210,814 字节的证明。末行应包含 `REPLAY PASS  1 proof  2538184 checked actions`。此步不需要求解器。

## 2. 从头求解并逐项检查

使用支持 `--lrat --no-binary` 的 [CaDiCaL 2.1.2](https://github.com/arminbiere/cadical/releases/tag/rel-2.1.2)。如果使用源码，在支持其构建工具的环境中按上游说明运行 `./configure` 和 `make`，将 `build/cadical` 放入 PATH，或用 `--solver` 指明可执行文件的路径。WSL 用户请在同一 Linux 环境中安装和使用全部工具。入口依次检查显式路径、PATH 和 Lean 工具链的 bin 目录。部分工具链自带兼容版本。

先小规模试跑。以下两条共用同一缓存，第二条包含第一条覆盖的所有算例。

~~~sh
python -B reproduce.py --through 10 --cache proof-cache
python -B reproduce.py --through 18 --cache proof-cache
~~~

- 首次试跑应有 `THROUGH 10 PASS  28 proofs`。完整运行只在 **`THROUGH 18 PASS  291 proofs`** 且退出码为零时通过。总动作数可以变化。
- `--through N` 接受 5 至 18，按阶数递增处理。先验证 188 个低阶输入，再处理 17 点 49 项和 18 点 54 项。至多四点没有候选。三项原文献排除也由本地公式重新求解。只做 18 点这一层仍需接受低阶前提。
- 每项先核对公式的子句数和 SHA-256，并重新审计实际的 DIMACS 子句。求解器返回 20 后，检查器还须核对公式的字节往返、接受 LRAT 推导并导出空子句。任何一步失败即停止。求解器单独打印 `UNSAT` 不算通过。
- 省略 `--cache` 可以节省磁盘，完成一项即清除其临时工作目录。已验证的缓存按算例与公式摘要命名，重启后程序仍会重建公式、审计并重新回放。缓存无效会报错，请保留故障文件并将它移出缓存后重试。一次只用一个进程写同一缓存。

### 保留文献前提，重算原研究的本地部分

~~~sh
python -B reproduce.py --original --cache proof-cache
~~~

依次为 17 点的 49 项和 18 点有本地记录的 51 项重新生成并核验证明。无需历史原件。通过时显示 `ORIGINAL COMPUTATIONS PASS  49 + 51 proofs  H16 and W22 remain external`。这条路线仍引用[至多 16 点结论与三项 W22 归约](../REFERENCES.zh-CN.md)。可继续用相同缓存运行 `--through 18`，补算其余部分。

## 3. 分层检查与保留证据

~~~sh
python -B -m verification generate --case w_6_13 --out runs/formulas
python -B -m verification audit --through 18
python -B -m verification audit --case t_3_3_13 d_6_10_3 d_8_10_1
python -B -m verification solve --case w_3_3 --out runs/first
python -B -m verification solve --level 17 --all
python -B -m verification solve --all
~~~

`generate` 仅重建输入并比对摘要。`audit` 还检查语义，全部通过会显示 `AUDIT PASS  291 cases`。`solve` 再求解和回放。底层命令默认直接调用 PATH 中的 `cadical` 和 `lake exe replay`。可用 `--solver PATH` 和 `--checker PATH` 明确指定可执行文件。用 `--out` 时，每个算例必须使用未占用的子目录。新求解时保留 `input.cnf`、`solver.log`、`proof.lrat` 和 `replay.txt`。

`--all` 默认只选 18 点的 54 项。`--level 17 --all` 仅选 17 点的 49 项。`--case` 可以跨阶选取算例。`--historical` 只选 18 点留有本地证明记录的 51 项。不要将任何单层成功当成从头验证了较小阶数。

## 4. 可选的历史原件核对

~~~sh
python -B -m verification unpack --case w_6_13 d_6_6_6
python -B -m verification replay --case w_6_13 d_6_6_6
~~~

以上两份已随仓库提供。`unpack` 核对解压后的摘要和行数。`replay` 还审计公式、回放原证明并比对历史动作数。两份合计应为 **3,505,990** 个动作。

只有要核对其他**历史原件**时，才需要另备文件。将 `算例名.lrat` 或 `算例名.lrat.gz` 放在 `archive/` 下，再运行以下命令。随附的样例可自动补入。

~~~sh
python -B -m verification replay --level 17 --all --archive archive
python -B -m verification replay --historical --archive archive
~~~

三项文献归约没有对应的历史证明流，因此 `replay --all` 在 18 点层会拒绝执行。完整独立计算请回到第 2 节。

## 5. 中断及排错

在仓库根目录放置名为 `STOP` 的文件会让程序在下一次检查时退出。正在运行的外部程序可能先执行完毕。移走该文件后重用原缓存即可。不要将其他版本的检查器或任意来源的可执行文件作为本版检查器。

如果摘要不匹配，应先从干净的副本核对分卷、JSON 和换行。若求解器返回 10、未生成证明或检查器拒绝，请保存出错算例、版本、命令和输出，用新的 `--out` 单独诊断。失败没有排除该算例，逻辑模型也不能直接当成几何反例。参见[核验边界](../lean/README.md)和上文的时间和配置。
