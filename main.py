#!/usr/bin/env python3
"""Write the 3AM fridge text entry to the output file.

The joke lands because the fridge has clearly been keeping
receipts. A polite claim of "just water" collapses the moment
it is followed by a handful of shredded cheese eaten standing
up, in the dark, like a raccoon who also has monthly payments
to worry about. The fridge is not angry, just disappointed,
and texting about it at 3AM makes the disappointment official.
"""

import os

ENTRY = 'you said "just water." then ate shredded cheese by the handful like a raccoon with a mortgage.'


def validate(text):
    """Reject anything that is not one clean, printable line."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) > 160:
        raise ValueError("entry must be at most 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("entry must be clean printable ASCII")


def main():
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as handle:
            handle.write(data)
    except OSError:
        with open("./entry.txt", "wb") as handle:
            handle.write(data)


if __name__ == "__main__":
    main()
