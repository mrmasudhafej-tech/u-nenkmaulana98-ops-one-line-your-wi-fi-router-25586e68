"""Small tests for the router-confession entry."""

import os
import tempfile
import unittest

import main


class TestConfession(unittest.TestCase):
    def test_line_within_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 280)
        self.assertTrue(main.LINE.strip())
        self.assertNotIn("\n", main.LINE)
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_line_is_one_sentence_confession(self):
        self.assertTrue(main.LINE.endswith("."))
        self.assertEqual(main.LINE.count("."), 1)
        self.assertIn("every night", main.LINE)

    def test_write_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "a", "entry.txt")
            second = os.path.join(tmp, "b", "entry.txt")
            main.write_entry(first)
            main.write_entry(second)
            with open(first, "rb") as handle:
                bytes_first = handle.read()
            with open(second, "rb") as handle:
                bytes_second = handle.read()
            self.assertEqual(bytes_first, bytes_second)
            self.assertEqual(bytes_first.decode("utf-8"), main.LINE)
            self.assertFalse(bytes_first.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
