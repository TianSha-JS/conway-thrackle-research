# v0.8 · 从源码独立复现 20 点候选分类

[首页](../README.zh-CN.md) · [English](census20.md) · [分类证明](../proofs/twenty.zh-CN.md) · [19 项清单](../certificates/CASES20.md) · [实测](../RESULTS.zh-CN.md)

## 1. 准备环境

下载完整源码 ZIP，解压到独立目录。在含 `reproduce.py` 的目录打开终端。建议使用 64 位 Python 3.12，只需标准库。若系统使用 `python3`，替换以下命令中的 `python`。保留目录结构，启用断言，勿加 `-O`、`-OO` 或设置 `PYTHONOPTIMIZE`。

本层的分类、图册生成及比对可以完全离线完成。无需安装 Python 包、CaDiCaL 或 Lean。无需 Git 历史、旧版本、外部证明或私有目录。只看图可直接用浏览器打开 [diagrams/20/index.html](../diagrams/20/index.html)。无需网络或本地服务器。如不启用 JavaScript，可查看[静态总览](../diagrams/20/index.svg)及[单图](../certificates/CASES20.md)。

## 2. 一条命令检查

~~~sh
python -B -S reproduce.py --classify20
~~~

`-B` 禁止写字节码缓存，`-S` 跳过第三方站点初始化。此模式只读仓库。请显式写出 `--classify20`，无参数入口为兼容旧版仍运行 19 点分类。成功需要退出码 0，输出末尾应为

~~~text
PARTITIONS + BFS PASS  71 general candidates, 19 bipartite
ATLAS PASS  19 numbered SVGs, 1 overview, offline HTML, Markdown and JSON
W22 TEST  6 targets, 13 outside. External reduction assumed. No proof replay.
ATLAS LABELS  6 W22 + 2 direct + 11 remaining. For the direct proofs run --thetas20.
CLASSIFICATION 20 PASS  n=20 m=21 Theta=10 D=9 W=0 total=19
~~~

程序先从长度条件枚举，再从一般候选构造边表、还原极大链、二着色。它比较两个集合的每个键，检查旋转次序、每组顶点、倍增长度及图形中的线段、颜色、编号和分支点。最后比对 23 份重建文件和 Lean 源码清单。这一步没有编译 Lean，也没有求解或回放证明。

## 3. 导出或从零生成

以下两条命令可分别运行。输出目标必须尚不存在。若目录已存在，请换一个目录名。

~~~sh
python -B -S reproduce.py --classify20 --out runs/census20
python -B -S -m verification.twenty runs/blind20
~~~

第一条先对照仓库再导出。第二条只从生成程序及网页模板构造结果，不读取已发布的清单、图册、Lean 文件、摘要或证明。第二条可用于清单缺失时的独立核对，成功时显示 `EXPORTED  23 files`。两种模式生成相同的相对目录。

| 输出 | 内容 |
|---|---|
| `certificates/L20b.json` | 19 份记录和统计 |
| `certificates/CASES20.md` | 含单图链接的双语表 |
| `diagrams/20/t_*.svg`、`d_*.svg` | 10 张三路图和 9 张哑铃图 |
| `diagrams/20/index.svg` | 静态总览 |
| `diagrams/20/index.html` | 单文件离线图册 |

如要自动比对，先按第一条命令生成 `runs/census20`。下列命令在另一个新目录从零生成，完成后才读取先前的导出结果逐字节比较。预期显示 MATCH  23 files byte for byte。

~~~sh
python -B -S -m verification.twenty runs/compare20 --compare runs/census20
~~~

顶点号为 0 至 19，边号为 0 至 20。JSON 的 `edges[i]` 是边 i 的两端，`rotations` 按分支顶点给出逆时针边号，`parts` 为二分组，第一组含顶点 0。`cycles` 记录原图的圈长，`wedge` 记录倍增目标圈长，`w22` 只标记文献的长度条件。图册标记了 20-T06 和 20-T07 的直接排除，菜单由公开分片规则生成。两者均保留在清单内。完整验证见[单独的复现步骤](order20.zh-CN.md)。

## 4. 可选的形式化检查与回归测试

~~~sh
python -B -S reproduce.py --classify20 --lean
python -B -S -m verification
python -B -S -m unittest discover -v
~~~

第一条另需预先安装 [Lean 4.36.0 和 Lake](../lean/README.md)，首次获取工具链可能需要网络。它构建数学库，输出分类与分片定理及公理依赖。成功末行以 `LEAN CLASSIFICATION 20 PASS` 开头。第二条核对全仓库的 16 个 JSON 摘要及历史清单。第三条运行回归测试，求解和回放流程使用模拟调用。三条命令都不会重新求解研究实例。

v0.7 的测量环境为 Windows、Python 3.12.9、CPU 共享上限 25%、提交内存上限 8 GiB。带导出的分类约 0.08 秒，峰值提交内存约 17 MiB。含 Lean 的一次检查约 5 秒，峰值约 2.4 GiB。时间不含安装，数字仅为单次观测。普通电脑无需独立显卡或大内存即可运行纯 Python 分类。

## 5. 结论边界与故障处理

- 生成或比对失败时先检查解压结构、Python 版本和是否混用了旧版文件。如存在仓库根目录的 `STOP` 文件，程序会按约定停止。请在新的解压目录核对，保留异常现场。
- 只有 Lean 步骤失败时，核对 `lake` 是否在 PATH 上以及 [lean-toolchain](../lean/lean-toolchain) 指定的版本是否已安装。Python 分类可单独运行。
- 19 是完整候选数。6 是文献归约能覆盖的数量。13 是超出该归约范围的数量。几何倍增和 W22 的证明需参阅[文献](../REFERENCES.zh-CN.md)。这套命令不判定 13 种候选的可画性。
- 如要复现低阶前提或 22 点边数上界，分别参阅 [v0.5 及更早版本](order19.zh-CN.md)和 [v0.6](bound22.zh-CN.md)。这些单独的求解路线资源需求更高。
