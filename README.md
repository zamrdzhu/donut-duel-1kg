# Donut Duel: The 1 kg High-Protein Recipe

A complete, beginner-clear donut recipe built on exactly 1 kg of
high-protein flour. It yields 24 donuts with a crisp, golden outside and
a tender crumb inside, with two topping variations (vanilla glaze and
chocolate glaze / cinnamon sugar) and three fail-proof tips for frying,
proofing, and glazing.

## How to run

```sh
python3 main.py
```

This writes the recipe text to `/output/entry.txt` (no trailing newline),
prints it to stdout, and exits non-zero if the text is not 1–1000
characters. Python 3 standard library only — no network, no file reads.

## The recipe

```
High-Protein Donuts (1 kg flour)
Mix 1000 g high-protein flour, 10 g instant yeast, 100 g sugar, 15 g salt. Add 3 large eggs (~150 g) and 450 ml milk — hydration ~60% (600 g liquid / 1000 g flour). Knead 10–12 min until smooth, elastic (windowpane test). Add 80 g softened butter; rest 10 min to relax gluten.
Proof 60–90 min at 28–30°C until doubled. Shape 24 rings (~65 g each); proof 30–40 min until puffy (poke test: dent springs back slowly).
Heat oil to 170–175°C. Fry 3–4 at a time, 60–90 seconds per side, until golden and crisp, tender crumb inside. Drain on a wire rack.
Toppings: (a) Vanilla: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla. (b) Chocolate: 200 g icing sugar, 30 g cocoa, 4 tbsp warm milk; or toss donuts in 100 g sugar + 2 tsp cinnamon.
Tips: 1) Keep oil 170–175°C (thermometer); too cool = greasy, too hot = raw inside. 2) Proof fully — under-proofed donuts stay dense. 3) Drain on a rack, not paper towels; glaze just warm so it sets thin, not soggy.
```

> Note: use lukewarm milk (around 35°C) so the yeast activates without
> being killed by heat, and glaze the donuts while they are just warm —
> the glaze then sets in a thin, even coat instead of soaking in.

## Why the proportions work

All percentages are baker's percentages against the 1000 g of flour:

- **Yeast 10 g (1%)** — enough for a reliable 60–90 minute first rise at
  28–30°C without over-proofing or yeasty flavour.
- **Salt 15 g (1.5%)** — seasons the crumb and tightens the gluten just
  enough for structure without slowing the yeast.
- **Sugar 100 g (10%)** — sweetens, feeds the yeast, and helps the crust
  brown golden in the fryer.
- **Butter 80 g (8%)** — added after kneading so it enriches the dough
  without blocking gluten development; it keeps the crumb tender.
- **Hydration ~60%** — 450 ml milk plus ~150 g eggs gives 600 g liquid on
  1000 g flour. That is wet enough for a soft, workable enriched dough
  but firm enough to shape into rings that hold up in hot oil.

High-protein flour builds strong gluten, which is why the recipe kneads
10–12 minutes to a windowpane and then rests 10 minutes: the rest lets
the gluten relax so the dough shapes easily instead of springing back.
The two rises (60–90 min, then 30–40 min, checked with the poke test)
give a light, airy crumb, and frying at 170–175°C for 60–90 seconds a
side cooks the centre through before the outside can darken.

## License

MIT — see `LICENSE`.
