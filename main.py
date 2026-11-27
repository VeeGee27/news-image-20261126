"""news-image-20261126 entrypoint — stdlib only.

Copies the pre-rendered entry.png to $MAKEFUN_OUTPUT_DIR and byte-verifies
the copy. No drawing happens here: the grading container is stdlib-only,
so this file must never import PIL or any third-party package.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if expected != actual:
        print("byte verification failed: copy differs from entry.png",
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, byte-verified)" % (dst, len(actual)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
