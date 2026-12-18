#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "At midnight I open the fridge again, find the same cheese I rejected "
    "at eleven, and somehow expect it to have worked on itself."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the bounty format: one non-empty line, at most 280 chars."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # chmod the file only — /output itself is root-owned in the grader.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(LINE)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
