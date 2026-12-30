# v0.5 源码复现指南

[首页](../README.zh-CN.md) · [v0.5](../BIPARTITE19.zh-CN.md) · [English](order19.md) · [研究记录](../RESULTS.zh-CN.md) · [公式及几何依据](../proofs/thetas.zh-CN.md)

## 选择复现范围

| 选项 | 完成后能核实的内容 | 工具 |
|---|---|---|
| `--classify19`（默认） | 64 个一般候选、16 个二分核心及全部图示 | Python |
| `--audit19` | 重建、审计 31 个输入，核对分片及对称覆盖 | Python |
| `--bipartite19` | 新求解并核验 31 份证明，结合 H18、W22 完成原论证 | Python、Lake、CaDiCaL |
| `--independent19` | 自行验证低阶二分子集、19 点全部 16 项，包括原来由 W22 处理的八项 | 同上 |
| `--independent19 --audit19` | 只检查独立路线的 100 个输入（67 个低阶、33 个 19 点），不求解 | Python |
| `--cache-only` | 用上述任一求解路线和指定缓存重新回放，缺件即停止 | Python、Lake |

本项目仅提供源码和历史记录。无需任何私人档案。独立路线尚未完成整套实测，不保证所有输入能在给定资源内解出。几何归约须结合[书面论证](../proofs/thetas.zh-CN.md)审阅。

## 1. 准备工具

1. 下载 v0.6 源码 ZIP 或历史 v0.5 源码 ZIP，解压至独立可写目录。旧标签可能含大型证明。所有命令在含 `reproduce.py` 的根目录运行。
2. 安装 64 位 Python 3.12。只用标准库。保留断言，禁用 `-O`、`-OO` 和 `PYTHONOPTIMIZE`。若命令名为 `python3`，相应替换。
3. 安装 [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0)，包括 Lake 和本机编译工具。若使用 elan，预先安装 `lean/lean-toolchain` 指定的工具链。第一次安装可能联网。
4. 安装支持 `--lrat --no-binary` 的 [CaDiCaL](https://github.com/arminbiere/cadical)。研究使用 2.1.2。驱动程序按 `--solver`、系统 PATH、Lean 工具目录的顺序查找。可将 `--solver "路径"` 加到求解命令。程序打印版本。准备完成后可以断网运行。

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

## 2. 先检查输入

~~~sh
python -B reproduce.py --classify19 --out runs/census19
python -B reproduce.py --audit19
python -B reproduce.py --classify19 --lean
python -B -m unittest discover -v
~~~

`--out` 要求目标目录不存在。未指定时在内存重建，并与仓库中的 JSON、逐案表、SVG、HTML 和 Lean 清单逐一比较。`--audit19` 还会核对 12 个 JSON 文件，重建 T04–T06 的 27 位状态、轨道和分片归属，审计每张实际公式。成功末行应为 `AUDIT 19 PASS  31 inputs  no solving or proof replay`。该输出不代表理论结论成立。最后两条分别用于编译核对和回归测试。

要额外检查独立路线的全部输入，运行以下命令。请保留 `--audit19`，单独使用 `--independent19` 会开始求解。

~~~sh
python -B reproduce.py --independent19 --audit19
~~~

预期末行为 `AUDIT 19 PASS  100 inputs  no solving or proof replay`。这 100 项已经包含前面的 31 项。同一构型可以对应多个分片，因此输入数量与图的数量不同。

## 3. 从一份输入开始

~~~sh
python -B reproduce.py --audit19 --only T05
python -B reproduce.py --bipartite19 --only t_4_4_12-g03 --cache proof-cache
python -B reproduce.py --bipartite19 --only T07 --cache proof-cache
~~~

`--only` 可取 [16 个大写编号](../certificates/CASES19.md)、[单个证明编号](../certificates/THETAS19.md)或 `base`。T07 会先核对两个 17 点支撑。选一个哑铃图时会同时重核四个哑铃支撑。选择 W22 组中的编号会直接尝试求解该原图。`base` 只处理至多 18 点的二分子集。单项成功只输出 `PARTIAL PASS`。

## 4. 完整运行

**按原来的数学前提重算。** 先检查 6 个直接支撑，再检查 4 个哑铃输入和 21 个三路输入。要接受至多 18 点二分结论 H18 和 [W22 及倍增引理](../REFERENCES.zh-CN.md)。历史上的 D06 和 T02 已计入 W22，不能重复计数。

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache
~~~

成功须退出码为 0，末行以 `BIPARTITE 19 PASS  31 local proofs` 开头，以 `16/16 conditional on H18 and W22` 结尾。

**不借用两个有限验证前提。** 重建所有低阶候选，逐张二着色并按奇偶性复核，按阶递增求解二分子集，六个直接支撑只计一次。随后求解 25 个本项目的目标输入，另对 W22 组八张原图各自生成一份四边公式。D06 和 T02 有已知输入摘要，其他六项在现场生成并审计。资格范围见[独立路线论证](../proofs/thetas.zh-CN.md)。

~~~sh
python -B reproduce.py --independent19 --cache proof-cache
~~~

成功须退出码为 0，末行以 `INDEPENDENT 19 PASS` 开头。缺少任何一项、只有求解器返回不可满足、超时、内存不足、缓存损坏或检查器拒绝时均不算完成。满足赋值也没有证明存在真实画法。未成功的项目要单独记录。

## 5. 缓存和中断

- 两条新求解命令默认使用根目录的 `proof-cache`。程序逐项重建输入和核对摘要，调用 CaDiCaL，要求返回码 20，再由编译出的独立检查器核对 DIMACS 字节和 LRAT 空子句推导。只有通过后才保存 gzip 缓存。新证明允许有不同的摘要、动作数或运行时间。
- 缓存按图名和输入 SHA-256 命名。再次运行会对命中项重新检查，不重复搜索。只保存完整证明，不能恢复未完成的求解器内部状态。不要让两个进程共写同一缓存。中断后可用原命令继续，若需完全重新开始可另选一个空目录。
- 在项目根目录建立 `STOP` 文件可请求在下一个检查点停止。已运行的外部求解器可能仍需完成当前调用。继续前移走 `STOP`。不建议在研究目录中操作。
- 以下命令只读缓存，缺件即停止。若要重放独立路线，将 `--bipartite19` 换成 `--independent19`。

~~~sh
python -B reproduce.py --bipartite19 --cache proof-cache --cache-only
~~~

## 6. 资源与故障处理

原研究参考机为 Windows 11、Ryzen 9 9950X3D、32 GB 内存、NVMe SSD。历史日志中 T04 的 g03 求解约 949 秒、回放约 35 秒，T07 目标单独求解约 16,508 秒、回放约 415 秒。旧版 v0.4 的 4 分 55 秒只涵盖已有哑铃图证明的回放流程。v0.5 的整套重算用时未知。应按小时至多日安排，独立路线可能更久。

建议 64 位多核处理器、16–32 GB 内存、SSD，无需独立显卡。31 份历史压缩证明合计约 17.70 GB，重新求解的缓存大小会变化。常规路线建议预留 60 GB 以上，独立路线建议从 150 GB 以上起步。留出编译、当前文本证明和压缩暂存空间。这些数值是规划建议，无实测最低值或占用上限。

| 现象 | 处理 |
|---|---|
| 找不到 Lake、CaDiCaL 或不支持文本 LRAT | 核对版本、路径和参数，先检查一片 |
| 清单或输入哈希不符 | 重新取得完整源码，保留原始换行，核对 Python 版本。不要修改期望摘要来跳过错误 |
| 缓存解压或回放失败 | 保留故障文件另作调查，换用空缓存目录重算该片 |
| 求解器退出码不是 20 | 检查资源与求解器兼容性，不记录为已排除 |
| 磁盘不足 | 换至有足够空间的工作目录，分别考虑缓存与当前临时文件 |

## 7. 兼容早期研究

~~~sh
python -B reproduce.py --fresh-dumbbells19 --cache proof-cache
python -B reproduce.py --cross19 --cache proof-cache
python -B reproduce.py --original --cache proof-cache
python -B reproduce.py --through 18 --cache proof-cache
python -B -m verification audit --case w_6_13
python -B -m verification solve --case w_6_13 --cache proof-cache
~~~

`--original` 重算历史 49 + 51 项，保留 H16 和 W22。`--through 18` 重算 291 个一般输入，包含非二分图，比独立路线的低阶二分子集更广。已持有历史文件者可选用 `--archive DIR` 导入与历史摘要匹配的证明。旧的 `--dumbbells19`、`--sample` 需显式指定档案目录。v0.5 没有在线证明下载步骤。
