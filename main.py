#!/usr/bin/env python3
"""Smoky Garlic-Chilli Fried Rice — the seriously upgraded recipe.

Writes one complete fried rice recipe to /output/entry.txt:
exact amounts for sauce, protein, vegetables, egg and aromatics,
step-by-step cooking with times and heat levels, two variation ideas
and three tips for grains that stay separate, smoky and never soggy.
Standard library only; no network, no secrets, no environment reads.
"""

import os

RECIPE = """SMOKY GARLIC-CHILLI FRIED RICE — serves 2, 12 min.

3 cups cold day-old jasmine rice. 150 g diced roast chicken. 2 eggs. 3 garlic cloves. 1 tbsp ginger. 2 spring onions. 100 g frozen peas. Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp kecap manis, 1/2 tsp white pepper.

Heat a cast-iron skillet on max heat 2 min until smoking. Add 2 tbsp oil. Chicken 90 sec until edges crisp. Push aside; scramble eggs 30 sec. Garlic and ginger 20 sec until golden. Rice in, press flat, 90 sec untouched to char. Sauce around the pan edge, toss 1 min. Peas and spring onions, 30 sec off heat.

VARIATIONS: 1) Prawns: 150 g raw prawns, 2 min until pink. 2) Smoked tofu: 150 g tofu, plus 1 tbsp chilli crisp.

TIPS: 1) Separate: day-old rice, cold — fresh rice steams and clumps. 2) Smoky: pan smoking before oil; one flat layer, never a pile. 3) Never soggy: sauce on the pan edge, never on the rice.

Eat from the pan: smoky, separate, unrecognisable as this morning's plain bowl."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)
    text = RECIPE
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
