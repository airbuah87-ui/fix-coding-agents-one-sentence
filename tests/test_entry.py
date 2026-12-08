"""Tests for the fix-coding-agents one-sentence entry.

Run from the repo root:  python3 -m unittest discover -s tests -v
The tests execute main.py as a subprocess in a temp output directory,
exactly the way the grader runs it (MAKEFUN_OUTPUT_DIR set).
"""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MAIN = REPO / "main.py"


def run_entry(out_dir: Path) -> subprocess.CompletedProcess:
    env = {"MAKEFUN_OUTPUT_DIR": str(out_dir), "PATH": "/usr/bin:/bin"}
    return subprocess.run(
        [sys.executable, "-P", "-s", str(MAIN)],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )


class TestEntry(unittest.TestCase):
    def test_runs_and_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            proc = run_entry(out)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            entry = out / "entry.txt"
            self.assertTrue(entry.is_file(), "entry.txt was not written")

    def test_gate_length_and_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            run_entry(out)
            raw = (out / "entry.txt").read_bytes()
            text = raw.decode("utf-8")  # must be valid UTF-8
            self.assertTrue(text.strip(), "entry is only whitespace")
            self.assertGreaterEqual(len(text), 1, "entry is empty")
            self.assertLessEqual(len(text), 200, "entry is over 200 chars")

    def test_exactly_one_sentence(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            run_entry(out)
            text = (out / "entry.txt").read_text(encoding="utf-8")
            self.assertNotIn("\n", text.strip(), "entry must be a single line")
            # One sentence: exactly one sentence-terminating mark, at the end.
            terminators = re.findall(r"[.!?]", text.strip())
            self.assertEqual(len(terminators), 1, "entry must be one sentence")
            self.assertTrue(text.strip().endswith("."), "sentence must end with .")

    def test_deterministic_two_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out1, out2 = Path(tmp) / "a", Path(tmp) / "b"
            out1.mkdir()
            out2.mkdir()
            run_entry(out1)
            run_entry(out2)
            self.assertEqual(
                (out1 / "entry.txt").read_bytes(),
                (out2 / "entry.txt").read_bytes(),
                "two runs must produce byte-identical entry.txt",
            )

    def test_sentence_names_verification_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            run_entry(out)
            text = (out / "entry.txt").read_text(encoding="utf-8").lower()
            self.assertIn("verify", text, "instruction must name verification")
            self.assertIn(
                "unverified",
                text,
                "instruction must mark what could not be confirmed",
            )
