#!/usr/bin/env python3
"""Write one commit-subject line to /output/entry.txt.

Deterministic: no network, no randomness, no time dependence.
The line is a fixed literal, so repeated runs are byte-identical.
"""

import os

LINE = "refactor: small cleanup, 214 files, no breaking changes (probably)"


def main() -> None:
    # Guard the gate: entry must be 1-140 chars, not only whitespace.
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry line is {len(text)} chars, must be 1-140")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
