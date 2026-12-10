#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (200-char competition).

Deterministic, stdlib-only. Writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (or --output, default /output/entry.txt).
"""

import argparse
import os
import sys

LINE = (
    "My GPS rerouted me through a wedding, a funeral and a goat "
    "market in Bekasi, and I was too polite to leave any of them."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
