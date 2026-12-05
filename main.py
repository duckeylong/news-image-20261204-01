#!/usr/bin/env python3
"""news-image-20261204 entry program.

Copies the bundled entry image (a JPEG named entry.png) to the output
directory as entry.png. Standard library only; no network; deterministic:
both runs write the same bytes.
"""
import hashlib
import os
import shutil
import sys

JPEG_MAGIC = b"\xff\xd8\xff"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    # Pre-copy check: the bundled file must be a JPEG (magic bytes FF D8 FF).
    with open(src, "rb") as f:
        head = f.read(3)
    if head != JPEG_MAGIC:
        sys.stderr.write("entry.png is not a JPEG (bad magic bytes)\n")
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    # Post-copy verification: size and sha256 must match the source exactly.
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        sys.stderr.write(
            "size mismatch after copy: src %d bytes, dst %d bytes\n"
            % (src_size, dst_size)
        )
        return 1
    with open(src, "rb") as f:
        src_sha = hashlib.sha256(f.read()).hexdigest()
    with open(dst, "rb") as f:
        dst_sha = hashlib.sha256(f.read()).hexdigest()
    if src_sha != dst_sha:
        sys.stderr.write("sha256 mismatch after copy\n")
        return 1

    sys.stdout.write("wrote %s (%d bytes, sha256 %s)\n" % (dst, dst_size, dst_sha))
    return 0


if __name__ == "__main__":
    sys.exit(main())
