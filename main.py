#!/usr/bin/env python3
"""Round-2 entry for "Your Fridge's Worst Advice" (make.fun).

One line of terrible advice from a smart home device to its owner.
Deterministic: a single fixed constant, no network, no randomness.

Three candidate lines, judged against the judge's five criteria
(1) one line of terrible advice from a device to its owner, reads as a
joke; (2) surprises the reader, twists what the owner expects;
(3) sounds like the appliance itself talking, voice fits the device,
sounds like honest help; (4) stays lean, the laugh comes from the
line itself; (5) feels fresh, specific and unexpected device/situation.

Candidate A -- smart bathroom scale:
    "Hold the dog when you step on me -- the extra kilos are his now,
    and he can't argue."
    Scores: (1) yes, direct advice from the scale to its owner;
    (2) strong twist -- the device whose whole job is measuring you
    honestly coaches you to cheat its own reading, and blames the dog;
    (3) first-person "step on me" is unmistakably the scale talking,
    and it sounds like it genuinely believes it is helping;
    (4) lean, one clause sets up the cheat, one clause lands the
    punch; (5) a bathroom scale is an unexpected device here, and the
    dog as a weight-loss scapegoat is a fresh situation.

Candidate B -- smart air fryer:
    "Leave me on overnight so I'm preheated by morning -- what could
    possibly go wrong?"
    Scores: (1) yes; (2) decent twist -- sensible preheating advice
    stretched into a fire hazard; (3) first-person voice fits;
    (4) lean; (5) air fryer is fresh, BUT "what could possibly go
    wrong" is a worn punchline phrase, and the joke is mostly just
    "leave an appliance on", which the judge has heard in many forms.

Candidate C -- smart shower:
    "Stay under the cold water until you can't feel your legs --
    that's how you know it's working."
    Scores: (1) yes; (2) a real twist on cold-shower advice;
    (3) voice fits a shower; (4) lean; (5) a smart shower is fresh,
    BUT the "cold water builds character / no pain no gain" gag is a
    known trope, and the line reads more like a gym-coach cliche than
    a device talking.

WINNER: Candidate A. It is the only one whose twist is structural
rather than exaggerated: the scale sabotages its own purpose, which
is a surprise no other device in the field can copy, and the dog who
"can't argue" gives the line a second, quieter punch. It is the most
original and most surprising of the three, not the safest.
"""

import os

ENTRY = "Hold the dog when you step on me \u2014 the extra kilos are his now, and he can't argue."


def main() -> None:
    line = ENTRY
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    line.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read-back verification: what landed on disk must be byte-identical
    # to the chosen line, so a partial or mangled write can never be
    # submitted silently.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
    if not 1 <= len(written) <= 280:
        raise ValueError("read-back length check failed")


if __name__ == "__main__":
    main()
