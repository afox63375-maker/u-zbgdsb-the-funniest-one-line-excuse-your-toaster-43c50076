#!/usr/bin/env python3
"""Write one toaster's excuse to entry.txt.

The competition asks for exactly one line of English, 160 characters or
fewer, in the first-person voice of a toaster excusing the owner's burnt
breakfast. The line below is the whole entry: a specific appliance with a
specific grudge (replaced on the counter by an air fryer in March, lever
untouched since), and the punchline saved for the final clause.
"""

import os
import sys

EXCUSE = (
    "You gave the air fryer my counter spot in March and haven't touched "
    "my lever since, so I burned your toast black enough to smell from "
    "the driveway."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
