#!/usr/bin/env python3
"""Write a one-line classic cheeseburger recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Toast potato bun; smash 80g beef thin on hot steel, salt & pepper, "
    "crust 90s; flip, drape American cheese, steam 20s; pickles, onion, "
    "ketchup, mustard; wrap 1m."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
