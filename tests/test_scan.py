import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts.scan import scan


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return p

    def test_duplicates_and_unique_files(self):
        for name, data in [("a.model", b"same"), ("b.model", b"same"),
                           ("c.model", b"diff"), ("other/a.model", b"same")]:
            self.put(name, data)
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*.model")}
        result = scan(self.root)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["files"], ["a.model", "b.model"])
        self.assertEqual(result[0]["potential_redundant_bytes"], 4)
        self.assertEqual(result[0]["sha256"], hashlib.sha256(b"same").hexdigest())
        self.assertEqual(before, {p.relative_to(self.root): p.read_bytes()
                                  for p in self.root.rglob("*.model")})

    def test_empty_and_unrelated_ignored(self):
        for name, data in [("a.model", b""), ("b.model", b""), ("c.txt", b"abc"),
                           ("d.txt", b"abc"), ("a.taiyi", b"abc")]:
            self.put(name, data)
        self.assertEqual(scan(self.root), [])

    def test_same_size_distinct_hashes(self):
        self.put("a.model", b"123")
        self.put("b.model", b"456")
        self.assertEqual(scan(self.root), [])

    def test_multiple_groups(self):
        for name in ("a.model", "b.taiyi", "nested/a.model", "nested/b.model"):
            self.put(name, b"abc")
        self.assertEqual(len(scan(self.root)), 2)

    def test_hardlinks_are_not_reclaimable_copies(self):
        a = self.put("a.model", b"abc")
        try:
            os.link(a, self.root / "b.model")
        except OSError:
            self.skipTest("Hard links not supported")
        self.assertEqual(scan(self.root), [])

    def test_symlinks_are_ignored(self):
        a = self.put("a.model", b"abc")
        try:
            (self.root / "b.model").symlink_to(a)
        except OSError:
            self.skipTest("Symlinks not supported")
        self.assertEqual(scan(self.root), [])

    def test_missing_and_non_directory(self):
        with self.assertRaises(FileNotFoundError):
            scan(self.root / "missing")
        with self.assertRaises(ValueError):
            scan(self.put("file.model", b"abc"))

    def test_changed_file_fails_closed(self):
        self.put("a.model", b"abc")
        self.put("b.model", b"abc")
        from scripts import scan as module
        original = module.identity
        calls = 0
        def changing(s):
            nonlocal calls
            calls += 1
            return original(s) + (calls,)
        with patch.object(module, "identity", changing):
            with self.assertRaises(RuntimeError):
                scan(self.root)

    def test_cli_error(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "scan.py"
        result = subprocess.run([sys.executable, str(script), str(self.root / "missing")],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
