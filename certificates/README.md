# Evidence files · 证据文件

## Θ(2,10,10) · Order 21 / 21 点

[Proof index / 分片与位序](THETA21.md) · [Ledger / 摘要](theta21.json) · [Guide](../verification/README.md) · [指南](../verification/README.zh-CN.md)

The ledger stores graph labels, local columns, 14 representative assignments and 16 historical receipts. The direct T03 entry has only an input recipe and digest. `ledger_sha256` and `roster_sha256` identify the original records for provenance. Neither record is needed at runtime. `lrat` is the historical uncompressed SHA-256. A null `gzip_bytes` means there is no recorded compressed size.

表内列号使用局部六边顺序，逐片表已换成原图边号。T03 仅有直接输入，没有历史证明回执。总账与原代表表的摘要仅作来源标识，复现不依赖这两份原件。历史证明摘要对应未压缩内容。压缩字节数为空表示没有压缩大小记录。

## Direct order-20 proofs · 20 点直接证明

[Final intervals / 有效区间](THETAS20.md) · [Inputs / 输入](poles20.json) · [Receipts / 历史回执](thetas20.json) · [Guide](../verification/order20.md) · [指南](../verification/order20.zh-CN.md)

`poles20.json` stores the two bases, rotations, physical column keys and indices, sorted representatives, orbit sizes, initial groups and historical comparison hashes. The checker derives the states from scratch. `thetas20.json` has one entry per accepted final shard. The `slice` field holds the parent number, inclusive start and exclusive end. The `states` field counts unquotiented states. `cnf` and `lrat` are SHA-256 digests of the physical input and uncompressed historical proof. Historical sizes, times and action counts are descriptive. The actual proof files are omitted.

`poles20.json` 记录两图基础输入、旋转、实际变量键与编号、已排序代表、轨道大小、初分组和历史摘要。验证时从零生成状态。`thetas20.json` 每项对应一个有效分片。`slice` 依次是父组编号、左端点、右端点，左闭右开。`states` 统计对称合并前的状态。`cnf` 和 `lrat` 分别是实际输入和未压缩历史证明的 SHA-256。历史大小、时间、动作数仅供对照，不含原始证明。

## Census · 分类

[20-vertex table / 20 点逐项表](CASES20.md) · [JSON](L20b.json) · [Atlas / 图册](../diagrams/20/index.html)

The 19 records store labeled edges, rotations, parts, cycle lengths and W22 targets. They contain no order-20 proof claims beyond the scope in the [classification proof](../proofs/twenty.md). The generator rebuilds them without using these records.

19 项记录包含边表、旋转、二分组、圈长和 W22 目标。其适用范围见[分类证明](../proofs/twenty.zh-CN.md)。生成程序无需预先读取这些记录。

[22-vertex dependencies, vertex bijections and input counts / 22 点依赖、顶点双射及输入数](BOUND22.md)

The general bound uses the existing twelve JSON ledgers. The two order-22 shapes are regenerated in memory. No precomputed order-22 census is read.

一般边数上界复用现有的 12 份 JSON。两种 22 点构型均在内存中重新生成，无须读取预存的 22 点分类表。

[19](CASES19.md) · [17](CASES.md) · [18](CASES18.md) · [Reproduction](../verification/order20.md) · [复现指南](../verification/order20.zh-CN.md)

## Four theta graphs · 四个三路图

[Shard index / 分片表](THETAS19.md) · [Inputs / 输入](thetas19.json) · [Orbits / 轨道](poles19.json)

For T04–T06, `poles19.json` stores the physical labels, 27 input columns, base and wire hashes, sorted representative strings and half-open slices. The driver reconstructs the states first. The 21 records in `thetas19.json` use independent stream IDs. The T07 record names the base, splice and final digests. Seeds identify the original solver choices. New proofs may differ in size, digest and action count.

T04 至 T06 的端点表包含边号、27 列输入、基础式及变量表摘要、有序代表和左闭右开区间。驱动程序从头重建状态。21 个目标输入各有独立的证明编号。T07 另记录四边前缀、剪接和最终输入摘要。新求解器可产生不同的证明长度、摘要和动作数。

## v0.4 dumbbells · 四个哑铃图

[Eight inputs / 八份输入](DUMBBELLS19.md) · [Inputs / 输入](dumbbells19.json) · [56 windows / 56 个剪接位置](windows19.json)

The file `dumbbells19.json` pins each input and proof. `single` is the four-edge prefix, `wires` the variable map, `splice` the result of adding 966 clauses and `cnf` the final input after symmetry selection. `smaller=17` records the order used for shortening. All four actual dependencies have `smaller=0` in L17. Each window stores three zero-based edge IDs, the two removed vertices, the new edge, sorted cycle lengths followed by the link length, and the resulting case or C4.

`dumbbells19.json` 保存各输入及证明的摘要。`single` 是四边式，`wires` 是变量表，`splice` 是增加 966 条剪接子句后的公式，`cnf` 是对称选择后的最终输入。`smaller=17` 表示缩短后有 17 点，实际用到的四个前提在 L17 中均为 `smaller=0`。每个剪接位置记录从零开始的三条边号、删除的两个顶点、新边、排序后的圈长与连接路长，以及目标算例或 C4。

## Order 19 · 19 点

[L19b.json](L19b.json) records the 16 bipartite candidates. Edge indices are zero-based. The keys of `rotations` are branch vertex IDs and the corresponding lists are edge IDs in counterclockwise order. `parts` starts with the class containing vertex 0. `wedge` gives the two target lengths, including targets above the W22 cutoff. [receipts19.json](receipts19.json) holds the extra computational records for D06 and T02. Both lie inside the eight W22 rows. The two proof streams can be regenerated with `--cross19`.

[L19b.json](L19b.json) 保存 16 个二分候选。边从零编号。`rotations` 的键是分支点编号，值是按逆时针排列的边号。`parts` 第一组含顶点 0。`wedge` 给出两个目标圈长，包括超过 W22 上限的情况。[receipts19.json](receipts19.json) 只列出 D06、T02 的额外计算记录。两项均在八项 W22 之内。可用 `--cross19` 重新生成两份证明。

## Order 17 · 17 点

[L17.json](L17.json) preserves the original 49-row ledger byte for byte. [receipts.json](receipts.json) extracts the action counts, clause counts, encoding choices, digests and acceptance status from the historical reports without distributing machine paths. [D(6,6,6)](d_6_6_6/README.md) is a direct input example. v0.5 includes no historical LRAT files.

[L17.json](L17.json) 原样保留 49 项清单。[receipts.json](receipts.json) 提取原报告中的动作数、子句数、编码、摘要及接受状态，去掉了机器路径。[D(6,6,6)](d_6_6_6/README.md) 是一个直接输入示例。v0.5 不随附原始证明。

| Field 字段 | Meaning 含义 |
|---|---|
| `case`, `n`, `orbit` | Graph identifier, vertices and rotation bit · 图编号、顶点数和旋转号 |
| `mode`, `recipe` | Original mode and portable encoding choice · 原模式与复现编码选择 |
| `smaller` | Zero for direct exclusion, 15 for the five shortening cases · 直接排除为 0，五项缩短为 15 |
| `source` | Relative archival directory or pilot filename stem · 原档案相对目录或早期文件名前缀 |
| `clauses`, `steps`, `bytes` | CNF clauses, LRAT actions, uncompressed LRAT bytes · 子句数、证明动作、展开字节数 |
| `cnf`, `lrat`, `gz` | SHA-256 of input, raw proof and optional gzip · 输入、原证明和压缩文件的摘要 |
| `params`, `audit` | SHA-256 of original parameter and audit files where available · 历史参数及审计文件的摘要 |
| `semantic_check`, `replay`, `replay_ms` | Historical coverage acceptance, replay status and elapsed milliseconds · 原记录中的语义审计、回放状态与毫秒数 |

The 37 `full` rows include four strengthened variants marked `full-alt` in the receipts. The other 12 comprise seven `rich`, three `sparse`, one `all612` and one `rich810`. The last two were early runs with plain text archives.

37 项 `full` 中有四项加强版，摘录里标为 `full-alt`。其余 12 项包括七个 `rich`、三个 `sparse`，以及 `all612` 和 `rich810` 各一个。最后两个是保存为纯文本的早期算例。

## Order 18 and the induction · 18 点与逐层归纳

[L18.json](L18.json) preserves the historical roster. Its 51 records with local proofs can be joined to [receipts18.json](receipts18.json) by case ID. The remaining three carry the mode `W22` and two cycle lengths. [additional18.json](additional18.json) supplies fresh solver recipes for those same three IDs. [through16.json](through16.json) gives all 188 lower-order inputs. These two new files contain input digests only. See [W(6,13)](w_6_13/README.md) for a worked example.

[L18.json](L18.json) 原样保留历史清单。51 项本地证明对应 [receipts18.json](receipts18.json)，按编号关联。其余三项记为 `W22` 和倍增所得的两个圈长。[additional18.json](additional18.json) 为相同三个编号补充新输入。[through16.json](through16.json) 列出至多 16 点的 188 个输入。这两份新清单只记录输入信息。算例见 [W(6,13)](w_6_13/README.md)。

| Field 字段 | Order 18 · 18 点的含义 |
|---|---|
| `mode`, `alt` | Full or splice encoding, strengthened prefix selector · 普通或带剪接，是否加强前缀 |
| `lobes` | Even cycle lengths after doubling · 倍增后的偶圈长度 |
| `folder`, `review` | Relative archival labels, unused by fresh solves · 归档标识，从头计算不读取 |
| `gzip`, `wires`, `verified` | Hashes of gzip proof, input definitions and original acceptance record · 压缩证明、变量表和原核验记录摘要 |
| `seed`, `solver_seconds`, `replay_ms` | Historical seed (0 for default), solver seconds and checker milliseconds · 历史种子（0 代表默认）、求解秒数与回放毫秒数 |

[SHA256SUMS](../SHA256SUMS) checks fifteen JSON files. It provides integrity checking relative to this package. It carries no external signature.

[SHA256SUMS](../SHA256SUMS) 覆盖十五个 JSON 文件，用于核对本版内部一致性，不含外部签名。
