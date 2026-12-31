"""Independent reproduction of the finite census. Run as a module for a blind export."""
from collections import Counter
from itertools import combinations
import json
from math import dist
from pathlib import Path
from xml.etree import ElementTree as ET

from algorithms import atlas20 as art
from algorithms.bipartite20 import classify
from algorithms.guards import ready
from .ledgers import ROOT, ROSTER, lean_list, require

DIAGRAMS = "diagrams/20"
DATA = "certificates/L20b.json"
INDEX = "certificates/CASES20.md"
SVG = "{http://www.w3.org/2000/svg}"


def check_rows(rows):
    require(len(rows) == len({r["case"] for r in rows}) == 19, "missing or repeated graph")
    ids = [f"20-{kind}{n:02d}" for kind, total in (("T", 10), ("D", 9))
           for n in range(1, total+1)]
    require([r["id"] for r in rows] == ids, "presentation IDs")
    for row in rows:
        key = row["case"]
        a, b, c = row["lengths"]
        theta = key.startswith("t_")
        require(row["n"] == 20 and row["m"] == len(row["edges"]) == a+b+c == 21, key)
        require(row["orbit"] == 0 and row["id"][3].lower() == key[0], key)
        require(key == f"{key[0]}_{a}_{b}_{c}", f"{key}: length label")
        x, y = row["wedge"]
        if theta:
            require((x, y) == (21-c, 21-b) and a <= b <= c, f"{key}: theta doubling")
            short = a
            order = {"0": [0, a, a+b], "1": [a-1, a+b-1, 20]}
        else:
            require((x, y) == (21-b+c, b) and a <= b, f"{key}: bridge doubling")
            short = c
            order = {"0": [0, a-1, a], str(a+c-1): [a+c-1, a+c, 20]}
        require(row["rotations"] == order, f"{key}: rotation record")
        require(x+y == 21+short and row["w22"] == (short == 1), f"{key}: W22 test")
        require([len(s) for s in row["parts"]] == [10, 10], f"{key}: class sizes")
        require(sorted(sum(row["parts"], [])) == list(range(20)), f"{key}: partition")
        for u, v in row["edges"]:
            require((u in row["parts"][0]) != (v in row["parts"][0]), f"{key}: color conflict")
    require(Counter(r["case"][0] for r in rows if r["w22"]) == {"t": 3, "d": 3}, "W22 split")
    require([r["id"] for r in rows if art.section(r) == "direct"] == ["20-T06", "20-T07"],
            "wrong direct exclusions")
    require(Counter(r["case"][0] for r in rows if art.section(r) == "other") ==
            {"t": 5, "d": 6}, "unexpected residual split")


def validate_svg(source, rows, numbered):
    """Read back the XML. Check the rendered segments against the edge list."""
    root = ET.fromstring(source)
    groups = root.findall(f".//{SVG}g[@data-case]")
    require(len(groups) == len(rows), "wrong number of panels")
    for panel, row in zip(groups, rows):
        key = row["case"]
        require(panel.get("data-case") == key, "wrong panel")
        verts = panel.findall(f"{SVG}circle[@data-vertex]")
        labels = panel.findall(f"{SVG}text[@data-label]")
        rings = panel.findall(f"{SVG}circle[@data-branch]")
        lines = panel.findall(f"{SVG}line")
        require(len(verts) == 20 and len(lines) == 21 and len(rings) == 2, f"{key}: dimensions")
        require(len(labels) == (20 if numbered else 0), f"{key}: label count")
        points = {}
        for e in verts:
            v = int(e.get("data-vertex"))
            points[v] = (float(e.get("cx")), float(e.get("cy")))
            expected = art.TEAL if v in row["parts"][0] else art.GOLD
            require(e.get("fill") == expected, f"{key}: color at {v}")
        require(sorted(points) == list(range(20)), f"{key}: vertex set")
        require(all(26 < x < 974 and 26 < y < 414 for x, y in points.values()), f"{key}: bounds")
        require(all(dist(p, q) > 45 for p, q in combinations(points.values(), 2)), f"{key}: overlap")
        require({e.get("data-branch") for e in rings} == set(row["rotations"]), f"{key}: branch set")
        for e in rings:
            pt = points[int(e.get("data-branch"))]
            require(pt == (float(e.get("cx")), float(e.get("cy"))), f"{key}: misplaced ring")
        for v, e in enumerate(labels):
            require(e.get("data-label") == e.text == str(v) and
                    points[v] == (float(e.get("x")), float(e.get("y"))), f"{key}: label {v}")
        counts = Counter()
        for i, (e, (u, v)) in enumerate(zip(lines, row["edges"])):
            require(e.get("data-edge") == str(i) and e.get("data-ends") == f"{u} {v}", key)
            for j, vertex in enumerate((u, v), 1):
                pt = (float(e.get(f"x{j}")), float(e.get(f"y{j}")))
                require(pt == points[vertex], f"{key}: endpoint {i}")
            counts[int(e.get("data-chain"))] += 1
        require(counts == dict(enumerate(row["lengths"])), f"{key}: chain lengths")


def case_table(rows):
    lines = [
        "# Order 20 · 20 点二分候选核心",
        "",
        "[JSON](L20b.json) · [Overview / 总览](../diagrams/20/index.svg) · "
        "[Atlas / 离线图册](../diagrams/20/index.html)",
        "",
        "Each ID opens a numbered connectivity diagram. Lengths count edges. The last two "
        "columns distinguish the numerical W22 test from the direct exclusions.",
        "",
        "点击编号打开带顶点号的示意图。长度按边计。最后两列分别记录 W22 数值条件与直接排除结果。",
        "",
        "| ID | Graph / 构型 | Key / 键 | Cycles / 圈长 | Doubled / 倍增 | Sum / 和 | W22 | Direct / 直接 |",
        "|:---|:---|:---|:---|:---|---:|:---:|:---:|",
    ]
    for r in rows:
        key = r["case"]
        x, y = r["wedge"]
        circles = ", ".join(map(str, r["cycles"]))
        direct = "[LRAT](THETAS20.md)" if key in art.DIRECT else "—"
        lines.append(f"| [{r['id']}](../{DIAGRAMS}/{key}.svg) | {art.label(r)} | `{key}` "
                     f"| {circles} | {x}, {y} | {x+y} | {'✓' if r['w22'] else '—'} | {direct} |")
    lines += [
        "",
        "All 19 records have 20 vertices, 21 edges, two parts of size 10 and rotation bit 0. "
        "A check mark denotes a conditional exclusion using doubling and W22. "
        "Two of the other 13 are excluded by direct proof. "
        "This leaves five thetas and six dumbbells outside the two routes.",
        "",
        "19 项均有 20 个顶点、21 条边，二分组各 10 点，旋转号均为 0。勾号表示借助倍增引理与 W22 "
        "可以排除。其余 13 项中有 2 项通过直接证明排除。本版剩余 5 种三路图和 6 种哑铃图。",
        "",
        "Rebuild / 重新生成",
        "",
        "~~~sh", "python -B -S reproduce.py --classify20 --out runs/census20", "~~~",
    ]
    return "\n".join(lines) + "\n"


def generate():
    """Do not open an existing answer file, Lean proof or historical ledger."""
    parent_count, rows = classify()
    check_rows(rows)
    targets = sum(r["w22"] for r in rows)
    data = dict(order=20, edge_count=21, parent_count=parent_count, count=len(rows),
                w22_targets=targets, outside_w22=len(rows)-targets, cores=rows)
    files = {DATA: json.dumps(data, indent=2) + "\n", INDEX: case_table(rows),
             f"{DIAGRAMS}/index.svg": art.overview(rows),
             f"{DIAGRAMS}/index.html": art.gallery(rows)}
    validate_svg(files[f"{DIAGRAMS}/index.svg"], rows, False)
    for row in rows:
        image = art.detail(row)
        validate_svg(image, [row], True)
        files[f"{DIAGRAMS}/{row['case']}.svg"] = image
    return data, files


def export(files, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    for rel, source in files.items():
        path = out / rel
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open("x", encoding="utf-8", newline="\n") as f:
            f.write(source)
    print(f"EXPORTED  {len(files)} files  {out}")


def compare_exports(first, second):
    """Compare two completed exports independently of the checked-in files."""
    def paths(folder):
        root = Path(folder)
        require(root.is_dir(), f"missing export directory: {root}")
        return {p.relative_to(root) for p in root.rglob("*") if p.is_file()}

    left, right = Path(first), Path(second)
    require(left.resolve() != right.resolve(), "choose two different export directories")
    names = paths(left)
    require(len(names) == 23 and names == paths(right), "export file lists differ or are incomplete")
    for rel in sorted(names):
        require((left/rel).read_bytes() == (right/rel).read_bytes(), f"export differs: {rel}")
    print("MATCH  23 files byte for byte")


def verify(out=None):
    ready()
    data, files = generate()
    rows = data["cores"]
    source = ROSTER.with_name("Twenty.lean").read_text(encoding="utf-8")
    require(lean_list(source, 20) == {r["case"]: r["orbit"] for r in rows},
            "Lean parameters differ from the reconstructed table")
    for rel, built in files.items():
        ready()
        require((ROOT / rel).read_text(encoding="utf-8") == built, f"changed file: {rel}")
    for r in rows:
        print(f"{r['id']}  {r['case']:13}  r={r['orbit']}  {str(r['wedge']):9}  "
              f"{'W22' if r['w22'] else 'outside W22'}")
    if out is not None:
        export(files, out)
    print(f"PARTITIONS + BFS PASS  {data['parent_count']} general candidates, 19 bipartite")
    print("ATLAS PASS  19 numbered SVGs, 1 overview, offline HTML, Markdown and JSON")
    print("W22 TEST  6 targets, 13 outside. External reduction assumed. No proof replay.")
    print("ATLAS LABELS  6 W22 + 2 direct + 11 remaining. For the direct proofs run --thetas20.")
    print("CLASSIFICATION 20 PASS  n=20 m=21 Theta=10 D=9 W=0 total=19")
    return rows


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new folder for a blind reconstruction")
    parser.add_argument("--compare", type=Path, metavar="DIR",
                        help="after export, compare all 23 files with an earlier export")
    args = parser.parse_args()
    _, artifacts = generate()
    export(artifacts, args.directory)
    if args.compare is not None:
        compare_exports(args.directory, args.compare)
