#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes the chosen tagline to entry.txt. The line was picked by a
Best-of-20 plus pairwise gate (see REPORT.md): it names Nightshift
and the real x402 agent-payments economy it measures on-chain,
makes the concrete claim that every payment is tallied, and
carries the honesty angle that corrections are published, not
buried. It stays under fifteen words and inside the 1-100
character gate, and the program verifies both limits before
writing anything.

Standard library only. No network, no subprocess, no temp files.
"""

import os

TAGLINE = "Nightshift tallies every x402 payment on-chain \u2014 corrections published, not buried."

MAX_CHARS = 100
MAX_WORDS = 15


def output_path():
    """Resolve where entry.txt goes, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    words = TAGLINE.split()
    if len(words) >= MAX_WORDS:
        raise SystemExit("tagline must stay under fifteen words")
    if not 1 <= len(TAGLINE) <= MAX_CHARS:
        raise SystemExit("tagline must be 1 to 100 characters")
    if "Nightshift" not in TAGLINE or "x402" not in TAGLINE:
        raise SystemExit("tagline must name Nightshift and x402")
    if "\n" in TAGLINE or "\r" in TAGLINE:
        raise SystemExit("tagline must be a single line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    encoded = TAGLINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(encoded)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != encoded:
        raise SystemExit("entry.txt does not match the tagline")


if __name__ == "__main__":
    main()
