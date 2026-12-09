"""Late Again: The One-Line Excuse-Off — entry generator.

Writes a single one-line excuse for arriving late to /output/entry.txt.
Python 3 standard library only; no network access.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Named parts of the excuse. The turn lives in the mismatch between
# the setup (a postcard address) and the payoff (apologizing to a mailbox).
SETUP = "My GPS took the postcard's address instead of the office"
PAYOFF = "so I spent 20 minutes in a Dayton cul-de-sac apologizing to a mailbox"


def compose_line():
    """Join the named parts into the single one-line excuse."""
    return SETUP + ", " + PAYOFF + "."


def validate(line):
    """Enforce the competition gate: 1-140 chars, single line, not blank."""
    assert isinstance(line, str), "line must be a string"
    assert line.strip(), "line must not be whitespace-only"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, "line must be 1-140 characters"
    return line


def main():
    line = validate(compose_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
