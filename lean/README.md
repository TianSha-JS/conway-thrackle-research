# Lean 4 · Arithmetic, finite cases and LRAT / 算术、有限构型及 LRAT

## v1.0 · Global bounds / 全局边数上界

Run `python -B -S reproduce.py --audit-global --lean` from the root. 在根目录运行此命令核对表格并检查 Lean 算术证明。

| Module / 模块 | Claims / 检查范围 |
|---|---|
| [Suppressed](MathProof/Thrackle/Suppressed.lean) | `Good` supplies the row conditions. `row` and `charged` check the local inequality and sum. `Census` supplies the identities and estimates, `bound` retains the overlap term, `noDouble` sets it to zero. 以给定的逐面条件和计数为前提，推得带共路误差项的界及该项消失时的推论。 |
| [Global](MathProof/Thrackle/Global.lean) | `shortRow`, `shortTotal` and `noTwelve` handle the second estimate. `Assembly` covers sparse pieces, certified cores, restored leaves and disjoint unions. `orderNonneg` supplies the vertex-count sign. `globalBound` and `withoutTwelve` prove the numerical conclusions. 另核无十二圈估计，并在显式分解前提下处理点数非负、添叶和分量合并。 |

[Check.lean](Check.lean) prints all 16 relevant statements and axiom dependencies. The example `witness` is a consistent numerical instance. It gives no underlying drawing. A formal derivation of a census from a drawing and LRAT replay of finite exclusions are separate from this build.

检查入口列出 16 项相关声明及所用公理。示例见证只说明数值条件可满足。真实画法如何提供所需数据和有限排除证明的核验需另查[书面证明](../proofs/global.zh-CN.md)及[复现指南](../verification/global.zh-CN.md)。

## Θ(2,10,10) · 21 vertices / 21 点

[Theta21.lean](MathProof/Thrackle/Theta21.lean) contains three statements checked by [Check.lean](Check.lean). [Tests](../tests/test_theta21.py) compare the orbit-size list and branch codes with the computed schedule.

- `parameters` checks the rotation and lengths, the failed direct W22 size test and the smaller T03 target. 计算两图的参数，确认直接对目标倍增超界，缩短后 T03 适用。
- `coverage` checks the sum of the 14 orbit sizes, the duplicate-free 16-leaf schedule and the reduction of the two bits under exchange. 核对 14 个轨道的大小合计、16 份分片不重复及两位交换归并。
- `combine` needs the exclusion of T03, geometric necessity and actual refutations as explicit premises. 合并定理显式要求 T03 排除、几何必要性和所有分片的不可满足性。

See [the proof](../proofs/theta21.md) and [复现指南](../verification/README.zh-CN.md). Building the checker alone accepts no LRAT proof. 编译不能替代实际回放。

## Two odd thetas · 两项直接排除

[OddThetas.lean](MathProof/Thrackle/OddThetas.lean) and [Check.lean](Check.lean) cover three more statements in `ThrackleOddThetas`. [The input tests](../tests/test_oddthetas.py) compare the Lean endpoints against the schedule that generates the actual shards.

[新增 Lean 文件](MathProof/Thrackle/OddThetas.lean)和[检查入口](Check.lean)包含 `ThrackleOddThetas` 下的三个命题。[测试](../tests/test_oddthetas.py)核对 Lean 端点与生成实际分片的规则。

| Theorem / 定理 | Scope / 范围 |
|---|---|
| `partition20` | Disjoint 6 + 2 + 11 partition, with five thetas and six dumbbells remaining · 无重复划分，剩余 5 种三路图和 6 种哑铃图 |
| `intervals20` | Increasing endpoints, 18 and 11 intervals, orbit arithmetic · 递增端点、18 及 11 个区间和轨道算术 |
| `afterDirect` | Both direct exclusions are explicit hypotheses after `afterW22` · 在 `afterW22` 后显式假设两项直接排除 |

Run `python -B -S reproduce.py --classify20 --lean` for the discrete checks. Building `replay` alone accepts no proofs. Full reproduction uses `--thetas20` and requires 29 successful checks. See the [proof](../proofs/thetas20.md).

`python -B -S reproduce.py --classify20 --lean` 只编译离散定理。构建 `replay` 仅得到检查器。完整计算需运行 `--thetas20` 并确认 29 份回放全部通过。参阅[证明](../proofs/thetas20.zh-CN.md)。

## Order 20 · 20 点二分候选分类

[Twenty.lean](MathProof/Thrackle/Twenty.lean) builds on the general roster, the even-cycle predicate and the doubling test. Run `python -B -S reproduce.py --classify20 --lean` from the repository root. [Check.lean](Check.lean) prints each statement and its dependencies.

[Twenty.lean](MathProof/Thrackle/Twenty.lean)复用一般核心枚举、偶圈判据和倍增条件。在仓库根目录执行 `python -B -S reproduce.py --classify20 --lean` 即可编译。以下定理均在 `ThrackleTwenty` 命名空间。

| Theorem / 定理 | Scope / 范围 |
|---|---|
| `inventory20` | 71 general candidates, exact nonrepeating roster of 19, all rotation bits zero · 一般候选 71 项，二分清单恰有 19 项，无重复且旋转号均为零 |
| `member20` | Membership iff permitted parameters, total 21 and even cycles · 成员条件恰为合法参数、总长 21 和各圈为偶圈 |
| `split20` | Six ordered lobe pairs, seven other thetas and six other dumbbells · 6 项倍增目标，另有 7 种三路图和 6 种哑铃图 |
| `afterW22` | Conditional implication taking doubling and W22 separately as hypotheses · 条件推论，倍增及 W22 均为显式前提 |

The geometric reduction, planar parity, drawings and SVGs are outside these Lean statements. 从画法到核心的归约、平面奇偶论证和图示需要另行审阅。

[Reproduction](../verification/README.md) · [复现指南](../verification/README.zh-CN.md)

The [toolchain](lean-toolchain) is Lean 4.36.0. This [Lake package](lakefile.toml) uses the Lean standard library only. Run from the repository root in an independent environment with that toolchain available.

[工具链](lean-toolchain) 为 Lean 4.36.0。[Lake 包](lakefile.toml) 只依赖 Lean 标准库。请在备有该工具链的独立环境里，从仓库根目录开始运行。

~~~sh
cd lean
lake build
lake env lean Check.lean
lake build replay
cd ..
python -B reproduce.py --classify22 --lean
python -B reproduce.py --classify19 --lean
~~~

| Source 源码 | What it checks 核对范围 |
|---|---|
| [Bound22.lean](MathProof/Thrackle/Bound22.lean) | `deletion22`, `tight22`, `uniform22` give the numerical restrictions. `cubic22` classifies multiplicities, `targets22` checks T06 and D05 in the roster and `exclude22` is conditional on H18 for the remainder, the geometric reduction and the two exclusions. · 核对删链计数、等长条件、重数分类与两个目标的清单成员关系。最后推论显式依赖余图的 H18、几何归约和两项排除。 |
| [Thetas.lean](MathProof/Thrackle/Thetas.lean) | `windows19` counts the 8 + 6 T07 outcomes. `partition19` checks the disjoint 8 + 4 + 4 split. `exclude19` combines three explicit hypotheses. All three compiled under Lean 4.36.0. · 核对 T07 的 14 个剪接结果和 16 项分组。在明确的三个排除前提下推出参数结论。三个定理均已在 Lean 4.36.0 下编译通过。 |
| [Dumbbells.lean](MathProof/Thrackle/Dumbbells.lean) | `splitD` identifies four new dumbbells. `support` counts shortened graphs. `afterFour` assumes the eight W22 exclusions and the four new exclusions. · 检查四个新增哑铃图及缩短后各图的次数。覆盖定理显式假设八项 W22 和四个新增排除。 |
| [Nineteen.lean](MathProof/Thrackle/Nineteen.lean) | `inventory19` checks the 64 → 16 → 3 + 6 + 7 counts and distinctness. `member19` characterizes membership. `split19` checks the eight W22 targets. `afterW22` takes their exclusion as an explicit hypothesis. · 计数、去重、参数等价和八项目标的数值条件。最后一个定理显式假设这八项已排除。 |
| [Roster.lean](MathProof/Thrackle/Roster.lean) | `exactCensus` describes allowed lengths. `census17` and `census18` check the two lists. `cover17` and `cover18` assume the per-case results. · 参数刻画、49 和 54 项清单及条件覆盖定理。逐案结论是输入前提。 |
| [Bipartite.lean](MathProof/Thrackle/Bipartite.lean) | `census`, `reduce`, `cover` check the 14 bipartite parameters and three doubling targets. · 18 点二分子表及三项倍增的算术条件。 |
| [Stream.lean](MathProof/Thrackle/Stream.lean) | `step_sound` and `check_sound` justify the LRAT transition and acceptance for lists of actions. · 检查状态转移，证明接受动作表意味着公式不可满足。 |
| [Replay.lean](MathProof/Thrackle/Replay.lean) | Round-trips canonical DIMACS and streams one text LRAT action per line. · 逐字节比对规范 DIMACS，每行解析一个文本 LRAT 动作。 |
| [Check.lean](Check.lean) | Prints the selected statements and dependencies on axioms. · 输出所选定理及公理依赖。 |

## Four dumbbells · 四个哑铃图

Run `python -B reproduce.py --fresh-dumbbells19` from the repository root. The example above checks the classification. Lean 4.36.0 reports no axioms for `splitD`, uses `propext`, `Classical.choice` and `Quot.sound` for `support`, and uses `propext` and `Quot.sound` for `afterFour`. The 56 positions here are counted by chain length. [Python](../algorithms/dumbbells19.py) performs the corresponding edge replacements. The [argument](../proofs/dumbbells.md) connects these checks to drawings.

在仓库根目录运行 `python -B reproduce.py --fresh-dumbbells19`。上方示例只核对分类与编译。Lean 4.36.0 报告 `splitD` 无公理依赖，`support` 依赖 `propext`、`Classical.choice` 和 `Quot.sound`，`afterFour` 依赖 `propext` 和 `Quot.sound`。Lean 按链长核对 56 个位置的计数，[Python](../algorithms/dumbbells19.py) 对应地在边表上逐一剪接。[数学论证](../proofs/dumbbells.zh-CN.md)解释这些步骤与真实画法的关系。

## Order 19 · 19 点

Run `python -B reproduce.py --classify19 --lean` in the root. The classification build does not run a solver. In the 4.36.0 build `inventory19` reports no axioms. `member19` and `afterW22` use `propext` and `Quot.sound`. The dependencies for `split19` additionally include `Classical.choice`. The theorems concern the discrete parameters. See [the argument](../proofs/nineteen.md) for the geometric steps.

在根目录运行 `python -B reproduce.py --classify19 --lean`。此步不调用求解器。4.36.0 编译中，`inventory19` 无公理依赖。`member19`、`afterW22` 依赖 `propext` 和 `Quot.sound`。`split19` 另有 `Classical.choice`。这些定理针对离散参数。几何步骤见[数学论证](../proofs/nineteen.zh-CN.md)。

## Trust boundary · 可信范围

The input is a canonical DIMACS file and a plain text proof, in that order. An accepted run concerns those actual bytes and relies on parsing, compiled execution and the runtime. Graph reduction, geometric necessity of the clauses and the induction over smaller graphs are separate. The package does not assert the exclusions as Lean axioms.

输入依次是规范 DIMACS 文件和未压缩的文本证明。接受结果对应实际输入，依赖解析、编译执行和运行环境。图的归约、各子句的几何必要性和小规模归纳是独立步骤。这里没有把算例排除声明为 Lean 公理。

In the standalone v0.2 build, both roster counts and the bipartite arithmetic check without axioms. The stream soundness theorem reports `propext`, `Classical.choice` and `Quot.sound`. The compiled executable consumes text LRAT, one action per line. The geometry and Python code remain open to human review.

v0.2 独立工程编译后，两张清单的计数和二分子表的数值条件均不依赖额外公理。流式回放可靠性定理报告 `propext`、`Classical.choice` 和 `Quot.sound`。可执行程序逐行读取文本 LRAT 动作。几何及 Python 编码需要人工审阅。
