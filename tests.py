#!/usr/bin/env python3

import unittest
import tempfile
from pathlib import Path

import core


class Test(unittest.TestCase):
    def test_clean_bash_history(self):
        cases = [
            ("a\nb\na\t\nc\nb \nc  \n", "a\nb\nc\n", (6, 3)),
            ("a\n\nb\n\na\n", "b\na\n", (5, 2)),
            ("a\n\n b", "a\nb\n", (3, 2)),
            ("\n \n\t\n", "", (3, 0)),
            ("", "", (0, 0)),
        ]
        with tempfile.TemporaryDirectory() as directory:
            history = Path(directory) / "history"
            for source, expected, counts in cases:
                with self.subTest(source=source):
                    history.write_text(source, encoding=core.ENCODING)
                    self.assertEqual(core.clean_bash_history_of_file(str(history)), counts)
                    self.assertEqual(history.read_text(encoding=core.ENCODING), expected)


if __name__ == "__main__":
    unittest.main()
