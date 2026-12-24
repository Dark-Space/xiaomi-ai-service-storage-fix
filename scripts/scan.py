#!/usr/bin/env python3
"""Read-only Taiyi duplicate scanner for a locally accessible directory."""
import argparse
import hashlib
import json
from pathlib import Path
from collections import defaultdict

def scan(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a directory")
    groups = defaultdict(list)
    for p in sorted(root.rglob("*")):
        if p.is_symlink() or not p.is_file():
            continue
        if p.suffix not in (".model", ".taiyi"):
            continue
        before = p.stat()
        h = hashlib.sha256()
        with p.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        after = p.stat()
        if (before.st_size, before.st_mtime_ns, before.st_ino) != (after.st_size, after.st_mtime_ns, after.st_ino):
            raise RuntimeError(f"File changed during scan: {p}")
        groups[(str(p.parent.relative_to(root)), after.st_size, h.hexdigest())].append(p.name)
    return [{"directory": d, "bytes_per_file": s, "sha256": h, "files": names,
             "potential_redundant_bytes": s * (len(names)-1)}
            for (d,s,h), names in groups.items() if len(names)>1]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", help="Local Taiyi directory or local copy")
    args = parser.parse_args()
    print(json.dumps(scan(args.directory), indent=2, ensure_ascii=False))
