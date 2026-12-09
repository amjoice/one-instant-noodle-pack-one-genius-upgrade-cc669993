#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one plain-text sentence of at most 180 characters to
/output/entry.txt: the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl.

Sparring winner (8 candidates, judged pairwise against the published
judge brief): the jammy six-minute egg — its molten golden yolk spills
into the broth, and the cheapest packet on the shelf eats like a chef's
midnight ramen. One upgrade, one egg, in every kitchen; vivid in motion,
colour and heat.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# The entry, kept in one place so the wording stays exactly as sparred.
_UPGRADE = (
    "Crack a jammy six-minute egg over the steaming noodles "
    "so its molten golden yolk spills into the broth, "
    "and the cheapest packet on the shelf eats like a chef's midnight ramen."
)

MAX_CHARS = 180


def build_entry():
    """Return the upgrade sentence: 175 characters, one line."""
    return _UPGRADE


def validate(entry):
    """Check the entry against the gate: 1-180 chars, one line, real text."""
    if not entry or not entry.strip():
        raise SystemExit("entry must not be empty or only white space")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must not carry leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d limit" % (len(entry), MAX_CHARS)
        )


def main():
    entry = build_entry()
    validate(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry)


if __name__ == "__main__":
    main()
