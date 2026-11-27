#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into /output/entry.png.

The artwork is rendered locally with Chromium (see page.html + render.mjs)
and shipped as a pre-rendered PNG; this script is a stdlib-only copier so
the grader only has to copy bytes, never render anything.

The artifact hash is pinned: the copy is verified byte-for-byte against
the SHA-256 recorded at build time, so a corrupted or swapped entry.png
fails loudly instead of submitting silently.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

# sha256 of entry.png, verified over two byte-identical Chromium renders.
EXPECTED_SHA256 = "103ee00e26f8794323978d34603da794cba43318978b771e4bd6bd86d2ab745e"
EXPECTED_SIZE = 333066

# PNG file signature: every valid PNG starts with these 8 bytes.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print(msg, file=sys.stderr)
    return 1


def main():
    if not os.path.isfile(SRC):
        return fail("missing artifact: %s" % SRC)
    size = os.path.getsize(SRC)
    if size != EXPECTED_SIZE:
        return fail("size mismatch: %s is %d bytes, expected %d"
                    % (SRC, size, EXPECTED_SIZE))
    with open(SRC, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        return fail("not a PNG: %s has bad magic bytes" % SRC)
    got = sha256_of(SRC)
    if got != EXPECTED_SHA256:
        return fail("sha256 mismatch: got %s, expected %s"
                    % (got, EXPECTED_SHA256))
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(SRC, OUT)
    except OSError as e:
        return fail("copy failed: %s" % e)
    if sha256_of(OUT) != EXPECTED_SHA256:
        return fail("output verification failed")
    print("copied %s -> %s (%d bytes, sha256 verified)"
          % (SRC, OUT, EXPECTED_SIZE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
