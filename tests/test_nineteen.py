"""Census, diagrams, negative controls and combined entry points. No SAT run."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

import reproduce
from algorithms.atlas19 import detail, overview
from algorithms.bipartite19 import classify, even_parameters, two_color
from algorithms.census import reconstruct
from verification.classification import (
    DATA, DIAGRAMS, SVG, check_routes, render, validate_svg, verify)
from verification.cross19 import CROSS, cross_records
from verification.ledgers import ROOT, ROSTER, lean_list
from verification.__main__ import main


class Census19(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = classify()
        cls.by_id = {r["id"]: r for r in cls.rows}

    def test_known_census(self):
        self.assertEqual(len(self.rows), 16)
        self.assertEqual(even_parameters(), {r["case"] for r in self.rows})
        self.assertEqual([r["id"] for r in self.rows],
                         [f"{k}{j:02d}" for k, n in [("W", 3), ("D", 6), ("T", 7)]
                          for j in range(1, n+1)])
        self.assertEqual({r["id"] for r in self.rows if r["w22"]},
                         {"W01", "W02", "W03", "D04", "D06", "T01", "T02", "T03"})

    def test_no_stored_results_used_as_generator(self):
        with patch.object(Path, "read_bytes", side_effect=AssertionError), \
                patch.object(Path, "read_text", side_effect=AssertionError):
            self.assertEqual(classify(), self.rows)

    def test_edges_rotations_and_colors(self):
        for r in self.rows:
            with self.subTest(case=r["case"]):
                self.assertEqual((r["n"], r["m"], len(r["edges"])), (19, 20, 20))
                self.assertEqual([len(p) for p in r["parts"]], [9, 10])
                self.assertEqual(sorted(sum(r["parts"], [])), list(range(19)))
                self.assertEqual([list(p) for p in two_color(r["edges"])], r["parts"])
                self.assertTrue(all((u in r["parts"][0]) != (v in r["parts"][0])
                                    for u, v in r["edges"]))
                rotations = {int(k): seq for k, seq in r["rotations"].items()}
                self.assertEqual(reconstruct(19, r["edges"], rotations), (r["case"], r["orbit"]))

    def test_negative_graphs(self):
        self.assertIsNone(two_color([(0, 1), (1, 2), (2, 0)], 3))
        for edges in [[(0, 1)], [(0, 0)], [(0, 3)], [(0, 1), (1, 0)]]:
            with self.assertRaises(ValueError):
                two_color(edges, 3)

    def test_missing_parent_is_rejected(self):
        with patch("algorithms.bipartite19.census", return_value=set()), \
                self.assertRaisesRegex(ValueError, "parent set"):
            classify()

    def test_doubling_and_overlap(self):
        check_routes(self.rows, cross_records())
        self.assertEqual(self.by_id["D06"]["wedge"], [12, 10])
        self.assertEqual(self.by_id["T02"]["wedge"], [8, 14])
        self.assertEqual({self.by_id[i]["case"] for i in ("D06", "T02")}, CROSS)
        for field, val in (("wedge", [6, 12]), ("w22", False)):
            wrong = deepcopy(self.rows)
            wrong[0][field] = val
            with self.assertRaises(ValueError):
                check_routes(wrong, cross_records())

    def test_lean_agreement(self):
        src = ROSTER.with_name("Nineteen.lean").read_text(encoding="utf-8")
        self.assertEqual(lean_list(src, 19), {r["case"]: r["orbit"] for r in self.rows})
        with self.assertRaises(ValueError):
            lean_list(src.replace("def roster19", "def x"), 19)

    def test_all_figures(self):
        validate_svg(overview(self.rows, CROSS), self.rows)
        for r in self.rows:
            svg = detail(r, CROSS)
            validate_svg(svg, [r])
            labels = ET.fromstring(svg).find(f"{SVG}g").findall(f"{SVG}text")
            self.assertEqual([s.text for s in labels], list(map(str, range(19))))

    def test_corrupt_svg(self):
        r = self.by_id["T02"]
        for kind in ("color", "edge", "node", "id", "rotation"):
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                row = deepcopy(r)
                root = ET.fromstring(detail(row, CROSS))
                group = root.find(f"{SVG}g")
                node = group.find(f"{SVG}circle[@data-vertex]")
                if kind == "color":
                    node.set("fill", "white")
                elif kind == "edge":
                    group.find(f"{SVG}line").set("x2", "3")
                elif kind == "node":
                    group.remove(node)
                elif kind == "rotation":
                    row["rotations"]["1"].reverse()
                else:
                    group.set("data-case", "test")
                validate_svg(ET.tostring(root, encoding="unicode"), [row])

    def test_isolated_export(self):
        with TemporaryDirectory() as t, redirect_stdout(io.StringIO()):
            fresh = Path(t) / "fresh"
            verify(fresh)
            self.assertEqual(json.loads((fresh / DATA).read_bytes())["cores"], self.rows)
            for key, source in render(self.rows).items():
                self.assertEqual((fresh / key).read_bytes(), source.encode())
            with self.assertRaises(FileExistsError):
                verify(fresh)

    def test_offline_gallery(self):
        page = (ROOT / DIAGRAMS / "index.html").read_text(encoding="utf-8")
        self.assertEqual(page.count("<article "), 16)
        self.assertEqual(page.count("<svg "), 16)
        self.assertEqual(page.count("<details>"), 16)
        for remote in ("<script", "<iframe", "src=", "@import", "url(", "href="):
            self.assertNotIn(remote, page.lower())
        for r in self.rows:
            self.assertIn(detail(r, CROSS), page)

    def test_original_file_pin_and_lean_program(self):
        self.assertEqual({k: r["steps"] for k, r in cross_records().items()},
                         {"d_8_10_2": 7040239, "t_2_6_12": 12794220})
        for f in ("inventory19", "member19", "split19", "afterW22"):
            self.assertIn(f"#print axioms ThrackleNineteen.{f}",
                          (ROOT / "lean/Check.lean").read_text(encoding="utf-8"))


class EntryPoints19(unittest.TestCase):
    def test_default_and_explicit_use_no_external_tool(self):
        for flags in [[], ["--classify19"]]:
            with patch.object(sys, "argv", ["reproduce.py", *flags]), \
                    patch("reproduce.run") as tool, patch("reproduce.shutil.which", return_value=None), \
                    redirect_stdout(io.StringIO()) as messages:
                reproduce.main()
                tool.assert_not_called()
                self.assertIn("CLASSIFICATION 19 PASS", messages.getvalue())

    def test_optional_solve_uses_only_two_cases(self):
        with patch.object(sys, "argv", ["verification", "solve", "--case", *sorted(CROSS)]), \
                patch("verification.__main__.check_package"), patch("shutil.which", return_value="mock"), \
                patch("verification.__main__.generate") as gen, \
                patch("verification.__main__.fresh", return_value=1), redirect_stdout(io.StringIO()) as messages:
            main()
            self.assertEqual([args.args[0]["case"] for args in gen.call_args_list], sorted(CROSS))
            self.assertIn("SOLVE PASS  2 proofs", messages.getvalue())
            self.assertNotIn("THROUGH 19", messages.getvalue())

    def test_reject_wrong_scope(self):
        for flags in [["--through", "19"], ["--classify19", "--solver", "bad"],
                      ["--cross19", "--through", "18"], ["--sample", "--lean"],
                      ["--classify19", "--out", str(ROOT)]]:
            with patch.object(sys, "argv", ["reproduce.py", *flags]), \
                    redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                reproduce.main()

    def test_legacy_single_case_command_cannot_bypass_theta_coverage(self):
        with patch.object(sys, "argv", ["verification", "solve", "--case", "t_4_4_12"]), \
                patch("verification.__main__.check_package"), redirect_stdout(io.StringIO()), \
                redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            main()


if __name__ == "__main__":
    unittest.main()
