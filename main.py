"""Sofa fluff denial: copy the bundled picture to the output directory.

The picture (entry.png beside this file, 1024x1024) shows a golden
retriever sitting proudly amid exploded sofa-cushion fluff, halo askew,
one incriminating puff on his head, pretending nothing happened. It was
drawn programmatically for this bounty; the copy is byte-exact, so both
harness runs write identical output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print("missing bundled image: entry.png", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > 1_048_576:  # gate: at most 1 MiB
        print("bundled image over 1 MiB", file=sys.stderr)
        return 3
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if sha256_of(SRC) != sha256_of(dst):
        print("copy mismatch: entry.png", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
