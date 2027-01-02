"""Census, package, replay and failure tests. No external solver needed."""
from contextlib import redirect_stderr, redirect_stdout
import gzip
import hashlib
import importlib
import io
import json
from pathlib import Path
import pkgutil
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import algorithms
from algorithms.census import census, reconstruct
from algorithms.graphs import listing, parse
from verification.__main__ import main, workspace
from verification.integrity import check_manifest, check_receipts
from verification.ledgers import MANIFEST, ROOT, ROSTER, SAMPLE, check_census, lean_list
from verification.proof import acceptance, solve, sources, unpack


def records():
    return {r["case"]: r for r in json.loads(MANIFEST.read_bytes())}


class CensusTests(unittest.TestCase):
    def test_independent_census(self):
        self.assertEqual(check_census().keys(), census(17))
        self.assertEqual([sum(g.kind == k for g in listing(17)) for k in "wdt"], [6, 19, 24])

    def test_reverse_walk_and_wrong_rotation(self):
        g = parse("t_6_6_6")
        self.assertEqual(reconstruct(17, *g.make()), (g.name, 1))
        with self.assertRaises(AssertionError):
            reconstruct(17, *g.make(0))

    def test_wrong_wedge_rotation(self):
        g = parse("w_3_15")
        self.assertEqual(g.orbit, 1)
        with self.assertRaises(AssertionError):
            reconstruct(17, *g.make(0))

    def test_lean_list(self):
        src = ROSTER.read_text(encoding="utf-8")
        self.assertEqual(lean_list(src), {k: r["orbit"] for k, r in records().items()})
        with self.assertRaises(ValueError):
            lean_list(src.replace("def roster17", "def missing"))

    def test_receipts(self):
        rows = records()
        check_receipts(rows)
        rows[SAMPLE]["steps"] += 1
        with self.assertRaises(ValueError):
            check_receipts(rows)


class ArchiveTests(unittest.TestCase):
    def test_source_distribution(self):
        self.assertEqual(check_manifest(), 16)
        self.assertFalse(list((ROOT / "certificates").rglob("*.lrat*")))
        with self.assertRaises(FileNotFoundError):
            sources(records()[SAMPLE], None)

    def test_wrong_proof_contents(self):
        row = dict(case="d_3_6_9", bytes=4, steps=1,
                   lrat=hashlib.sha256(b"abc\n").hexdigest())
        with TemporaryDirectory(dir=ROOT, prefix=".check17-") as name:
            work = Path(name)
            path = work / "d_3_6_9.lrat.gz"
            path.write_bytes(gzip.compress(b"xxx\n"))
            with self.assertRaisesRegex(ValueError, "wrong LRAT bytes"):
                unpack(row, work, work)

    def test_plain_archive_without_newline(self):
        data = b"line1\nline2"
        row = dict(case="w_6_12", bytes=len(data), steps=2,
                   lrat=hashlib.sha256(data).hexdigest())
        with TemporaryDirectory(dir=ROOT, prefix=".check17-") as name:
            work = Path(name)
            (work / "w_6_12.lrat").write_bytes(data)
            with redirect_stdout(io.StringIO()):
                self.assertEqual(unpack(row, work, work).read_bytes(), data)

    def test_archive_missing(self):
        with self.assertRaises(FileNotFoundError):
            sources(records()["w_6_12"], None)
        with patch.object(sys, "argv", ["verification", "replay", "--level", "17", "--all"]), \
                patch("verification.__main__.check_package"), \
                patch("verification.__main__.generate") as generate, \
                redirect_stderr(io.StringIO()) as err, redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit):
                main()
            self.assertIn("49 proof(s) missing", err.getvalue())
            generate.assert_not_called()

    def test_no_output_overwrite(self):
        with TemporaryDirectory(dir=ROOT, prefix=".check17-") as name:
            directory = Path(name)
            with workspace(directory, SAMPLE) as case_dir:
                self.assertTrue(case_dir.is_dir())
            with self.assertRaises(FileExistsError):
                with workspace(directory, SAMPLE):
                    self.fail("work directory was reused")


class ReplayTests(unittest.TestCase):
    report = ("CNF verified byte for byte, 350433 clauses\n"
              "LRAT ACCEPTED input.cnf proof.lrat, 967806 actions in 1 ms\n")

    def test_required_acceptance(self):
        self.assertEqual(acceptance(self.report, 350433, 967806), 967806)
        for text, count, steps in (
            ("UNSAT\n", 350433, None), (self.report, 1, None),
            (self.report, 350433, 9), (self.report * 2, 350433, None),
            (self.report.replace("ACCEPTED", "REJECTED"), 350433, None),
        ):
            with self.subTest(report=text), self.assertRaises(ValueError):
                acceptance(text, count, steps)

    def test_solver_exit_alone_is_insufficient(self):
        for status in (0, 10, 20):
            with TemporaryDirectory(dir=ROOT, prefix=".check17-") as name:
                formula = Path(name) / "input.cnf"
                with patch("verification.proof.subprocess.run",
                           return_value=subprocess.CompletedProcess([], status)):
                    with self.assertRaises(ValueError):
                        solve("cadical", formula)


class DistributionTests(unittest.TestCase):
    def test_imports(self):
        for item in pkgutil.iter_modules(algorithms.__path__):
            importlib.import_module("algorithms." + item.name)

    def test_lean_layout(self):
        lean = ROOT / "lean"
        cfg = tomllib.loads((lean / "lakefile.toml").read_text(encoding="utf-8"))
        self.assertEqual(cfg["lean_exe"][0]["root"], "MathProof.Thrackle.Replay")
        self.assertEqual(cfg["version"], "1.0.0")
        sources = list((lean / "MathProof").glob("Thrackle/*.lean"))
        self.assertEqual({p.stem for p in sources}, {"Roster", "Stream", "Replay", "Bipartite", "Nineteen", "Dumbbells", "Thetas", "Bound22", "Twenty", "OddThetas", "Theta21", "Suppressed", "Global"})
        for src in sources + [lean / "MathProof.lean", lean / "Check.lean"]:
            content = src.read_text(encoding="utf-8")
            self.assertNotRegex(content, r"(?m)^\s*(axiom|sorry|admit)\b")
            for module in re.findall(r"(?m)^import\s+(MathProof[\w.]*)", content):
                self.assertTrue(lean.joinpath(*module.split(".")).with_suffix(".lean").is_file())

    def test_case_index(self):
        source = (ROOT / "certificates/CASES.md").read_text(encoding="utf-8")
        for name, row in records().items():
            expected = f"| {row['clauses']} | {row['steps']} | {row['bytes']} |"
            matches = [s for s in source.splitlines() if name in s and expected in s]
            self.assertEqual(len(matches), 1, name)

    def test_relative_links(self):
        excluded = {".git", ".lake", ".venv", "venv", "runs", "archive"}
        md_files = list(ROOT.glob("*.md"))
        for folder in ("algorithms", "certificates", "proofs", "verification", "lean"):
            md_files.extend((ROOT / folder).glob("*.md"))
        md_files.extend((ROOT / "certificates").glob("*/*.md"))
        for md in md_files:
            text = md.read_text(encoding="utf-8")
            for url in re.findall(r"\]\(([^\s()]+)\)", text):
                if url.startswith(("https://", "#")):
                    continue
                relative = (md.parent / url.split("#")[0]).resolve().relative_to(ROOT)
                self.assertFalse(set(relative.parts) & excluded, f"{md.name}: {url}")
                cursor = ROOT
                for part in relative.parts:
                    self.assertTrue(any(child.name == part for child in cursor.iterdir()),
                                    f"broken link in {md.name}: {url}")
                    cursor = cursor / part
        svg = ElementTree.parse(ROOT / "proofs/cores.svg")
        self.assertEqual(len(svg.findall(".//{http://www.w3.org/2000/svg}circle")), 51)


if __name__ == "__main__":
    unittest.main()
