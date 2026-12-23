"""Offline by default. The optional CLI smoke uses a fixed local builder and real reviewer."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

import relay


def fixture(role, prompt, folder):
    if role == "review":
        return relay.invoke(role, prompt, folder, timeout=180)
    for name in ("src", "tests"):
        (folder / name).mkdir(exist_ok=True)
    target = folder / "src/add.py"
    op = "+" if target.exists() else "-"
    target.write_text(f"def add(a, b):\n    return a {op} b\n", encoding="utf-8")
    (folder / "tests/test_add.py").write_text("""import unittest
from src.add import add

class TestAdd(unittest.TestCase):
    def test_values(self):
        for a,b,expected in [(2,3,5),(-4,-1,-5),(0,0,0)]:
            self.assertEqual(add(a,b),expected)
""", encoding="utf-8")
    p = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                       cwd=folder, capture_output=True, text=True, timeout=15)
    return "python -B -m unittest discover -s tests\n" + p.stderr


class Flow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.task = self.root / "tasks/D000.json"
        self.task.parent.mkdir()
        self.task.with_suffix(".md").write_bytes((relay.ROOT / "tasks/D000.md").read_bytes())
        relay.save(self.task, dict(status="ready", files=["src/add.py", "tests/test_add.py"]))

    def run_flow(self, call):
        return relay.relay(self.root, "D000", call)

    def test_retry(self):
        calls = []
        def call(role, prompt, folder):
            calls.append(role)
            if role == "build":
                if len(calls) == 3:
                    self.assertIn("fix subtraction", prompt)
                return fixture(role, prompt, folder)
            return json.dumps(dict(decision="revise" if "FAILED" in prompt else "accepted",
                                   feedback="fix subtraction"))
        self.assertEqual(self.run_flow(call), "accepted")
        self.assertEqual(self.run_flow(call), "not_ready")
        self.assertEqual(calls, ["build", "review"] * 2)
        self.assertFalse((self.root / "src").exists())

    def test_watch(self):
        from unittest.mock import patch
        data = relay.read(self.task)
        relay.save(self.task, dict(data, status="draft"))
        def release(seconds):
            relay.save(self.task, data)
        def call(role, prompt, folder):
            if role == "build":
                raise RuntimeError("simulated stop")
            self.fail("unexpected review")
        with patch.object(relay.time, "sleep", release):
            self.assertEqual(relay.relay(self.root, "D000", call, wait=True), "blocked")
        self.assertEqual(relay.read(self.task)["reason"], "simulated stop")

    def test_classroom_gate(self):
        relay.save(self.task.with_name("D001.json"), relay.read(self.task))
        self.task.with_name("D001.md").write_text("- status: draft")
        with self.assertRaisesRegex(ValueError, "Markdown not released"):
            relay.relay(self.root, "D001", fixture)

    def test_limit(self):
        def call(role, prompt, folder):
            if role == "review":
                return '{"decision":"revise","feedback":"retry"}'
            return fixture(role, prompt, folder)
        self.assertEqual(self.run_flow(call), "blocked")
        self.assertEqual(relay.read(self.task)["iteration"], 3)

    def test_extra_file(self):
        def call(role, prompt, folder):
            (folder / "other").touch()
            return ""
        self.assertEqual(self.run_flow(call), "blocked")

    def test_error(self):
        def call(*args):
            raise RuntimeError("MISSING_CREDENTIAL")
        self.assertEqual(self.run_flow(call), "blocked")
        self.assertEqual(relay.read(self.task)["reason"], "MISSING_CREDENTIAL")

    def test_invalid_review(self):
        self.assertEqual(self.run_flow(lambda r,p,d: fixture(r,p,d) if r=="build" else "OK"), "blocked")

    def test_no_escape(self):
        relay.save(self.task, dict(status="ready", files=["src/../escaped.py"]))
        with self.assertRaises(ValueError):
            self.run_flow(fixture)

    def test_lock(self):
        with relay.lock(self.root / ".relay"):
            with self.assertRaises(OSError):
                self.run_flow(fixture)


if __name__ == "__main__":
    if "--live-review" in sys.argv:
        test = Flow()
        test.setUp()
        try:
            outcome = test.run_flow(fixture)
            state = relay.read(test.task)
            print(outcome, state["iteration"])
            sys.exit(0 if outcome == "accepted" and state["iteration"] == 2 else 1)
        finally:
            test.doCleanups()
    unittest.main()
