"""Offline checks for the paired behavior trial helper."""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EvaluationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "results.csv"

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, ROOT / "evaluate.py", *args],
                                capture_output=True, encoding="utf-8", cwd=self.path.parent)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout + result.stderr

    def test_prompts_and_rubrics(self):
        prompts = json.loads((ROOT / "evals/prompts.json").read_text(encoding="utf-8"))
        rubric = (ROOT / "evals/rubric.md").read_text(encoding="utf-8")
        self.assertEqual(self.cli("list").splitlines(), list(prompts))
        for name, prompt in prompts.items():
            self.assertIn(f"| {name} |", rubric)
            self.assertEqual(self.cli("prompt", name).strip(), prompt)

    def test_sheet_and_summary(self):
        args = ("sheet", self.path, "--client", "sample", "--model", "example",
                "--cases", "spec", "control", "--repeats", "2")
        self.cli(*args)
        self.cli(*args, success=False)
        with self.path.open(newline="") as stream:
            rows = list(csv.reader(stream))
        self.assertEqual(len(rows), 9)
        self.assertEqual([r[4] for r in rows[1::2]], ["plain", "guided", "guided", "plain"])
        self.assertIn("4 incomplete", self.cli("report", self.path))
        rows[1][5:] = ["1", "2", "0", "30"]
        rows[2][5:] = ["0", "1", "1", "45"]
        rows[3][5:] = ["1", "2", "", ""]
        with self.path.open("w", newline="") as stream:
            csv.writer(stream).writerows(rows)
        result = self.cli("report", self.path)
        self.assertIn("1 complete, 3 incomplete", result)
        self.assertIn("regression: spec", result)
        self.assertIn("+15.00", result)
        self.assertIn("+1.00", result)

    def test_invalid_or_duplicate_scores(self):
        pilot = (ROOT / "evals/pilot.csv").read_text(encoding="utf-8")
        for content in (pilot.replace(",0,1,,", ",4,1,,"), pilot + pilot.splitlines()[1] + "\n"):
            self.path.write_text(content)
            self.cli("report", self.path, success=False)

    def test_pilot(self):
        result = self.cli("report", ROOT / "evals/pilot.csv")
        self.assertIn("plain: 6/10 passed", result)
        self.assertIn("guided: 9/10 passed", result)
        self.assertNotIn("seconds", result)
        followup = self.cli("report", ROOT / "evals/followup.csv")
        self.assertEqual(followup.count("1/1 passed"), 2)
