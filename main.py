"""Entry program for One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the bundled single-frame image to /output/entry.png after checking
format integrity, pixel bounds (<= 1024x1024), and byte cap (<= 1 MiB).
Uses only the Python 3.13 standard library so `python3.13 -P -s main.py`
runs deterministically with zero external dependencies.
"""

import hashlib
import os
import shutil
import struct
from pathlib import Path

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
IMAGE_FILENAME = "cat_sofa.jpg"
EXPECTED_SHA256 = "ac03230132635caa1242650be291f9f04dc82356b7ee9b4f0e1b5c72680b5146"

JPEG_SOF_MARKERS = frozenset(
    {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
)
JPEG_NO_LENGTH_MARKERS = frozenset({0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6, 0xD7, 0xD8, 0xD9})


def read_jpeg_size(raw: bytes) -> tuple[int, int]:
    """Verify JPEG start/end markers and return (width, height)."""
    if len(raw) < 4 or raw[:2] != b"\xff\xd8" or raw[-2:] != b"\xff\xd9":
        raise ValueError("Invalid JPEG stream: missing SOI or EOI marker")
    offset = 2
    total = len(raw)
    while offset < total:
        if raw[offset] != 0xFF:
            raise ValueError(f"Unexpected byte 0x{raw[offset]:02x} at offset {offset}")
        while offset < total and raw[offset] == 0xFF:
            offset += 1
        if offset >= total:
            break
        marker = raw[offset]
        offset += 1
        if marker in (0xD9, 0xDA):
            break
        if marker in JPEG_NO_LENGTH_MARKERS:
            continue
        if offset + 2 > total:
            raise ValueError("Truncated JPEG segment header")
        seg_len = struct.unpack(">H", raw[offset : offset + 2])[0]
        if seg_len < 2 or offset + seg_len > total:
            raise ValueError(f"Malformed JPEG segment length {seg_len}")
        if marker in JPEG_SOF_MARKERS:
            if seg_len < 7:
                raise ValueError("SOF segment too short")
            height, width = struct.unpack(">HH", raw[offset + 3 : offset + 7])
            return width, height
        offset += seg_len
    raise ValueError("JPEG stream contains no SOF dimension marker")


def emit_entry() -> Path:
    src = Path(__file__).resolve().with_name(IMAGE_FILENAME)
    if not src.is_file():
        raise SystemExit(f"Bundled image missing: {src}")
    raw = src.read_bytes()
    if len(raw) > MAX_BYTES:
        raise SystemExit(f"Image exceeds 1 MiB cap: {len(raw)} bytes")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"Unexpected image digest: {digest}")
    width, height = read_jpeg_size(raw)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"Expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
        )
    out_path = Path(os.environ.get("ENTRY_PATH", "/output/entry.png"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_path)
    return out_path


if __name__ == "__main__":
    emit_entry()
