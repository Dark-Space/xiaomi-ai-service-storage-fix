#!/usr/bin/env python3
"""Read-only Taiyi duplicate scanner for a locally accessible directory."""
import argparse
import hashlib
import json
import os
import stat
from pathlib import Path
from collections import defaultdict


def identity(s):
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_nlink)


def fail(error):
    raise error


def scan(root):
    root = Path(root)
    if root.is_symlink():
        raise ValueError("Directory must not be a symbolic link")
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a directory")
    candidates = defaultdict(list)
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=fail):
        parent = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (parent / d).is_symlink())
        for name in sorted(files):
            p = parent / name
            if p.suffix not in (".model", ".taiyi"):
                continue
            before = p.lstat()
            # Hard links and empty files do not establish independently reclaimable bytes.
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size == 0:
                continue
            candidates[(str(parent.relative_to(root)), before.st_size)].append((p, before))
    groups = defaultdict(list)
    for (directory, size), entries in sorted(candidates.items()):
        if len(entries) < 2:
            continue
        for p, before in entries:
            h = hashlib.sha256()
            flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
            if identity(p.lstat()) != identity(before):
                raise RuntimeError(f"File changed before scan: {p}")
            with os.fdopen(os.open(p, flags), "rb") as f:
                opened = os.fstat(f.fileno())
                # Windows lstat and fstat may report different inode/device metadata.
                # Compare like with like throughout; also check size and mtime across handles.
                if (opened.st_size, opened.st_mtime_ns) != (before.st_size, before.st_mtime_ns):
                    raise RuntimeError(f"File changed before scan: {p}")
                if os.name != "nt" and identity(opened) != identity(before):
                    raise RuntimeError(f"File changed before scan: {p}")
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    h.update(chunk)
                if identity(os.fstat(f.fileno())) != identity(opened):
                    raise RuntimeError(f"File changed during scan: {p}")
            if identity(p.lstat()) != identity(before):
                raise RuntimeError(f"File changed during scan: {p}")
            groups[(directory, size, h.hexdigest())].append(p.name)
    return [{"directory": d, "bytes_per_file": s, "sha256": h, "files": names,
             "potential_redundant_bytes": s * (len(names) - 1)}
            for (d, s, h), names in sorted(groups.items()) if len(names) > 1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version="0.1.0")
    parser.add_argument("directory", help="Local Taiyi directory or local copy")
    args = parser.parse_args()
    try:
        print(json.dumps(scan(args.directory), indent=2, ensure_ascii=False))
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Scan failed: {error}\n")
