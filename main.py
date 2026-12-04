#!/usr/bin/env python3
"""The One Percent Excuse - make.fun entry (program/v1).

Writes exactly one funny line to /output/entry.txt. Deterministic: no
input, no network, no randomness.

Revision 2026-12-04: the gate checks moved into check_gate() so the
entrypoint stays short and the rules read in one place.
"""
import os

# One original line, written from scratch for this competition.
# The twist: the laptop blames the user - it had one percent, a
# dream and no backup plan, while the user had eight hours and a
# charger and still let it come to this. A complete joke on its
# own, no setup needed. Revised 2026-12-04: the "no backup plan"
# kicker lands the indictment harder than the bare "dream" ending.
ENTRY = "You had eight hours and a charger. I had one percent, a dream, and no backup plan."


def check_gate(text: str) -> None:
    """Raise unless the entry passes the gate: 1-200 chars, one line."""
    size = len(text)
    if not 1 <= size <= 200:
        raise ValueError("entry must be 1-200 characters long")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if any(c in text for c in "\r\n"):
        raise ValueError("entry must be one single line")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: the bytes on disk must be exactly the chosen line.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt is not exactly the chosen line")
    text = raw.decode("utf-8")
    check_gate(text)


if __name__ == "__main__":
    main()
