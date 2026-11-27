#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261126 bounty (b278, Trio B).

Stdlib only: the grader runs with no third-party packages installed, so this
file imports nothing but os and shutil. The front page itself is rendered at
build time by gen.py (Pillow) into entry.png next to this file; all this file
does is copy that image into the grader's output directory, readable by all.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError("entry.png missing next to main.py; run gen.py first")
    out_dir = os.path.dirname(DST)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, DST)
    # copyfile keeps the bytes identical; force world-readable mode so the
    # scorer (a different user) can read the output file.
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
