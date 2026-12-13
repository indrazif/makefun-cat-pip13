#!/usr/bin/env python3
"""One Image: The Cat Is Innocent -- Pip entry.
Writes ONE image to /output/entry.png: a prim white cat sits with paws
together and eyes averted beside a collapsed birthday cake, a frosting
pawprint trail leading straight to her, pink frosting on one paw and a
lit birthday candle stuck on her head.
Gate: PNG/JPEG, at most 1 MiB and 1024x1024 pixels. She has never seen a cake.
"""
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ART = HERE / "art.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR")
    return Path(override) if override else Path("/output")


def png_size(data: bytes) -> tuple[int, int]:
    if not data.startswith(PNG_SIG) or data[12:16] != b"IHDR":
        sys.exit("art.png is not a PNG with an IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    data = ART.read_bytes()
    if len(data) > MAX_BYTES:
        sys.exit(f"image must be at most {MAX_BYTES} bytes, got {len(data)}")
    width, height = png_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"image must fit {MAX_SIDE}x{MAX_SIDE}, got {width}x{height}")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.png").write_bytes(data)
    print(f"wrote entry.png ({width}x{height}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
