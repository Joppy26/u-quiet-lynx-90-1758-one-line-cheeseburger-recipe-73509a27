#!/usr/bin/env python3
"""Write a one-line classic cheeseburger recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Toast soft plain bun; sear 45g thin beef patty 1m/side, salt & pepper; "
    "melt 1 American cheese slice; 2 pickles, 5g diced onion, 5g ketchup, "
    "2g mustard; wrap 1m."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
