# Lean 4 · 清单与 LRAT 检查器

[Reproduction](../verification/README.md) · [复现指南](../verification/README.zh-CN.md)

The [toolchain](lean-toolchain) is Lean 4.36.0. This [Lake package](lakefile.toml) uses the Lean standard library only. Run from the repository root in an independent environment with that toolchain available.

[工具链](lean-toolchain) 为 Lean 4.36.0。[Lake 包](lakefile.toml) 只依赖 Lean 标准库。请在备有该工具链的独立环境里，从仓库根目录开始运行。

~~~sh
cd lean
lake build
lake env lean Check.lean
lake build replay
cd ..
python -B -m verification replay
~~~

| Source 源码 | What it checks 核对范围 |
|---|---|
| [Roster.lean](MathProof/Thrackle/Roster.lean) | `exactCensus` describes allowed lengths. `census17` and `census18` check the two lists. `cover17` and `cover18` assume the per-case results. · 参数刻画、49 和 54 项清单及条件覆盖定理。逐案结论是输入前提。 |
| [Bipartite.lean](MathProof/Thrackle/Bipartite.lean) | `census`, `reduce`, `cover` check the 14 bipartite parameters and three doubling targets. · 18 点二分子表及三项倍增的算术条件。 |
| [Stream.lean](MathProof/Thrackle/Stream.lean) | `step_sound` and `check_sound` justify the LRAT transition and acceptance for lists of actions. · 检查状态转移，证明接受动作表意味着公式不可满足。 |
| [Replay.lean](MathProof/Thrackle/Replay.lean) | Round-trips canonical DIMACS and streams one text LRAT action per line. · 逐字节比对规范 DIMACS，每行解析一个文本 LRAT 动作。 |
| [Check.lean](Check.lean) | Prints the selected statements and dependencies on axioms. · 输出所选定理及公理依赖。 |

## Trust boundary · 可信范围

The input is a canonical DIMACS file and a plain text proof, in that order. An accepted run concerns those actual bytes and relies on parsing, compiled execution and the runtime. Graph reduction, geometric necessity of the clauses and the induction over smaller graphs are separate. The package does not assert the exclusions as Lean axioms.

输入依次是规范 DIMACS 文件和未压缩的文本证明。接受结果对应实际输入，依赖解析、编译执行和运行环境。图的归约、各子句的几何必要性和小规模归纳是独立步骤。这里没有把算例排除声明为 Lean 公理。

In the standalone v0.2 build, both roster counts and the bipartite arithmetic check without axioms. The stream soundness theorem reports `propext`, `Classical.choice` and `Quot.sound`. The compiled executable consumes text LRAT, one action per line. The geometry and Python code remain open to human review.

v0.2 独立工程编译后，两张清单的计数和二分子表的数值条件均不依赖额外公理。流式回放可靠性定理报告 `propext`、`Classical.choice` 和 `Quot.sound`。可执行程序逐行读取文本 LRAT 动作。几何及 Python 编码需要人工审阅。
