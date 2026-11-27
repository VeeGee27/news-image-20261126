"""news-image-20261126 entrypoint — stdlib only.

Copies the pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR and byte-verifies
the copy. No drawing happens here: the grading container is stdlib-only,
so this file must never import PIL or any third-party package.
"""
import hashlib
import os
import shutil
import sys


def _sha256(path):
    h = hashlib.sha256()
    size = 0
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py: %s" % src, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    expected, _ = _sha256(src)
    actual, size = _sha256(dst)
    if expected != actual:
        print("byte verification failed: copy differs from entry.png",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, byte-verified)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
