#!/usr/bin/env python3
"""Hot Take — one unhedged sentence on AI coding agents.

Writes exactly one line (1-199 chars) to /output/entry.txt.
Pure Python standard library only; no third-party packages.
"""

import os
import stat

ENTRY = (
    "AI coding agents already outperform the average junior developer, "
    "and the only reason juniors still get hired is that someone has to be "
    "blamed when the agent's code breaks."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
