#!/usr/bin/env python3
"""The Sentence That Never Shipped — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse for missing a deadline, in a single sentence
"""

import os

ENTRY = (
    "I missed the deadline because I spent three days polishing one sentence, and it still isn't this one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
