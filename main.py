#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one recipe card to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Angle, from field research: the field is saturated with
peanut-chilli noodles, shakshuka and tuna pasta, so this
card rescues the other midnight staple -- a bag of crisps
gone stale -- as a Spanish-style tortilla. Judge order:
practical rescue, exact ratios + method + real pro tip,
one-pass clarity, flavour, economy.
"""

import os
import sys

ENTRY = (
    "Stale-Crisp Tortilla, Smoky Lemon Mayo\n"
    "Serves 1; 15 min, one 20 cm pan.\n"
    "Ingredients: 100 g plain salted crisps (stale fine), "
    "4 large eggs (25 g crisps per egg), 1 tbsp olive oil, "
    "2 tbsp mayonnaise, 1 tsp lemon or vinegar, 1/2 tsp "
    "smoked paprika, 1/4 tsp garlic powder, 1/4 tsp black "
    "pepper, 1/2 tsp hot sauce.\n"
    "1. Whisk eggs with pepper. Crush crisps in the bag to "
    "small pieces, fold in, soak 8 min until pliable, "
    "no dry shards.\n"
    "2. Stir mayo, lemon, paprika, garlic powder and hot "
    "sauce into a sauce.\n"
    "3. Heat oil on medium-low. Pour in the mix, tuck edges "
    "round, cook 4-5 min until edges set, centre still "
    "glossy and jiggly.\n"
    "4. Flip onto a plate, slide back, cook 1-2 min more. "
    "Rest 3 minutes; cut into wedges.\n"
    "Pro tip: add no salt -- crisps season the eggs as they "
    "soak; that soak turns them back into tender potato, "
    "not leathery shards.\n"
    "Lacy edges, soft savoury centre, smoky acid mayo cutting "
    "the richness. The crisps were finished; dinner was not."
)

MAX_CHARS = 1000


def validate(text):
    """Check the gate locally: 1-1000 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    for marker in ("100 g plain salted crisps", "4 large eggs",
                   "soak 8 min", "medium-low", "Pro tip:",
                   "25 g crisps per egg"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
