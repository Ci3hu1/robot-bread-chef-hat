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


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read width and height from a JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("entry.jpg has a broken JPEG marker")
        marker = data[pos + 1]
        length = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        pos += 2 + length
    raise ValueError("entry.jpg has no JPEG frame segment")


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
    try:
        width, height = jpeg_size(data)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    if (width, height) != (1024, 1024):
        print(f"entry.jpg is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry.jpg is over the 1 MiB gate", file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, out_path)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
