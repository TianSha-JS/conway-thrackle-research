"""Independent count checks and negative tests. No solver or external process."""
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from algorithms.face_rows import ceilings, LENGTHS, octagons, rows
import reproduce
from verification import global_bound as gb


class Rows(unittest.TestCase):
    def test_multiset_counts(self):
        # Generating function in two budget variables. Each segment length
        # adds its two gap costs. The A variable only uses the first budget.
        for d, expected in zip(LENGTHS, gb.EXPECTED, strict=True):
            allowed = {14:(0,0,2), 16:(0,3,5), 18:(3,5,7), 20:(5,8,10)}.get(d, (6,8,10))
            count = Counter({(0,0): 1})
            for cap, (near, far) in zip(allowed, ((6,9),(4,5),(2,1))):
                for size in range(1, cap+1):
                    for (x,y), value in list(count.items()):
                        u,v = x+near+size, y+far+size
                        while u <= d and v <= d:
                            count[u,v] += value
                            u += near+size
                            v += far+size
            self.assertEqual(sum((d-u+1)*num for (u,v),num in count.items()), expected[0])
            self.assertEqual(sum(1 for _ in rows(d)), expected[0])

    def test_equations(self):
        tight = []
        for d in LENGTHS:
            for r in rows(d):
                g,p,q,w,n,rebate,s1,s2 = r.values()
                a,b,c = map(len,(r.hexagons,r.octagons,r.decagons))
                h,o,t = map(sum,(r.hexagons,r.octagons,r.decagons))
                self.assertEqual(d, g+h+o+t)
                self.assertGreaterEqual(g, max(6*a+4*b+2*c+r.A,9*a+5*b+c))
                self.assertEqual(w, 10*g - 120 + 5*o + 8*t)
                self.assertEqual(n, 120+20*h+15*o+12*t)
                self.assertEqual(rebate, 210*(2*b-3*q))
                self.assertEqual(s1, 771*w-49*n-540*r.A+1080*(a+b+c+p)-rebate)
                self.assertEqual(s2, 24*w-n)
                self.assertGreaterEqual(min(s1,s2), 0)
                if not s1:
                    tight.append((d,r.octagons,r.decagons,r.A))
        self.assertEqual(set(tight), {(14,(),(2,2,2),k) for k in (0,2)}
                         | {(16,(3,3),(),k) for k in (0,2)})

    def test_partitions(self):
        table = dict(octagons())
        self.assertEqual(len(table), 22)
        for parts, credit in table.items():
            self.assertEqual(sum(parts), 8)
            for q in range(parts.count(3)+1):
                self.assertGreaterEqual(420*len(parts)-630*q, credit)
                self.assertGreaterEqual(credit, 0)

    def test_tail(self):
        # For d >= 28 both lower bounds on the margins grow linearly.
        for slope, intercept in ((771*6-980, -771*120-5880),
                                 (24*6-20, -24*120-120)):
            self.assertGreater(slope, 0)
            self.assertGreater(28*slope + intercept, 0)

    def test_invalid(self):
        for d in (12,13,28):
            with self.assertRaises(ValueError):
                next(rows(d))
        for n,b in ((-1,False),(True,False),(0,False),(100,1),(4.5,True)):
            with self.assertRaises(ValueError):
                ceilings(n,b)

    def test_comparisons(self):
        self.assertEqual(ceilings(100,False),(120,117,117,100))
        self.assertEqual(ceilings(100,True),(120,116,116,100))
        for n in (1,2,13,1000000,999999999):
            for flag in (False,True):
                _,a,b,_ = ceilings(n,flag)
                c = 1+int(flag)
                self.assertEqual(a*1347 <= max(1347*n,1604*n-1640*c) < (a+1)*1347, True)
                self.assertEqual(b*21 <= max(21*n,25*(n-c)) < (b+1)*21, True)


class Distribution(unittest.TestCase):
    def test_export(self):
        with TemporaryDirectory() as folder:
            out = Path(folder)/"data"
            gb.verify(out)
            digest = sha256((out/"rows.csv").read_bytes()).hexdigest()
            self.assertEqual((out/"rows.sha256").read_text().strip(), digest+"  rows.csv")
            self.assertEqual(len((out/"rows.csv").read_bytes().splitlines()),39912)
            with self.assertRaises(FileExistsError):
                gb.verify(out)

    def test_tamper(self):
        files, full = gb.artifacts()
        for name in files:
            with self.subTest(name=name), patch.object(gb,"artifacts",return_value=(
                    {**files,name:files[name]+b"x"},full)), self.assertRaises(ValueError):
                gb.verify()

    def test_assets(self):
        html=(gb.DIR/"index.html").read_text(encoding="utf-8")
        self.assertNotIn("@@",html)
        self.assertNotRegex(html,r'<(?:script|img|iframe) [^>]*src=')
        for name in (*gb.PLATES,"dual"):
            root=ET.parse(gb.DIR/(name+".svg")).getroot()
            self.assertTrue(root.attrib["viewBox"])
        for link in ("../../proofs/global.md","../../proofs/global.zh-CN.md",
                     "../../verification/global.md","../../verification/global.zh-CN.md",
                     "../21/index.html","dual.svg"):
            self.assertTrue((gb.DIR/link).is_file(),link)

    def test_published_table(self):
        from csv import reader
        doc=(gb.ROOT/"certificates"/"GLOBAL.md").read_text(encoding="utf-8")
        data=(gb.ROOT/"certificates"/"long-faces.csv").read_text().splitlines()
        for row in reader(data[1:]):
            expected="|"+"|".join(f"{int(n):,}" for n in row)+"|"
            self.assertEqual(doc.count(expected),1,expected)

    def test_lean_exports(self):
        exports=(gb.ROOT/"lean"/"Check.lean").read_text()
        for name in ("globalBound","withoutTwelve","orderNonneg","shortTotal","noTwelve"):
            self.assertIn("#print axioms ThrackleGlobal."+name,exports)

    def test_bad_arguments(self):
        for s in ("--audit-global --solver bogus","--audit-global --cache c",
                  "--audit-global --audit19","--audit-global --only T03",
                  "--audit-global --audit21","--audit-global --archive x",
                  "--rebuild-global --lean","--rebuild-global --inputs","--inputs"):
            with self.subTest(flags=s), patch.object(sys,"argv",["reproduce.py",*s.split()]), \
                 patch("reproduce.run",side_effect=AssertionError("unexpected command")), \
                 redirect_stderr(StringIO()),self.assertRaises(SystemExit) as e:
                reproduce.main()
            self.assertEqual(e.exception.code,2)

    def test_dispatch(self):
        for flags, modes in (("--audit-global",[]),
              ("--audit-global --inputs",["--audit22","--audit19","--audit20","--audit21"]),
              ("--rebuild-global",["--original","--bipartite19","--thetas20","--theta21"])):
            with patch.object(sys,"argv",["reproduce.py",*flags.split()]), \
                 patch.object(reproduce,"run") as run, patch.object(gb,"verify"), \
                 patch("shutil.which",return_value="lake"), \
                 patch.object(reproduce,"find_solver",return_value="dummy"), redirect_stdout(StringIO()):
                reproduce.main()
                calls=[c.args for c in run.call_args_list]
                self.assertEqual([x[4] for x in calls if x[0]==sys.executable], modes)
                if "--audit-global" in flags:
                    self.assertFalse(any("--solver" in x for x in calls))

    def test_failure_stops_before_success(self):
        buf=StringIO()
        with patch.object(sys,"argv",["reproduce.py","--rebuild-global"]), \
             patch.object(gb,"verify"), patch("shutil.which",return_value="lake"), \
             patch.object(reproduce,"find_solver",return_value="dummy"), \
             patch.object(reproduce,"run",side_effect=[None,None,None,RuntimeError("stop")]), \
             redirect_stdout(buf), self.assertRaises(RuntimeError):
            reproduce.main()
        self.assertNotIn("GLOBAL FINITE PASS",buf.getvalue())
