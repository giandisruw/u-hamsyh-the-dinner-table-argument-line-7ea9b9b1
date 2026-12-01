#!/usr/bin/env python3
"""The Dinner Table Argument Line — entry program.

Writes one plain-text sentence, a single line stating an unpopular food
opinion, to /output/entry.txt. The line was picked by a Caffeine-judged
round-robin tournament over 10 candidates (90 judge calls): the well-done
steak line won 8 of its 9 games with 6.55 of 9 points, the clear winner.
"""

import os

ENTRY = "A well-done steak is just beef jerky that hasn't accepted its fate yet."

MAX_CHARS = 180


def validate_entry(text):
    """Check the entry against the gate: UTF-8, 1-180 chars, not only
    whitespace, a single line and a single sentence, with no leading or
    trailing whitespace and no control characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def write_entry(text, out_path):
    """Validate the entry, then write it byte-exact with no trailing newline."""
    checked = validate_entry(text)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(checked)
    return checked


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(ENTRY, out)


if __name__ == "__main__":
    main()
