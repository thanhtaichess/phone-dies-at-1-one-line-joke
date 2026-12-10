# SPDX-License-Identifier: MIT
"""Write the one-line entry for the Phone Dies at 1% contest."""

import os
from pathlib import Path

ENTRY = "My phone died at 1% in the blackout; I lit birthday candles and sang to no one."


def check(text):
    """Return True only when text satisfies the contest gate."""
    if not 1 <= len(text) <= 140:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not check(ENTRY):
        raise ValueError("entry does not satisfy the 1-140 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
