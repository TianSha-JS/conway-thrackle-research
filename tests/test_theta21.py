"""Direct, conditional and audit dispatch, with NO external solver or proof subprocess."""
import argparse
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import reproduce
from algorithms.extend21 import layers
from algorithms.separate import Encoder
from algorithms.theta21 import CASE, SUPPORT, coverage, windows
from verification import order21 as v


class Theta21Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta = v.load()
        cls.blocks, cls.hub, cls.windows = v.inventory(cls.meta)

    def test_all_words(self):
        words = [w for block in self.blocks for w in block]
        self.assertEqual(len(set(words)), 52)
        self.assertTrue(all(len(w) == 22 and set(w) == {"0", "1"} for w in words))
        self.assertEqual([i for i, b in enumerate(self.blocks) if len(b) == 2], [9, 13])
        self.assertTrue(all(sorted(b) == b for b in self.blocks))

    def test_signed_poles_and_extensions(self):
        enc = Encoder(*CASE.make())
        self.assertEqual((enc.s[3,0], -enc.s[10,1]), (-2, 28))
        result = layers(enc, self.hub, enc.C.inputs)
        self.assertEqual(list(map(len, result)), [66,66,57,57])
        self.assertTrue(all(len(set(map(abs, r))) == 28 for a in result for r in a))

    def test_shorten_every_window(self):
        rows = windows(CASE)
        self.assertEqual([w["triple"] for w in rows],
                         [[a, a+1, a+2] for start in (2,12) for a in range(start,start+8)])
        self.assertEqual(len({tuple(w["removed"]) for w in rows}), 16)
        self.assertEqual(self.meta["support"]["case"], SUPPORT)
        self.assertNotIn("lrat", self.meta["support"])

    def test_wrong_star_or_dependency(self):
        for field in ("support", "representatives", "keys", "labels"):
            m = deepcopy(self.meta)
            if field == "support":
                m[field]["case"] = "t_2_6_12"
            else:
                m[field].reverse()
            with self.subTest(field=field), self.assertRaises(AssertionError):
                coverage(m)

    def test_no_duplicate_parent_or_missing_child(self):
        for field, replacement in (("branch","10"), ("stream","21-S09"),
                                   ("cnf",self.meta["receipts"][1]["cnf"]),
                                   ("steps",0), ("clauses",1096160)):
            m = deepcopy(self.meta)
            m["receipts"][10][field] = replacement
            with self.subTest(field=field), self.assertRaises(ValueError):
                v.inventory(m)
        m = deepcopy(self.meta)
        m["receipts"].pop(9)
        with self.assertRaises(ValueError):
            v.inventory(m)

    def test_schedule_and_lean(self):
        lean = (v.ROOT/"lean/MathProof/Thrackle/Theta21.lean").read_text(encoding="utf-8")
        counts = re.search(r"def sizes : List Nat := \[([0-9,]+)\]",lean)[1]
        self.assertEqual(list(map(int, counts.split(","))), list(map(len,self.blocks)))
        branch = re.search(r"if i = 9 then \[(.*?)\] else",lean)[1]
        extra = [int(i) for i in re.findall(r"\(9,([0-9]+)\)",branch)]
        self.assertEqual([int(r["branch"],2) for r in self.meta["receipts"] if r["branch"]],extra)

    def test_exports(self):
        files = v.exports(self.meta, self.blocks, self.windows)
        self.assertEqual(len(files), 3)
        svg = ElementTree.fromstring(files["diagrams/21/t_2_10_10.svg"])
        self.assertEqual(len(svg.findall(".//*[@data-v]")),21)
        self.assertEqual(len(svg.findall(".//*[@data-e]")),22)
        html = files["diagrams/21/index.html"]
        self.assertNotIn("@@",html)
        self.assertNotRegex(html,r"(?i)<(?:img|script|iframe|link)\b[^>]*\b(?:src|href)=")
        self.assertIn("connect-src 'none'",html)
        with TemporaryDirectory() as tmp:
            out = Path(tmp)/"new"
            v.verify_files(self.meta,self.blocks,self.windows,out)
            for name in files:
                self.assertEqual((out/name).read_bytes(), (v.ROOT/name).read_bytes())
            with self.assertRaises(FileExistsError):
                v.verify_files(self.meta,self.blocks,self.windows,out)

    def test_cli_rejects_mixed_or_invalid_modes(self):
        for flags in ("--audit21 --solver s", "--audit21 --cache q", "--theta21 --audit21",
                      "--theta21 --only T03", "--theta21 --only 21-S09", "--theta21 --audit19",
                      "--independent21 --only 21-S09-10", "--independent21 --cache-only",
                      "--independent21 --solver s --cache-only --cache q", "--audit21 --only ../21-S00",
                      "--theta21 --archive x", "--theta21 --lean", "--independent21 --out x"):
            with self.subTest(flags=flags), patch.object(sys, "argv", ["reproduce.py",*flags.split()]), \
                 patch("subprocess.run", side_effect=AssertionError("unexpected process")), \
                 redirect_stderr(StringIO()), self.assertRaises(SystemExit) as caught:
                reproduce.main()
            self.assertEqual(caught.exception.code,2)

    def test_dispatch_without_external_tools(self):
        def support(case, folder, **kwargs):
            self.assertEqual(case.name, SUPPORT)
            self.assertFalse(kwargs["splice"])
            p = folder/"input.cnf"
            p.write_bytes(b"p cnf 135505 717202\n")
            return p, {}

        for flags, count, tag, uses_t03 in [
                ("--audit21",17,"AUDIT",True), ("--theta21",16,"THETA",False),
                ("--independent21",17,"INDEPENDENT",True),
                ("--independent21 --cache . --cache-only",17,"INDEPENDENT",True),
                ("--independent21 --only T03",1,"PARTIAL",True),
                ("--independent21 --only 21-S09-01",2,"PARTIAL",True),
                ("--theta21 --only 21-S09-00",1,"PARTIAL",False),
                ("--independent21 --only 21-S11",1,"PARTIAL",False)]:
            with self.subTest(flags=flags), patch.object(sys, "argv", ["reproduce.py",*flags.split()]), \
                 patch("subprocess.run", side_effect=AssertionError("unexpected process")), \
                 patch("reproduce.run") as build, patch("shutil.which",return_value="lake"), \
                 patch("reproduce.find_solver",return_value="cadical") as find, \
                 patch.object(Path,"is_file",return_value=True), patch.object(v,"shared",return_value=(None,None)), \
                 patch.object(v,"strengthen"), patch.object(v,"leaf") as leaf, \
                 patch.object(v,"four_input",side_effect=support) as direct, \
                 patch.object(v,"fresh",return_value=1) as check, redirect_stdout(StringIO()) as out:
                reproduce.main()
            self.assertIn(tag+" 21 PASS",out.getvalue())
            self.assertEqual(direct.call_count,int(uses_t03))
            self.assertEqual(leaf.call_count,count-int(uses_t03))
            self.assertEqual(find.call_count,int(tag!="AUDIT" and "--cache-only" not in flags))
            if tag=="AUDIT":
                build.assert_not_called()
                check.assert_not_called()
            else:
                self.assertEqual(len({c.args[0]["cnf"] for c in check.call_args_list}),count)
                self.assertEqual(check.call_args_list[0].args[0]["case"]==SUPPORT,uses_t03)

    def test_refuse_incomplete_or_failed_replay(self):
        args = argparse.Namespace(only=None, independent21=True, audit21=False)
        planned = {"T03"} | {r["stream"] for r in self.meta["receipts"]}
        done = {k:1 for k in planned}
        for key in planned:
            wrong = done.copy()
            wrong.pop(key)
            with self.assertRaises(ValueError):
                v.finish(args,planned,wrong)
            wrong[key] = 0
            with self.assertRaises(ValueError):
                v.finish(args,planned,wrong)
