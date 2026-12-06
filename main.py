"""Last Slice, One Line.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt.

The line is a fixed string chosen in this session from the variants
below. No input is read, no randomness is used: two runs produce
byte-identical output.
"""

import os

# Twelve variants drafted in this session, all in the first-person
# voice of the last slice, each one line of at most 140 characters,
# each with its punch at the end. The chosen line is VARIANTS[0]:
# it is the most on-topic (spoken by the slice, about the slice),
# its turn ("like I was the evidence") cannot be guessed from the
# setup, and it carries one concrete detail, the lid closing.
VARIANTS = [
    "I watched them take my brothers one by one, "
    "then close the lid like I was the evidence.",
    "The fridge light clicks on at 3 a.m. and I'm still here, "
    "the slice even the midnight snackers passed over.",
    "They said save the best for last, then saved me so well "
    "nobody came back.",
    "I've been in this box since Friday, and the only thing "
    "colder than me is the group chat's silence.",
    "Everyone fought over the first slice. I got the box, the "
    "dark, and a front-row seat to the leftovers' reunion.",
    "I'm not cold, I'm marinating in rejection and fridge light, "
    "waiting for someone brave enough to microwave me.",
    "The lid closed, the lights went out, and I realised I "
    "wasn't dinner, I was the plot twist nobody ordered.",
    "Three a.m., fridge humming, and I'm the last slice "
    "negotiating with the light bulb for one more hour of hope.",
    "They took the pepperoni, the crust, the glory, and left me "
    "here doing the night shift in a cardboard office.",
    "I heard someone say 'nobody wants the last slice', so I "
    "started charging rent for this box.",
    "My brothers got eaten warm. I got a cold box, a dry sauce, "
    "and a front-row seat to the fridge light's pity.",
    "If I'm the last slice, then this box is my castle, the "
    "fridge light my spotlight, and midnight my coronation.",
]

# The chosen line: VARIANTS[0], first-person voice of the last
# slice, concrete detail (the lid closing), setup and punch in one
# breath, punch last.
CHOSEN = VARIANTS[0]


def main() -> None:
    # The competition gate: /output/entry.txt must hold UTF-8 text
    # of 1 to 140 characters on a single line. Enforce it here so a
    # bad line fails loudly in development instead of at grading.
    assert "\n" not in CHOSEN, "entry must be a single line"
    assert 1 <= len(CHOSEN) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CHOSEN)


if __name__ == "__main__":
    main()
