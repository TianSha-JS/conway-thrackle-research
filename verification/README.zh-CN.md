# 复现指南 · v0.1

[首页](../README.zh-CN.md) · [English](README.md) · [逐案表](../certificates/CASES.md) · [Lean 说明](../lean/README.md)

以下命令面向独立副本，均从仓库根目录运行。使用 **Python 3.12**，开启断言，标准库即可。可用 `python -B -m verification --help` 查看选项。请保留四个证明分卷及其原始字节。语义审计依赖断言，程序会拒绝 `-O` 和 `-OO` 模式。

## 1. 核对候选清单和随附数据

~~~sh
python -B -m verification
python -B -m unittest discover -v
~~~

第一条应输出 `CENSUS PASS`、`RECEIPTS PASS` 和 `FILES PASS`。它比较两种 Python 枚举，沿边恢复实际链和旋转，读取 Lean 源码中的表，核对两份 JSON、四个分卷及其合并后的 gzip 摘要。读取 Lean 表只做文本比对。[Lean 说明](../lean/README.md) 另列内核检查方法。

## 2. 从图重新生成公式，审查每条子句

~~~sh
python -B -m verification generate --case d_6_6_6 --out runs/formulas
python -B -m verification audit --case d_3_6_9
python -B -m verification audit --all
~~~

`generate` 构造输入并与 [L17](../certificates/L17.json) 的 SHA-256 对照。第一条保留 `runs/formulas/d_6_6_6/input.cnf` 及变量表。`audit` 还会对照几何条件检查实际子句。第二条包含缩短步骤和 H15 条件。第三条依次处理全部 49 项，末尾应出现 `AUDIT PASS  49 cases`。这一步不用求解器，也没有回放 LRAT。

## 3. 回放随附的 17 点完整证明

准备[指定版本的 Lean 工具链](../lean/lean-toolchain)和 Lake。首次构建可能需要下载 Lean。本项目无 Mathlib 依赖。第一条只核对证明文件，第二条会重建公式、进行语义审计，再调用 Lean 检查器。

~~~sh
python -B -m verification unpack
python -B -m verification replay
~~~

默认算例是 `d_6_6_6`。程序按序拼接四个分卷，解压后核对 224,587,993 字节的 SHA-256 和行数。检查器读入 350,433 条子句并重新序列化，随后接受 967,806 个动作。检查输出中的 `LRAT ACCEPTED` 和末尾的 `REPLAY PASS`。如已有编译好的程序，可加 `--checker PATH_TO_REPLAY`，并确保能找到相应的 Lean 运行库。

## 4. 用历史证明回放整个 17 点层

这条路线需要另外取得缺少的证明流。仓库随附 49 份中的一份，没有设置下载账号或私有链接。可将原件平铺到 `archive/`，文件名为 `算例编号.lrat` 或 `算例编号.lrat.gz`，例如 `archive/w_6_12.lrat`。程序也能读原档案布局。以指定档案目录为根，常规项用 `<source>/proof.lrat.gz`，两个早期算例用 `<source>.lrat`。`source` 见 [L17.json](../certificates/L17.json)。

~~~sh
python -B -m verification replay --all --archive archive
~~~

程序在开始前检查所请求的证明是否都在，缺失时直接报告并停止。若档案也有随附算例，优先使用档案版本。未压缩证明的摘要、字节数和动作数都要和原清单吻合。完整通过应报告 **49 份证明、129,914,097 个已检查动作**。原档案只读。请使用可信的本地检查器。

## 5. 没有原档案时从头求解

使用能输出文本 LRAT 的 [CaDiCaL](https://github.com/arminbiere/cadical)。原工具链为 2.1.2 版。把 `cadical` 放入程序搜索路径，或指定 `--solver PATH_TO_CADICAL`。最终检查需要 Lean 和 Lake。

~~~sh
python -B -m verification solve --case d_6_6_6 --out runs/fresh
python -B -m verification solve --all
~~~

这两条分别适用于单案和整层。程序先生成输入、核对摘要、审计语义，再用 `--lrat --no-binary` 参数启动求解器。求解器返回 20 后才进入独立的 Lean 回放。只有检查器接受的证明才算通过。新证明的字节和动作数可能因求解器版本、设置而不同，输入公式的摘要必须始终相同。这条路线无需另外 48 份原证明。

## 资源和失败处理

- 多项任务一律顺序运行。默认在当前目录为每项新建临时工作目录，退出时清理。指定 `--out runs/名称` 可保留日志、公式和未压缩证明。已有同名算例目录时拒绝覆盖。
- 原证明全部展开约 43.9 GB。从头求解可能耗用较多 CPU 时间和磁盘空间，宜先跑一项。`--case` 后可列出多个编号。程序不自动跳过算例。
- 非零退出码、断言失败、程序缺失、摘要不符、超时均表示本次没有验证完指定范围。在根目录放置 `STOP` 可要求程序在下一个 Python 检查点停止，已启动的外部进程不会因此被强制结束。
- 报告结果时请注明算例、命令、版本和最后通过的步骤。新证明能通过检查与复刻原件的每一个字节是两件事。详见[证据边界](../RESULTS.zh-CN.md)。
