"""Four reproducible, bilingual connectivity diagrams for the 22-vertex bound."""
from .atlas19 import BLUE, GOLD, INK, MUTED, PAPER

TEAL = "#087463"
RUST = "#a64328"
WHITE = "#ffffff"
FONT = "Segoe UI,Arial,Microsoft YaHei,PingFang SC,Noto Sans CJK SC,sans-serif"


def layout(kind, paths):
    if kind == "k4":
        pos = dict(A=(88, 522), B=(872, 522), C=(480, 124), D=(480, 340))
        bends = []
    else:
        pos = dict(A=(236, 136), B=(236, 510), C=(724, 136), D=(724, 510))
        bends = [[(x + sign*114, 190), (x + sign*166, 323), (x + sign*114, 456)]
                 for x in (236, 724) for sign in (-1, 1)]
    for i, p in enumerate(paths):
        a, b = pos[p[0]], pos[p[-1]]
        mid = bends[i] if i < len(bends) else [
            tuple((a[d]*(4-j) + b[d]*j + 2)//4 for d in (0, 1)) for j in (1, 2, 3)]
        pos.update(zip(p[1:-1], mid, strict=True))
    return pos


def plate(kind, row, after):
    paths = row["paths"]
    pos = layout(kind, paths)
    cut = row["deletion"]
    drop = paths[cut]
    removed = set(drop[1:-1]) if after else set()
    tag = '01' if kind == "k4" else '02'
    title = ("K₄ subdivision  /  K₄ 细分图" if kind == "k4" else
             "Two doubled pairs  /  双平行对型")
    if after:
        title = "T06   Θ(4, 8, 8)" if kind == "k4" else "D05   D(8, 8, 4)"
    counts = "19 V   ·   20 E" if after else "22 V   ·   24 E"
    action = (f"Delete {drop[0]}–{drop[-1]}  /  删除整条链" if after else
              "6 chains × 4 edges  /  六条链各长四")
    hint = "Kept  /  保留" if after else "Branch  /  分支点"
    alt = "Deleted  /  删除" if after else "Internal  /  内点"
    desc = ("The dashed chain and hollow nodes are excluded. 虚线与空心内点不计入子图。"
            if after else "Four branch vertices and eighteen internal vertices. 四个分支点和十八个内点。")

    def label(x, y, s, size=19, color=INK, weight=600, align="start"):
        return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                f'text-anchor="{align}" fill="{color}">{s}</text>')

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 632" '
           f'width="960" height="632" role="img" aria-labelledby="title desc" font-family="{FONT}">',
           f'<title id="title">{title} · {counts}</title>',
           f'<desc id="desc">{desc} Connectivity only. 仅表示连接关系。</desc>',
           f'<rect width="960" height="632" rx="21" fill="{WHITE}"/>',
           f'<rect x="1" y="1" width="958" height="630" rx="20" stroke="#c7d9df" stroke-width="2" fill="none"/>',
           f'<rect x="25" y="22" width="74" height="40" rx="9" fill="{INK}"/>',
           label(62, 49, tag + ('b' if after else 'a'), 20, WHITE, 700, "middle"),
           label(119, 51, title, 26, INK, 700), label(926, 49, counts, 21, BLUE, 700, "end"),
           '<path d="M26 81H934" stroke="#d7e4e8" stroke-width="2"/>',
           f'<g id="graph" data-plate="{kind}" data-view="{"kept" if after else "full"}">']
    for i, path in enumerate(paths):
        faded = after and i == cut
        color = RUST if faded else (TEAL if after else BLUE)
        style = ' stroke-dasharray="9 9"' if faded else ''
        for a, b in zip(path, path[1:]):
            (x, y), (u, v) = pos[a], pos[b]
            svg.append(f'<line data-edge="{a}-{b}" data-chain="{i}" data-state="{"removed" if faded else "kept"}" '
                       f'x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" '
                       f'stroke-width="{4 if faded else 5}"{style}/>')
    for v, (x, y) in pos.items():
        branch = v.isalpha()
        gone = v in removed
        fill = WHITE if gone or not branch else GOLD
        color = RUST if gone else (INK if branch else (TEAL if after else BLUE))
        svg.append(f'<circle data-vertex="{v}" data-state="{"removed" if gone else "kept"}" '
                   f'cx="{x}" cy="{y}" r="{20 if branch else 15}" fill="{fill}" '
                   f'stroke="{color}" stroke-width="3"/>')
        svg.append(label(x, y+(7 if branch else 5), v, 20 if branch else 15, color, 700, "middle"))
    svg += ['</g>', f'<rect x="17" y="565" width="926" height="52" rx="12" fill="{PAPER}"/>',
            label(35, 598, action, 19, INK, 600)]
    if after:
        svg += [f'<path d="M475 591h40" stroke="{TEAL}" stroke-width="5"/>',
                f'<path d="M695 591h40" stroke="{RUST}" stroke-width="4" stroke-dasharray="8 6"/>']
    else:
        svg += [f'<circle cx="495" cy="591" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>',
                f'<circle cx="715" cy="591" r="9" fill="{WHITE}" stroke="{BLUE}" stroke-width="2"/>']
    svg += [label(530, 598, hint, 18, MUTED), label(750, 598, alt, 18, MUTED), '</svg>']
    return "\n".join(svg) + "\n"
