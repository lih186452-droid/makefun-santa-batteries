import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


EXPECTED = "Santa never gives violins because practice sounds like cats negotiating a hostage."


class EntryTest(unittest.TestCase):
    def test_exact_entry_and_write(self):
        self.assertEqual(main.ENTRY, EXPECTED)
        self.assertEqual(len(main.ENTRY), len(EXPECTED))
        self.assertEqual(len(main.ENTRY.split()), len(EXPECTED.split()))

        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "output" / "entry.txt"
            with patch.object(main, "Path", side_effect=lambda value: target):
                written = main.write_entry()
            self.assertEqual(written, target)
            self.assertEqual(target.read_text(encoding="utf-8"), EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main(verbosity=0)
    print("OK")
