#!/usr/bin/env python3
"""One excuse to the boss: Marta at the café is managing me now.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "I kept saying 'one more coffee, then I start' — 23 coffees later, "
    "Marta at the café knows my order, knows when this was due, and "
    "asks about it before I do. She's managing me now."
)


def main() -> None:
    # Gate: one line, UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
