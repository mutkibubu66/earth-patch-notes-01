#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes.

Writes the sharpest one-line patch note for Planet Earth v2.0 to
/output/entry.txt. Deterministic: the same line every run. Pure
standard library only.
"""

import os
import sys

PATCH_NOTE = (
    "v2.0 \u2014 Fixed: Mondays no longer last 40 hours. Nerfed: rent. "
    "Buffed: sunsets. Known issue: humans still haven't read the manual."
)

MAX_CHARS = 180


def validate_note(text: str) -> None:
    """Check the note is exactly one line and 1 to 180 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    # Length gate first: an over-long note fails on size whatever its
    # shape, so the size error is the honest one; the shape checks follow.
    if len(text) > MAX_CHARS:
        print(
            f"error: patch note must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: patch note must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: patch note must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: patch note must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_note(PATCH_NOTE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PATCH_NOTE + "\n")


if __name__ == "__main__":
    main()
