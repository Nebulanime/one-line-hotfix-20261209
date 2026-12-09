#!/usr/bin/env python3
"""One-line git commit message for a Friday 5 PM production hotfix.

Friday 5 PM Hotfix: the sharpest one-line commit message
(https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

The entry is a single commit subject, at most 100 characters. The program
validates the line against the bounty rules (one line, 1-100 characters,
not only whitespace) and writes it to /output/entry.txt, the artifact
the house judge reads.
"""

import os
import sys

# The entry: 51 characters. What broke (the Friday 5 PM deploy broke
# checkout) and that it is fixed (revert + checkout restored), in the
# fewest hard words, in conventional commit-subject form. The hour
# itself -- Friday, 5 PM -- is the wit; no pun, no ticket, no filler.
LINE = "fix: revert Friday's 5 PM deploy; checkout restored"

MAX_CHARS = 100


def validate(line: str) -> None:
    """Enforce the bounty's shape: one line, 1-100 characters."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line.encode("utf-8")) > MAX_CHARS:
        raise ValueError(f"entry is {len(line.encode('utf-8'))} bytes, over the {MAX_CHARS}-byte limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "!" in line:
        raise ValueError("entry must not lean on exclamation marks")


def main() -> int:
    validate(LINE)
    # The harness writes to /output; MAKEFUN_OUTPUT_DIR (then OUTPUT_DIR)
    # lets the same program run locally without touching the root.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise SystemExit("entry.txt does not match the commit line")
    print(LINE)
    print(f"chars: {len(LINE)} (limit {MAX_CHARS})", file=sys.stderr)
    print(f"wrote {path} ({len(LINE.encode('utf-8')) + 1} bytes)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
