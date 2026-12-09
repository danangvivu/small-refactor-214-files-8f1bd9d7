#!/usr/bin/env python3
"""Write the one-line commit-message entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "refactor: rename isPaid to is_paid in 214 files; every invoice now reads unpaid and finance just refunded our top account $214,000"


def main() -> None:
    # The gate: 1-140 UTF-8 chars, a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
