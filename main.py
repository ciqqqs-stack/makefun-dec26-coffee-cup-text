#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You — write the one-line text.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""
import os
import sys
from pathlib import Path

LINE = (
    "3:04 PM. Still empty. You walked past the coffee machine to get a "
    "mint. A MINT. I held your whole morning together and this is the thanks?"
)
MAX_CHARS = 160


def main():
    if (not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE
            or LINE.strip() != LINE):
        print(f"error: line must be 1-{MAX_CHARS} chars on one line",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
