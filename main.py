#!/usr/bin/env python3
"""The Printer Apology — a one-line apology from an office printer.

The printer jammed on page 47 of a 48-page document, panicked, and
could not face the ending. This program writes that apology to
/output/entry.txt (the competition gate reads it from there) and
also prints it to stdout, deterministically, every run.
"""

ENTRY = "I'm sorry I jammed on page 47. I panicked \u2014 the document was 48 pages and I couldn't face the ending."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
