#!/usr/bin/env python3
"""Entry point: validate entry.png as a complete PNG, then copy it out."""
import hashlib
import shutil
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def check_png(data: bytes) -> tuple[int, int]:
    if not data.startswith(PNG_SIG):
        raise ValueError("missing PNG signature")
    pos = len(PNG_SIG)
    width = height = None
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        crc_read = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != crc_read:
            raise ValueError(f"CRC mismatch in {kind!r}")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
        if kind == b"IEND":
            seen_iend = True
            pos += 12 + length
            break
        pos += 12 + length
    if not seen_iend:
        raise ValueError("no IEND chunk")
    if width is None or width > 1024 or height > 1024:
        raise ValueError(f"bad dimensions {width}x{height}")
    if len(data) > 1_048_576:
        raise ValueError("over 1 MiB")
    return width, height


def main() -> int:
    # Read the bundled image, verify every chunk, then publish it.
    data = SRC.read_bytes()
    w, h = check_png(data)
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"entry.png OK {w}x{h} {len(data)} bytes sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
