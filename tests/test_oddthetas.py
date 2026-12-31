"""Order-20 release checks. No external solver, real proof or native executable."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch
import re
import sys

import reproduce
from algorithms.bipartite20 import classify
from algorithms.graphs import parse
from algorithms.poles20 import PLAN, coverage, partition
from algorithms.theta19 import actions
from verification import order20 as v
from verification import __main__ as driver


class OddThetas(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = v.load("thetas20.json")
        cls.meta = v.load("poles20.json")
        cls.graphs = {r["case"]: r for r in classify()[1]}
        with redirect_stdout(StringIO()):
            cls.groups = v.inventory(cls.meta, cls.rows)

    def test_expanded_ownership(self):
        for name, (code, order, n, *_) in PLAN.items():
            case = parse(name)
            self.assertEqual(len(list(actions(case))), order)
            group = self.groups[name]
            with redirect_stdout(StringIO()):
                owners = coverage(case, self.graphs[name], self.meta[name], group)
            self.assertEqual(len(owners), 978)
            self.assertEqual({j for _, j in owners.values()}, set(range(n)))
            for r in group:
                subset = [j for shard, j in owners.values() if code + "-" + shard == r["stream"]]
                self.assertEqual(len(subset), r["states"])
                self.assertEqual(set(subset), set(range(*r["slice"][1:])))

    def test_exact_totals_and_table(self):
        self.assertEqual([len(g) for g in self.groups.values()], [18, 11])
        self.assertEqual(sum(r["steps"] for r in self.rows), 118558852)
        self.assertEqual(sum(r["gzip_bytes"] for r in self.rows), 19473233060)
        self.assertEqual(sum(r["replay_ms"] for r in self.rows), 3325836)
        self.assertEqual(v.shard_table(self.rows),
                         (v.ROOT / "certificates/THETAS20.md").read_text(encoding="utf-8"))

    def test_lean_endpoints(self):
        src = (v.ROOT / "lean/MathProof/Thrackle/OddThetas.lean").read_text(encoding="utf-8")
        for name, (code, *_) in PLAN.items():
            ends = re.search(r"def ends" + code[3:] + r" : List Nat :=\s*\[([\d,]+)\]", src)
            points = list(map(int, ends[1].split(",")))
            self.assertEqual(list(zip(points, points[1:])),
                             [tuple(s[1:]) for _, s in partition(name)[1]])
            self.assertIn("⟨.theta," + name[2:].replace("_", ",") + "⟩,0", src)

    def test_reject_wrong_schedule(self):
        name = "t_3_7_11"
        for key, value in [("slice", [4,163,203]), ("stream","20-T06-g04_a"),
                           ("slice",[4,163,182]), ("slice",[5,163,183])]:
            group = deepcopy(self.groups[name])
            group[6][key] = value
            with self.subTest(value=value), self.assertRaises(AssertionError):
                coverage(parse(name), self.graphs[name], self.meta[name], group)

    def test_reject_wrong_orbit_data(self):
        name = "t_3_9_9"
        for key in ("states","sizes","owner_sha256","rotation","parent_slices"):
            meta = deepcopy(self.meta[name])
            if key == "rotation":
                meta[key]["1"].reverse()
            elif key == "owner_sha256":
                meta[key] = "0"*64
            else:
                meta[key] = meta[key][1:]
            with self.subTest(key=key), self.assertRaises(AssertionError):
                coverage(parse(name), self.graphs[name], meta, self.groups[name])

    def test_no_absent_or_reused_proof(self):
        for field in ("cnf","lrat","stream"):
            changed = deepcopy(self.rows)
            changed[-1][field] = changed[0][field]
            with self.assertRaises(ValueError):
                v.inventory(self.meta, changed)
        with self.assertRaises(ValueError):
            v.inventory(self.meta, self.rows[:-1])

    def test_selection(self):
        for key in ["20-T06-g04_a","T06","", "20-T01", "20-T07-g05_a","../20-T06"]:
            with self.assertRaises(ValueError):
                v.select(self.groups, key)
        for row in self.rows:
            self.assertEqual(v.select(self.groups, row["stream"]), {row["case"]:[row]})

    def test_cli_separation(self):
        for flags in ("--audit20 --solver x","--audit20 --cache x","--audit20 --only 20-T06 --lean",
                      "--thetas20 --cache-only","--thetas20 --archive .","--audit20 --thetas20",
                      "--thetas20 --audit19","--thetas20 --out x","--thetas20 --classify20",
                      "--thetas20 --cache-only --cache x --solver x"):
            with self.subTest(flags=flags), patch.object(sys,"argv",["reproduce.py",*flags.split()]), \
                    redirect_stderr(StringIO()), self.assertRaises(SystemExit) as caught:
                reproduce.main()
            self.assertEqual(caught.exception.code, 2)

    def test_driver_scope_with_mocked_tools(self):
        for flags, total, tag in [("--audit20",29,"AUDIT"),("--thetas20",29,"THETAS"),
                                  ("--thetas20 --only 20-T07",11,"GRAPH"),
                                  ("--thetas20 --only 20-T06-g04_c27",1,"SHARD"),
                                  ("--thetas20 --cache . --cache-only",29,"THETAS")]:
            with self.subTest(flags=flags), patch.object(sys,"argv",["reproduce.py",*flags.split()]), \
                    patch("reproduce.run") as build, patch("reproduce.find_solver",return_value="cadical") as find, \
                    patch("shutil.which",return_value="lake"), patch.object(Path,"is_file",return_value=True), \
                    patch.object(v,"inventory",return_value=self.groups), \
                    patch.object(v,"four_input",return_value=(None,None)), patch.object(v,"bind_prefix"), \
                    patch.object(v,"shard") as shard, patch.object(v,"fresh",return_value=1) as check, \
                    redirect_stdout(StringIO()) as output:
                reproduce.main()
                self.assertIn(tag+" 20 PASS", output.getvalue())
                self.assertEqual(shard.call_count, total)
                self.assertEqual(check.call_count, 0 if tag=="AUDIT" else total)
                self.assertEqual(find.call_count, int(tag!="AUDIT" and "--cache-only" not in flags))
                if tag=="AUDIT":
                    build.assert_not_called()
                else:
                    self.assertIn(("lake","build","MathProof","replay"), [c.args for c in build.call_args_list])
                    self.assertEqual(len({c.args[0]["cnf"] for c in check.call_args_list}), total)
                    if tag != "THETAS":
                        self.assertNotIn("THETAS 20 PASS", output.getvalue())

    def test_cache_and_seed_with_mocked_proof(self):
        row = self.rows[0]
        with TemporaryDirectory() as base, patch.object(driver,"solve") as solve, \
                patch.object(driver,"replay",return_value=7) as replay, redirect_stdout(StringIO()):
            root = Path(base)
            args = SimpleNamespace(cache=root/"cache", checker="checker", solver="solver", cache_only=False)
            formula, fake = root/"input.cnf", root/"fake"
            fake.write_bytes(b"test fixture only")
            solve.return_value = fake
            self.assertEqual(v.fresh(row, args, formula), 7)
            solve.assert_called_once_with("solver", formula, row["seed"])
            args.cache_only = True
            self.assertEqual(v.fresh(row, args, formula), 7)
            self.assertEqual(replay.call_count, 2)
            self.assertEqual(replay.call_args.args[2].read_bytes(), fake.read_bytes())
            self.assertFalse(replay.call_args.kwargs["historical"])
            with self.assertRaises(FileNotFoundError):
                v.fresh(self.rows[1], args, formula)
            self.assertEqual(solve.call_count, 1)

    def test_failed_replay_never_cached(self):
        with TemporaryDirectory() as tmp, patch.object(driver,"solve",return_value=Path("unused")), \
                patch.object(driver,"replay",side_effect=ValueError("rejected")):
            args = SimpleNamespace(cache=Path(tmp), checker="checker", solver="solver", cache_only=False)
            with self.assertRaisesRegex(ValueError, "rejected"):
                v.fresh(self.rows[-1], args, Path(tmp)/"input.cnf")
            self.assertEqual(list(Path(tmp).iterdir()), [])
