#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "At midnight I open the fridge again, find the same cheese I rejected "
    "at eleven, and somehow expect it to have worked on itself."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
