# v0.6 · 从源码复现 22 点边数上界

[首页](../README.zh-CN.md) · [English](bound22.md) · [完整证明](../proofs/bound22.zh-CN.md) · [逐层依赖](../certificates/BOUND22.md) · [v0.5 及早期命令](order19.zh-CN.md)

## 选择要做的检查

| 目标 | 参数 | 工具及验证范围 |
|---|---|---|
| 看懂新增推理 | `--classify22` | Python 重建两型、核对删链、四张 SVG 及 19 点图册 |
| 编译离散定理 | `--classify22 --lean` | 加用 Lean 与 Lake，打印定理及其依赖 |
| 检查所有输入 | `--audit22` | Python 逐项生成、解析并审计 296 个输入，不求解、不回放 |
| 独立重算计算前提 | `--independent22` | 按顺序求解和检查 296 份证明，不引用 H16 和 W22 的计算结论 |
| 按历史论证重算 | `--original22` | 求解和检查 105 份证明，接受文献中的 H16、W22 及倍增引理 |
| 复查自己的缓存 | 上一行或上两行加 `--cache DIR --cache-only` | 重新审计并逐份检查，缺件即停，不调用求解器 |

v0.6 的结论是 $n\le22\Rightarrow m\le n+1$。若要复现全部计算前提，使用独立重算命令，并阅读[书面证明](../proofs/bound22.zh-CN.md)及其中链接的几何论证。只核对摘要、分类、输入或编译 Lean 都不足以证明公式不可满足。

## 1. 准备一个干净目录

1. 下载本版的源码 ZIP，解压至独立可写目录。从包含 `reproduce.py` 的根目录运行命令。保留目录结构、隐藏文件和换行。无需 Git 历史、其他版本、分卷、私人清单或外部证书。若使用 Git，建议浅克隆以避免下载旧版历史中的大型文件。
2. 安装 64 位 Python 3.12。仅用标准库。保留断言，不用 `-O`、`-OO`，也不要设置 `PYTHONOPTIMIZE`。系统使用 `python3` 时可替换命令名。
3. 编译和回放需要 [Lean 4.36.0 与 Lake](https://github.com/leanprover/lean4/releases/tag/v4.36.0) 及本机编译工具。使用 elan 时应先装好 [lean-toolchain](../lean/lean-toolchain) 指定的版本。源码包带有 [Lake 清单](../lean/lake-manifest.json)，不依赖 Mathlib。
4. 求解需要能输出文本 LRAT 的 [CaDiCaL](https://github.com/arminbiere/cadical)，原研究使用 2.1.2。将可执行文件加入 PATH，或给求解命令附加 `--solver "完整路径"`。未指定时程序先找 PATH，再查 Lean 工具目录。安装工具可能需要网络，准备好后可离线运行。

~~~sh
python --version
cd lean
lake env lean --version
lake --version
cd ..
cadical --version
~~~

最后一行只在求解器已加入 PATH 时使用。源码包不附带上述工具的二进制文件。

## 2. 先做可快速复查的部分

~~~sh
python -B reproduce.py --classify22 --out runs/census22
python -B reproduce.py --classify22 --lean
python -B -m unittest discover -v
~~~

第一行只需 Python。`--out` 可省略，指定时须为不存在的目录。程序先重建 19 点分类，再核对 22 点的数值范围和两个同构类。它把每条压缩边展开成四边路，检查删链后的 20 条原边及图示的端点、线型、顶点与文件内容。预期输出包括

~~~text
k4  labelled=1  delete A-01-02-03-B  ->  T06 t_4_8_8
double  labelled=6  delete B-16-17-18-D  ->  D05 d_8_8_4
CLASSIFICATION 22 PASS  m=24 L=4 k=6  2 classes  4 diagrams  T06 + D05
~~~

如需在无预存 22 点 SVG 的情况下重新导出，可用 `python -B -m verification.extremes runs/redraw`。这是生成命令，不会替换仓库中的图。第二条检查 Lean 声明，第三条运行回归测试。测试对求解和回放使用模拟调用。

## 3. 检查完整输入

~~~sh
python -B reproduce.py --audit22
~~~

要求退出码为 0，末行是 `AUDIT 22 PASS  296 inputs  no solving or proof replay`。程序检查 16 份 JSON 及其摘要，从低阶到高阶逐项重建和审计实际 DIMACS 子句。还会检查 D05 的剪接支撑、T06 的所有端点状态、分片覆盖和输入后缀。临时公式按项清理。可跳过这次单独审计直接进入第 4 节，求解命令也会重做审计。

## 4. 独立重算与验收

从一个空缓存开始。在同一台机器重启时可复用原目录。

~~~sh
python -B reproduce.py --independent22 --cache proof-cache
~~~

1. [至多 16 点的 188 项](../certificates/through16.json)先建立低阶前提。
2. [17 点的 49 项](../certificates/CASES.md)含五个使用至多 15 点结论的剪接算例。[18 点的 54 项](../certificates/CASES18.md)含八个需要至多 16 点结论的输入。共 291 项，含非二分图。
3. [D05](../certificates/DUMBBELLS19.md)的一份输入使用上述 49 项中的 S02、S04。最后是 [T06](../certificates/THETAS19.md) 的 f00 至 f03，共 296 项。四个分片分别覆盖 248、250、238、242 个原始状态。
4. 每项重新生成公式。新求解时要求 CaDiCaL 返回 20 并输出文本证明。独立编译的 [LRAT 检查器](../lean/README.md)逐字节核对 DIMACS，并检查空子句推导。即使缓存命中也须重新回放。任何一项失败，程序都不能输出整套成功标记。

完成须有退出码 0 和以下末行，并另行审阅书面几何论证。

~~~text
INDEPENDENT 22 PASS  296 proofs  general H18 + D05 + T06  review geometry
~~~

**按历史前提重算的另一选项**

~~~sh
python -B reproduce.py --original22 --cache proof-cache
~~~

这一条使用[文献的 H16 与 W22 归约](../REFERENCES.zh-CN.md)，重算 49 + 51 + 1 + 4 项。预期末行为 `ORIGINAL 22 PASS  105 proofs  H16 and W22 remain external  review geometry`。这 105 项是独立路线的子集。W22 中的 22 指两圈长度之和的界。旧命令 `--independent19` 只核验低阶二分子集，不能替代一般图 18 点结论。

## 5. 缓存、中断和故障

~~~sh
python -B reproduce.py --independent22 --cache proof-cache --cache-only
~~~

- 不指定目录时，两条求解命令默认将通过检查的证明按图名和公式 SHA-256 存入根目录的 `proof-cache`。只读缓存复查要显式指定 `--cache`。复查原论证时将 `--independent22` 换为 `--original22`。缺文件会停止，程序不会悄悄转为求解。
- 不要让两个进程同时写同一个缓存。在根目录放置 `STOP` 文件可以请求在检查点停止，正在运行的外部工具可能要到本次调用结束才返回。移走 `STOP` 后用原命令继续。未完成的单份求解要重新开始。
- 如果某项摘要不符，检查源码是否完整、换行是否改变及 Python 版本。不要改写预期摘要。若缓存损坏，保留问题文件并改用新目录。求解器不支持 `--lrat --no-binary` 时，检查版本及路径。
- 超时、内存或磁盘不足、返回码异常、检查器拒绝都意味着相应输入未通过。可满足赋值只说明必要条件有解，不能据此宣称找到反例。建议保留终端输出、失败输入编号及工具版本。

## 6. 配置与实测边界

原研究参考机使用 Windows 11、Ryzen 9 9950X3D、32 GB 内存和 NVMe SSD。源码审计与实际求解的资源需求相差很大。完整重算建议使用现代 64 位 CPU、32 GB 内存和有充足空间的 SSD，无须独立显卡。可从 150 GB 可用空间起规划，监测缓存及当前未压缩证明的大小，并预留扩容余地。这是建议值，尚未测得完整重算的最低配置、总用时或磁盘上限。

本版[验收记录](../RESULTS.zh-CN.md)单列输入审计与历史 LRAT 回执。尚无整套 296 份证明重新求解、回放成功的实测记录。
