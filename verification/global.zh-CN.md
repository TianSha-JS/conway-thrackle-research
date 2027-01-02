# 从一份源码复现 v1.0

[English](global.md) · [首页](../README.zh-CN.md) · [数学证明](../proofs/global.zh-CN.md) · [核验记录](../RESULTS.zh-CN.md) · [Lean](../lean/README.md)

解压到可写位置，在含 `reproduce.py` 的目录执行下列命令。无需 Git 历史、旧版本、原始证明分卷或私人目录。使用 64 位 CPython 3.12，不要关闭断言。快速检查只用标准库。所有项目数据均来自本仓库，外部通用工具需另装，准备好后可以离线运行。

## 1. 核对有限表格

~~~sh
python -B -S reproduce.py --audit-global
python -B -S reproduce.py --audit-global --out runs/global
~~~

应正常退出并出现 `GLOBAL AUDIT PASS`。第一条在内存检查，不写出表格。第二条要求目标目录**尚不存在**，导出自包含的图册 HTML、两张摘要表、全表 `rows.csv` 和它的 SHA-256。导出页保留仓库的相对链接。若要跳转到其他文件，请打开[原目录的图册](../diagrams/global/index.html)。

- [long-faces.csv](../certificates/long-faces.csv) 依次给出面长、行数、与主界和无十二圈界对应的逐面最小余量，以及主式取等的行数。余量按右减左计算。
- 全表 `rows.csv` 中 `d` 为面长，`hex,oct,dec` 为三种段长的有序多重集。`+` 分隔各段，`-` 表示空集。`A` 为面对十二边面的原边出现数。`g,p,q,W,N,R` 见[证明第 2–5 节](../proofs/global.zh-CN.md)。末两列为余量。按未压缩、ASCII、LF 换行的原始文件计算摘要，与 [rows.sha256](../certificates/rows.sha256) 对比。
- [octagons.csv](../certificates/octagons.csv) 列出八的全部 22 种整数分拆。把长度为三的段一律视为面对十六边面，得到最小返还量。
- [face_rows.py](../algorithms/face_rows.py) 按段长非降顺序枚举。[global_bound.py](global_bound.py) 逐行检查，比较摘要表、全表哈希与图册字节。[测试](../tests/test_global.py) 另按各段长的重数独立计数。39,911 行只代表放宽的整数条件。面长至少 28 的统一估计见证明第 5 节。

## 2. 检查 Lean 算术证明

安装[指定版本](../lean/lean-toolchain)的 Lean 和 Lake，初次使用可能需要下载。运行

~~~sh
python -B -S reproduce.py --audit-global --lean
~~~

这会在 `lean/` 中额外执行 `lake build MathProof` 和 `lake env lean Check.lean`。应先见 `GLOBAL LEAN PASS`，再见 `GLOBAL AUDIT PASS`，且退出码为零。请阅读定理签名及公理输出。两条最终定理是 `ThrackleGlobal.globalBound` 和 `ThrackleGlobal.withoutTwelve`，显式要求计数与分量组合的前提。编译定理本身没有从画法构造嵌入，也没有回放 LRAT 证明。

## 3. 审计有限图输入，不求解

~~~sh
python -B -S reproduce.py --audit-global --inputs
~~~

依次执行以下审计。不同审计之间有重叠，不能把各项相加作为独立证明数。

| 阶段 | 范围 |
|---|---|
| [`--audit22`](bound22.zh-CN.md) | 至多 18 点一般图的 291 个输入及另外五个输入，共 296 个 |
| [`--audit19`](order19.zh-CN.md) | B19 的 31 个本地输入 |
| [`--audit20`](order20.zh-CN.md) | 两张三路图的 29 个分片输入 |
| [`--audit21`](README.zh-CN.md) | 16 个最终子片和一份直接 T03 输入 |

成功须见 `GLOBAL INPUTS PASS` 并正常退出。各阶段也可单独运行。持续集成把它们拆分到不同作业。输入哈希和覆盖通过不能代替不可满足性证明。

## 4. 重算本项目的有限证明

**这条路线可能消耗大量计算资源。** 安装 Lean 4.36.0、Lake、原生编译工具和支持文本 LRAT 的 CaDiCaL，建议 2.1.2。在 `lean/` 检查 `lake env lean --version`，在系统路径检查 `cadical --version`，也可用 `--solver PATH` 指定。详见 [21 点工具安装及排错](README.zh-CN.md)。这条路线接受文献中的 H16 和 W22。

~~~sh
python -B -S reproduce.py --rebuild-global --cache proof-cache
~~~

总入口先核对算术、编译回放器，随后依次执行以下四个阶段。也可拆开执行，便于从已有缓存恢复。

~~~sh
python -B -S reproduce.py --original --cache proof-cache
python -B -S reproduce.py --bipartite19 --cache proof-cache
python -B -S reproduce.py --thetas20 --cache proof-cache
python -B -S reproduce.py --theta21 --cache proof-cache
~~~

四个阶段对应 49 + 51、31、29、16 份本地证明输入。总入口要求退出码为零并显示 `GLOBAL FINITE PASS`。任一阶段出错即停止。已有缓存仍须重新回放。请保留缓存供以后复查。在仓库根目录创建 `STOP` 文件可请求在检查点停止，已经运行的第三方求解器可能需要更久才返回。

ZIP 不含求解器、编译产物或大型证明分卷。重新求解可能需要大量内存、磁盘和时间，v1.0 暂无整条路线的实测总耗时或硬件保证。失败和中断不提供数学结论。重新分发源码前请排除生成物。

**独立复现的边界。** [低阶计算的替代路线](bound22.zh-CN.md)和 [T03 的直接验证](README.zh-CN.md)可分别检查某些依赖，但都不能替代面间距论证中对 W22 的全部引用。T03 独立求解并回放尚无完整成功记录。总入口未验证外部证明档案。几何引理和从真实画法到算术条件的步骤需要结合[数学证明](../proofs/global.zh-CN.md)阅读。

## 5. 回归检查

~~~sh
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

单元测试覆盖错误路径，使用模拟调用测试昂贵流程的调度，不启动真实求解。先前 21 点专题的两条路线详见[原复现指南](README.zh-CN.md)。
