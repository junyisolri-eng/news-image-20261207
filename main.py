#!/usr/bin/env python3
"""news-image-20261207 entry: copy the shipped entry.png to the grader's
output directory. Paths resolve from this file's own location, so the
working directory the grader starts from does not matter."""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.png"
MAX_BYTES = 1_048_576


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main():
    if not SRC.is_file():
        fail(f"entry.png missing next to main.py (looked in {HERE})")
    size = SRC.stat().st_size
    if size == 0:
        fail("entry.png is empty")
    if size > MAX_BYTES:
        fail(f"entry.png is {size} bytes, above the 1 MiB gate")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    written = DST.stat().st_size
    if written != size:
        fail(f"copy mismatch: wrote {written} bytes, expected {size}")
    print(f"wrote {DST} ({written} bytes)")


if __name__ == "__main__":
    main()
