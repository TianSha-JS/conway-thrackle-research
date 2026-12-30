"""A self-contained bilingual, script-free gallery of the numbered diagrams."""
from collections import Counter
from .atlas19 import detail
from .dumbbells19 import TARGETS, reductions


DETAILS = {
    "t_4_4_12": "978 states · 251 orbits · 6 proofs / 978 种状态 · 251 个代表 · 6 份证明",
    "t_4_6_10": "978 states · 502 orbits · 10 proofs / 978 种状态 · 502 个代表 · 10 份证明",
    "t_4_8_8": "978 states · 251 orbits · 4 proofs / 978 种状态 · 251 个代表 · 4 份证明",
    "t_6_6_8": "14 splices · 2 smaller graphs · 1 proof / 14 个剪接位置 · 2 种短图 · 1 份目标证明"
}

STYLE = """
* { box-sizing:border-box }
body { margin:0; color:#102f46; background:#f1f6f7;
       font:16px/1.6 system-ui,"Microsoft YaHei",sans-serif }
header { color:#fff; background:#102f46; border-bottom:4px solid #f9b43d }
.wrap, main { margin:auto; width:min(1240px,94vw); padding:25px 0 }
small { font-size:13px; letter-spacing:2px; font-weight:700; color:#98e1dc }
h1 { margin:8px 0 0; line-height:1.25; font-size:clamp(24px,4vw,40px) }
h2 { font-size:clamp(16px,2.6vw,24px); margin:4px 0 0; font-weight:500 }
p { margin:.35em 0; font-size:15px }
aside { margin-bottom:20px }
main>input { position:absolute; width:1px; height:1px; opacity:0 }
label { display:inline-block; margin:0 5px 10px 0; padding:7px 13px; cursor:pointer;
        color:#153951; border-radius:24px; background:white; border:1px solid #b9d0d8;
        font-size:14px; font-weight:600 }
label:hover { background:#e1f1f2 }
input:checked + label { background:#11677e; color:white; border-color:#11677e }
input:focus-visible + label { outline:3px solid #c05b00; outline-offset:2px }
section { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,455px),1fr));
          gap:20px; margin-top:12px }
article { background:white; border-radius:15px; overflow:hidden; border:1px solid #d4e3e8;
          break-inside:avoid }
svg { width:100%; height:auto; display:block }
summary { background:#e5eff1; font-weight:600; font-size:14px; padding:10px 22px; cursor:pointer }
.details { padding:10px 22px 16px; overflow-wrap:anywhere }
.details p { font-size:14px }
code { color:#11677e; font-size:14px }
.summary { display:flex; flex-wrap:wrap; gap:12px; margin:16px 0 4px }
.summary b { border-bottom:3px solid #279289; padding:0 2px 3px; font-size:15px }
.summary b:nth-child(2) { border-color:#d38e13 }
.summary b:nth-child(3) { border-color:#8b9eb1 }
article.theta { border:2px solid #d79526 }
article.theta summary { background:#fff3d8 }
table { width:100%; border-collapse:collapse; font-size:13px; margin:12px 0 }
th,td { text-align:left; padding:5px 7px; border-bottom:1px solid #d4e3e8 }
footer { margin-top:24px; color:#46677a }
@media print { header { color:#102f46; background:white } label,main>input{display:none}
section{grid-template-columns:1fr 1fr; gap:10px} article{break-inside:avoid} }
"""


def gallery(rows, cross):
    short = reductions()
    filters = [("all", "All · 全部", 16), ("w", "W · 共点双圈", 3), ("d", "D · 哑铃", 6),
               ("t", "Θ · 三路图", 7), ("w22", "W22", 8), ("proof", "D proofs · 哑铃验证", 4),
               ("check", "Cross-checks · 交叉核验", 2), ("theta", "Θ proofs · 三路验证", 4)]
    rules = "\n".join(f"#{k}:checked ~ section article:not(.{k}) {{display:none}}"
                      for k, _, _ in filters[1:])
    output = [
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>19 · Bipartite cores / 19 点二分核心图册</title>',
        f"<style>{STYLE}{rules}</style></head><body>",
        '<header><div class="wrap"><small>TIANSHA &nbsp; / &nbsp; THRACKLES &nbsp; · &nbsp; v0.5</small>',
        '<h1>16 bipartite cores</h1><h2 lang="zh-CN">19 点二分核心图册 · 19 个顶点，20 条边</h2>',
        '</div></header><main><aside>',
        '<p>Each abstract graph has 19 vertices and 20 edges. Teal and amber mark its two parts. '
        'Rings indicate branch vertices. These diagrams do not depict thrackle drawings.</p>',
        '<p lang="zh-CN">蓝绿和琥珀色表示二分组，外圈标记分支点。图中仅展示连接关系，不表示实际缠绕画法。</p>',
        '<p>W22 marks a literature reduction. Two of those eight cases also have local LRAT records.</p>',
        '<p lang="zh-CN">W22 表示文献归约，八项中有两项另有本地 LRAT 记录。可按类型筛选，展开卡片查看分组和圈长。</p>',
        '<p>Gold borders mark the new theta cases. Expand a card for verification details.</p>',
        '<p lang="zh-CN">金色边框标出新增的四个三路图。展开卡片可查看核验依据。</p>',
        '<div class="summary"><b>8 W22 · 文献归约</b><b>4 D · 哑铃验证</b>'
        '<b>4 Θ proofs · 三路验证</b></div></aside>']
    for key, caption, count in filters:
        checked = ' checked' if key == "all" else ''
        output.append(f'<input type="radio" id="{key}" name="filter"{checked}>'
                      f'<label for="{key}">{caption} &nbsp; {count}</label>')
    output.append('<section aria-label="Cores / 核心">')
    for row in rows:
        k = row["case"]
        classes = [k[0], "w22" if row["w22"] else ("proof" if k in TARGETS else "theta")]
        if k in cross:
            classes.append("check")
        x, y = row["wedge"]
        lobes = f"{x} + {y} = {x + y} " + ("≤ 22" if row["w22"] else "&gt; 22")
        output += [f'<article class="{" ".join(classes)}">', detail(row, cross),
                   f'<details><summary>{k} &nbsp; · &nbsp; Details / 参数</summary><div class="details">',
                   '<p>Cycle lengths / 圈长 &nbsp; ' + ' · '.join(map(str, row["cycles"])) + '</p>',
                   '<p>Wedge test / 共点双圈条件 &nbsp; ' + lobes + '</p>']
        for name, part in zip("AB", row["parts"]):
            output.append(f'<p><b>{name}</b> &nbsp; <code>{", ".join(map(str,part))}</code></p>')
        if k in DETAILS:
            output.append(f'<p>{DETAILS[k]}</p>')
        if k in TARGETS:
            output.append('<table><thead><tr><th>After splice / 剪接后</th><th>Count / 数量</th>'
                          '<th>Middle edges / 中间边号</th></tr></thead><tbody>')
            for target, count in Counter(w["target"] for w in short[k]).items():
                mids = ", ".join(str(w["triple"][1]) for w in short[k] if w["target"] == target)
                desc = "C4 · 四圈" if target == "C4" else target
                output.append(f'<tr><td>{desc}</td><td>{count}</td><td>{mids}</td></tr>')
            output.append('</tbody></table><p>Edge IDs start at 0 in L19b.json. The diagram labels '
                          'vertices. / 边号从 L19b.json 的第 0 条边起算，图中数字为顶点编号。</p>')
        output.append('</div></details></article>')
    output += ['</section><footer>TianSha · MITNC-1.0 · Source available / 源码可用</footer>',
               '</main></body></html>', '']
    return "\n".join(output)
