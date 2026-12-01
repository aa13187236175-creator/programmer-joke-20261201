#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes a single one-line programmer joke to /output/entry.txt.
"""

import os

LINE = ("Debugging is like being the detective in a crime movie "
        "where you are also the murderer, and the victim is the "
        "Friday deploy.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
