"""Regression tests for the two reductions. SAT/Lean calls here are simulated."""
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import reproduce
from algorithms.extremes22 import (PLATES, canonical, classify, cubic, parameters,
                                   witness)
from verification import bound22, extremes
from verification.assets import key_of
from verification.ledgers import ROOT
from verification.levels import EXTERNAL


class ExtremalTests(unittest.TestCase):
    def test_all_labelled_graphs(self):
        self.assertEqual(parameters(), [(24, 4, 6)])
        graphs = list(cubic())
        self.assertEqual(len(set(graphs)), 7)
        self.assertEqual(Counter(canonical(m) for m in graphs),
                         {(1, 1, 1, 1, 1, 1): 1, (0, 1, 2, 2, 1, 0): 6})
        for a, b, c, d, e, f in graphs:
            self.assertEqual((a, b, c), (f, e, d))

    def test_omitted_and_duplicate_plates(self):
        with self.assertRaises(ValueError):
            classify({"k4": PLATES["k4"]})
        with self.assertRaises(ValueError):
            classify(dict(PLATES, duplicate=PLATES["double"]))

    def test_bad_length_and_deletion(self):
        row = classify()["double"]
        short = row["paths"].copy()
        short[0] = short[0][:-1]
        with self.assertRaises(ValueError):
            witness(short, 5, "D05", row["case"])
        with self.assertRaises(ValueError):
            witness(row["paths"], 0, "D05", row["case"])

    def test_twenty_real_edges_not_just_degrees(self):
        row = classify()["k4"]
        self.assertEqual(row["image"][:5], ["C", "D", "16", "17", "18"])
        with self.assertRaises(ValueError):
            witness(row["paths"], 0, "T06", "t_4_6_10")

    def test_corrupted_svg(self):
        row = classify()["k4"]
        src = (ROOT/"diagrams/22/k4-t06.svg").read_text(encoding="utf-8")
        for old, new in [('stroke-dasharray="9 9"', ''), ('data-state="removed"', 'data-state="kept"'),
                         ('data-vertex="12"', 'data-vertex="11"'), ('x1="88"', 'x1="89"')]:
            self.assertIn(old, src)
            with self.assertRaises(ValueError):
                extremes.validate(src.replace(old, new, 1), row, True)

    def test_portable_classification_and_export(self):
        with TemporaryDirectory() as home, patch("reproduce.run") as external, \
                patch("shutil.which", return_value=None), redirect_stdout(StringIO()) as output:
            folder = Path(home)/"export"
            with patch.object(sys, "argv", ["reproduce.py", "--classify22", "--out", str(folder)]):
                reproduce.main()
            external.assert_not_called()
            self.assertIn("CLASSIFICATION 22 PASS", output.getvalue())
            files = sorted(folder.rglob("*.svg"))
            self.assertEqual(len(files), 4)
            for f in files:
                self.assertEqual(f.read_bytes(), (ROOT/f.relative_to(folder)).read_bytes())

    def test_lean_declarations(self):
        text = (ROOT/"lean/Check.lean").read_text(encoding="utf-8")
        for name in ("deletion22", "tight22", "uniform22", "cubic22", "targets22", "exclude22"):
            self.assertIn("#print axioms ThrackleBound." + name, text)


class Routes(unittest.TestCase):
    def test_wrong_plans(self):
        with redirect_stdout(StringIO()):
            rows, _ = bound22.plan(extremes.verify(), False)
        self.assertEqual(len(rows), 296)
        for wrong in (rows[1:], rows[:-1], rows[:-1] + [rows[-2]], rows[::-1]):
            with self.assertRaises(ValueError):
                bound22.validate_plan(wrong, False)
        with self.assertRaises(ValueError):
            bound22.validate_plan(rows, True)

    def test_incompatible_flags(self):
        for flags in (["--independent22", "--audit19"], ["--original22", "--only", "T06"],
                      ["--classify22", "--solver", "x"], ["--audit22", "--cache", "temp"],
                      ["--independent22", "--archive", "."], ["--original22", "--through", "18"],
                      ["--independent22", "--cache-only"], ["--audit22", "--lean"],
                      ["--audit22", "--original22"], ["--independent22", "--out", "x"]):
            with patch.object(sys, "argv", ["reproduce.py", *flags]), \
                    redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                reproduce.main()

    def simulate(self, options, output, calls, stop=None):
        def check(row, args, path):
            self.assertFalse(args.audit22)
            calls.append(key_of(row))
            return 0 if calls[-1] == stop else 1

        with patch.object(sys, "argv", ["reproduce.py", *options]), \
                patch.object(reproduce, "run") as run, \
                patch.object(reproduce, "find_solver", return_value="cadical") as solver, \
                patch("shutil.which", return_value="lake"), patch.object(Path, "is_file", return_value=True), \
                patch.object(bound22, "generate"), patch.object(bound22, "bind_prefix"), \
                patch.object(bound22, "four_input", return_value=(Path("mock"), {})), \
                patch.object(bound22, "shard") as shards, \
                patch.object(bound22, "fresh", side_effect=check), redirect_stdout(output):
            reproduce.main()
            if "--audit22" in options:
                run.assert_not_called()
            if "--cache-only" in options or "--audit22" in options:
                solver.assert_not_called()
            self.assertEqual(shards.call_count, 4)

    def test_audit_never_solves(self):
        out, calls = StringIO(), []
        self.simulate(["--audit22"], out, calls)
        self.assertEqual(calls, [])
        self.assertIn("AUDIT 22 PASS  296 inputs", out.getvalue())
        self.assertNotIn("INDEPENDENT 22 PASS", out.getvalue())

    def test_general_and_historical_routes(self):
        full, original = [], []
        out = StringIO()
        self.simulate(["--independent22"], out, full)
        self.simulate(["--original22"], out, original)
        self.assertEqual((len(full), len(original)), (296, 105))
        self.assertEqual(full[-5:], ["d_8_8_4", *[f"t_4_8_8-f{i:02d}" for i in range(4)]])
        self.assertEqual([x for x in full[188:] if x not in EXTERNAL], original)
        self.assertIn("INDEPENDENT 22 PASS", out.getvalue())
        self.assertIn("H16 and W22 remain external", out.getvalue())

    def test_rejection_stops_run(self):
        for stop in ["d_8_8_4", "t_4_8_8-f03", "d_6_8_4"]:
            out, calls = StringIO(), []
            with self.assertRaisesRegex(ValueError, "no accepted proof"):
                self.simulate(["--original22"], out, calls, stop)
            self.assertNotIn("ORIGINAL 22 PASS", out.getvalue())
            self.assertEqual(calls[-1], stop)

    def test_cache_only(self):
        calls = []
        with TemporaryDirectory() as tmp:
            self.simulate(["--independent22", "--cache", tmp, "--cache-only"], StringIO(), calls)
        self.assertEqual(len(calls), 296)
