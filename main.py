#!/usr/bin/env python3
"""Write one sentence naming the best instant-noodle upgrade.

The entry is a single sentence of at most 180 characters. It is written
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output), then read back
and validated so the submitted file is exactly what was intended.
"""

import os
import sys

SENTENCE = (
    "Whisk one egg yolk with the seasoning packet and a ladle of hot "
    "noodle water into a glossy emulsion, then toss the noodles through "
    "it until every strand turns silky and rich."
)
MAX_CHARS = 180
OUTPUT_NAME = "entry.txt"


def validate(text):
    """Raise ValueError unless text is one line of at most 180 chars."""
    if not text:
        raise ValueError("sentence must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "sentence is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    if not text.endswith("."):
        raise ValueError("sentence must end with a period")
    return text


def output_dir():
    """Return the output directory from the environment, or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory, sentence):
    """Write sentence plus a trailing newline; return the file path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    return path


def read_back(path):
    """Read the written file and return its content without the newline."""
    with open(path, "r", encoding="utf-8") as handle:
        content = handle.read()
    if not content.endswith("\n"):
        raise ValueError("entry file must end with a newline")
    body = content[:-1]
    if "\n" in body or "\r" in body:
        raise ValueError("entry file must contain exactly one line")
    return body


def main():
    sentence = validate(SENTENCE)
    path = write_entry(output_dir(), sentence)
    written = read_back(path)
    if written != sentence:
        raise ValueError("read-back does not match the intended sentence")
    validate(written)
    print(written)
    print("chars: %d/%d" % (len(written), MAX_CHARS))
    print("wrote: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
