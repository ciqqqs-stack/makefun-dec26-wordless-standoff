import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

HERE = Path(__file__).resolve().parent


class TestEntry(unittest.TestCase):
    def test_dimensions_and_size_cap(self):
        entry = HERE / "entry.png"
        self.assertEqual(main.png_dimensions(entry), (1024, 1024))
        self.assertLessEqual(entry.stat().st_size, 1_048_576)
        self.assertGreater(entry.stat().st_size, 0)

    def test_copy_works(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            result = subprocess.run(
                [sys.executable, "-P", "-s", "main.py"],
                cwd=HERE, env=env, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            copied = Path(tmp) / "entry.png"
            self.assertTrue(copied.is_file())
            self.assertEqual(copied.read_bytes(),
                             (HERE / "entry.png").read_bytes())
            self.assertEqual(main.png_dimensions(copied), (1024, 1024))
            self.assertLessEqual(copied.stat().st_size, 1_048_576)


if __name__ == "__main__":
    unittest.main()
