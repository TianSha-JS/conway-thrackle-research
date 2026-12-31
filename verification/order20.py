"""Two complete direct exclusions, with separate input-only and proof modes."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from algorithms.bipartite20 import classify
from algorithms.graphs import parse
from algorithms.guards import ready
from algorithms.poles19 import bind_prefix, shard
from algorithms.poles20 import PLAN, coverage

from .__main__ import fresh
from .formula import four_input
from .integrity import check_manifest
from .ledgers import ROOT, require

PINS = {
    "poles20.json": "f93dd66f3c8a53dc1cf69f1e6aa48155bc943f91456e5e2a3303b25347839ac4",
    "thetas20.json": "059d3b9e927259c45f0905029e4f8e1007b08ccde653343873426113ca4281be",
}


def load(filename):
    data = (ROOT / "certificates" / filename).read_bytes()
    require(sha256(data).hexdigest() == PINS[filename], "changed " + filename)
    return json.loads(data)


def shard_table(rows):
    lines = [
        "# 20-T06 · 20-T07 — Proof index / 分片清单",
        "",
        "[Proof](../proofs/thetas20.md) · [证明](../proofs/thetas20.zh-CN.md) · "
        "[Run](../verification/README.md) · [复现](../verification/README.zh-CN.md) · "
        "[JSON](thetas20.json) · [Atlas / 离线图册](../diagrams/20/index.html)",
        "",
        "Use one complete ID after `--only`. Intervals index sorted representatives from zero. "
        "The right endpoint is excluded. Parent groups are numbered from zero. "
        "Actions refer to the original accepted proofs. A new solver run may differ.",
        "",
        "在 `--only` 后填完整分片编号。按字典序排列代表，代表和父组均从 0 编号，区间不含右端。"
        "动作数来自历史回放，新生成的证明可以不同。",
    ]
    for name, (code, _, total, *_) in PLAN.items():
        group = [r for r in rows if r["case"] == name]
        lines.extend([
            "", f"## [{code}](../diagrams/20/{name}.svg) · Θ({name[2:].replace('_', ',')})",
            "", "| ID | Parent / 父组 | Range / 代表区间 | Raw / 原状态 | Clauses / 子句 | "
            "Actions / 动作 | CNF SHA-256 (12) |",
            "|---|---:|---|---:|---:|---:|---|",
        ])
        for r in group:
            g, lo, hi = r["slice"]
            lines.append(f"| `{r['stream']}` | {g} | [{lo}, {hi}) | {r['states']} | "
                         f"{r['clauses']:,} | {r['steps']:,} | `{r['cnf'][:12]}` |")
        lines.append(f"| **{len(group)}** | | **[0, {total})** | **{sum(r['states'] for r in group)}** |"
                     f" | **{sum(r['steps'] for r in group):,}** | |")
    return "\n".join(lines) + "\n"


def inventory(meta, rows):
    require(__debug__, "run Python without -O or -OO")
    _, census = classify()
    require(set(meta) == set(PLAN), "wrong order-20 target set")
    require(len(rows) == 29 and all(len({r[k] for r in rows}) == 29
                                    for k in ("stream", "cnf", "lrat")), "duplicate or missing proof")
    groups = {}
    for name, (code, *_) in PLAN.items():
        record, = (r for r in census if r["id"] == code)
        group = [r for r in rows if r["case"] == name]
        count, steps = (18, 76183619) if code == "20-T06" else (11, 42375233)
        require(len(group) == count and sum(r["steps"] for r in group) == steps, code)
        require(all(r["steps"] > 0 and r["replay_ms"] > 0 and r["gzip_bytes"] > 0
                    and 0 <= r["seed"] < 2**31 for r in group), "bad receipt")
        coverage(parse(name), record, meta[name], group)
        groups[name] = group
    return groups


def select(groups, only):
    jobs = {name: [r for r in group if only is None or only in (r["id"], r["stream"])]
            for name, group in groups.items()}
    require(any(jobs.values()), "unknown --only ID. See certificates/THETAS20.md")
    return {k: v for k, v in jobs.items() if v}


def run20(args):
    ready()
    require(__debug__, "run Python without -O or -OO")
    check_manifest()
    meta = load("poles20.json")
    rows = load("thetas20.json")
    groups = inventory(meta, rows)
    require((ROOT / "certificates" / "THETAS20.md").read_text(encoding="utf-8") == shard_table(rows),
            "shard index does not match source data")
    jobs = select(groups, args.only)
    planned = {r["stream"] for group in jobs.values() for r in group}
    if args.cache_only:
        require(args.cache.is_dir(), "missing local proof cache")
    if args.cache:
        print(f"Proof cache: {args.cache}", flush=True)
    done = {}
    for name, group in jobs.items():
        base = meta[name]
        with TemporaryDirectory(dir=ROOT, prefix=".check20-") as tmp:
            root = Path(tmp)
            prefix, _ = four_input(parse(name), root, strengthened=True,
                                   splice=False, expected=base)
            bind_prefix(prefix, base)
            for row in group:
                ready()
                key = row["stream"]
                require(key not in done, "duplicate execution: " + key)
                print(f"[{len(done)+1}/{len(planned)}] {key}  {row['cnf']}", flush=True)
                with TemporaryDirectory(dir=root) as folder:
                    formula = shard(prefix, Path(folder) / "input.cnf", base, row)
                    if args.audit20:
                        done[key] = 0
                    else:
                        count = fresh(row, args, formula)
                        require(count > 0, "no checked proof for " + key)
                        done[key] = count
    require(done.keys() == planned, "incomplete plan")
    if args.audit20:
        print(f"AUDIT 20 PASS  {len(done)} inputs  no solving or proof replay")
    elif args.only is not None:
        label = "GRAPH" if args.only in {v[0] for v in PLAN.values()} else "SHARD"
        print(f"{label} 20 PASS  {args.only}  {len(done)} proofs  selected scope only")
    else:
        require(len(done) == 29 and all(done.values()), "all 29 proofs required")
        print(f"THETAS 20 PASS  20-T06 + 20-T07  29/29 proofs  {sum(done.values())} checked actions")
