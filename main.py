#!/usr/bin/env python3
"""Write the phone's one-liner to /output/entry.txt.

Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty.
The entry is a single line in the phone's own voice, written byte-exact
with no trailing newline, exactly as the judges will read it.
"""

from pathlib import Path

ENTRY_TEXT = "I know you're reading this on me right now, at 2 a.m., with 12% battery. Go to sleep."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Return the entry line exactly as it must appear in the file."""
    return ENTRY_TEXT


def write_entry(path: Path, text: str) -> None:
    """Write *text* to *path* byte-exact, with no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(OUTPUT_PATH, build_entry())


if __name__ == "__main__":
    main()
