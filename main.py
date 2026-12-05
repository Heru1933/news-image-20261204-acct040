#!/usr/bin/env python3
"""news-image-20261204 entrypoint (acct040).

Delivers the pre-rendered 1024x1024 newspaper front page for Friday
4 December 2026: copies ``entry.png`` (shipped beside this file) into
the grader's output directory and exits 0.

The image itself is a 42-story newspaper: masthead "THE WORLD ON ONE
DAY", a numbers strip, a UTC timeline, 15 drawn hero stories, 27
further stories in brief, and a numbered world map. All artwork is
drawn; no photographs, faces, victims, blood, or real logos appear.

Stdlib only. Nothing is written inside this repository: the output
goes to $MAKEFUN_OUTPUT_DIR when set, otherwise to a temp folder
outside the repo.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT_FILENAME = "entry.png"
CHUNK = 1024 * 1024


def pick_output_dir():
    """Grader directory, or a temp folder outside the repo."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    base = os.environ.get("TMPDIR", "/tmp")
    return Path(base) / "news-image-20261204-acct040-out"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def is_png(path):
    """True when the file starts with the PNG magic bytes."""
    with open(path, "rb") as handle:
        return handle.read(len(PNG_MAGIC)) == PNG_MAGIC


def run():
    if not SOURCE.is_file():
        print("error: entry.png is missing next to main.py", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    shutil.copyfile(SOURCE, target)
    if not is_png(target) or sha256_of(target) != sha256_of(SOURCE):
        print("error: copied file does not match entry.png", file=sys.stderr)
        return 1
    print(
        "wrote %s (%d bytes) to %s"
        % (OUTPUT_FILENAME, target.stat().st_size, target)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
