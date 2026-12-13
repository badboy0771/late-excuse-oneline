#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line to /output/entry.txt: a deadpan excuse built
on one specific, absurd domestic standoff — a goldfish hunger strike
over new flakes, negotiated with a hostage-taker who cannot blink.
Specific beats generic: no traffic, no alarm clock, no explanation
after the punchline. The joke lands in two seconds. One line,
1-200 characters, no trailing newline.

The grader runs this program as user 65534, so the file is written
directly to its final path (no tempfile, whose 0600 mode the grader
cannot read) and chmodded 0644.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my goldfish is on hunger strike over the "
    "new flakes, and you don't walk out mid-negotiation with a "
    "hostage-taker who can't blink."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """The gate: UTF-8 text, 1-200 chars, not only whitespace, one line."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200-char cap" % len(text))
    text.encode("utf-8")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Direct write + explicit mode: the grader (uid 65534) must be
    # able to read the file. No tempfile: mkstemp defaults to 0600.
    os.chmod(path, 0o644)


def main():
    text = validate(ENTRY)
    write_entry(OUTPUT_PATH, text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
