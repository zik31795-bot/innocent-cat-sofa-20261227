#!/usr/bin/env python3
"""Write the one entry image for the cat-and-sofa bounty.

The picture itself was made for this competition: an orange tabby sits
beside a teal sofa it swears it never touched, while the torn cushion,
the stuffing on its head, the cat-shaped dent, the drifting fur and the
toppled cushion say otherwise. This program only has to hand that single
image to the grader, byte for byte, at /output/entry.png (the gate takes
a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels; the stored
picture is a 1024 by 1024 JPEG).

Pure standard library, no network, no input files: the image ships in
this repository next to this script.
"""

import os
import shutil
import sys

# The stored picture, beside this script in the repository.
SOURCE_NAME = "entry.jpg"

# Where the grader expects the one image. MAKEFUN_OUTPUT_DIR overrides
# the folder for local runs, so the same code path can be exercised
# outside the sandbox without writing to /output.
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"

# The gate's caps, checked here too so a bad picture fails loudly at
# hand-in time instead of silently in the sandbox.
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def jpeg_size(path):
    """Return (width, height) from a JPEG's start-of-frame segment.

    Walks the marker segments after the SOI marker until a start-of-frame
    marker (0xC0-0xCF except DHT/JPG/DAC) gives the frame size. Returns
    None when the file is not a JPEG or carries no such segment, so the
    caller can refuse a picture the gate would refuse anyway.
    """
    with open(path, "rb") as handle:
        data = handle.read(64 * 1024)
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        return None
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = (data[pos + 2] << 8) | data[pos + 3]
        if length < 2:
            return None
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            if pos + 9 > len(data):
                return None
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + length
    return None


def output_dir():
    """Return the folder the entry image belongs in."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return override
    return DEFAULT_OUTPUT_DIR


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size == 0 or size > MAX_BYTES:
        print(f"entry image is {size} bytes, gate allows 1..{MAX_BYTES}",
              file=sys.stderr)
        return 1

    dimensions = jpeg_size(source)
    if dimensions is None:
        print("entry image is not a readable JPEG", file=sys.stderr)
        return 1
    width, height = dimensions
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry image is {width}x{height}, gate allows at most "
              f"{MAX_SIDE}x{MAX_SIDE}", file=sys.stderr)
        return 1

    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, OUTPUT_NAME)

    # Copy byte for byte: re-encoding could only lose quality, and the
    # judge should see exactly the picture that was checked by eye.
    shutil.copyfile(source, destination)

    written = os.path.getsize(destination)
    if written != size:
        print(f"short copy: wrote {written} of {size} bytes",
              file=sys.stderr)
        return 1

    print(f"wrote {destination} ({written} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
