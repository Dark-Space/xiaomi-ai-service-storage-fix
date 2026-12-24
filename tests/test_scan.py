import tempfile
import unittest
from pathlib import Path
from scripts.scan import scan

class ScanTests(unittest.TestCase):
    def test_duplicates_and_unique_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.model").write_bytes(b"same")
            (root / "b.model").write_bytes(b"same")
            (root / "c.model").write_bytes(b"diff")
            (root / "other").mkdir()
            (root / "other" / "a.model").write_bytes(b"same")
            result = scan(root)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["files"], ["a.model", "b.model"])
            self.assertEqual(result[0]["potential_redundant_bytes"], 4)
            self.assertEqual(len(list(root.rglob("*.model"))), 4)

if __name__ == "__main__":
    unittest.main()
