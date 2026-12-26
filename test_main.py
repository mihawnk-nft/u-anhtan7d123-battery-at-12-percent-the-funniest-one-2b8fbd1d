"""Gate tests: run main.py the way the grader does and check the output."""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
        check=True, env=env, cwd=HERE, timeout=30,
    )
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_gate_conditions(self):
        with tempfile.TemporaryDirectory() as d:
            raw = run_once(d)
        text = raw.decode("utf-8")  # must be valid UTF-8
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 140)
        self.assertTrue(text.strip(), "not only white space")
        self.assertNotIn("\n", text, "exactly one line")

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            self.assertEqual(run_once(d1), run_once(d2))


if __name__ == "__main__":
    unittest.main()
