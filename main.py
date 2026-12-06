#!/usr/bin/env python3
"""Hand in the entry: copy the committed entry.png to /output/entry.png.

The picture itself was drawn by make_image.py, a one-off program the
maker ran while building this entry; the PNG is committed to the
repository so the hand-in is a byte-for-byte copy with no drawing step
left to go wrong at grade time.
"""
import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"missing {source}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
