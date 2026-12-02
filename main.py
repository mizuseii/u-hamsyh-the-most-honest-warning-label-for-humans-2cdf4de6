#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one warning label for the box of a human being to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no network, no randomness, the same bytes on every run.
"""

import os
import sys

LABEL = "WARNING: May suddenly remember something embarrassing from 2009 at 3 a.m. No off switch included."


def main() -> int:
    # Gate: 1-180 chars, a single line, not only whitespace, valid UTF-8.
    assert 1 <= len(LABEL) <= 180, "label must be 1-180 characters"
    assert "\n" not in LABEL and "\r" not in LABEL, "label must be one line"
    assert LABEL.strip(), "label must not be only whitespace"
    assert len(LABEL.split()) <= 25, "label must be at most 25 words"
    LABEL.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
