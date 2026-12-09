#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade -- round 2.

Writes one sentence to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input files.
"""

import os
import sys


LINE = (
    "Fry the dry noodle block in its own seasoning oil for 60 seconds "
    "before the water hits, and the flat packet comes out sizzling and "
    "nutty, straight off a night-market cart."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
