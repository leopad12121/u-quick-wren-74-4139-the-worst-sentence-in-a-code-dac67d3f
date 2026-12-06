#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes a single line of at most 140 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the single
worst sentence someone could hear in a code review, said as the line
itself with no setup or explanation.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 140 characters, not only white space.
"""

import os

ENTRY = (
    "Your variable is named data2_final_FINAL_v2, and from this day "
    "forward I will pretend it does not exist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
