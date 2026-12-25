#!/usr/bin/env python3
"""Write one toaster's excuse to entry.txt.

The competition asks for exactly one bare line of English, 160 characters
or fewer, in the first-person voice of a toaster excusing the owner's
burnt breakfast: no title in front of it, no quotation marks around it.
The line below is the whole entry — a specific appliance with a specific
grudge (replaced on the counter by an air fryer in March, lever untouched
since), and the punchline saved for the final clause. It is validated
before anything is written, then saved as entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import sys

EXCUSE = (
    "You gave the air fryer my counter spot in March and haven't touched "
    "my lever since, so I burned your toast black enough to smell from "
    "the driveway."
)

MAX_CHARS = 160


QUOTE_PAIRS = {'"': '"', "'": "'", "“": "”", "‘": "’"}


def validate(line: str) -> None:
    """Refuse to ship anything the gate would reject.

    Beyond the hard rules (non-empty, one line, within the character
    limit), this also catches the formatting slips that quietly waste
    characters or read as packaging rather than the excuse itself:
    stray edge whitespace, quotation marks wrapped around the whole
    line, and a title or label parked in front of the sentence.
    """
    if not line.strip():
        raise ValueError("entry line is empty; write the excuse itself")
    if line != line.strip():
        raise ValueError("entry line has leading/trailing whitespace; trim it")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line, with no line breaks")
    if len(line) > MAX_CHARS:
        over = len(line) - MAX_CHARS
        raise ValueError(
            f"entry is {len(line)} chars ({over} over the {MAX_CHARS} limit)"
        )
    if len(line) >= 2 and QUOTE_PAIRS.get(line[0]) == line[-1]:
        raise ValueError(
            "entry is wrapped in quotation marks; submit the bare line"
        )
    head = line.split(":", 1)[0]
    if line.startswith("#") or (
        ":" in line and len(head) <= 30 and head.replace(" ", "").isalpha()
    ):
        raise ValueError(
            "entry starts with a title/label; begin with the excuse itself"
        )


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
