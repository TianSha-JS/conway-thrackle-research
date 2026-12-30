"""Cross-check the counted classes, actual order-19 subgraphs and published SVGs."""
from collections import Counter
from itertools import combinations
from math import dist
from pathlib import Path
import sys
from xml.etree import ElementTree as ET

from algorithms.atlas22 import plate
from algorithms.extremes22 import classify, edge, segments
from algorithms.guards import ready
from .classification import verify as verify19, write_files
from .ledgers import ROOT, require

SVG = "{http://www.w3.org/2000/svg}"


def validate(source, row, after):
    root = ET.fromstring(source)
    group = root.find(f"{SVG}g[@id='graph']")
    paths = row["paths"]
    drop = paths[row["deletion"]]
    omitted = set(drop[1:-1]) if after else set()
    xyz = {}
    for node in group.findall(SVG + "circle"):
        v = node.attrib["data-vertex"]
        require(v not in xyz and node.get("data-state") == ("removed" if v in omitted else "kept"),
                "SVG vertex state or duplicate")
        xyz[v] = tuple(int(node.get(c)) for c in ("cx", "cy"))
    require(set(xyz) == {v for p in paths for v in p}, "SVG vertex set")
    require(all(dist(xyz[a], xyz[b]) >= 40 for a, b in combinations(xyz, 2)), "overlapping labels")
    kept, deleted = [], []
    for line in group.findall(SVG + "line"):
        a, b = line.attrib["data-edge"].split("-")
        line_xy = tuple(int(line.get(c)) for c in ("x1", "y1", "x2", "y2"))
        require(xyz[a] + xyz[b] == line_xy, "SVG endpoint")
        gone = line.get("data-state") == "removed"
        require(gone == bool(line.get("stroke-dasharray")), "SVG deletion style")
        (deleted if gone else kept).append(edge(a, b))
    require(Counter(deleted) == Counter(segments([drop]) if after else []), "wrong deletion")
    require(Counter(kept + deleted) == Counter(segments(paths)), "wrong SVG edges")
    require({v for e in kept for v in e} == set(xyz) - omitted, "wrong survivor vertices")


def render(rows):
    files = {}
    for kind, row in rows.items():
        for after in (False, True):
            name = kind + ("-" + row["id"].lower() if after else "")
            data = plate(kind, row, after)
            validate(data, row, after)
            files[f"diagrams/22/{name}.svg"] = data
    return files


def verify(out=None, *, generate=False):
    ready()
    require(__debug__, "assertions must be enabled")
    census = verify19()
    rows = classify()
    targets = {r["id"]: r["case"] for r in census if not r["w22"]}
    for kind, row in rows.items():
        require(row["case"] == targets[row["id"]], "missing order-19 target")
        line = "-".join(row["paths"][row["deletion"]])
        print(f'{kind}  labelled={row["labelled"]}  delete {line}  ->  {row["id"]} {row["case"]}')
        print("  image of 0..18:", *row["image"])
    files = render(rows)
    if not generate:
        for name, svg in files.items():
            require((ROOT / name).read_bytes() == svg.encode("utf-8"), "changed " + name)
    if out is not None:
        out = Path(out)
        out.mkdir(parents=True, exist_ok=False)
        write_files(files, out)
    if generate:
        print("EXPORT 22  four diagrams generated without reading existing 22-vertex SVGs")
    else:
        print("CLASSIFICATION 22 PASS  m=24 L=4 k=6  2 classes  4 diagrams  T06 + D05")
    return census


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -B -m verification.extremes NEW_DIRECTORY")
    verify(sys.argv[1], generate=True)
