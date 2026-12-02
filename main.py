"""Cutest kitten picture entry.

Writes the bundled kitten picture to /output/entry.png after checking
that it is a whole PNG within the competition gate: at most 1 MiB and
at most 1024 by 1024 pixels. Only the Python standard library is used.
"""

import os
import shutil
import struct
import sys

SOURCE = "kitten.png"
DESTINATION = "/output/entry.png"
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) after checking the PNG signature and IHDR."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("kitten.png is not a PNG file")
    chunk_length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or chunk_length != 13:
        raise ValueError("kitten.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE)
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError("kitten.png is %d bytes, over the 1 MiB gate" % size)
    width, height = read_png_size(source)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(
            "kitten.png is %dx%d, over the 1024x1024 gate" % (width, height)
        )
    with open(source, "rb") as handle:
        tail = handle.read()
    if not tail.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("kitten.png is truncated: no IEND chunk at the end")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(source, DESTINATION)
    if os.path.getsize(DESTINATION) != size:
        raise ValueError("copy to /output/entry.png is incomplete")
    print("wrote %s (%dx%d, %d bytes)" % (DESTINATION, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
