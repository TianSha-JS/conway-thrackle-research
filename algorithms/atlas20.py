"""Deterministic, offline connectivity plates for the order-20 census.

The two rotation records are printed separately. A planar schematic of a
theta has opposite rotations, unlike the necessary order-20 rotations.
"""
from html import escape
import json
from math import cos, pi, sin
from pathlib import Path

from .atlas19 import label
from .poles20 import PLAN, partition

INK, TEAL, GOLD = "#133b41", "#00746d", "#ffcf73"
MUTED, PAPER, PALE = "#46646a", "#f6f7f2", "#e1efea"
FONT = "Segoe UI,Arial,Microsoft YaHei,sans-serif"
# Editorial metadata only. Never consulted by the classifier or the W22 test.
DIRECT = frozenset(PLAN)


def section(row):
    if row["w22"]:
        return "w22"
    return "direct" if row["case"] in DIRECT else "other"


def layout(row):
    """The 1000 by 440 plate. Coordinates are in SVG units, y downwards."""
    p, q, h = row["lengths"]
    pos = {}
    if row["case"][0] == "t":
        pos.update({0: (85, 220), 1: (915, 220)})
        v = 2
        for length, rise in ((p, 0), (q, -170), (h, 170)):
            for i in range(1, length):
                t = i / length
                x = (0.76*t + 0.12*(1-cos(pi*t))) if rise else t
                pos[v] = (85+830*x, 220+rise*sin(pi*t))
                v += 1
    else:
        # Reserve enough space on the connector even when it has nine edges.
        unit = 876 / (p + q + max(2.5, 1.55*h))
        left, right = 62+p*unit, 938-q*unit
        for i in range(h+1):
            pos[0 if i == 0 else p+i-1] = (left+(right-left)*i/h, 220)
        for tip, start, length, sign in ((left, 1, p, 1), (right, p+h, q, -1)):
            rx = length*unit/2
            ry = min(168, 1.13*rx)
            for i in range(1, length):
                t = 2*pi*i/length
                pos[start+i-1] = (tip+sign*rx*(cos(t)-1), 220-sign*ry*sin(t))
    return {v: (f"{x:.2f}", f"{y:.2f}") for v, (x,y) in pos.items()}


def chain(row, e):
    p, q, h = row["lengths"]
    if row["case"][0] == "t":
        return 0 if e < p else 1 if e < p+q else 2
    return 0 if e < p else 2 if e < p+h else 1


def text(x, y, s, size, color=INK, weight=600, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>')


def graph(row, numbered=True, transform="translate(0 0)"):
    pos = layout(row)
    items = [f'<g data-case="{row["case"]}" transform="{transform}">',
             f'<title>{row["id"]} · {label(row)}</title>']
    for i, (a, b) in enumerate(row["edges"]):
        x, y = pos[a]
        u, v = pos[b]
        items.append(f'<line data-edge="{i}" data-chain="{chain(row, i)}" data-ends="{a} {b}" '
                     f'x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{INK}" '
                     f'stroke-width="{5 if numbered else 7}"><title>e{i} · {a} — {b}</title></line>')
    for v in range(20):
        x, y = pos[v]
        at = f'cx="{x}" cy="{y}"'
        if str(v) in row["rotations"]:
            items.append(f'<circle data-branch="{v}" {at} r="24" fill="white" '
                         f'stroke="{INK}" stroke-width="4"/>')
        a = v in row["parts"][0]
        color, rim = (TEAL, TEAL) if a else (GOLD, "#925200")
        items.append(f'<circle data-vertex="{v}" {at} r="{16 if numbered else 14}" '
                     f'fill="{color}" stroke="{rim}" stroke-width="2">'
                     f'<title>{"A" if a else "B"} · {v}</title></circle>')
        if numbered:
            items.append(f'<text data-label="{v}" x="{x}" y="{y}" dy=".35em" font-size="17" '
                         f'font-weight="700" text-anchor="middle" fill="{"white" if a else INK}">{v}</text>')
    return "\n".join(items+["</g>"])


def svg(width, height, title, body, background="white"):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" font-family="{FONT}">',
        f'<title>{escape(title)}</title>',
        '<desc>Connectivity only. Teal and amber are the two parts. Rings mark degree three. '
        '仅示连接。青色与琥珀色区分两组顶点，双圈标记三度点。</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        *body, '</svg>', ''])


def detail(row):
    title = row["id"] + " · " + label(row)
    wedge = " + ".join(map(str, row["wedge"])) + " = " + str(sum(row["wedge"]))
    rotation = "     /     ".join(v + "  (" + ", ".join(map(str, ids)) + ")"
                                  for v, ids in row["rotations"].items())
    return svg(1080, 636, title, [
        '<rect width="1080" height="8" fill="#00746d"/>',
        text(40, 63, row["id"], 26, TEAL, 700),
        text(200, 65, label(row), 37, INK, 700),
        text(1040, 60, "20 vertices · 21 edges     /     20 点 · 21 边", 21, MUTED, 500, "end"),
        '<path d="M40 91H1040" stroke="#ccdcd8" stroke-width="2"/>',
        graph(row, True, "translate(40 88)"),
        '<rect y="534" width="1080" height="102" fill="#f1f6f3"/>',
        text(40, 573, "CCW · 逆时针边号     " + rotation, 20),
        text(1040, 573, "W22    " + wedge if row["w22"] else wedge + " > 22",
             20, TEAL if row["w22"] else MUTED, 700, "end"),
        text(40, 610, "Connectivity only · 仅示连接关系", 19, MUTED, 500),
        *([text(540, 610, "LRAT · 直接排除", 19, "#784318", 700, "middle")]
          if section(row) == "direct" else []),
        text(1040, 610, "A  ·  %d       B  ·  %d       ◎  degree 3 / 三度点" %
             tuple(map(len, row["parts"])), 18, MUTED, 500, "end")
    ])


def overview(rows):
    body = [text(48, 70, "Bipartite cores   /   二分候选核心", 44, INK, 700),
            text(1792, 66, "20 V    ·    21 E      /      10 Θ   +   9 D", 32, TEAL, 700, "end")]
    for i, row in enumerate(rows):
        x, y = 36 + (i % 4)*446, 110 + (i//4)*260
        body += [f'<rect x="{x}" y="{y}" width="430" height="242" rx="15" fill="white" '
                 'stroke="#d3e1dc" stroke-width="2"/>',
                 text(x+20, y+42, row["id"], 24, TEAL, 700),
                 text(x+144, y+42, label(row), 26, INK, 650)]
        if row["w22"]:
            body.append(text(x+410, y+41, "W22", 22, TEAL, 700, "end"))
        elif section(row) == "direct":
            body.append(text(x+410, y+41, "LRAT", 22, "#854319", 700, "end"))
        body.append(graph(row, False, f"translate({x+10} {y+53}) scale(.41)"))
    body += ['<rect x="1374" y="1150" width="430" height="242" rx="15" fill="#133b41"/>',
             text(1404, 1200, "19   =   6   +   2   +   11", 32, GOLD, 700),
             text(1404, 1252, "6 W22 · 文献归约", 24, "white"),
             text(1404, 1300, "2 LRAT · 直接排除", 24, "white"),
             text(1404, 1348, "11 remaining · 本版其余", 24, "white")]
    return svg(1840, 1426, "Order 20 · 19 bipartite cores · 二分候选核心", body, PAPER)


def gallery(rows):
    """All graphs, metadata, styles and scripts are embedded in one file."""
    src = Path(__file__).with_name("gallery20.html.in").read_text(encoding="utf-8")
    data = []
    for r in rows:
        entry = dict(r, group=section(r), label=label(r), svg=detail(r))
        if section(r) == "direct":
            parents, leaves = partition(r["case"])
            entry["proof"] = dict(parents=parents, leaves=leaves)
        data.append(entry)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return src.replace("/*__CORES__*/[]", payload)
