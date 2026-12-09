#!/usr/bin/env python3
"""One-line excuse generator for the make.fun "Best Excuse Wins" bounty.

The whole program does one small thing: it takes a single, carefully
worded excuse for a missed deadline and saves it as entry.txt so the
bounty grader can read it. The excuse itself is a constant — the code
around it only handles the output directory and the write.

Why this excuse works: it never blames traffic, a laptop, or a pet.
Instead it confesses to the most relatable writer's trap there is —
endless polishing — and then undercuts itself, because the very
sentence the speaker spent three days on is still not the one you're
reading. The joke lands in the final clause.
"""

import os
import sys

# The bounty caps the line at 140 characters. This one comes in well
# under that, at 101 characters including spaces and punctuation.
MAX_CHARS = 140

EXCUSE = (
    "I missed the deadline because I spent three days polishing "
    "one sentence, and it still isn't this one."
)

# A trailing newline, so the output file ends the way text files should.
ENTRY_TEXT = EXCUSE + "\n"


def output_directory():
    """Where entry.txt goes: the grader's directory, or /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_excuse():
    """Guard the two things the bounty actually enforces.

    The line has to fit in one sentence, so it must not contain a
    newline, and it has to fit the character cap. Failing loudly here
    beats shipping a line the grader would reject.
    """
    if "\n" in EXCUSE:
        sys.exit("error: excuse must be a single line")
    if len(EXCUSE) > MAX_CHARS:
        sys.exit(f"error: excuse is {len(EXCUSE)} chars, cap is {MAX_CHARS}")


def save_entry(path):
    """Write the excuse to entry.txt inside the given directory."""
    os.makedirs(path, exist_ok=True)
    target = os.path.join(path, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


def run():
    check_excuse()
    save_entry(output_directory())
    # Confirm what landed, so a silent write failure never slips through.
    print(f"wrote {len(EXCUSE)}-char excuse to {output_directory()}/entry.txt")


if __name__ == "__main__":
    run()
