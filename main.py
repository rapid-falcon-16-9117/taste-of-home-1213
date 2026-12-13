#!/usr/bin/env python3
"""Write the taste-of-home one-liner to entry.txt.

The dish is Mum's tomato-egg. Two details carry it: eggs that
catch lacy, crisp edges in smoking oil, and a spoon of sugar
to round the tomatoes. The last clause is the memory the
flavour drags back with it.
"""

import os
from pathlib import Path

LINE = (
    "Mum's tomato-egg: eggs 20 seconds in smoking oil till edges "
    "lace crisp, then tomatoes with 1 tsp sugar — eat over rice "
    "standing up, like we did before Dad got home."
)


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def check_line(line: str) -> None:
    # Competition gate: exactly one line, 1-200 characters.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, limit is 200")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target, then rename, so a reader never
    # sees a half-written entry.txt.
    staging = target.with_name(target.name + ".tmp")
    staging.write_text(LINE + "\n", encoding="utf-8")
    staging.replace(target)
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
