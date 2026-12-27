# 54 cores at order 18 · 18 点的 54 个候选核心

[Results](../RESULTS.md) · [验证结果](../RESULTS.zh-CN.md) · [Historical ledger / 原清单](L18.json) · [51 receipts / 核验摘录](receipts18.json) · [3 inputs / 新输入](additional18.json)

Lengths count edges. Each ID works with <code>python -B -m verification audit --case ID</code>. Columns for clauses and encoding refer to the fresh run. The last two columns describe the 51 historical LRAT replays. A dash marks a literature reduction with a new solver input and no historical proof file. [Bundled example](w_6_13/README.md).

参数表示边数。把编号代入 <code>python -B -m verification audit --case ID</code> 即可审计输入。子句与编码列对应新版计算路径，后两列只统计历史回放。横线表示原清单引用文献，本版新增求解输入，未收录历史证明。[随附示例](w_6_13/README.md)。

**base** ordinary four-edge clauses / 普通四边式 · **alt** strengthened / 加强四边式 · **+S** three-edge splice, requires H16 / 加剪接条件，需先排除 16 点及以下。

| ID 编号 | Rotation 旋转 | Historical 原依据 | Fresh 新编码 | Clauses 子句 | LRAT actions 历史动作 | Solver s 历史求解秒 |
|:--|--:|:--|:--|--:|--:|--:|
| t_1_2_16 | 1 | direct / 直接 | alt | 570204 | 13603990 | 15810 |
| t_1_4_14 | 1 | direct / 直接 | alt | 568549 | 7372672 | 5016 |
| t_1_5_13 | 0 | direct / 直接 | alt | 568518 | 4720691 | 5847 |
| t_1_6_12 | 1 | direct / 直接 | alt | 568487 | 5591446 | 4241 |
| t_1_7_11 | 0 | direct / 直接 | base | 453980 | 3275437 | 2638 |
| t_1_8_10 | 1 | direct / 直接 | alt | 568425 | 4892433 | 4023 |
| t_1_9_9 | 0 | direct / 直接 | base | 453918 | 3596151 | 2809 |
| t_2_3_14 | 1 | direct / 直接 | alt | 568912 | 12328514 | 22722 |
| t_2_4_13 | 1 | direct / 直接 | alt | 568913 | 3456360 | 2919 |
| t_2_5_12 | 1 | direct / 直接 | alt | 568914 | 7389029 | 10833 |
| t_2_6_11 | 1 | direct / 直接 | alt | 568915 | 5239612 | 5398 |
| t_2_7_10 | 1 | direct / 直接 | alt | 568916 | 6031654 | 9274 |
| t_2_8_9 | 1 | H16 + splice | alt+S | 569957 | 5061236 | 5067 |
| t_3_3_13 | 0 | W22 | alt+S | 569740 | — | — |
| t_3_4_12 | 1 | H16 + splice | alt+S | 569741 | 10250244 | 15870 |
| t_3_5_11 | 0 | direct / 直接 | base | 453584 | 6788743 | 6006 |
| d_3_6_10 | 0 | direct / 直接 | alt | 570212 | 3010413 | 2470 |
| t_3_6_10 | 1 | H16 + splice | alt+S | 569743 | 6009868 | 3145 |
| t_3_7_9 | 0 | direct / 直接 | base | 453518 | 7134527 | 6406 |
| d_3_8_8 | 0 | direct / 直接 | alt | 570286 | 5801450 | 6144 |
| t_3_8_8 | 1 | H16 + splice | alt+S | 569745 | 5925042 | 8409 |
| d_3_10_6 | 0 | direct / 直接 | alt | 570360 | 6533389 | 8255 |
| d_3_12_4 | 0 | direct / 直接 | alt | 570434 | 5914937 | 3565 |
| d_3_14_2 | 0 | direct / 直接 | alt | 570688 | 7021366 | 7021 |
| w_3_16 | 0 | direct / 直接 | alt | 563894 | 13390698 | 15701 |
| t_4_4_11 | 1 | H16 + splice | alt+S | 569703 | 7152993 | 10159 |
| t_4_5_10 | 1 | direct / 直接 | alt | 568664 | 9938921 | 18653 |
| t_4_6_9 | 1 | direct / 直接 | alt | 568665 | 6990886 | 8010 |
| t_4_7_8 | 1 | direct / 直接 | alt | 568666 | 6019895 | 10874 |
| t_5_5_9 | 0 | direct / 直接 | alt | 568626 | 11793290 | 23520 |
| d_5_6_8 | 0 | direct / 直接 | alt | 568313 | 4000095 | 2901 |
| t_5_6_8 | 1 | direct / 直接 | alt | 568627 | 7469874 | 4110 |
| t_5_7_7 | 0 | direct / 直接 | alt | 568628 | 11302077 | 9852 |
| d_5_8_6 | 0 | direct / 直接 | alt | 568387 | 5662560 | 6528 |
| d_5_10_4 | 0 | direct / 直接 | alt | 568461 | 5780604 | 7174 |
| d_5_12_2 | 0 | direct / 直接 | alt | 568715 | 5411459 | 5734 |
| w_5_14 | 0 | direct / 直接 | alt | 562357 | 5978297 | 6119 |
| d_6_6_7 | 0 | direct / 直接 | alt | 568314 | 2258511 | 1994 |
| t_6_6_7 | 1 | direct / 直接 | alt | 568589 | 9448407 | 12287 |
| d_6_7_6 | 0 | direct / 直接 | alt | 568351 | 3776393 | 3101 |
| d_6_8_5 | 0 | direct / 直接 | base | 452814 | 2426268 | 1486 |
| d_6_9_4 | 0 | direct / 直接 | alt | 568425 | 2736861 | 3174 |
| d_6_10_3 | 0 | W22 | alt+S | 569307 | — | — |
| d_6_11_2 | 0 | direct / 直接 | alt | 568679 | 2429822 | 2825 |
| d_6_12_1 | 0 | direct / 直接 | alt | 568250 | 2528367 | 3216 |
| w_6_13 | 0 | direct / 直接 | alt | 562325 | 2538184 | 1206 |
| d_7_8_4 | 0 | direct / 直接 | alt | 568389 | 5564071 | 5656 |
| d_7_10_2 | 0 | direct / 直接 | alt | 568643 | 5462371 | 7882 |
| w_7_12 | 0 | direct / 直接 | alt | 562293 | 4580758 | 5155 |
| d_8_8_3 | 0 | direct / 直接 | base | 452748 | 2711430 | 1895 |
| d_8_9_2 | 0 | direct / 直接 | alt | 568607 | 3061071 | 2998 |
| d_8_10_1 | 0 | W22 | alt+S | 569042 | — | — |
| w_8_11 | 0 | direct / 直接 | alt | 562261 | 2394094 | 2582 |
| w_9_10 | 0 | direct / 直接 | alt | 562229 | 3358472 | 4141 |
