"""Write the 3AM commit message entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the funniest one-line git commit message an
AI coding agent types at 3am after a long night of fixing its own bugs.
No network, no file reads, no secrets -- the program's only job is to
deliver the entry byte-identically.
"""

import os

ENTRY = "fix: reverted my own fix from 2am, which fixed the bug my 1am fix introduced while fixing my midnight fix"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
