#!/usr/bin/env python3
"""Entry program for make.fun competition news-image-20261204.

Validates the bundled front-page image (entry.png, drawn by
build_image.py) as a whole PNG, then copies it to the output path the
kit specifies: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png,
per the kit's RULES.txt).

Standard library only, no network, no clock, no randomness: the output
bytes are exactly the bundled file's bytes, so two runs are identical.

Usage:
    python3 main.py [--check]

--check validates the bundled image and exits without writing anything.
"""

import argparse
import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB, the competition's size cap
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png(data):
    """Walk the whole PNG, verifying structure and every chunk CRC.

    Returns (width, height). Raises ValueError on any defect.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"file is {len(data)} bytes, over the {MAX_BYTES} byte cap")
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")

    pos = 8
    width = height = None
    seen = set()
    first = True
    while True:
        if pos + 8 > len(data):
            raise ValueError("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        if first and ctype != b"IHDR":
            raise ValueError(
                f"first chunk is {ctype!r}, expected IHDR")
        first = False
        start = pos + 8
        end = start + length
        if end + 4 > len(data):
            raise ValueError(f"truncated {ctype!r} chunk")
        body = data[start:end]
        stored = struct.unpack(">I", data[end:end + 4])[0]
        actual = zlib.crc32(body, zlib.crc32(ctype)) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError(
                f"bad CRC in {ctype!r} chunk: stored {stored:#010x}, "
                f"computed {actual:#010x}")
        if ctype == b"IHDR":
            if seen:
                raise ValueError("duplicate IHDR chunk")
            if length != 13:
                raise ValueError("IHDR chunk has the wrong length")
            width, height = struct.unpack(">II", body[:8])
        elif ctype == b"IEND":
            if length != 0:
                raise ValueError("IEND chunk carries data")
            pos = end + 4
            break
        seen.add(ctype)
        pos = end + 4

    if b"IHDR" not in seen:
        raise ValueError("missing IHDR chunk")
    if b"IDAT" not in seen:
        raise ValueError("missing IDAT chunk (no image data)")
    if pos != len(data):
        raise ValueError(f"{len(data) - pos} trailing bytes after IEND")
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError(
            f"image is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
    return width, height


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate and copy the bundled entry.png.")
    parser.add_argument(
        "--check", action="store_true",
        help="validate the bundled image without writing anything")
    args = parser.parse_args(argv)

    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail(f"bundled image not found: {source}")

    try:
        data = source.read_bytes()
    except OSError as exc:
        fail(f"cannot read bundled image: {exc}")

    try:
        width, height = check_png(data)
    except ValueError as exc:
        fail(f"bundled image is not a valid entry PNG: {exc}")

    digest = hashlib.sha256(data).hexdigest()
    print(f"entry.png: {width}x{height}, {len(data)} bytes, "
          f"sha256 {digest}")

    if args.check:
        print("check passed: bundled image is valid, nothing written")
        return 0

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_path = out_dir / "entry.png"
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    except OSError as exc:
        fail(f"cannot write {out_path}: {exc}")

    # Re-read the output and confirm it is byte-for-byte the bundled
    # image: a partial or altered write must fail loudly, never silently.
    try:
        written = out_path.read_bytes()
    except OSError as exc:
        fail(f"cannot re-read {out_path} to verify it: {exc}")
    if hashlib.sha256(written).hexdigest() != digest:
        fail(f"{out_path} does not match the bundled image after writing")

    print(f"wrote {out_path} (verified byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
