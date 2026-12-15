"""Use the synthetic example and a temporary journal across fresh processes."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "research-predictions"
SCRIPT = SKILL / "scripts" / "journal.py"


class JournalTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "private" / "log.jsonl"
        example = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("```jsonl\n")[1].split("```")[0]
        self.events = [json.loads(line) for line in example.splitlines()]

    def call(self, *args, rows=(), success=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--file", str(self.path), *args],
            input="".join(json.dumps(row) + "\n" for row in rows),
            capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0 if success else 2, result.stderr)
        return result.stdout

    def test_resume_blind_then_resolve(self):
        self.call("append", rows=self.events[:3])
        initial = self.path.read_bytes()
        view = self.call("open", "--project", "parser")
        self.assertIn("demo-01", view)
        self.assertNotIn("researcher", view)
        self.assertNotIn("0.7", view)
        self.assertEqual(self.call("open", "--project", "other"), "")
        self.call("append", rows=self.events[3:])
        self.assertTrue(self.path.read_bytes().startswith(initial))
        self.assertEqual(self.call("open"), "")
        self.assertEqual(json.loads(self.call("show", "demo-01")), self.events)
        self.call("append", rows=[dict(self.events[1], by="late")], success=False)

    def test_inconclusive_stays_open(self):
        self.call("append", rows=self.events[:2] + [dict(self.events[-1], verdict="inconclusive")])
        self.assertIn("demo-01", self.call("open"))
        self.call("append", rows=self.events[-1:])
        self.assertEqual(self.call("open"), "")

    def test_bad_batch_or_conflict_leaves_history_intact(self):
        question, forecast = self.events[:2]
        self.call("append", rows=[question])
        original = self.path.read_bytes()
        for bad in [question, forecast, dict(forecast, id="missing"),
                    dict(forecast, p_yes=70), dict(forecast, p_yes=True)]:
            self.call("append", rows=[forecast, bad], success=False)
            self.assertEqual(original, self.path.read_bytes())
        self.path.with_name(self.path.name + ".lock").touch()
        self.call("append", rows=[forecast], success=False)
        self.assertEqual(original, self.path.read_bytes())
