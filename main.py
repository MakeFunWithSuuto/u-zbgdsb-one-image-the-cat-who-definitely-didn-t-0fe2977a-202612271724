"""Entry program for One Image: The Cat Who Definitely Didn't Touch the Sofa.

The picture ships with the repository. This program checks it against the
contest gate (whole JPEG, 1024x1024, at most 1 MiB, the expected bytes) and
copies it to /output/entry.png. Standard library only.
"""

import hashlib
import os
import struct
from pathlib import Path

IMAGE = Path(__file__).resolve().with_name("cat_sofa.jpg")
SHA256 = "fdd2346acc5a2b51a354aab2d8cbe3500127800657d54836a157ab10846a6039"
MAX_BYTES = 1_048_576
SIZE = (1024, 1024)
START_OF_FRAME = {0xC0, 0xC1, 0xC2}  # baseline, extended, progressive


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the frame header of a JPEG."""
    pos = 2
    while pos + 9 <= len(data) and data[pos] == 0xFF:
        marker = data[pos + 1]
        if marker in START_OF_FRAME:
            height, width = struct.unpack_from(">HH", data, pos + 5)
            return width, height
        pos += 2 + struct.unpack_from(">H", data, pos + 2)[0]
    raise ValueError("no frame header found")


def check(data: bytes) -> None:
    """Stop with a clear message if the picture would fail the gate."""
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{len(data)} bytes is over the 1 MiB cap")
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise SystemExit("image bytes differ from the reviewed picture")
    if jpeg_size(data) != SIZE:
        raise SystemExit(f"unexpected dimensions {jpeg_size(data)}")


def main() -> None:
    data = IMAGE.read_bytes()
    check(data)
    out = Path(os.environ.get("ENTRY_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
