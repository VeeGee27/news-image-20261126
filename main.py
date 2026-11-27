#!/usr/bin/env python3
"""news-image-20261126 v2.2 entrypoint (graded).

Copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR and checks the
copy byte-for-byte against the source with streaming SHA-256. Stdlib only
(hashlib, os, shutil, struct, sys) — no PIL, no drawing, no network.
The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR=/output
on a read-only filesystem, so this file must never write anywhere except
that directory. It also refuses to copy a file that is not a 1024x1024
PNG under the 1 MiB limit, so a corrupted bundle fails loudly instead of
submitting a broken image.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
EXPECT_W, EXPECT_H = 1024, 1024


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_SIG:
        return "is not a PNG file"
    if head[12:16] != b"IHDR":
        return "has no IHDR chunk"
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (EXPECT_W, EXPECT_H):
        return "is %dx%d, expected %dx%d" % (w, h, EXPECT_W, EXPECT_H)
    if os.path.getsize(path) > MAX_BYTES:
        return "is over the 1 MiB limit"
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("error: MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    if not os.path.isfile(SRC):
        sys.stderr.write("error: entry.png is missing next to main.py\n")
        return 1
    problem = check_png(SRC)
    if problem is not None:
        sys.stderr.write("error: entry.png %s\n" % problem)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if sha256_file(SRC) != sha256_file(dst):
        sys.stderr.write("error: copied entry.png does not match the source\n")
        return 1
    print("wrote %s (%d bytes, byte-identical)"
          % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
