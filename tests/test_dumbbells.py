"""Dependency, archive and negative tests for the v0.4 verification route."""
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from itertools import combinations
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import reproduce
from algorithms.bipartite19 import classify
from algorithms.dumbbells19 import TARGETS, SUPPORT, reductions, shortened
from algorithms.graphs import parse
from algorithms.symmetry19 import audit_orbits, selectors
from verification import dumbbells
from verification.__main__ import main
from verification.integrity import EXAMPLES
from verification.ledgers import ROOT, MANIFEST
from verification.proof import sources


class ProofSet(unittest.TestCase):
    def setUp(self):
        self.sources = {r["case"]: r for r in json.loads(MANIFEST.read_bytes())}
        self.rows = dumbbells.bridge_records()

    def test_coverage_and_absence_of_induction(self):
        self.assertEqual(dumbbells.dependencies(classify(), self.sources), self.rows)
        self.assertEqual([self.sources[x]["smaller"] for x in SUPPORT], [0]*4)
        self.sources[SUPPORT[2]]["smaller"] = 15
        with self.assertRaises(ValueError):
            dumbbells.dependencies(classify(), self.sources)

    def test_all_graphs_are_rebuilt(self):
        expected = (
            {"C4": 8, SUPPORT[0]: 6},
            {"C4": 4, SUPPORT[0]: 6, SUPPORT[1]: 4},
            {"C4": 4, SUPPORT[1]: 8, SUPPORT[2]: 2},
            {SUPPORT[1]: 12, SUPPORT[3]: 2},
        )
        data = reductions()
        for name, counts in zip(TARGETS, expected):
            edges, _ = parse(name).make()
            self.assertEqual(Counter(w["target"] for w in data[name]), counts)
            self.assertEqual(len(set(w["triple"][1] for w in data[name])), 14)
            for w in data[name]:
                rest = [e for j, e in enumerate(edges) if j not in w["triple"]]
                # Change both orientation and vertex numbering before reconstruction.
                renamed = [(31-b, 31-a) for a, b in rest + [w["joined"]]][::-1]
                self.assertEqual(shortened(renamed), tuple(w["lengths"]))

    def test_reject_malformed_contractions(self):
        edges, _ = parse(SUPPORT[0]).make()
        for extra in [(0, 0), edges[1], (900, 901)]:
            with self.assertRaises(AssertionError):
                shortened(edges[1:] + [extra])

    def test_w22_is_disjoint(self):
        census = classify()
        other = {x["case"] for x in census if not x["w22"]} - set(TARGETS)
        self.assertEqual(other, {"t_4_4_12", "t_4_6_10", "t_4_8_8", "t_6_6_8"})
        wrong = deepcopy(census)
        next(r for r in wrong if r["id"] == "D03")["w22"] = True
        with self.assertRaises(ValueError):
            dumbbells.dependencies(wrong, self.sources)

    def test_all_streams_present_in_order(self):
        self.assertEqual(len(EXAMPLES), 9)
        self.assertEqual(sum(map(len, EXAMPLES.values())), 120)
        for name in TARGETS + SUPPORT:
            row = (self.sources | self.rows)[name]
            parts = sources(row, None)
            self.assertEqual(len(parts), dumbbells.COUNTS[name])
            self.assertTrue(all(0 < p.stat().st_size <= 24*1024**2 for p in parts))
            for j, p in enumerate(parts, 1):
                self.assertEqual(p.name, f"proof.lrat.gz.part{j:02d}")
            if name in TARGETS:
                self.assertEqual(sum(p.stat().st_size for p in parts), row["compressed_bytes"])

    def test_pin_receipts(self):
        with TemporaryDirectory() as tmp:
            bad = Path(tmp)/"altered.json"
            bad.write_bytes(dumbbells.LEDGER.read_bytes().replace(b"2684129", b"2684128"))
            with patch.object(dumbbells, "LEDGER", bad), self.assertRaises(ValueError):
                dumbbells.bridge_records()

    def test_orbit_counts_and_negative_controls(self):
        for name in TARGETS:
            graph = parse(name)
            edges, _ = graph.make()
            labels = [("s", i, j) for i, j in combinations(range(20), 2)
                      if set(edges[i]).isdisjoint(edges[j])]
            keys = list(enumerate(labels, 2))
            clauses = list(selectors(graph, {k: i for i, k in keys}))
            result = audit_orbits(graph, keys, clauses)
            for k, n in result.items():
                self.assertEqual(n, self.rows[name][k])
            with self.assertRaises((AssertionError, ValueError)):
                audit_orbits(graph, keys, [*clauses, (-clauses[0][0],)])
            if len(clauses) > 1:
                with self.assertRaises((AssertionError, ValueError)):
                    audit_orbits(graph, keys, clauses[:-1])

    def test_new_gallery(self):
        html = (ROOT/"diagrams/19/index.html").read_text(encoding="utf-8")
        self.assertEqual(html.count('class="d proof"'), 4)
        self.assertEqual(html.count('class="t listed"'), 4)
        self.assertEqual(html.count("Middle edges / 中间边号"), 4)
        self.assertIn("v0.4", html)

    def test_lean_entries_are_checked(self):
        text = (ROOT/"lean/Check.lean").read_text(encoding="utf-8")
        for t in ("splitD", "support", "afterFour"):
            self.assertIn("#print axioms ThrackleDumbbells." + t, text)


class Routes(unittest.TestCase):
    def launch(self, *args):
        with patch.object(sys, "argv", ["reproduce.py", *args]), \
                patch("shutil.which", return_value="lake"), \
                patch.object(Path, "is_file", return_value=True), \
                patch.object(reproduce, "find_solver", return_value="cadical") as choose, \
                patch.object(reproduce, "run") as run, redirect_stderr(io.StringIO()):
            reproduce.main()
            action, = [c.args for c in run.call_args_list if "verification" in c.args]
            return action, choose.called

    def test_archive_route_never_calls_solver(self):
        action, needed = self.launch("--dumbbells19")
        self.assertFalse(needed)
        self.assertEqual(action[5:7], ("replay", "--dumbbells19"))
        self.assertIn("--checker", action)

    def test_optional_fresh_route(self):
        action, needed = self.launch("--fresh-dumbbells19", "--cache", "proof-cache")
        self.assertTrue(needed)
        self.assertEqual(action[5:7], ("solve", "--dumbbells19"))
        self.assertTrue({"--cache", "--checker", "--solver"} <= set(action))

    def test_reject_ambiguous_switches(self):
        for other in (["--classify19"], ["--fresh-dumbbells19"], ["--through","18"],
                      ["--cache","unused"], ["--solver","unused"], ["--lean"]):
            with self.assertRaises(SystemExit):
                self.launch("--dumbbells19", *other)

    def test_dependency_order_and_failure(self):
        for fail in (None, SUPPORT[1], TARGETS[-1]):
            calls, output = [], io.StringIO()

            def check(row, *args):
                calls.append(row["case"])
                if calls[-1] == fail:
                    raise ValueError("test rejection")
                return row["steps"]

            with patch.object(sys, "argv", ["verification", "replay", "--dumbbells19"]), \
                    redirect_stdout(output), patch("shutil.which", return_value="lake"), \
                    patch("verification.__main__.generate"), patch("verification.__main__.unpack"), \
                    patch("verification.__main__.check_package"), \
                    patch("verification.__main__.replay", side_effect=check):
                if fail:
                    with self.assertRaisesRegex(ValueError, "test rejection"):
                        main()
                    self.assertNotIn("DUMBBELLS 19 PASS", output.getvalue())
                    self.assertEqual(calls[-1], fail)
                else:
                    main()
                    self.assertEqual(tuple(calls), SUPPORT + TARGETS)
                    self.assertIn("DUMBBELLS 19 PASS  4 support + 4 target proofs  19582879", output.getvalue())


if __name__ == "__main__":
    unittest.main()
