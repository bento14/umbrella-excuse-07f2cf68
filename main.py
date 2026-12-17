#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 280
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is not the taxi, the wind or the broken rib the brief
suggests -- the whole field will say those. It is the umbrella stand:
a dozen identical black umbrellas dripping in a row, an owner who
cannot tell his own from the rest, and an umbrella that leaves with
whoever finally picks it. "Picked me" does both jobs at once.
"""

import os
import sys

MAX_CHARS = 280

# The line in its three beats: the denial, the stand, the leaving.
# Revised on read-aloud: the first draft ran 196 chars and said the
# punchline twice ("picked me up and chose me", plus a filler
# "actually" and "other"). Cutting those leaves "picked me" alone at
# the end, where it lands as both the literal lift and the choice.
DENIAL = "I didn't vanish in the rain"
STAND = "you left me dripping in a restaurant stand with eleven identical black umbrellas"
LEAVING = "so I went home with the first stranger who picked me."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s, %s" % (DENIAL, STAND, LEAVING)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
