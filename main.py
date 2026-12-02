#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast -- make.fun entry.

Writes one short toast recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). Deterministic: no network, no randomness, no clock.

The recipe: one thick slice of white bread plus four ordinary pantry
ingredients -- salted butter, runny honey, chilli flakes, flaky sea
salt. 588 characters, inside the 1-600 gate.
"""
import os
import sys

ENTRY_TEXT = (
    "Midnight Hot-Honey Butter Toast — One thick slice of white bread. "
    "Salted butter, a generous knob. A teaspoon of runny honey. "
    "A pinch of chilli flakes. A pinch of flaky sea salt. "
    "Toast the bread until deeply golden and crisp at the edges. "
    "While it is still hot, spread the butter thick so it melts into "
    "every crater. Drizzle the honey in a slow spiral, scatter the "
    "chilli flakes, finish with the salt. Sweet, salty, warmly spiced, "
    "with crunch giving way to soft, buttery crumb. Eat it standing in "
    "the dark kitchen, before the butter stops melting — three minutes, "
    "one knife, no washing up."
)


def main():
    assert 1 <= len(ENTRY_TEXT) <= 600, "entry must be 1-600 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)
    print(f"[entry: {len(ENTRY_TEXT)} characters]", file=sys.stderr)


if __name__ == "__main__":
    main()
