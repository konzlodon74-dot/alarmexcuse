#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one line, spoken by the clock."""

import os
import sys

# The excuse, in the clock's own voice: it overslept its own alarm.
LINE = "Sorry, I set my own alarm for 7:05 and slept through it. I learned from the best."


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (1 <= len(line) <= 100):
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    line.encode("utf-8")  # ensure UTF-8 encodable


def main() -> None:
    validate(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
