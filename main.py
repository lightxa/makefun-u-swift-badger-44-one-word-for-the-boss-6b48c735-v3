#!/usr/bin/env python3
"""One Word for the Boss -- variant 3.

Writes exactly one word describing the boss to /output/entry.txt,
as the make.fun program/v1 harness requires. Pure standard library,
deterministic, no network access at run time.

The word: Thermostat. The boss sets the temperature of the whole
room. When they are cold, everybody shivers; when they run hot,
everybody sweats. One dial, one mood, the entire office adjusts.
"""

import os
import sys

# The entry: a single word, no spaces, no punctuation, no explanation.
WORD = "Thermostat"

# The gate allows 1 to 30 characters of non-whitespace UTF-8 text.
MAX_CHARS = 30


def resolve_output_path():
    """Return the path the harness reads: /output/entry.txt.

    Falls back to an output directory next to this script when the
    sandbox path is not writable, so local runs behave the same way.
    """
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"),
    ]
    for base in candidates:
        if not base:
            continue
        try:
            os.makedirs(base, exist_ok=True)
        except OSError:
            continue
        return os.path.join(base, "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def validate(word):
    """Check the word against the competition gate before writing it.

    The gate requires UTF-8 text of 1 to 30 characters, not only
    white space, and the task requires exactly one word, so any
    whitespace inside the word is a failure, not something to trim.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not word or word != word.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word")
    if len(word) > MAX_CHARS:
        raise ValueError("entry must be at most 30 characters")
    word.encode("utf-8")
    return word


def main(argv=None):
    """Write the single word to the output file and report it."""
    word = validate(WORD)
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(word)
    print("wrote %r (%d chars) to %s" % (word, len(word), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
