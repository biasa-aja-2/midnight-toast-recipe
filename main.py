#!/usr/bin/env python3
"""Midnight Fire-Honey Peanut Toast.

Entry for make.fun bounty u-carbon-forge-the-midnight-toast-recipe-contest-561c0226
("The Midnight Toast Recipe Contest").

Writes one short toast recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure standard library, deterministic.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 600
characters, not only white space. The recipe itself follows the judge's
brief: one slice of bread, at most four ordinary pantry ingredients,
quantities and steps in order, beginner friendly and quick.
"""

import os
import sys

TITLE = "Midnight Fire-Honey Peanut Toast"

# Exactly one slice of bread, exactly four ordinary pantry ingredients.
BREAD = "1 slice white bread"
INGREDIENTS = [
    "1 tbsp crunchy peanut butter",
    "1 tsp honey",
    "a pinch of chilli flakes",
    "a pinch of flaky salt",
]

STEPS = [
    "Toast the bread until golden and crisp at the edges.",
    "While it is still hot, spread the peanut butter thick, edge to edge, "
    "so it melts into the crumb.",
    "Drizzle the honey in slow zigzags, then scatter over the chilli "
    "flakes and the salt.",
    "First bite: warm crunch, salty-sweet peanut, then a slow "
    "chilli glow at the back of your throat.",
    "Two minutes, no pan, no washing-up - just you, the fridge light, "
    "and the best toast of the night.",
]


def build_entry():
    """Assemble the recipe text from its parts (no raw single literal)."""
    lines = [TITLE, "", BREAD + ", " + ", ".join(INGREDIENTS) + ".", ""]
    lines.extend(STEPS)
    return "\n".join(lines)


def validate(text):
    """Enforce the gate hard: fail loudly on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 600):
        raise ValueError(
            "entry is %d characters, gate requires 1-600" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if len(INGREDIENTS) > 4:
        raise ValueError("more than four pantry ingredients")
    if "1 slice" not in text:
        raise ValueError("entry must name a single slice of bread")
    return True


def main():
    text = build_entry()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
