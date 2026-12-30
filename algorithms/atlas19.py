"""Deterministic SVG diagrams. Every drawn segment is one edge from Case.make()."""
from html import escape
from .dumbbells19 import TARGETS
from math import cos, pi, sin

INK = "#102f46"
BLUE = "#11677e"
GOLD = "#f9b43d"
MUTED = "#46677a"
PAPER = "#f1f6f7"
FONT = "Inter,Segoe UI,Arial,Helvetica,sans-serif"


def label(row):
    symbol = {"w": "W", "d": "D", "t": "Θ"}[row["case"][0]]
    return f"{symbol}({', '.join(map(str, row['lengths']))})"


def layout(row):
    """Vertex coordinates in the 1000 × 360 plotting rectangle, y downwards."""
    pos = {}
    kind = row["case"][0]
    if kind == "t":
        # The shortest path is central, then the upper and lower paths.
        pos = {0: (82, 180), 1: (918, 180)}
        vertex = 2
        for length, rise in zip(row["lengths"], [0, -145, 145]):
            for k in range(1, length):
                z = k / length
                pos[vertex] = (82 + 836*z, 180 + rise*4*z*(1-z))
                vertex += 1
    else:
        p, q, *extra = row["lengths"]
        bridge = extra[0] if extra else 0
        unit = 858 / (p + q + 1.6*bridge)
        left, right = 71 + p*unit, 929 - q*unit

        def loop(tip, step, start, count, direction):
            rx = count*unit/2
            ry = min(144, rx*1.13)
            for i in range(1, count):
                t = 2*pi*i/count
                pos[start+i-1] = (tip + direction*rx*(cos(t)-1), 180-direction*ry*sin(t))
            pos[step] = (tip, 180)

        loop(left, 0, 1, p, 1)
        for k in range(1, bridge):
            pos[p+k-1] = (left + (right-left)*k/bridge, 180)
        loop(right, p + bridge - 1 if bridge else 0, p + bridge, q, -1)
    return {v: (round(x, 2), round(y, 2)) for v, (x, y) in pos.items()}


def text(x, y, value, size, color=INK, align="start", weight=600):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'text-anchor="{align}" font-weight="{weight}">{escape(str(value))}</text>')


def frame(width, height, title, body, bg=PAPER):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="{FONT}" role="img">',
        f'<title>{escape(title)}</title>',
        '<desc>Abstract graph only. Colors mark the two parts. Rings mark branch vertices. '
        '连接示意。两色表示二分组，外圈表示分支点。</desc>',
        f'<rect width="{width}" height="{height}" fill="{bg}"/>',
        *body, '</svg>', ''])


def graph(row, numbered, transform):
    pos = layout(row)
    u = row["case"]
    body = [f'<g data-case="{u}" transform="{transform}">',
            f'<title>{row["id"]} · {label(row)}</title>']
    width = 5 if numbered else 6
    for e, (a, b) in enumerate(row["edges"]):
        x, y = pos[a]
        x2, y2 = pos[b]
        body.append(f'<line data-edge="{e}" data-ends="{a} {b}" '
                    f'x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                    f'stroke="{INK}" stroke-width="{width}"/>')
    for v in range(19):
        a = v in row["parts"][0]
        x, y = pos[v]
        cx, cy = f"{x:.2f}", f"{y:.2f}"
        attrs = f'cx="{cx}" cy="{cy}"'
        if str(v) in row["rotations"]:
            radius = 22 if numbered else 21
            body.append(f'<circle data-branch="{v}" {attrs} r="{radius}" fill="white" '
                        f'stroke="{INK}" stroke-width="4"/>')
        fill = BLUE if a else GOLD
        border = BLUE if a else "#924212"
        radius = 15 if numbered else 12
        body.append(f'<circle data-vertex="{v}" {attrs} r="{radius}" fill="{fill}" '
                    f'stroke="{border}" stroke-width="2"><title>{v} · {"A" if a else "B"}</title></circle>')
        if numbered:
            body.append(text(cx, f"{y+6:.2f}", v, 17, "#ffffff" if a else INK, "middle", 700))
    body.append('</g>')
    return "\n".join(body)


def head(row, x, y, mult, cross):
    badge = "W22 + LRAT" if row["case"] in cross else ("W22" if row["w22"] else "")
    if row["case"] in TARGETS:
        badge = "LRAT  v0.4"
    elif not row["w22"]:
        badge = "LRAT  v0.5"
    out = [text(x, y, row["id"], int(19*mult), BLUE, weight=700),
           text(x + int(64*mult), y, label(row), int(26*mult), weight=700)]
    if badge:
        out.append(text(x+int(446*mult), y, badge, int(16*mult), "#755013", "end", 700))
    return out


def detail(row, cross):
    parts = row["parts"]
    body = [*head(row, 56, 68, 2, cross),
            '<path d="M56 96H944" stroke="#d4e3e8" stroke-width="2"/>',
            graph(row, True, "translate(0 120)"),
            '<path d="M56 503H944" stroke="#d4e3e8" stroke-width="2"/>',
            text(56, 548, f"A   ·   {len(parts[0])}", 24, BLUE, weight=700),
            text(199, 548, f"B   ·   {len(parts[1])}", 24, "#904c07", weight=700),
            text(505, 548, f"r = {row['orbit']}", 23, MUTED, "middle"),
            text(944, 548, "|V| = 19     |E| = 20", 23, INK, "end")]
    return frame(1000, 588, f"{label(row)} · {row['case']}", body, "#ffffff")


def overview(rows, cross):
    body = ['<rect width="1100" height="114" fill="#102f46"/>',
            text(39, 52, "BIPARTITE   /   19", 30, "#ffffff", weight=700),
            text(40, 86, "|V| = 19     |E| = 20     ·     16 cores    ·    v0.5", 19, "#c4e0e6"),
            text(1060, 68, "3 W    +    6 D    +    7 Θ", 29, "#ffffff", "end", 600)]
    for i, row in enumerate(rows):
        x, y = 24 + i % 2 * 536, 138 + i // 2 * 259
        body.extend([f'<rect x="{x}" y="{y}" width="516" height="241" rx="14" '
                     'fill="white" stroke="#d8e5e8" stroke-width="1.5"/>',
                     *head(row, x+31, y+43, 1, cross),
                     graph(row, False, f"translate({x+13} {y+54}) scale(0.49)")])
    return frame(1100, 2216, "16 bipartite cores · 19 点二分图的 16 种候选核心", body)
