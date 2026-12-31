"""Regressions for the order-20 classification, with no SAT or Lean subprocess."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import reproduce
from algorithms import atlas20 as art, bipartite20 as bip
from verification import twenty as v
from verification.ledgers import ROOT, ROSTER, lean_list


class TwentyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.files = v.generate()
        cls.rows = cls.data["cores"]
        cls.by_id = {r["id"]: r for r in cls.rows}

    def test_two_censuses(self):
        self.assertEqual(self.data["parent_count"], 71)
        self.assertEqual(len(bip.partitions()), 19)
        self.assertEqual(bip.partitions(), {r["case"] for r in self.rows})
        self.assertEqual([r["lengths"][0] for r in self.rows[:10]], [1]*3+[3]*4+[5]*2+[7])
        self.assertEqual([r["lengths"][2] for r in self.rows[10:]], [1]*3+[3]*2+[5]*2+[7,9])
        self.assertEqual([r["orbit"] for r in self.rows], [0]*19)
        for r in self.rows:
            self.assertEqual(len({frozenset(e) for e in r["edges"]}), 21)
            self.assertGreaterEqual(min(r["cycles"]), 6)
            self.assertTrue(all(x % 2 == 0 for x in r["cycles"]))

    def test_omission_and_duplicates(self):
        with patch.object(bip, "partitions", return_value=bip.partitions()-{"t_7_7_7"}):
            with self.assertRaisesRegex(ValueError, "differ"):
                bip.classify()
        base = list(bip.listing(20))
        for seq in (base[1:], base + [base[0]], base[:-1]+[base[0]]):
            with patch.object(bip, "listing", return_value=seq), self.assertRaises(ValueError):
                bip.classify()

    def test_general_graph_check_is_active(self):
        with patch.object(bip, "two_color", return_value=None), self.assertRaisesRegex(ValueError, "parity"):
            bip.classify()
        with patch.object(bip, "reconstruct", return_value=("x",0)), self.assertRaisesRegex(ValueError, "chain"):
            bip.classify()

    def test_unit_paths_and_pole_orders(self):
        for r in self.rows[:3]:
            self.assertEqual(r["edges"][0],[0,1])
            self.assertEqual(r["rotations"]["1"][0],0)
        for r in self.rows[10:13]:
            p = r["lengths"][0]
            self.assertEqual(r["edges"][p],[0,p])
            self.assertEqual(r["rotations"][str(p)], [p,p+1,20])
        self.assertEqual(self.by_id["20-T06"]["rotations"], {"0":[0,3,10],"1":[2,9,20]})
        self.assertEqual(self.by_id["20-T07"]["rotations"], {"0":[0,3,12],"1":[2,11,20]})

    def test_exact_six_and_two_inside_thirteen(self):
        self.assertEqual({r["id"] for r in self.rows if r["w22"]},
                         {"20-T01","20-T02","20-T03","20-D01","20-D02","20-D03"})
        self.assertEqual([r["wedge"] for r in self.rows if r["w22"]],
                         [[6,16],[8,14],[10,12],[8,14],[10,12],[12,10]])
        self.assertEqual(sum(not r["w22"] for r in self.rows), 13)
        self.assertEqual([r["id"] for r in self.rows if art.section(r)=="direct"], ["20-T06","20-T07"])
        self.assertEqual(sum(art.section(r)=="other" for r in self.rows), 11)
        with patch.object(art, "DIRECT", frozenset()):
            self.assertEqual(bip.classify()[1], self.rows)

    def test_bad_metadata(self):
        for k, value in (("w22",False),("orbit",1),("wedge",[7,15]),("rotations",{}),
                         ("parts",[list(range(10)),list(range(10,20))]),("id","T01")):
            rows = deepcopy(self.rows)
            rows[0][k] = value
            with self.subTest(k=k), self.assertRaises(ValueError):
                v.check_rows(rows)

    def test_graphics(self):
        for row in self.rows:
            src = self.files[f"{v.DIAGRAMS}/{row['case']}.svg"]
            v.validate_svg(src, [row], True)
            self.assertIn(f"../{v.DIAGRAMS}/{row['case']}.svg", self.files[v.INDEX])
        v.validate_svg(self.files[f"{v.DIAGRAMS}/index.svg"], self.rows, False)
        self.assertEqual(len(self.files), 23)

    def test_corrupt_graphics(self):
        src = art.detail(self.rows[0])
        for old, new in ((art.TEAL, art.GOLD), ('data-ends="0 1"','data-ends="1 0"'),
                         ('data-label="1"', 'data-label="2"'), ('data-branch="0"', 'data-branch="5"'),
                         ('x1="85.00"', 'x1="86.00"'), ('data-chain="0"','data-chain="2"')):
            altered = src.replace(old, new)
            self.assertNotEqual(altered, src)
            with self.subTest(old=old), self.assertRaises(ValueError):
                v.validate_svg(altered, self.rows[:1], True)

    def test_offline_atlas_payload(self):
        page = self.files["diagrams/20/index.html"]
        for token in ("<script src", "<iframe", "fetch(", "@import", "XMLHttpRequest", "https://"):
            self.assertNotIn(token, page)
        self.assertIn("connect-src 'none'", page)
        payload = json.loads(page.split("const rows = ", 1)[1].split(";\n", 1)[0])
        self.assertEqual([r["case"] for r in payload], [r["case"] for r in self.rows])
        for entry, expected in zip(payload, self.rows):
            self.assertEqual(entry.pop("svg"), art.detail(expected))
            if art.section(expected) == "direct":
                proof = entry.pop("proof")
                parents, leaves = art.partition(expected["case"])
                self.assertEqual(proof["parents"], parents)
                self.assertEqual(proof["leaves"], list(map(list, leaves)))
            self.assertEqual(entry.pop("group"), art.section(expected))
            self.assertEqual(entry.pop("label"), art.label(expected))
            self.assertEqual(entry, expected)

    def test_lean_roster(self):
        src = ROSTER.with_name("Twenty.lean").read_text(encoding="utf-8")
        self.assertEqual(lean_list(src,20), {r["case"]:0 for r in self.rows})
        audit = (ROOT/"lean"/"Check.lean").read_text(encoding="utf-8")
        for thm in ("inventory20","member20","split20","afterW22"):
            self.assertIn(f"#print axioms ThrackleTwenty.{thm}",audit)

    def test_generation_does_not_read_published_answers(self):
        original = Path.open
        reads = set()

        def guard(path, *args, **kwargs):
            reads.add(path.name)
            if path.name != "gallery20.html.in":
                raise AssertionError(path)
            return original(path, *args, **kwargs)

        with patch.object(Path,"open",guard):
            self.assertEqual(v.generate(),(self.data,self.files))
        self.assertEqual(reads, {"gallery20.html.in"})

    def test_cli_export(self):
        with TemporaryDirectory() as tmp, patch("reproduce.run") as tool, \
                patch("shutil.which", return_value=None), redirect_stdout(StringIO()) as result:
            folder = Path(tmp)/"fresh"
            with patch.object(sys,"argv",["reproduce.py","--classify20","--out",str(folder)]):
                reproduce.main()
                with redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                    reproduce.main()
            tool.assert_not_called()
            self.assertIn("CLASSIFICATION 20 PASS",result.getvalue())
            for rel, source in self.files.items():
                self.assertEqual((folder/rel).read_bytes(),source.encode("utf-8"))
            self.assertEqual(json.loads((folder/v.DATA).read_text(encoding="utf-8")),self.data)

    def test_incompatible_modes(self):
        for arg in ("--audit19","--audit22","--through 17","--cache tmp","--solver exe",
                    "--archive .","--only X","--cache-only","--independent22","--classify19"):
            with patch.object(sys,"argv",["reproduce.py","--classify20",*arg.split()]), \
                    redirect_stderr(StringIO()), self.assertRaises(SystemExit) as caught:
                reproduce.main()
            self.assertEqual(caught.exception.code, 2)

    def test_blind_comparison(self):
        with TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            first = Path(tmp)/"one"
            second = Path(tmp)/"two"
            for folder in (first, second):
                v.export(self.files, folder)
            v.compare_exports(first, second)
            with self.assertRaisesRegex(ValueError,"different export"):
                v.compare_exports(first,first)
            (second/v.DATA).write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError,"export differs"):
                v.compare_exports(first, second)
            (second/"extra.txt").write_bytes(b"x")
            with self.assertRaisesRegex(ValueError,"file lists"):
                v.compare_exports(first, second)

    def test_tampered_output_rejected(self):
        with TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            v.export(self.files,Path(tmp)/"copy")
            with patch.object(v,"ROOT",Path(tmp)/"copy"):
                (v.ROOT/v.INDEX).write_text("bad table",encoding="utf-8")
                with self.assertRaisesRegex(ValueError,"changed file"):
                    v.verify()
