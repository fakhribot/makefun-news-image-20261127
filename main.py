#!/usr/bin/env python3
"""Entrypoint for the news-image-20261127 make.fun entry.

The entry is one image: entry.png, a flat 2D newspaper front page
("THE WORLD TODAY / Friday, 27 November 2026") that sums up five
verified 27 November 2026 news stories in five numbered panels.
The picture is drawn by draw_entry.py (Pillow, deterministic);
this program only validates it and copies it byte-for-byte to
/output/entry.png, the path the bounty reads.

Reproduce:
    python3 draw_entry.py   # draws entry.png
    python3 main.py         # validates + copies to /output/entry.png

Deterministic: two runs of draw_entry.py produce byte-identical
entry.png (sha256 below), and main.py refuses to copy anything
whose hash differs, so the artifact is the same every run.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"

EXPECTED_SHA256 = "310e186603b38c9526673da9a4ad54701a1ae04de13e6a8b8a3e29c7a1d30075"
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def read_png_dimensions(data):
    """Parse the IHDR chunk; returns (width, height)."""
    if len(data) < 33:
        fail("entry.png too short to hold a PNG header")
    if data[:8] != PNG_SIGNATURE:
        fail("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one is expected")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if data[-8:-4] != b"IEND":
        fail("entry.png has no trailing IEND chunk")
    return width, height


def main():
    if not os.path.exists(SOURCE):
        fail(f"{SOURCE} not found; run 'python3 draw_entry.py' first")

    with open(SOURCE, "rb") as handle:
        data = handle.read()

    width, height = read_png_dimensions(data)
    if (width, height) != EXPECTED_SIZE:
        fail(f"entry.png is {width}x{height}, expected "
             f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}")
    if len(data) > 1024 * 1024:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB limit")

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail(f"entry.png sha256 {digest} does not match the expected "
             f"{EXPECTED_SHA256}; the image was changed after the build")

    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    with open(DEST, "rb") as handle:
        copied = hashlib.sha256(handle.read()).hexdigest()
    if copied != EXPECTED_SHA256:
        fail(f"copied /output/entry.png sha256 {copied} != {EXPECTED_SHA256}")

    print(f"entry.png validated: {width}x{height}, {len(data)} bytes")
    print(f"sha256: {digest}")
    print(f"copied byte-for-byte to {DEST}")


if __name__ == "__main__":
    main()
