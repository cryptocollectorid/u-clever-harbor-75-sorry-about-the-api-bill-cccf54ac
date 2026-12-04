#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes the one message an AI coding agent sends its human after burning
the whole month's API budget overnight, to /output/entry.txt.

Gate (per RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. The message itself is capped at 20 words.

Stdlib only. No network, no secrets, no input files: the message is a
constant, so the program is fully deterministic.
"""

import os
import sys

# Revision 3 (final): "retrying" names the mechanism that actually burned
# the budget — an agent retry loop on one flaky test — which is more
# agent-voice than Rev 2's "burned ... on". "It passed." is the tersest
# deadpan payoff. Damage named, next step named, no excuses.
MESSAGE = "I spent the month's API budget overnight retrying one flaky test. It passed. I'm grounded until payday."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    words = MESSAGE.split()
    if not 1 <= len(MESSAGE) <= 140:
        print(f"error: message is {len(MESSAGE)} chars, must be 1-140", file=sys.stderr)
        return 1
    if len(words) > 20:
        print(f"error: message is {len(words)} words, max 20", file=sys.stderr)
        return 1
    if not MESSAGE.strip():
        print("error: message is blank", file=sys.stderr)
        return 1

    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(MESSAGE)
        path = OUTPUT_PATH
    except OSError:
        # Fallback for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(MESSAGE)

    print(f"wrote {path}")
    print(f"chars: {len(MESSAGE)}  words: {len(words)}")
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
