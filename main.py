"""The One-Liner Room: Funniest Programmer Joke.

Writes one programmer one-liner (at most 140 characters) to
/output/entry.txt, where the make.fun program/v1 gate reads it.
Pure standard library, deterministic, no network.
"""

import os
import sys

JOKE = (
    "I spent three hours debugging my code, then found the bug: "
    "it was doing exactly what I wrote."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def validate(text):
    """Return the text unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds 140 characters")
    text.encode("utf-8")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the entry text to path, creating its directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    text = validate(JOKE)
    if argv:
        write_entry(text, argv[0])
        return 0
    try:
        write_entry(text)
    except OSError:
        write_entry(text, FALLBACK_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
