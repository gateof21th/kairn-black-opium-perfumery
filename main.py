#!/usr/bin/env python3
"""Midnight Roast: a kitchen-perfumery recipe inspired by Black Opium's notes.

Writes one short recipe (<= 1000 characters) to /output/entry.txt.
The angle: coffee outweighs vanilla 3:2 and is added last, in two halves,
so the blend stays black and bitter on top with vanilla warmth underneath
-- a deep gourmand, not a cafe drink and not a dessert.

Before writing, main() self-checks the length gate, the 30.0 g batch
total, and the 3:2 coffee-to-vanilla ratio, so an edit that breaks the
recipe maths fails instead of silently producing a wrong entry.
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 1000
BATCH_GRAMS = 30.0
COFFEE_TO_VANILLA = 1.5  # 3:2

# Grams per ingredient, mirroring the "Weigh" line in RECIPE below.
# Kept as data (not just prose) so main() can verify the batch maths.
INGREDIENTS_GRAMS = (
    ("perfumer's alcohol", 24.7),
    ("coffee absolute", 1.8),
    ("vanilla absolute", 1.2),
    ("jasmine absolute", 0.5),
    ("orange blossom absolute", 0.4),
    ("pear fragrance oil", 0.3),
    ("pink pepper oil", 0.2),
    ("patchouli oil", 0.5),
    ("cedarwood oil", 0.4),
)

RECIPE = """Midnight Roast (30 g), after Black Opium's notes, not its formula.
Weigh (0.01 g scale): perfumer's alcohol 24.7 g; coffee absolute 1.8 g; vanilla absolute 1.2 g; jasmine absolute 0.5 g; orange blossom absolute 0.4 g; pear fragrance oil 0.3 g; pink pepper oil 0.2 g; patchouli oil 0.5 g; cedarwood oil 0.4 g.
Coffee beats vanilla 3:2: black and bitter on top, vanilla warmth underneath, never frosting. Florals/pear stay low; patchouli/cedar ground it. Deep gourmand, not cafe, not dessert.
Method: 1) Stir vanilla into alcohol until clear. 2) Add patchouli, cedar, jasmine, orange blossom, pear, pink pepper; swirl. 3) Add coffee last, in two halves, swirling between, so bitterness stays on top. 4) Seal in amber glass, dark cupboard, shake daily. Macerate 14 days, chill 24 h, coffee-filter, rest 7 days to cure.
Patch test: one drop, inner elbow, wait 24 h; skip if red/itchy (jasmine/pink pepper can sensitize). ~18%: pulse points only, off broken skin, away from flame.
"""


def main() -> None:
    text = RECIPE.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"recipe is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    # Self-check the recipe maths: batch total and coffee:vanilla ratio.
    # Rounded because decimal gram values are not exact in binary float.
    total_grams = round(sum(grams for _, grams in INGREDIENTS_GRAMS), 2)
    assert total_grams == BATCH_GRAMS, (
        f"ingredients sum to {total_grams} g, expected {BATCH_GRAMS} g"
    )
    grams_by_name = dict(INGREDIENTS_GRAMS)
    coffee = grams_by_name["coffee absolute"]
    vanilla = grams_by_name["vanilla absolute"]
    assert round(coffee / vanilla, 6) == COFFEE_TO_VANILLA, (
        "coffee must outweigh vanilla 3:2"
    )
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
