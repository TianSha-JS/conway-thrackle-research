"""Deterministic SVG and offline HTML. Only derived coverage and public receipts enter the atlas."""
import json
from pathlib import Path

from .theta21 import CASE, H, mapping
from .theta19 import paths

COLORS = ("#aa491a", "#006e68", "#4059a4")
UPPER = [(110, 116), (179, 73), (269, 47), (371, 33), (480, 28),
         (589, 33), (691, 47), (781, 73), (850, 116)]
POINTS = [(62, 190), (898, 190), (480, 190)] + UPPER + [(x, 380-y) for x, y in UPPER]


def graph():
    edges, _ = CASE.make()
    assert len(set(POINTS)) == CASE.n
    out = ['<svg id="theta" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 380" '
           'role="img" aria-labelledby="graphTitle graphDesc">',
           '<title id="graphTitle">Θ(2,10,10) · 21 vertices / 21 点三路图</title>',
           '<desc id="graphDesc">Three paths between 0 and 1. Incidence only. '
           '从 0 到 1 的三条路。仅示意连接关系。</desc>']
    for j, arm in enumerate(paths(CASE)):
        for i in arm:
            a, b = edges[i]
            (x, y), (r, s) = POINTS[a], POINTS[b]
            out.append(f'<line data-e="{i}" x1="{x}" y1="{y}" x2="{r}" y2="{s}" '
                       f'stroke="{COLORS[j]}" stroke-width="5" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(POINTS):
        dot = "#14393f" if i < 2 else "#fffefa"
        ink = "#ffffff" if i < 2 else "#153940"
        out.append(f'<g data-v="{i}" transform="translate({x} {y})">'
                   f'<circle r="{20 if i<2 else 16}" fill="{dot}" stroke="#14393f" stroke-width="2.4"/>'
                   f'<text y="5.5" text-anchor="middle" fill="{ink}" '
                   f'font-family="Arial, sans-serif" font-size="16" font-weight="bold">{i}</text></g>')
    return "\n".join(out + ["</svg>"])


def plate():
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 582" width="1024" height="582" '
           'font-family="Segoe UI, Microsoft YaHei, sans-serif" fill="#14393f" role="img">',
           '<title>Θ(2,10,10) · Incidence diagram / 构型示意图</title>',
           '<rect width="1024" height="582" rx="18" fill="#fffefa"/>',
           '<text x="44" y="54" font-size="32" font-weight="700">Θ(2,10,10)</text>',
           '<text x="980" y="50" text-anchor="end" font-size="18">21 vertices / 点'
           '　·　22 edges / 边</text>',
           '<path d="M44 76H980 M44 490H980" stroke="#cdded9" fill="none"/>',
           graph().replace('<svg id=', '<svg x="32" y="93" width="960" height="380" id=')]
    for a, name, y in [(0, 'A   ·   2', 251), (1, 'B   ·   10', 192), (2, 'C   ·   10', 409)]:
        out.append(f'<text x="512" y="{y}" fill="{COLORS[a]}" text-anchor="middle" '
                   f'font-size="19" font-weight="700">{name}</text>')
    out += ['<text x="44" y="524" font-size="17" font-weight="600">A + B = 12　 ·　 A + C = 12</text>',
            '<text x="980" y="524" text-anchor="end" font-size="16">Shared path / 共用路径　0 → 2 → 1</text>',
            '<text x="44" y="555" font-size="15" fill="#4d686a">Vertex labels only. Incidence diagram, '
            'no crossing information.　数字为点号，仅示意连接关系。</text>', '</svg>']
    return "\n".join(out) + "\n"


def gallery(meta, blocks, windows):
    template = Path(__file__).with_name("gallery21.html.in").read_text(encoding="utf-8")
    assert template.count("@@SVG@@") == template.count("@@DATA@@") == 1
    data = dict(edges=CASE.make()[0], points=POINTS, arms=paths(CASE), poles=H,
                windows=windows, blocks=blocks, tags=[mapping(H, tag) for tag in meta["keys"]],
                receipts=meta["receipts"], support=meta["support"])
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":"))
    assert "<" not in payload
    return template.replace("@@SVG@@", graph()).replace("@@DATA@@", payload)


def index(meta, blocks):
    out = ["# Θ(2,10,10) · Proof index / 证明清单", "",
           "[Proof](../proofs/theta21.md) · [证明](../proofs/theta21.zh-CN.md) · "
           "[Guide](../verification/README.md) · [复现](../verification/README.zh-CN.md) · "
           "[Atlas / 图册](../diagrams/21/index.html) · [JSON](theta21.json)", "",
           "## 16 target inputs / 16 份目标输入", "",
           "Pass a leaf ID to --only. Each digest below is the start of a CNF SHA-256. "
           "Counts come from historical LRAT replays. Re-solving may change the proofs.", "",
           "用 --only 选择一行。摘要为 CNF 的 SHA-256 前缀。动作数来自历史 LRAT 回放，新证明可以不同。", "",
           "| ID | Star / 代表 | Branch / 子片 | Seed / 种子 | Clauses / 子句 | Actions / 动作 | CNF (16) |",
           "|---|---:|---|---:|---:|---:|---|"]
    for r in meta["receipts"]:
        out.append(f"| {r['stream']} | {r['star']:02} | {r['branch'] or '—'} | {r['seed']} | "
                   f"{r['clauses']:,} | {r['steps']:,} | {r['cnf'][:16]} |")
    out += ["", "**102,331,212** historical actions / 历史核验动作。", "",
            "The independent route also requires a fresh direct T03 proof. No historical T03 LRAT is claimed. "
            "The other route uses doubling and W22 for T03.", "",
            "独立路线另需直接求解并回放 T03，其余路线用倍增与 W22 排除 T03。T03 没有随附历史证明回执。", "",
            "## 52 words → 14 orbits / 52 个状态与 14 个轨道", "",
            "Each line starts with the least word. S09 branches on two additional bits. "
            "Their orbits are {00}, {01,10} and {11}. Branches do not duplicate the parent in the count.", "",
            "每行首项为代表。S09 再按两个新位分为 {00}、{01,10}、{11}，父项不重复计数。", "",
            "| Star / 代表 | Size / 大小 | Words / 状态 |", "|---|---:|---|"]
    for i, group in enumerate(blocks):
        out.append(f"| S{i:02} | {len(group)} | " + " · ".join(chr(96)+s+chr(96) for s in group) + " |")
    out += ["", "## Bit order / 位序", "",
            "Original edge IDs, zero based. s(i,j) = positive crossing. o(i,j,k) = j before k on i.", "",
            "原图边号从 0 起。s 表示交号为正，o 表示沿 i 先遇 j 后遇 k。", "",
            "~~~text"]
    for i, t in enumerate(meta["keys"]):
        op, *ids = mapping(H, t)
        out.append(f"{i+1:02}  {op}({','.join(map(str,ids))})")
    return "\n".join(out + ["~~~", ""])
