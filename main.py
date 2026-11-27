#!/usr/bin/env python3
"""news-image-20261126 v2.1 entrypoint (graded).

Copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR and checks the
copy byte-for-byte against the source with SHA-256. Stdlib only — no PIL,
no drawing, no network. The grader runs `python3 -P -s /bot/main.py`
with MAKEFUN_OUTPUT_DIR=/output on a read-only filesystem, so this file
must never write anywhere except that directory.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("error: MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    if not os.path.isfile(SRC):
        sys.stderr.write("error: entry.png is missing next to main.py\n")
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
