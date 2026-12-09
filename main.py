#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule to /output/entry.txt. The rule names a
real, specific trap — a test that passes alone but fails in the
suite — and hands over a concrete move a developer can use the
same day: the bug is shared state, so run the test first, then run
it last, and the neighbour that breaks it is the culprit. No vague
urging, no slogan: one trap, one move, memorable mid-debug.
"""

import os

ENTRY = (
    "If a test passes alone but fails in the suite, the bug is "
    "shared state: run it first, then run it last, and the "
    "neighbour that breaks it is your culprit."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
