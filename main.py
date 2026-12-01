#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one upgraded instant-noodle recipe to /output/entry.txt.
The recipe is built from fixed fragments (broth, protein and veg,
method, variations, tips) so the program is deterministic: every
run writes the same bytes.
"""
import os

BROTH = (
    "One pack chicken ramen, upgraded. "
    "Broth: 350ml water, 1 tsp miso, 1 tsp soy sauce, "
    "1/2 tsp sesame oil, 1/2 tsp chilli flakes, pinch of sugar."
)
INGREDIENTS = (
    "Protein: 1 chicken thigh, sliced thin. "
    "Veg: 60g mushrooms, 1 spring onion. "
    "Egg: 1 egg. "
    "Toppings: sesame seeds, chilli oil."
)
METHOD = (
    "Cook: simmer thigh 6 min on medium heat, slice. "
    "Boil noodles 2 min 30 sec, add mushrooms in the last minute. "
    "Stir miso, soy and sugar into the broth off the heat, then sesame oil. "
    "Soft-boil the egg 6 min 30 sec, then ice bath and halve. "
    "Bowl: noodles, broth, chicken, mushrooms, egg, "
    "spring onion, sesame, chilli oil."
)
VARIATIONS = (
    "Variations: swap thigh for 6 prawns (2 min) "
    "or stir in 1 tbsp peanut butter for creamy."
)
TIPS = (
    "Tips: 1) never boil miso, it dulls the flavour; "
    "2) cook noodles separately to stay firm; "
    "3) rest the bowl 1 min before eating so the broth clings to the noodles."
)


def build_entry():
    return " ".join([BROTH, INGREDIENTS, METHOD, VARIATIONS, TIPS]).strip()


def main():
    text = build_entry()
    assert text.strip(), "entry must not be only whitespace"
    # Gate per this competition's competition.yaml: 1-1000 characters.
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
