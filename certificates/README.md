# Evidence files · 证据文件

[Case index / 逐案表](CASES.md) · [Reproduction](../verification/README.md) · [复现指南](../verification/README.zh-CN.md)

[L17.json](L17.json) preserves the original 49-row ledger byte for byte. [receipts.json](receipts.json) extracts the action counts, clause counts, encoding choices, digests and acceptance status from the historical reports without distributing machine paths. [D(6,6,6)](d_6_6_6/README.md) contains a full proof. The other 48 proof streams are not included.

[L17.json](L17.json) 原样保留 49 项清单。[receipts.json](receipts.json) 提取原报告中的动作数、子句数、编码、摘要及接受状态，去掉了机器路径。[D(6,6,6)](d_6_6_6/README.md) 附完整证明，其余 48 份没有打包。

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

[SHA256SUMS](../SHA256SUMS) covers the two ledgers and four proof parts. It detects changes relative to this copy. It is not an external signature. The source labels are useful for matching an archive and do not imply those folders are distributed.

[SHA256SUMS](../SHA256SUMS) 覆盖两份清单和四个分卷，可检查相对本版的变化，不提供外部签名。原目录标识用于配对档案，对应目录没有打包。
