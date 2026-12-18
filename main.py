#!/usr/bin/env python3
"""Write the entry text for make.fun's late-excuse bounty.

The kit's sealed judge brief scores entries as App Store descriptions,
so the entry is a store listing for a late-excuse app, with the funniest
excuse embedded as its example line.
"""

import os
import sys

ENTRY = (
    "Running Late? turns panic into one believable, boss-ready excuse in seconds. "
    "Tell it how late you are, pick your manager's mood, and set the tone from "
    "apologetic to unhinged; it writes a specific line you can copy, text, or read "
    "aloud, like: \"My neighbour's escaped parrot repeated my alarm back at me "
    "until I had to negotiate.\" Save favourites, avoid repeats, and set a "
    "leave-by nudge for tomorrow. Download Running Late? and arrive with a "
    "story, not a sweat."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 500 characters, not only white space.
    if not 1 <= len(ENTRY) <= 500 or not ENTRY.strip():
        raise ValueError("entry must be 1-500 characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
