"""Rebuild row and octagon tables, check slacks and compare the distributable atlas."""
import csv
import io
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

from algorithms.face_rows import LENGTHS, octagons, rows
from algorithms.guards import ready
from .integrity import check_manifest
from .ledgers import ROOT, require

EXPECTED = ((86, 0), (546, 0), (1481, 4260), (3207, 3860), (5887, 8460),
            (10468, 16800), (18236, 23040))
PLATES = ("sectors", "compress", "overlap", "chain")
DIR = ROOT / "diagrams" / "global"


def pack(terms):
    return "+".join(map(str, terms)) or "-"


def csv_bytes(lines):
    buf = io.StringIO(newline="")
    csv.writer(buf, lineterminator="\n").writerows(lines)
    return buf.getvalue().encode("ascii")


def collect():
    summaries = [("length", "rows", "min_global_slack", "min_no12_slack", "tight_rows")]
    columns = ("d", "hex", "oct", "dec", "A", "g", "p", "q", "W", "N", "R",
               "global_slack", "no12_slack")
    full = [columns]
    for d, expected in zip(LENGTHS, EXPECTED, strict=True):
        ready()
        seen = set()
        margins = []
        alt = []
        for row in rows(d):
            require(row not in seen, "duplicate row")
            seen.add(row)
            v = row.values()
            require(v[3] > 0 and min(v[-2:]) >= 0, f"negative margin at {row}")
            margins.append(v[-2])
            alt.append(v[-1])
            full.append((d, pack(row.hexagons), pack(row.octagons), pack(row.decagons),
                         row.A, *v))
        require((len(seen), min(margins)) == expected, f"wrong coverage at d={d}")
        summaries.append((d, len(seen), min(margins), min(alt), margins.count(0)))
    eight = [("partition", "runs", "threes", "min_rebate")]
    for terms, rebate in octagons():
        require(rebate >= 0, "octagon rebate")
        eight.append((pack(terms), len(terms), terms.count(3), rebate))
    require(len({r[0] for r in eight[1:]}) == len(eight)-1 == 22, "octagon coverage")
    require(len(full) == 39912, "row count")
    return csv_bytes(summaries), csv_bytes(eight), csv_bytes(full)


def artifacts():
    summary, eight, full = collect()
    digest = sha256(full).hexdigest()
    page = (ROOT / "algorithms" / "global_atlas.html.in").read_text(encoding="utf-8")
    for name in PLATES:
        svg = (DIR / f"{name}.svg").read_text(encoding="utf-8").strip()
        root = ElementTree.fromstring(svg)
        require(root.tag == "{http://www.w3.org/2000/svg}svg" and
                page.count("@@" + name + "@@") == 1, f"bad plate {name}")
        page = page.replace("@@" + name + "@@", svg)
    require(page.count("@@table@@") == 1, "missing table")
    import json
    data = [list(map(int, line.split(","))) for line in summary.decode().splitlines()[1:]]
    page = page.replace("@@table@@", json.dumps(data, separators=(",", ":")))
    files = {"certificates/long-faces.csv": summary, "certificates/octagons.csv": eight,
             "certificates/rows.sha256": (digest+"  rows.csv\n").encode("ascii"),
             "diagrams/global/index.html": page.encode("utf-8")}
    return files, full


def verify(out=None):
    ready()
    require(__debug__, "run without -O")
    check_manifest()
    files, full = artifacts()
    for rel, data in files.items():
        require((ROOT / rel).read_bytes() == data, f"mismatch: {rel}")
    if out is not None:
        dest = Path(out)
        dest.mkdir(parents=True, exist_ok=False)
        for rel, data in files.items():
            (dest / Path(rel).name).write_bytes(data)
        (dest / "rows.csv").write_bytes(full)
    print("GLOBAL ROWS PASS  39911 rows  22 octagon partitions  atlas matches")
    print("rows.csv SHA-256", sha256(full).hexdigest())
    print("Rows are arithmetic relaxations. Geometry and finite exclusions remain premises.")
