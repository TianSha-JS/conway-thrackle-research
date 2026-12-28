"""Rebuild the bipartite classification before comparing with published artifacts."""
from collections import Counter
from itertools import combinations
import json
from math import atan2, dist
from pathlib import Path
from xml.etree import ElementTree as ET

from algorithms.atlas19 import BLUE, GOLD, detail, label, overview
from algorithms.bipartite19 import classify
from algorithms.guards import ready
from algorithms.gallery19 import gallery
from .cross19 import CROSS, cross_records
from .ledgers import ROOT, ROSTER, lean_list, require

SVG = "{http://www.w3.org/2000/svg}"
DIAGRAMS = "diagrams/19"
DATA = "certificates/L19b.json"
INDEX = "certificates/CASES19.md"


def check_routes(rows, receipts):
    expected = {}
    for row in rows:
        g = row["case"]
        p, q, *extra = row["lengths"]
        t = extra[0] if extra else 0
        if g.startswith("t_"):
            expected[g] = [p + q, 20 - q]
            eligible = p <= 2
        else:
            expected[g] = [20 - q + t, q]
            eligible = t <= 2
        require(row["wedge"] == expected[g] and row["w22"] == eligible,
                f"{g}: inconsistent W22 target")
    eligible = {r["case"]: r for r in rows if r["w22"]}
    require(len(eligible) == 8 and set(receipts) == CROSS <= eligible.keys(),
            "local checks must overlap the W22 subset")
    for k, v in receipts.items():
        require(v["orbit"] == eligible[k]["orbit"], f"{k}: wrong rotation")


def validate_svg(source, rows):
    """Re-read actual coordinates, segments, colors and counterclockwise orders."""
    root = ET.fromstring(source)
    groups = root.findall(f".//{SVG}g[@data-case]")
    require(len(groups) == len(rows), "wrong number of diagrams")
    for group, row in zip(groups, rows):
        key = row["case"]
        require(group.get("data-case") == key, "wrong diagram order")
        nodes = group.findall(f"{SVG}circle[@data-vertex]")
        halo = group.findall(f"{SVG}circle[@data-branch]")
        links = group.findall(f"{SVG}line")
        require(len(nodes) == 19 and len(links) == 20, f"{key}: diagram size")
        pos = {}
        for node in nodes:
            i = int(node.get("data-vertex"))
            pos[i] = (float(node.get("cx")), float(node.get("cy")))
            color = BLUE if i in row["parts"][0] else GOLD
            require(node.get("fill") == color, f"{key}: wrong diagram color at {i}")
        require(set(pos) == set(range(19)), f"{key}: missing vertices")
        require(min(dist(x, y) for x, y in combinations(pos.values(), 2)) > 39,
                f"{key}: overlapping symbols")
        branches = {str(v) for v, d in Counter(i for a in row["edges"] for i in a).items() if d > 2}
        require({h.get("data-branch") for h in halo} == set(row["rotations"]) == branches,
                f"{key}: wrong branch markers")
        rays = {int(v): [] for v in row["rotations"]}
        for e, (segment, (u, v)) in enumerate(zip(links, row["edges"])):
            require(segment.get("data-edge") == str(e) and segment.get("data-ends") == f"{u} {v}",
                    f"{key}: wrong edge label")
            ends = tuple(float(segment.get(k)) for k in ("x1", "y1", "x2", "y2"))
            require(ends == pos[u] + pos[v], f"{key}: edge {e} misses a vertex")
            for a, b in ((u, v), (v, u)):
                if a in rays:
                    x, y = pos[a]
                    xx, yy = pos[b]
                    rays[a].append((atan2(y - yy, xx - x), e))
        for v, angles in rays.items():
            order = [e for _, e in sorted(angles)]
            target = row["rotations"][str(v)]
            start = order.index(target[0])
            require(order[start:] + order[:start] == target, f"{key}: wrong rotation at {v}")


def case_table(rows):
    lines = [
        "# 19 vertices · 19 点二分候选核心",
        "",
        "[Atlas / 总图](../diagrams/19/index.svg) · [Offline gallery / 离线图册](../diagrams/19/index.html)"
        " · [JSON](L19b.json)",
        "",
        "Select a graph for a numbered SVG. A and B are the two vertex classes. "
        "Lengths count edges. The last column marks two additional computations inside the eight W22 rows.",
        "",
        "点击图名查看带顶点编号的单图。A、B 两组数是二分组的点数，长度按边计。"
        "最右列标出的两项均已计入 W22 的八项。",
        "",
        "W22 uses the cited even-wedge theorem, directly for W or after doubling for D and Θ. "
        "A dash means this release supplies no exclusion for that row. The prospective lobe lengths are shown even above the cutoff.",
        "",
        "W22 表示引用偶长共点双圈定理，W 直接适用，D、Θ 先倍增。即使超过上限也列出目标圈长。"
        "横线表示本版没有通过该栏方法排除该项。",
        "",
        "| ID | Graph / 图 | Case / 编号 | A · B | r | Lobes / 圈长 | Sum / 和 | W22 | LRAT |",
        "|:---|:---|:---|:---:|---:|:---:|---:|:---:|:---:|",
    ]
    for row in rows:
        k = row["case"]
        a, b = map(len, row["parts"])
        x, y = row["wedge"]
        lines.append(f"| {row['id']} | [{label(row)}](../{DIAGRAMS}/{k}.svg) | `{k}` "
                     f"| {a} · {b} | {row['orbit']} | {x}, {y} | {x + y} | "
                     f"{'W22' if row['w22'] else '—'} | {'LRAT' if k in CROSS else '—'} |")
    lines += ["", "The two LRAT files can be regenerated with CaDiCaL. Only receipts are included for order 19. "
              "See `proofs/nineteen.md` in the repository for the argument.",
              "", "两份 LRAT 可用 CaDiCaL 重算。19 点部分只附历史核验摘录。几何前提见仓库中的 `proofs/nineteen.zh-CN.md`。"]
    return "\n".join(lines) + "\n"


def render(rows):
    data = {"order": 19, "edge_count": 20, "parent_count": 64, "count": len(rows),
            "cores": rows}
    files = {DATA: json.dumps(data, indent=2, ensure_ascii=False) + "\n",
             INDEX: case_table(rows), f"{DIAGRAMS}/index.svg": overview(rows, CROSS),
             f"{DIAGRAMS}/index.html": gallery(rows, CROSS)}
    for row in rows:
        files[f"{DIAGRAMS}/{row['case']}.svg"] = detail(row, CROSS)
    return files


def write_files(files, base):
    for path, source in files.items():
        dest = base / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("x", encoding="utf-8", newline="\n") as out:
            out.write(source)


def verify(out=None, verbose=False):
    ready()
    require(__debug__, "assertions must be enabled. Run without -O or -OO.")
    rows = classify()
    # No stored classification or solver output enters the generation step.
    check_routes(rows, cross_records())
    src = ROSTER.with_name("Nineteen.lean").read_text(encoding="utf-8")
    require(lean_list(src, 19) == {r["case"]: r["orbit"] for r in rows},
            "Lean list differs from the reconstructed classification")
    files = render(rows)
    by_name = {r["case"]: r for r in rows}
    for rel, built in files.items():
        ready()
        saved = (ROOT / rel).read_text(encoding="utf-8")
        if rel.endswith(".svg"):
            stem = Path(rel).stem
            validate_svg(saved, rows if stem == "index" else [by_name[stem]])
        require(saved == built, f"published output differs: {rel}")
    if out is not None:
        out = Path(out)
        out.mkdir(parents=True, exist_ok=False)
        write_files(files, out)
        print(f"NEW COPY  {out}  ({len(files)} files)")
    if verbose:
        for r in rows:
            x, y = r["wedge"]
            route = "W22" if r["w22"] else "listed"
            extra = " + LRAT receipt" if r["case"] in CROSS else ""
            print(f"{r['id']}  {r['case']:14}  r={r['orbit']}  ({x:2},{y:2})  {route}{extra}")
        print("BFS + parity + chain reconstruction + even partitions + Lean source agree.")
        print("SVG PASS  16 numbered diagrams and 1 overview")
        print("W22: 8 conditional reductions, including 2 local receipts. No proof replay here.")
    print("CLASSIFICATION 19 PASS  64 candidates  16 bipartite  W=3 D=6 Theta=7")
    return rows
