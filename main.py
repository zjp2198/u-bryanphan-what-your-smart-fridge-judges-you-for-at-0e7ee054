#!/usr/bin/env python3
"""Smart Fridge Judges You entry.

Writes one sentence: the message a smart fridge sends to the
family group chat after Dad's fourth 2 AM visit -- cold pizza
over the sink, no plate, no witnesses, except the fridge.
Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ('Visit four at 2 AM: she ate cold
# pizza over the sink so there'd be no plate, which means legally,
# in this house, it never happened.'): naming Dad casts the family
# group chat instantly, the colon list ('cold pizza over the sink,
# no plate, no witnesses') compresses the evidence so the turn
# arrives sooner, and 'legally ... it never happened' became
# 'except me, and I'm in the group chat' -- the fridge is the one
# witness, and the message itself is the snitch, so the premise
# lands as the final beat.
LINE = (
    "Dad's fourth visit at 2 AM: cold pizza over the sink, "
    "no plate, no witnesses \u2014 except me, and I'm in "
    "the group chat."
)


def main() -> None:
    # Gate self-check: one sentence, 1-180 characters, not blank.
    assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
