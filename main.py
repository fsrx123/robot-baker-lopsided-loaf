#!/usr/bin/env python3
"""Half Balloon, Half Blanket — a tiny robot baker and its lopsided loaf.

Copies the bundled picture (robot.jpg, a 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), the path the
make.fun gate reads. The gate accepts a whole PNG or JPEG at most 1 MiB
and exactly 1024 by 1024 pixels, so this program validates the bundled
file's size and dimensions before writing anything.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "robot.jpg")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
EXPECTED = (1024, 1024)


def jpeg_dimensions(path):
    """Return (width, height) parsed from a JPEG's start-of-frame marker."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("robot.jpg is not a JPEG file")
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        # SOF0/SOF1/SOF2 carry the frame size.
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no JPEG frame header found in robot.jpg")


def main():
    if not os.path.isfile(SOURCE):
        sys.exit(f"missing bundled image: {SOURCE}")

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        sys.exit(f"robot.jpg is {size} bytes, over the {MAX_BYTES}-byte gate")

    dims = jpeg_dimensions(SOURCE)
    if dims != EXPECTED:
        sys.exit(f"robot.jpg is {dims[0]}x{dims[1]}, expected 1024x1024")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Write via a temp file in the same directory, then rename, so the
    # gate can never observe a half-copied entry.png.
    tmp = dest + ".tmp"
    shutil.copyfile(SOURCE, tmp)
    os.replace(tmp, dest)

    # Re-check what actually landed on disk, not just the source.
    written = os.path.getsize(dest)
    if written != size or jpeg_dimensions(dest) != EXPECTED:
        sys.exit(f"written entry failed verification: {written} bytes")
    print(f"wrote {dest} ({written} bytes, {dims[0]}x{dims[1]} JPEG)")


if __name__ == "__main__":
    main()
