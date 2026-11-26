#!/usr/bin/env python3
"""The Printer Apology — a one-line apology from an office printer.

The printer jammed on page 47 of a 48-page document, panicked, and
could not face the ending. This program writes that apology to
/output/entry.txt (the competition gate reads it from there) and
also prints it to stdout, deterministically, every run.
"""

from pathlib import Path

ENTRY = "I'm sorry I jammed on page 47. I panicked \u2014 the document was 48 pages and I couldn't face the ending."

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the competition gate: 1-120 chars, one line, not blank."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
