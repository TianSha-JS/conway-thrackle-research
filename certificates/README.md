# Evidence files · 证据文件

[19](CASES19.md) · [17](CASES.md) · [18](CASES18.md) · [Reproduction](../verification/README.md) · [复现指南](../verification/README.zh-CN.md)

## Order 19 · 19 点

[L19b.json](L19b.json) records the 16 bipartite candidates. Edge indices are zero-based. The keys of `rotations` are branch vertex IDs and the corresponding lists are edge IDs in counterclockwise order. `parts` starts with the class containing vertex 0. `wedge` gives the two target lengths, including targets above the W22 cutoff. [receipts19.json](receipts19.json) holds the extra computational records for D06 and T02. Both lie inside the eight W22 rows. The two proof streams can be regenerated with `--cross19`.

[L19b.json](L19b.json) 保存 16 个二分候选。边从零编号。`rotations` 的键是分支点编号，值是按逆时针排列的边号。`parts` 第一组含顶点 0。`wedge` 给出两个目标圈长，包括超过 W22 上限的情况。[receipts19.json](receipts19.json) 只列出 D06、T02 的额外计算记录。两项均在八项 W22 之内。可用 `--cross19` 重新生成两份证明。

## Order 17 · 17 点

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

## Order 18 and the induction · 18 点与逐层归纳

[L18.json](L18.json) preserves the historical roster. Its 51 records with local proofs can be joined to [receipts18.json](receipts18.json) by case ID. The remaining three carry the mode `W22` and two cycle lengths. [additional18.json](additional18.json) supplies fresh solver recipes for those same three IDs. [through16.json](through16.json) gives all 188 lower-order inputs. These two new files contain input digests only. See [W(6,13)](w_6_13/README.md) for the additional bundled proof.

[L18.json](L18.json) 原样保留历史清单。51 项本地证明对应 [receipts18.json](receipts18.json)，按编号关联。其余三项记为 `W22` 和倍增所得的两个圈长。[additional18.json](additional18.json) 为相同三个编号补充新输入。[through16.json](through16.json) 列出至多 16 点的 188 个输入。这两份新清单只记录输入信息。新增的完整随附证明见 [W(6,13)](w_6_13/README.md)。

| Field 字段 | Order 18 · 18 点的含义 |
|---|---|
| `mode`, `alt` | Full or splice encoding, strengthened prefix selector · 普通或带剪接，是否加强前缀 |
| `lobes` | Even cycle lengths after doubling · 倍增后的偶圈长度 |
| `folder`, `review` | Relative archival labels, unused by fresh solves · 归档标识，从头计算不读取 |
| `gzip`, `wires`, `verified` | Hashes of gzip proof, input definitions and original acceptance record · 压缩证明、变量表和原核验记录摘要 |
| `seed`, `solver_seconds`, `replay_ms` | Historical seed (0 for default), solver seconds and checker milliseconds · 历史种子（0 代表默认）、求解秒数与回放毫秒数 |

[SHA256SUMS](../SHA256SUMS) checks eight JSON files and 14 ordered parts. It provides integrity checking relative to this package. It carries no external signature.

[SHA256SUMS](../SHA256SUMS) 覆盖八个 JSON 文件与 14 个分卷，用于核对本版内部一致性，不含外部签名。
