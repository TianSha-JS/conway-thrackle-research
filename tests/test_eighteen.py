"""Exercise both proof routes without requiring a solver for regression tests."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from hashlib import sha256
import gzip
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import sys

import reproduce
from algorithms.graphs import parse
from algorithms.splice import audit_splice
from verification import levels
from verification.__main__ import main
from verification.formula import generate
from verification.integrity import PARTS18
from verification.ledgers import ROOT, check_census
from verification.proof import sources


class InputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = levels.read_index("L18.json", levels.L18_DIGEST)
        cls.receipts = levels.read_index("receipts18.json", levels.RECEIPTS_DIGEST)
        cls.extra = levels.read_index("additional18.json", levels.SUPPLEMENT_DIGEST)

    def test_18_equivalence_and_coverage(self):
        rows = levels.check18()
        self.assertEqual(len(rows), 54)
        self.assertEqual(sum(x["clauses"] for x in rows.values()), 29995631)
        self.assertEqual(sum("lrat" in x for x in rows.values()), 51)
        self.assertEqual(sum(x["mode"] == "erase" for x in rows.values()), 8)
        self.assertEqual(sum(x["alt"] for x in rows.values()), 48)

    def test_reject_missing_or_wrong_records(self):
        for which in ("w22", "gap", "receipt", "incomplete", "rotation", "case"):
            with self.subTest(which=which), self.assertRaises(ValueError):
                a, b, c = deepcopy((self.ledger, self.receipts, self.extra))
                if which == "w22":
                    a["t_3_3_13"]["lobes"] = [8, 14]
                elif which == "gap":
                    del c["d_6_10_3"]
                elif which == "receipt":
                    b["w_6_13"]["replay"] = "UNSAT"
                elif which == "incomplete":
                    del a["w_6_13"]
                elif which == "rotation":
                    c["d_8_10_1"]["orbit"] = 1
                else:
                    b["t_2_8_9"]["cnf"] = b["w_6_13"]["cnf"]
                levels.combine18(a, b, c)

    def test_no_mislabelled_archive(self):
        for row in self.extra.values():
            with self.assertRaisesRegex(FileNotFoundError, "no historical"):
                sources(row, None)

    def test_ordered_parts(self):
        row = levels.check18()["w_6_13"]
        self.assertEqual(sources(row, None), list(PARTS18))
        self.assertEqual(sum(p.stat().st_size for p in PARTS18), 247676210)
        self.assertEqual(row["steps"], 2538184)

    def test_inductive_coverage(self):
        rows = levels.check_lower()
        self.assertEqual(len(rows), 188)
        self.assertEqual(sorted({r["n"] for r in rows.values()}), list(range(5, 17)))
        self.assertTrue(all(r["mode"] == "full" for r in rows.values()))
        self.assertEqual(len(rows.keys() | check_census().keys() | levels.check18().keys()), 291)

    def test_splice_and_corrupted_suffix(self):
        with TemporaryDirectory() as temp:
            work = Path(temp)
            row = self.extra["d_8_10_1"]
            path = generate(row, work)
            case = parse(row["case"])
            with path.open("r+b") as handle:
                handle.seek(-2, 2)
                self.assertEqual(handle.read(), b"0\n")
                handle.seek(-2, 2)
                handle.write(b"1\n")
            with self.assertRaises(AssertionError):
                audit_splice(case, work / "single.cnf", path)

    def test_changed_input_digest(self):
        with TemporaryDirectory() as temp, self.assertRaisesRegex(ValueError, "cnf mismatch"):
            r = dict(levels.check_lower()["w_3_3"], cnf="0"*64)
            generate(r, Path(temp))

    def test_every_case_in_index(self):
        sheet = (ROOT / "certificates/CASES18.md").read_text(encoding="utf-8")
        for name, r in levels.check18().items():
            line, = [s for s in sheet.splitlines() if f"| {name} |" in s]
            self.assertIn(f"| {r['clauses']} |", line)
            if "lrat" in r:
                self.assertIn(f"| {r['steps']} |", line)
            else:
                self.assertIn("W22", line)
                self.assertIn("| — |", line)


class RouteTests(unittest.TestCase):
    def invoke(self, *args):
        buffer = io.StringIO()
        with patch.object(sys, "argv", ["verification", *args]), \
                patch("verification.__main__.check_package"), \
                redirect_stderr(buffer), redirect_stdout(buffer):
            main()
        return buffer.getvalue()

    def test_original_calls_both_layers_and_names_external_inputs(self):
        out = io.StringIO()
        with patch.object(sys, "argv", ["reproduce.py", "--original", "--cache", "proof-cache"]), \
                patch("shutil.which", return_value="lake"), patch.object(Path, "is_file", return_value=True), \
                patch.object(reproduce, "find_solver", return_value="cadical"), \
                patch.object(reproduce, "run") as run, redirect_stdout(out):
            reproduce.main()
        actions = [c.args[5:] for c in run.call_args_list if "verification" in c.args]
        self.assertEqual(len(actions), 2)
        self.assertEqual(actions[0][:4], ("solve", "--level", "17", "--all"))
        self.assertEqual(actions[1][:2], ("solve", "--historical"))
        self.assertTrue(all("--cache" in a and "--checker" in a and "--solver" in a for a in actions))
        self.assertIn("H16 and W22 remain external", out.getvalue())
        self.assertNotIn("THROUGH 18 PASS", out.getvalue())

    def test_failed_second_layer_cannot_claim_completion(self):
        out = io.StringIO()
        with patch.object(sys, "argv", ["reproduce.py", "--original"]), \
                patch("shutil.which", return_value="lake"), patch.object(Path, "is_file", return_value=True), \
                patch.object(reproduce, "find_solver", return_value="cadical"), \
                patch.object(reproduce, "run", side_effect=[None] * 4 + [RuntimeError("rejected")]), \
                redirect_stdout(out), self.assertRaisesRegex(RuntimeError, "rejected"):
            reproduce.main()
        self.assertNotIn("ORIGINAL COMPUTATIONS PASS", out.getvalue())

    def test_all_means_all_54(self):
        with patch("verification.__main__.generate") as gen:
            result = self.invoke("audit", "--all")
            self.assertIn("AUDIT PASS  54 cases", result)
            self.assertEqual(len(gen.call_args_list), 54)
            self.assertTrue(levels.EXTERNAL <= {c.args[0]["case"] for c in gen.call_args_list})

    def test_up_to_18_visits_every_level(self):
        with patch("verification.__main__.generate") as gen, \
                patch("verification.__main__.fresh", return_value=1) as fresh, \
                patch("shutil.which", return_value="unused"):
            self.assertIn("THROUGH 18 PASS  291 proofs", self.invoke("solve", "--through", "18"))
            orders = [c.args[0]["n"] for c in gen.call_args_list]
            self.assertEqual(orders, sorted(orders))
            self.assertEqual(fresh.call_count, 291)

    def test_legacy_subset_is_explicit(self):
        with patch("verification.__main__.generate") as gen:
            self.assertIn("AUDIT PASS  51 cases", self.invoke("audit", "--historical"))
            self.assertFalse(levels.EXTERNAL & {c.args[0]["case"] for c in gen.call_args_list})

    def test_missing_proofs_and_invalid_arguments(self):
        for args in (("replay", "--all"), ("unpack", "--case", "d_6_10_3"),
                     ("replay", "--historical"), ("solve", "--case", "foo"),
                     ("audit", "--case", "w_6_13", "w_6_13"),
                     ("audit", "--level", "17", "--case", "w_6_13"),
                     ("audit", "--through", "19"), ("replay", "--through", "18"),
                     ("audit", "--cache", "fake")):
            with self.subTest(args=args), self.assertRaises(SystemExit) as ctx:
                self.invoke(*args)
            self.assertNotEqual(ctx.exception.code, 0)

    def test_cache_does_not_bypass_checker(self):
        with TemporaryDirectory() as temp, patch("shutil.which", return_value="unused"), \
                patch("verification.__main__.replay", side_effect=ValueError("bad LRAT")), \
                patch("verification.__main__.solve") as solve:
            row = levels.check_lower()["w_3_3"]
            proof = Path(temp) / ("w_3_3-" + row["cnf"] + ".lrat.gz")
            proof.write_bytes(gzip.compress(b"1 0 0\n"))
            with self.assertRaisesRegex(ValueError, "bad LRAT"):
                self.invoke("solve", "--through", "5", "--cache", temp)
            solve.assert_not_called()

    def test_bad_digest_before_replay(self):
        from verification.proof import replay
        with TemporaryDirectory() as temp, patch("subprocess.run") as run:
            file = Path(temp) / "input.cnf"
            file.write_bytes(b"p cnf 0 0\n")
            with self.assertRaisesRegex(ValueError, "formula changed"):
                replay({"cnf": sha256(b"other").hexdigest()}, file, file)
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
