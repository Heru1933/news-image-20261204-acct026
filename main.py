#!/usr/bin/env python3
"""news-image-20261204 entry: "The World on One Day — Friday 4 December 2026".

A 42-story newspaper front page for 4 December 2026: 15 drawn hero stories
with a five-number strip, a UTC timeline, a 27-story also-on panel, a
numbered world map, and a date check. The image is pre-rendered and shipped
as entry.png next to this script; this entrypoint only copies it to the
output directory the grader names.

Stdlib only. Never writes inside the repository.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(HERE), "acct026-output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # Post-copy size check: the grader's copy must be byte-identical in size
    # to the shipped image; a short copy is a failed run, not a quiet pass.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("error: copied size %d != source size %d"
              % (os.path.getsize(dest), os.path.getsize(SOURCE)),
              file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        src_digest = hashlib.sha256(fh.read()).hexdigest()
    with open(dest, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if digest != src_digest:
        print("error: copied sha256 %s != source sha256 %s"
              % (digest, src_digest), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (dest, os.path.getsize(dest), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
