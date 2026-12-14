import subprocess
import json
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "instagram-strategist/scripts/ig.py"


def run(mode, data, *args):
    proc = subprocess.run([sys.executable, SCRIPT, mode, *args], input=data,
                          encoding="utf8", capture_output=True, check=True)
    return json.loads(proc.stdout)


class TestStrategy(unittest.TestCase):
    def test_hook(self):
        top, bottom = run("hook", "Hey guys in this video\nSave 3 hours on your first edit")
        self.assertEqual(top["verdict"], "strong")
        self.assertEqual(bottom["verdict"], "weak")

    def test_turkish(self):
        self.assertEqual(run("hook", "Bu videoda üç hata var")[0]["flags"], ["preamble"])

    def test_emoji(self):
        self.assertEqual(run("caption", "\u200bİzmir 👩‍💻 #ışık")["clean"], "İzmir 👩‍💻 #ışık")

    def test_timing(self):
        self.assertEqual(run("beats", "Bir iki\nüç dört", "--wpm", "120")[-1]["end"], 2)

    def test_sparse(self):
        row = run("audit", "account,post,views,reach,sends\na,x,300,100,2")[0]
        self.assertIsNone(row["multiple"])
        self.assertEqual(row["sends_per_reach"], .02)

    def test_groups(self):
        rows = run("audit", "account,post,views,window\na,x,600,7d\na,y,100,7d\na,z,200,7d\na,t,300,7d\na,s,5000,1d\nb,a,999,7d")
        self.assertEqual(rows[0]["multiple"], 3)
        self.assertIsNone(rows[-1]["multiple"])

    def test_zero(self):
        row = run("audit", "account,post,views,baseline,reach,sends\na,x,20,0,0,0")[0]
        self.assertIsNone(row["multiple"])
        self.assertIsNone(row["sends_per_reach"])

    def test_invalid(self):
        for rows in ("a,x,-2", "a,x,3\na,x,4", "a,x,5k"):
            with self.assertRaises(subprocess.CalledProcessError):
                run("audit", "account,post,views\n" + rows)


if __name__ == "__main__":
    unittest.main()
