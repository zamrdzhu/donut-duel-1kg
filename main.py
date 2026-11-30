"""Donut Duel entry: 1 kg high-protein donut recipe.

Writes the recipe text to /output/entry.txt (no trailing newline),
prints it to stdout, and exits non-zero if it is not 1-1000 chars.
Python 3 standard library only; no network, no file reads.
"""

import os
import sys

RECIPE = """High-Protein Donuts (1 kg flour)
Mix 1000 g high-protein flour, 10 g instant yeast, 100 g sugar, 15 g salt. Add 3 large eggs (~150 g) and 450 ml milk — hydration ~60% (600 g liquid / 1000 g flour). Knead 10–12 min until smooth, elastic (windowpane test). Add 80 g softened butter; rest 10 min to relax gluten.
Proof 60–90 min at 28–30°C until doubled. Shape 24 rings (~65 g each); proof 30–40 min until puffy (poke test: dent springs back slowly).
Heat oil to 170–175°C. Fry 3–4 at a time, 60–90 seconds per side, until golden and crisp, tender crumb inside. Drain on a wire rack.
Toppings: (a) Vanilla: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla. (b) Chocolate: 200 g icing sugar, 30 g cocoa, 4 tbsp warm milk; or toss donuts in 100 g sugar + 2 tsp cinnamon.
Tips: 1) Keep oil 170–175°C (thermometer); too cool = greasy, too hot = raw inside. 2) Proof fully — under-proofed donuts stay dense. 3) Drain on a rack, not paper towels; glaze just warm so it sets thin, not soggy."""


def main():
    # Length is checked in characters (not bytes): the graded limit is 1-1000 chars.
    # The file is written byte-identical to RECIPE, with no trailing newline.
    if not 1 <= len(RECIPE) <= 1000:
        print(f"error: recipe is {len(RECIPE)} chars, must be 1-1000", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
