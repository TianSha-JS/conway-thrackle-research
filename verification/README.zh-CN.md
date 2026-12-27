# v0.2 复现指南

[首页](../README.zh-CN.md) · [English](README.md) · [核验记录](../RESULTS.zh-CN.md) · [数学论证](../proofs/eighteen.zh-CN.md) · [54 项清单](../certificates/CASES18.md)

从完整仓库根目录运行下列命令。请解压到可写目录，保留两个算例的 14 个原始分卷。独立重算不需要作者的私有目录、账号、历史证明或其他版本的仓库。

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

如果摘要不匹配，应先从干净的副本核对分卷、JSON 和换行。若求解器返回 10、未生成证明或检查器拒绝，请保存出错算例、版本、命令和输出，用新的 `--out` 单独诊断。失败没有排除该算例，逻辑模型也不能直接当成几何反例。参见[核验边界](../lean/README.md)和[时间及配置](../README.zh-CN.md)。
