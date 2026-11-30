#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a single original dating-app bio for a robot vacuum to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

# The joke is built from the vacuum's own life: crumbs are its job,
# the swallowed sock is its one regret, the dock is its home base,
# and the punchline turns "loyal" into a literal height joke.
BIO = (
    "I eat crumbs for a living, once swallowed a sock whole, "
    "and I always come home to my dock. "
    "Swipe right \u2014 I'm loyal, just low to the ground."
)


def main() -> None:
    text = BIO.strip()
    assert 1 <= len(text) <= 160, f"bio is {len(text)} chars, must be 1-160"
    assert text.strip(), "bio must not be only whitespace"
    assert "\n" not in text, "bio must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
