# Four theta graphs · 19 点三路图

[English](../proofs/thetas.md) · [中文](../proofs/thetas.zh-CN.md) · [All 16 / 全表](CASES19.md) · [Input records / 输入](thetas19.json) · [27-bit representatives / 代表](poles19.json)

A stream ID selects one shard. Intervals are zero-based, with the right endpoint excluded. Raw counts expand the orbits. The last two columns give historical clause and action counts. Only the input digest must match a fresh run. One shard alone gives a partial result.

可按证明编号选取一个分片。代表区间从零起算，左闭右开。原状态数按轨道展开。末两列为历史子句数和动作数。新求解须匹配输入摘要，推导允许不同。单片通过仅表示局部结果。

~~~sh
python -B reproduce.py --audit19 --only T05
python -B reproduce.py --bipartite19 --only t_4_6_10-g03
python -B reproduce.py --bipartite19 --only T07
~~~

| ID | Stream / 证明编号 | Orbit interval / 代表 | Raw / 原状态 | Clauses / 子句 | Actions / 动作 |
|---|---|---:|---:|---:|---:|
| T04 | `t_4_4_12-g00` | [0, 41) | 164 | 717766 | 4892623 |
| T04 | `t_4_4_12-g01` | [41, 83) | 166 | 717957 | 5976255 |
| T04 | `t_4_4_12-g02` | [83, 125) | 168 | 717871 | 2812286 |
| T04 | `t_4_4_12-g03` | [125, 167) | 158 | 717871 | 2358634 |
| T04 | `t_4_4_12-g04` | [167, 209) | 158 | 718086 | 2490940 |
| T04 | `t_4_4_12-g05` | [209, 251) | 164 | 717871 | 2906365 |
| T05 | `t_4_6_10-g00` | [0, 50) | 100 | 717990 | 4886086 |
| T05 | `t_4_6_10-g01` | [50, 100) | 99 | 718143 | 6623865 |
| T05 | `t_4_6_10-g02` | [100, 150) | 97 | 718143 | 3381950 |
| T05 | `t_4_6_10-g03` | [150, 200) | 95 | 718194 | 2880171 |
| T05 | `t_4_6_10-g04` | [200, 251) | 98 | 718270 | 2831688 |
| T05 | `t_4_6_10-g05` | [251, 301) | 99 | 718143 | 5773226 |
| T05 | `t_4_6_10-g06` | [301, 351) | 100 | 718143 | 2877445 |
| T05 | `t_4_6_10-g07` | [351, 401) | 98 | 718143 | 2830007 |
| T05 | `t_4_6_10-g08` | [401, 451) | 98 | 718245 | 3043064 |
| T05 | `t_4_6_10-g09` | [451, 502) | 94 | 718166 | 6603055 |
| T06 | `t_4_8_8-f00` | [0, 62) | 248 | 718295 | 5203319 |
| T06 | `t_4_8_8-f01` | [62, 125) | 250 | 718444 | 6118030 |
| T06 | `t_4_8_8-f02` | [125, 188) | 238 | 718508 | 4323750 |
| T06 | `t_4_8_8-f03` | [188, 251) | 242 | 718636 | 2740849 |
| T07 | `t_6_6_8` | — | — | 718056 | 15257147 |

T07 has a single target with 14 splices. It first needs two direct proofs from [L17](L17.json). The 21 target records total 96,810,755 actions. Including the two supports gives 105,177,182.

T07 只有一份目标输入，涉及 14 个剪接位置。先重算 [L17](L17.json) 中的两项直接证明。21 份目标的历史动作总数为 96,810,755，计入两个支撑算例后为 105,177,182。

| Support / 支撑 | Occurrences / 次数 | Clauses / 子句 | Actions / 动作 |
|---|---:|---:|---:|
| Θ(4,6,8) · `t_4_6_8` | 8 | 351,093 | 3,287,912 |
| Θ(6,6,6) · `t_6_6_6` | 6 | 350,845 | 5,078,515 |
