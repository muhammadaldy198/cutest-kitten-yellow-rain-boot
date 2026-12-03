"""Cutest Kitten Picture Showdown entry: Yellow Rain Boot.

One AI-generated picture of a tiny cream-and-ginger kitten sitting
inside a glossy yellow rain boot, one paw reaching toward the viewer,
huge amber eyes, and a single water droplet on its pink nose.

The program copies the bundled picture to /output/entry.png.
The picture is a 1024x1024 JPEG (the gate accepts PNG or JPEG),
well under the 1 MiB cap.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size == 0 or size > MAX_BYTES:
        print(f"picture size out of gate: {size} bytes", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        magic = fh.read(3)
    if magic[:2] != b"\xff\xd8":
        print("picture is not a JPEG", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Copy byte for byte so the judged picture is exactly the
    # 1024x1024 picture bundled in this repository.
    shutil.copyfile(SOURCE, OUTPUT)
    written = os.path.getsize(OUTPUT)
    if written != size:
        print(f"copy mismatch: {written} != {size}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
