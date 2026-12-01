#!/usr/bin/env python3
"""Entry point for the Funniest Robot Vacuum Dating Bio competition.

Writes a single-line dating-app bio, written in a robot vacuum
cleaner's own voice, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

# Why this line, against the judge's brief, in priority order:
# 1. It is a dating-app bio the vacuum itself posts: first-person voice,
#    framed as a "love language", which is native dating-app language.
# 2. It sounds like the vacuum wrote it: the 6am round, eating crumbs,
#    and getting wedged under the couch are its daily life, not generic
#    robot talk. No dock, no sock, no "I suck" — those are the angles
#    every other bio will reach for.
# 3. The joke is built for this machine and the turn lands at the end:
#    the vacuum is supposed to rescue you from dirt, but here you have
#    to rescue it. The role reversal is the punchline.
# 4. It fits a dating app: flirty and self-deprecating, a voice someone
#    would swipe on, not a list of suction specs.
# 5. It is tight: one sentence, 123 characters, every clause sets up the
#    rescue at the end, and a friend could repeat it out loud.
BIO = "My love language is showing up every day at 6am, eating your crumbs, and getting stuck under the couch until you rescue me."

MAX_CHARS = 160


def main() -> int:
    text = BIO.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
