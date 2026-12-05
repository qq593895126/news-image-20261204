#!/usr/bin/env python3
"""Entry for the make.fun bounty "Sum up 4 December's world news in one image".

Writes the pre-rendered summary image to /output/entry.png
(or $OUTPUT_DIR/entry.png when OUTPUT_DIR is set).

The image is a 1024x1024 summary of the top world news of Friday,
4 December 2026, rendered from verified reports (see README.md).
It is bundled in this repo under assets/entry.png; this script copies
it to the location the bounty expects.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    if not os.path.exists(SRC):
        print(f"error: bundled image not found: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    print(f"wrote {DST} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
