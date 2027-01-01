# v0.8 · 从源码复现两种 20 点三路图的直接排除

[首页](../README.zh-CN.md) · [English](order20.md) · [数学证明](../proofs/thetas20.zh-CN.md) · [29 个分片](../certificates/THETAS20.md) · [分类及图册](census20.zh-CN.md) · [核验记录](../RESULTS20.zh-CN.md)

下载完整源码 ZIP 即可获得本项目所需的数据和程序。另需安装通用工具。复现过程中不会下载作者的证明，不用 Git 历史、早期版本或研究目录。

| 要做的事 | 命令选项 | 额外工具 |
|---|---|---|
| 重建 19 项分类和离线图册 | `--classify20` | Python |
| 重建两份基础公式、覆盖及 29 个最终输入 | `--audit20` | Python |
| 从头求解并回放两图的 29 份证明 | `--thetas20` | Python、Lean、Lake、CaDiCaL |
| 仅重新检查自己保存的全部证明 | `--thetas20 --cache DIR --cache-only` | Python、Lean、Lake 以及已有缓存 |

## 1. 工具与工作目录

1. 在独立、可写、空间充足的目录解压，保留全部层级。在含 `reproduce.py` 的根目录打开终端。Windows 建议较短路径。以下命令中的 `python` 可按系统替换为 `python3`。
2. 使用 64 位 Python 3.12 和标准库。`-B` 避免写入字节码，`-S` 跳过站点初始化。请启用断言，勿用 `-O`、`-OO` 或 `PYTHONOPTIMIZE`。不带参数的兼容入口仍选择 19 点分类。
3. 要回放证明，请安装 [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0)、Lake 及原生编译工具。使用 elan 时按 [lean-toolchain](../lean/lean-toolchain) 预装版本。首次获取工具链可能需要联网。
4. 要生成新证明，请安装支持 `--lrat --no-binary` 的 [CaDiCaL](https://github.com/arminbiere/cadical)，历史版本为 2.1.2。程序依次查找显式的 `--solver PATH`、PATH 及 Lean 工具链中的可执行文件。工具齐备后可以断网运行。

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

末行只检查 PATH 中的求解器。若使用单独安装的程序，可在求解命令末尾添加 `--solver "完整路径"`。

## 2. 先核对输入

~~~sh
python -B -S reproduce.py --audit20
~~~

程序先比对 [16 份 JSON 的摘要](../SHA256SUMS)，从图重建 27 位状态，独立检查两图各 978 个状态的唯一归属，再逐图重建基础公式，按片写入临时 DIMACS，检查实际基础子句、所有代表的选择量赋值和最终摘要。中间应出现以下内容。

~~~text
ORBIT COVER PASS  20-T06  978 states  489 orbits  12 parents  18 leaves
ORBIT COVER PASS  20-T07  978 states  251 orbits  8 parents  11 leaves
~~~

完整输入审计的末行为 `AUDIT 20 PASS  29 inputs  no solving or proof replay`。它不证明公式不可满足。若只想试选定范围，可执行下列任一条。两图的状态覆盖仍会检查，只有所选范围会生成实际公式。

~~~sh
python -B -S reproduce.py --audit20 --only 20-T07
python -B -S reproduce.py --audit20 --only 20-T06-g04_c27
~~~

## 3. 完整复现

从全新解压、无缓存的目录开始。无需先运行第 2 节。下列命令自动执行 `lake build MathProof replay` 和 `lake env lean Check.lean`，核对输入，按 18 加 11 的顺序逐片求解和回放。

~~~sh
python -B -S reproduce.py --thetas20
~~~

每片使用[记录](../certificates/thetas20.json)中的种子生成文本 LRAT。程序不沿用历史搜索的冲突次数限制。求解器返回 20 且产生证明文件后，才交给独立的编译检查器。检查器要逐字节确认规范 DIMACS 并报告唯一的 `LRAT ACCEPTED`。回放前后均核对公式摘要。只有通过回放的证明才写入压缩缓存。

**完整成功条件**为程序退出码 0，且最后一行以下列文字开头。

~~~text
THETAS 20 PASS  20-T06 + 20-T07  29/29 proofs
~~~

随后是本次实际回放的动作总数。新证明的动作数、文件大小和摘要允许与历史值不同。输入摘要必须一致。历史记录中的 118,558,852 个动作不充当通过条件。读者还应审阅[从真实画法到某片必有解的推导](../proofs/thetas20.zh-CN.md)。

## 4. 按图、按片和断点续做

~~~sh
python -B -S reproduce.py --thetas20 --only 20-T06
python -B -S reproduce.py --thetas20 --only 20-T07
python -B -S reproduce.py --thetas20 --only 20-T06-g10_a
~~~

前两条分别核对 18、11 片，最后一条仅核对一片。末行分别以 `GRAPH 20 PASS` 或 `SHARD 20 PASS` 开始。有效编号见[最终分片表](../certificates/THETAS20.md)。被替换的父组不能作为分片。图册的命令下拉框采用同一套编号。

默认目录是仓库根部的 `proof-cache/`。也可指定同一外部目录，缓存按图名和完整输入 SHA-256 命名。以下先做一张图，再补齐并统一核验，最后只回放缓存。

~~~sh
python -B -S reproduce.py --thetas20 --only 20-T07 --cache runs/cache20
python -B -S reproduce.py --thetas20 --cache runs/cache20
python -B -S reproduce.py --thetas20 --cache runs/cache20 --cache-only
~~~

`--cache-only` 要求指定已有目录，缺一份即失败，不可同时指定求解器。若使用默认缓存，最后一步改为 `--cache proof-cache --cache-only`。每次都会重建输入并重新回放命中的缓存。混用来源不明的缓存有风险，请只用自己生成的证明。v0.8 的两图入口不接受 `--archive`。

## 5. 资源和异常

- 这 29 份历史证明压缩后合计 19,473,233,060 字节。单片 `20-T06-g04_c27` 压缩后约 2.33 GB。回放计时合计 3,325,836 毫秒，约 55.4 分钟。历史计时不含求解和压缩，不能用作完整重算预估。准备数十 GB 可用空间，同时容纳缓存、当前片未压缩证明、公式、日志和构建文件。缓存压缩级别及新证明大小可能不同。
- 程序按片串行处理，使用 CPU。完整求解的峰值内存、墙钟时间和最低硬件配置尚未测定。可先做一片评估环境。仅核对输入的观测见[记录](../RESULTS20.zh-CN.md)。
- 临时目录 `.check20-*/` 通常在退出时清理。请另存终端输出。暂停可在两片之间中止，或在根目录放置 `STOP` 文件，程序在下次检查时停止。该文件不会立即终止已启动的求解器或回放器。继续前移开 `STOP`，沿用同一缓存重跑。没有已验缓存的片从头开始。
- 缓存损坏时保留异常文件，移至缓存目录之外，再用普通求解命令补做。摘要不匹配时检查版本混用、文件换行或不完整解压。求解超时、内存不足、无证明、检查失败或只完成部分分片都不能报告完整通过。即使求解给出满足赋值，也不能仅据此断定存在画法。

## 6. 分类与代码回归

~~~sh
python -B -S reproduce.py --classify20 --lean
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

这三条分别编译离散定理、核对索引、运行回归测试。测试使用模拟调用检查求解及缓存流程。详见[独立导出及逐字节比较](census20.zh-CN.md)、[19 点与更早版本](order19.zh-CN.md)、[22 点上界](bound22.zh-CN.md)。
