# 复现指南

**v1.0** · [全局边数上界和源码检查](global.zh-CN.md) · [English](global.md)

## v0.9 · 从一份源码复现 Θ(2,10,10) 的排除

[首页](../README.zh-CN.md) · [English](README.md) · [证明](../proofs/theta21.zh-CN.md) · [输入表](../certificates/THETA21.md) · [图册](../diagrams/21/index.html) · [历史记录](../RESULTS.zh-CN.md)

目标是排除这一张三路图。两条路线共用 16 个目标输入。区别在于怎样排除第 09 类需要的 19 点 T03。只想核对数据时，按第 2 节操作即可。要自行完成排除，请阅读书面证明，按第 3 或第 4 节运行至成功。

## 1. 准备环境

- 完整解压当前源码 ZIP，保留隐藏文件和目录层级。在含 `reproduce.py` 的可写根目录打开终端。Windows 建议短路径。无需 Git、旧版分卷、私人文件或下载其他研究数据。
- 使用 64 位 Python 3.12 和标准库。系统命令若为 `python3` 请相应替换。`-B` 避免写入字节码，`-S` 跳过站点初始化。不能使用 `-O`、`-OO` 或设置 `PYTHONOPTIMIZE`。不带参数的旧入口默认进行 19 点分类。
- 求解与回放需 [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0)、Lake 和原生编译工具。使用 elan 时预装 [lean-toolchain](../lean/lean-toolchain) 指定的版本。检查器的源码在 [lean](../lean/README.md) 中。
- 生成证明需要能输出文本 LRAT 的 [CaDiCaL](https://github.com/arminbiere/cadical)，建议使用 2.1.2。驱动程序依次查找 `--solver PATH`、系统 PATH 和 Lean 工具链中的 `cadical`。可在求解命令后附 `--solver "可执行文件的完整路径"`。首次准备工具可能需要网络，装好后可离线运行。

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

末行只检查 PATH。若程序使用工具链附带的求解器或显式路径，可跳过末行。

## 2. 核对输入及图册，无需 Lean 或求解器

~~~sh
python -B -S reproduce.py --audit21
~~~

程序核对 [16 份 JSON 的摘要](../SHA256SUMS)，重建图和 52 个状态，核对 14 个代表及 16 个窗口。当场生成 T03、21 点公共公式和 16 份最终输入，核对完整子句、线号、扩展选择和 SHA-256。预期包含以下输出。

~~~text
ATLAS 21 PASS  SVG + offline HTML + state and proof index
COVER 21 PASS  52 states  14 orbits  16 windows -> T03  10+12=22
PROJECTION PASS  66 + 66 + 57 + 57 extensions  28 literals each
AUDIT 21 PASS  17 inputs  no solving or proof replay
~~~

最后的 17 包含目标分片 16 份和 T03 一份，公共公式和 S09 父项不重复计数。输入审计无法证明不可满足。以下三个命令可各自使用，分别审计支撑、一份子片、在**不存在**的目录导出重建的图册与清单。导出前会与仓库文件逐字节比对。

~~~sh
python -B -S reproduce.py --audit21 --only T03
python -B -S reproduce.py --audit21 --only 21-S09-01
python -B -S -m verification.order21 runs/atlas21
~~~

## 3. 路线 A · 按历史前提复现

接受[倍增引理与 W22](../REFERENCES.zh-CN.md)，通过圈长为 10、12 的共点双圈排除 Θ(2,8,10)。此时不需要重新验证全部 19 点图。

~~~sh
python -B -S reproduce.py --theta21
~~~

程序编译 Lean 定理与检查器，生成及审计目标公式，逐份求解并回放。退出码必须为 0，且末行以 `THETA 21 PASS  16/16 leaves  conditional on doubling and W22` 开头。该命令不回放外部 W22 证明库。

## 4. 路线 B · 直接验证 T03，消除外部有限计算依赖

~~~sh
python -B -S reproduce.py --independent21
~~~

该命令先用四边投影直接求解 T03，无缩短、低阶上界或 W22。T03 回放成功后才进入相同的 16 份目标证明。要求退出码为 0，且末行以 `INDEPENDENT 21 PASS  T03 + 16/16 leaves` 开头。两条路线均需审阅[几何论证](../proofs/theta21.zh-CN.md)。

**直接 T03 是尚未实测通过的计算环节。** 目前已核对其输入，尚无完整求解及回放的成功记录。可以先单独运行以下命令评估环境。若未完成，独立路线保持未验证状态，程序不会自动改用 W22。

~~~sh
python -B -S reproduce.py --independent21 --only T03
~~~

## 5. 单片、缓存与续跑

程序默认将已经回放通过的证明存入 `proof-cache/`。可指定同一个缓存目录，顺序运行以下命令，先检查一片，再按独立路线处理全图，最后只用缓存回放。第三条需先有全部 17 份缓存。

~~~sh
python -B -S reproduce.py --independent21 --only 21-S09-01 --cache proof-cache
python -B -S reproduce.py --independent21 --cache proof-cache
python -B -S reproduce.py --independent21 --cache proof-cache --cache-only
~~~

- `--only` 接受[表中完整 ID](../certificates/THETA21.md)。S09 只有 00、01、11 三片。独立路线单选 S09 的子片会先验证 T03。普通片单选时不需要 T03。求解后的 `PARTIAL 21 PASS` 只表示所选范围通过。请去掉 `--only` 作完整检查。
- 路线 A 可以使用相同缓存，将最后两条的 `--independent21` 改为 `--theta21`。缓存按图名和输入摘要匹配。每次重建输入，缓存命中仍要回放。`--cache-only` 必须指定已有的 `--cache DIR`，缺件即停，不能传入 `--solver`。v0.9 的两个新入口均不使用 `--archive`。
- 每片要求求解器报告 UNSAT（退出码 20）并输出文本 LRAT。回放器逐字节核对 CNF，检查 LRAT 至矛盾。新证明可以与历史记录不同。收到满足赋值、求解中断、内存耗尽、缺文件、摘要错误或回放失败时均不能报告全图通过。局部公式可满足也不能推出图可画。
- 保留终端输出。可在两片之间中断，或在仓库根目录放置 `STOP` 文件。它只在程序下次检查时生效，不能立即中断外部工具。移开 `STOP` 后用相同缓存重跑。失败或损坏的缓存请先保留并移至缓存目录外。未完成的片从头求解，临时目录 `.check21-*/` 正常退出时会清理。

## 6. 资源与证据范围

普通 64 位 CPU 即可运行，程序逐片处理，无需独立显卡。建议从 16–32 GB 内存和至少 60 GB 可用 SSD 空间起步，给未压缩证明、临时公式和缓存留余量。仅为规划建议，未测最低配置，独立路线可能需要更多资源。

16 份历史回放的计时合计约 53.2 分钟，未计求解、构建、解压和压缩。15 份有压缩大小记录的证明合计约 17.79 GB，另有 S04 的未压缩证明。T03 不在这些数字里。不能用历史计时估算整套重算用时。源码验收范围见[记录](../RESULTS.zh-CN.md)。

~~~sh
python -B -S -m verification
python -B -S -m unittest discover -v
cd lean
lake build MathProof replay
lake env lean Check.lean
cd ..
~~~

以上是索引、回归和构建检查。测试用模拟调用验证求解与回放流程。编译检查器本身不会验证任何一份真实证书。

[20 点排除](order20.zh-CN.md) · [20 点分类](census20.zh-CN.md) · [19 点及更早版本](order19.zh-CN.md) · [22 点边数界](bound22.zh-CN.md)
