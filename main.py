#!/usr/bin/env python3
"""Write the Good Girl inspired-by kitchen perfumery recipe to /output/entry.txt.

The recipe uses only the public Good Girl notes (almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao, vanilla). Perfumer's alcohol is named
only as the carrier, not as a note. All amounts are whole grams so a plain
1 g kitchen scale can weigh them, and they add up to a 100 g batch at
15% fragrance.
"""

import os
import re

ENTRY = """Good Girl, Inspired - Kitchen Perfumery (100 g batch, 15% fragrance)
Use skin-safe perfume accords; obey any lower supplier max skin rate. Never raw bitter-almond oil - sweet-almond accord only.
Carrier (not a note): perfumer's alcohol 85 g.
Bright floral heart: tuberose 3 g, jasmine sambac 3 g.
Coffee-cacao middle: coffee 2 g, cacao 1 g.
Sweet base: almond accord 3 g, tonka bean 1 g, vanilla 2 g.
Total 100 g; every amount weighs on a plain 1 g kitchen scale.
1) In a clean dry glass, weigh the alcohol. Stir in the base, then the middle, then the heart.
2) Pour into a dark glass spray bottle; label with the date and ingredients.
3) Macerate (cure) 4 weeks in a cool dark cupboard, shaking gently once a week; rest 2 days before use.
4) Patch-test one spray inside the elbow and wait 24 hours before wearing.
Safety: alcohol is flammable - no flames; keep from eyes and children. Never spray broken or irritated skin; stop if it itches or reddens. Wash hands after mixing."""

# (ingredient, grams) in recipe order; the carrier is listed first.
INGREDIENTS = [
    ("perfumer's alcohol", 85),
    ("tuberose", 3),
    ("jasmine sambac", 3),
    ("coffee", 2),
    ("cacao", 1),
    ("almond", 3),
    ("tonka bean", 1),
    ("vanilla", 2),
]

NOTES = ["almond", "coffee", "tuberose", "jasmine sambac",
         "tonka bean", "cacao", "vanilla"]

# Fragrance notes that must never appear: they are outside the public list.
FORBIDDEN = ["bergamot", "musk", "sandalwood", "patchouli", "rose",
             "lavender", "citrus", "lemon", "orange", "cedar", "amber",
             "iris", "peony", "freesia", "vetiver", "oud"]


def validate(text):
    """Check the entry against the gate and the recipe's own arithmetic."""
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    for word in FORBIDDEN:
        # Word boundaries so "tuberose" does not trip the "rose" check.
        assert not re.search(rf"\b{word}\b", lowered), \
            f"off-list note present: {word}"
    total = sum(grams for _, grams in INGREDIENTS)
    fragrance = total - INGREDIENTS[0][1]
    assert total == 100, f"batch total {total} g, expected 100 g"
    assert fragrance == 15, f"fragrance {fragrance} g, expected 15 g (15%)"
    for name, grams in INGREDIENTS:
        assert f"{grams} g" in text, f"grams missing for {name}"
    for required in ["patch-test", "24 hours", "4 weeks", "flammable"]:
        assert required in lowered, f"missing safety/cure detail: {required}"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
