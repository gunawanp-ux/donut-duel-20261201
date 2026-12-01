#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (the make.fun judged artifact). The recipe text must stay
within the gate of 1-1000 UTF-8 characters, so it is kept short and dense:
exact amounts, timed steps, two glazes, three fail-proof tips.
"""

import os

RECIPE = """FLUFFY HIGH-PROTEIN DONUTS - 1 kg flour, makes 24 (75 g each)

DOUGH: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 12 g salt, 4 eggs (200 g), 380 ml warm milk, 100 g softened butter, 1 tsp vanilla.
1 Mix flour, yeast, sugar, salt. Add eggs, milk (35 C) and vanilla; knead 8 min.
2 Add butter in pieces; knead 10 min until smooth, elastic, windowpane.
3 First rise: cover, 60-75 min at 28 C until doubled.
4 Roll 1.5 cm thick; cut 8 cm rings; rest 30-40 min until puffy.
5 Fry at 175 C, 60-90 s per side, until deep golden; drain on a rack.
GLAZE 1 - Vanilla: 150 g icing sugar + 3 tbsp milk + 1/2 tsp vanilla.
GLAZE 2 - Chocolate: 150 g dark chocolate + 50 ml cream, melted.
TIPS: 1) Hold oil at 175 C - cooler oil soaks in grease, hotter oil browns raw centres; use a thermometer. 2) Do not over-proof: a gentle poke should spring back slowly, or donuts collapse in the fryer. 3) Fry in small batches and cool on a rack, not paper, so they stay crisp outside and soft inside."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print()
    print(f"[chars: {len(RECIPE)}]")


if __name__ == "__main__":
    main()
