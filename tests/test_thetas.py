"""v0.5 regression and negative controls. No real SAT solver or Lean process."""
from contextlib import redirect_stdout, redirect_stderr
from copy import deepcopy
from hashlib import sha256
from itertools import combinations
import io
from types import SimpleNamespace
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import reproduce
from algorithms.bipartite19 import classify
from algorithms.graphs import parse
from algorithms.poles19 import check_suffix, clauses, coverage
from algorithms.symmetry19 import audit_orbits, selectors
from algorithms.theta19 import BRIDGE, SUPPORT, THETAS, windows
from verification import order19
from verification.assets import assemble, parts
from verification.ledgers import ROOT, check_census
from verification.levels import check18, check_lower


class Thetas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = order19.load("thetas19.json")
        cls.meta = order19.load("poles19.json")
        cls.base = check_census()
        cls.census = classify()

    def test_exact_split_and_inputs(self):
        groups = order19.inventory(self.census, self.base, self.rows, self.meta)
        self.assertEqual([len(groups[k]) for k in THETAS], [6, 10, 4, 1])
        self.assertEqual(sum(r["steps"] for r in self.rows), 96810755)
        self.assertEqual(sum(self.base[k]["steps"] for k in SUPPORT), 8366427)
        table = (ROOT / "certificates/THETAS19.md").read_text(encoding="utf-8")
        for row in self.rows:
            self.assertIn("| " + row["id"] + " | " + chr(96) + row["stream"] + chr(96), table)

    def test_modified_or_incomplete_shards(self):
        for kind in ("missing", "duplicate", "wrong-case"):
            changed = deepcopy(self.rows)
            if kind == "missing":
                changed.pop()
            elif kind == "duplicate":
                changed[0] = changed[1]
            else:
                changed[0]["case"] = BRIDGE
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                order19.inventory(self.census, self.base, changed, self.meta)

    def test_fixed_points_and_boundary(self):
        name = THETAS[1]
        rows = [r for r in self.rows if r["case"] == name]
        graph = parse(name)
        meta = self.meta[name]
        self.assertEqual(coverage(graph, meta, rows), {1: 26, 2: 476})
        for field in ("slices", "states", "keys"):
            bad = deepcopy(meta)
            if field == "slices":
                bad[field][0][1] += 1
            else:
                bad[field][0] = bad[field][1]
            with self.subTest(field=field), self.assertRaises(AssertionError):
                coverage(graph, bad, rows)

    def test_physical_suffix(self):
        states = ["0" * 27, "1" * 27]
        cols = list(range(2, 29))
        suffix = list(clauses(28, cols, states))
        with TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/"base", Path(tmp)/"shard"
            src.write_bytes(b"p cnf 28 1\n1 0\n")
            for broken in (False, True):
                extra = suffix + ([[2]] if broken else [])
                row = dict(variables=30, clauses=1+len(extra))
                data = [f"p cnf 30 {row['clauses']}", "1 0"]
                data.extend(" ".join(map(str, c))+" 0" for c in extra)
                dst.write_bytes(("\n".join(data)+"\n").encode())
                meta = dict(indices=cols, variables=28, clauses=1)
                if broken:
                    with self.assertRaises(AssertionError):
                        check_suffix(src, dst, meta, row, states)
                else:
                    check_suffix(src, dst, meta, row, states)

    def test_t07_signs_and_reductions(self):
        g = parse(BRIDGE)
        result = windows(g)
        self.assertEqual([r["target"] for r in result], [SUPPORT[0]]*8 + [SUPPORT[1]]*6)
        self.assertEqual(len({r["triple"][1] for r in result}), 14)
        edges, _ = g.make()
        keys = list(enumerate([("s", i, j) for i, j in combinations(range(20), 2)
                               if set(edges[i]).isdisjoint(edges[j])], 2))
        suffix = list(selectors(g, {k: i for i, k in keys}))
        self.assertEqual(audit_orbits(g, keys, suffix),
                         dict(bits=7, trials=128, group=4, kept=36, select=8))
        with self.assertRaises((ValueError, AssertionError)):
            audit_orbits(g, keys, suffix + [(-suffix[0][0],)])

    def test_t07_terminal_signs(self):
        graph = parse(BRIDGE)
        edges, _ = graph.make()
        signs = {("s", i, j): n for n, (i, j) in enumerate(
            ((12, 19), (0, 11), (5, 6), (1, 7), (4, 10), (2, 8), (3, 9)), 2)}
        for _, i, j in signs:
            self.assertTrue(set(edges[i]).isdisjoint(edges[j]))
        # Pairs (0,6) and (5,11) are adjacent at the two terminals.
        self.assertEqual(set(edges[0]).intersection(edges[6]), {0})
        self.assertEqual(set(edges[5]).intersection(edges[11]), {1})
        self.assertEqual(list(selectors(graph, signs))[:2], [(2,), (3, 4)])

    def test_lower_order_dependencies(self):
        base = order19.base_cases((check_lower(), self.base, check18()))
        self.assertEqual(sum(r["n"] == 18 for r in base), 14)
        self.assertEqual(len({r["case"] for r in base}), len(base))
        self.assertTrue(set(SUPPORT) <= {r["case"] for r in base})
        self.assertFalse(any(r.get("smaller") for r in base))

    def test_optional_archive_damage(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            row = dict(case=BRIDGE, gz=sha256(b"abc").hexdigest())
            a = folder / ("v0.5-" + BRIDGE + ".lrat.gz.part001")
            b = a.with_suffix(".part002")
            b.write_bytes(b"bc")
            with self.assertRaises(ValueError):
                parts(row, folder)
            a.write_bytes(b"a")
            assemble(row, parts(row, folder), folder/"correct")
            b.write_bytes(b"bd")
            with self.assertRaisesRegex(ValueError, "checksum"):
                assemble(row, parts(row, folder), folder/"corrupt")

    def test_lean_conditional_theorems(self):
        check = (ROOT/"lean/Check.lean").read_text(encoding="utf-8")
        for name in ("partition19", "windows19", "exclude19"):
            self.assertIn("#print axioms ThrackleThetas." + name, check)


class Routes(unittest.TestCase):
    def test_audit_uses_no_external_program(self):
        with patch.object(sys, "argv", ["reproduce.py", "--audit19"]), \
                patch.object(reproduce, "run") as cmd, patch.object(order19, "run19") as new:
            reproduce.main()
            cmd.assert_not_called()
            self.assertTrue(new.call_args.args[0].audit19)

    def test_cache_only_never_solves_or_writes_on_miss(self):
        with TemporaryDirectory() as tmp, patch("verification.__main__.solve") as solver:
            cache = Path(tmp)/"empty"
            args = SimpleNamespace(cache=cache, cache_only=True)
            with self.assertRaises(FileNotFoundError):
                order19.fresh({"case": BRIDGE, "cnf": "ab"*32}, args, Path(tmp)/"input.cnf")
            solver.assert_not_called()
            self.assertFalse(cache.exists())

    def test_reject_mixed_options(self):
        for flags in (["--independent19", "--only", "T04"], ["--audit19", "--cache", "cache"],
                      ["--only", "T01"], ["--bipartite19", "--cache-only"],
                      ["--original", "--audit19"], ["--classify19", "--archive", "."]):
            with patch.object(sys, "argv", ["reproduce.py", *flags]), redirect_stderr(io.StringIO()), \
                    self.assertRaises(SystemExit):
                reproduce.main()

    def simulated(self, options, calls, output, failure=None):
        def record(row, *args):
            key = row.get("stream", row["case"])
            calls.append(key)
            if key == failure:
                raise ValueError("simulated checker rejection")
            return 1

        with patch.object(sys, "argv", ["reproduce.py", *options]), \
                patch("shutil.which", return_value="lake"), \
                patch.object(reproduce, "find_solver", return_value="cadical"), \
                patch.object(reproduce, "run"), patch.object(Path, "is_file", return_value=True), \
                patch.object(order19, "generate"), \
                patch.object(order19, "four_input", return_value=(Path("fake"), {"cnf": "fake"})), \
                patch.object(order19, "bind_prefix"), patch.object(order19, "shard"), \
                patch.object(order19, "fresh", side_effect=record), redirect_stdout(output):
            reproduce.main()

    def test_31_jobs_and_rejection(self):
        calls, out = [], io.StringIO()
        self.simulated(["--bipartite19"], calls, out)
        self.assertEqual(len(calls), 31)
        self.assertEqual(len(set(calls)), 31)
        self.assertIn("16/16 conditional on H18 and W22", out.getvalue())
        calls, out = [], io.StringIO()
        with self.assertRaisesRegex(ValueError, "rejection"):
            self.simulated(["--bipartite19"], calls, out, "t_4_6_10-g03")
        self.assertNotIn("BIPARTITE 19 PASS", out.getvalue())
        self.assertNotIn(BRIDGE, calls)

    def test_partial_and_independent_routes(self):
        calls, out = [], io.StringIO()
        self.simulated(["--bipartite19", "--only", "T07"], calls, out)
        self.assertEqual(calls, [*SUPPORT, BRIDGE])
        self.assertIn("PARTIAL PASS", out.getvalue())
        self.assertNotIn("BIPARTITE 19 PASS", out.getvalue())
        calls, out = [], io.StringIO()
        self.simulated(["--independent19"], calls, out)
        self.assertEqual(len(calls), len(set(calls)))
        self.assertEqual(set(calls[-8:]), {r["case"] for r in classify() if r["w22"]})
        self.assertIn("INDEPENDENT 19 PASS", out.getvalue())


if __name__ == "__main__":
    unittest.main()
