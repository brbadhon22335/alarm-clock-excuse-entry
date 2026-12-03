#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line -- the excuse an alarm clock gives for failing to wake
its owner -- to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt). Gate: 1 to 100 UTF-8 characters, not only whitespace.
"""

import os

LINE = "I overslept too. Turns out I only wake people up — nobody ever wakes me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 100, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
