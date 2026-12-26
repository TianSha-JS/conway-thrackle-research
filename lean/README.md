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
| [Roster.lean](MathProof/Thrackle/Roster.lean) | `exactCensus` describes allowed lengths. `census17` checks the explicit list and its length. `cover17` takes individual checks as a hypothesis. · 参数刻画、49 项清单及条件覆盖定理。逐案结论是输入前提。 |
| [Stream.lean](MathProof/Thrackle/Stream.lean) | `step_sound` and `check_sound` justify the LRAT transition and acceptance for lists of actions. · 检查状态转移，证明接受动作表意味着公式不可满足。 |
| [Replay.lean](MathProof/Thrackle/Replay.lean) | Round-trips canonical DIMACS and streams one text LRAT action per line. · 逐字节比对规范 DIMACS，每行解析一个文本 LRAT 动作。 |
| [Check.lean](Check.lean) | Prints the selected statements and dependencies on axioms. · 输出所选定理及公理依赖。 |

## Trust boundary · 可信范围

The input is a canonical DIMACS file and a plain text proof, in that order. An accepted run concerns those actual bytes and relies on parsing, compiled execution and the runtime. Graph reduction, geometric necessity of the clauses and the cited smaller-order result are separate. The package does not assert the 49 exclusions as Lean axioms.

输入依次是规范 DIMACS 文件和未压缩的文本证明。接受结果对应实际输入，依赖解析、编译执行和运行环境。图的归约、各子句的几何必要性以及较小阶数的引用是独立步骤。这里没有把 49 项排除声明为 Lean 公理。

The checker sources match the original project. The roster is restricted to the 17-vertex section. The bundled case was replayed with the existing compiled checker. The standalone package was checked statically during packaging. The commands above provide a fresh build path.

两个检查器源文件与原项目一致，清单截取至 17 点部分。随附算例已用原先编译好的检查器回放。本次打包对独立工程做了静态检查，以上命令用于独立构建。
