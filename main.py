#!/usr/bin/env python3
"""Wordless Standoff — write the square illustration.

Validates that the bundled entry.png is a 1024x1024 PNG of at most
1 MiB (1,048,576 bytes) via its header and file size, then copies it
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library only.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

EXPECTED = (1024, 1024)
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) from a PNG IHDR header, or raise ValueError."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"error: missing {source}", file=sys.stderr)
        return 1
    size = source.stat().st_size
    if size == 0:
        print("error: entry.png is empty", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"error: entry.png is {size} bytes, over the {MAX_BYTES}-byte cap",
              file=sys.stderr)
        return 1
    try:
        width, height = png_dimensions(source)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if (width, height) != EXPECTED:
        print(f"error: entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({width}x{height} PNG, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
