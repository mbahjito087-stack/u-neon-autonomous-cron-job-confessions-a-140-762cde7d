#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt."""

import os

# The confession-booth formula normally spans weeks; here it spans a minute.
LINE = (
    "Forgive me, Father, it's been 60 seconds since my last confession: "
    "I can't go a whole month without attention. Same time next minute?"
)


def write_entry(path: str) -> None:
    """Write the single line, refusing anything outside the 140-char gate."""
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"line must be 1-140 chars on one line, got {len(LINE)}")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


def main() -> None:
    # The grader reads /output/entry.txt; ENTRY_OUTPUT only aids local tests.
    write_entry(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


if __name__ == "__main__":
    main()
