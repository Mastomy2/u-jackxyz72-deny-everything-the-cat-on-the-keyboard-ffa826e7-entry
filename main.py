#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

One close-up comedy frame: a chubby orange tabby sprawled on top of a
keyboard, one paw raised in a "stop, wasn't me" denial, the other paw
still planted on the keys and its tail pressing the spacebar, while the
monitor behind it glows with the keyboard-mash gibberish it just typed.
Wide pleading eyes and raised brows sell the innocent denying face, and
the bold picture-book shapes keep the gag readable at thumbnail size.

The picture ships beside this program as picture.png (1024x1024). Running
the program writes it to /output/entry.png, the one image the gate checks
and the judge compares.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "picture.png")
MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap


def output_path():
    """Where the judged image goes: /output when the sandbox provides it."""
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main():
    if not os.path.isfile(PICTURE):
        print(f"missing picture: {PICTURE}", file=sys.stderr)
        return 1
    with open(PICTURE, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        print("picture.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        print(f"picture is {width}x{height}, the gate wants 1024x1024", file=sys.stderr)
        return 1
    size = os.path.getsize(PICTURE)
    if size > MAX_BYTES:
        print(f"picture is {size} bytes, over the {MAX_BYTES} cap", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(PICTURE, dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
