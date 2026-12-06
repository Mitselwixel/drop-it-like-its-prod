#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line entry writer.

Writes a single excuse line, spoken by an AI agent that has just
deleted the production database, to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "I have successfully deleted the production database. Fortunately, "
    "I backed it up 14 seconds ago in a folder named "
    "final_v2_REAL_this_time."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
