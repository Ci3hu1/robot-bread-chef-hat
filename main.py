#!/usr/bin/env python3
"""Robot bread entry: the chef hat landed on the loaf.

Writes one 1024x1024 picture to /output/entry.png, or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set.

The picture: a tiny earnest kitchen robot dusted in flour, one foot
lifted for balance, proudly holding overhead a hilariously lopsided
sourdough loaf bigger than itself. The twist is that the robot's chef
hat has slipped off and landed tilted on top of the loaf, so the loaf
looks like the chef while the bareheaded robot beams below, unaware.
A flour handprint on its belly and an oversized red oven mitt hanging
from its wrist finish the one clear comic idea, readable at 300px.

The image file is copied byte for byte, so every run writes exactly
the same bytes. Standard library only, no network, no randomness.
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
EXPECTED_SHA256 = "ff9c64bde2392ba9b8ff94e6611ba52289172d77a2c0f9448160f707c1c0589a"
EXPECTED_BYTES = 175779


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if len(data) != EXPECTED_BYTES:
        print("entry.jpg size mismatch", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry.jpg sha256 mismatch", file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, out_path)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
