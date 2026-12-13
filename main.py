#!/usr/bin/env python3
"""Donut Duel entry: pandan yeast donuts with gula melaka coconut glaze.

Writes the recipe text to /output/entry.txt (UTF-8, 1-1000 characters).
Stdlib only, deterministic, no network. Exit code 0 with or without arguments.
"""
import os

ENTRY = """Pandan Donuts with Gula Melaka Coconut Glaze (makes 12)
Dough: 500g bread flour, 240ml warm milk (38°C), 7g instant yeast, 60g sugar, 1 egg (50g), 50g soft butter, 5g salt, 2 tsp pandan paste, 1L neutral oil for frying.
Glaze: 120g gula melaka (palm sugar), chopped, 80ml coconut milk, 1 pinch salt, 40g desiccated coconut, toasted.
1. Stir yeast and 1 tsp of the sugar into milk; rest 10 min until foamy. Mix flour, remaining sugar, salt, egg, pandan and yeast milk; knead 5 min, add butter, knead 8 min until smooth and elastic.
2. Cover; proof 60 min at 26-28°C until doubled. Roll 1.5cm thick, cut 8cm rings, re-roll scraps once. Proof on a floured tray 30-40 min at 26-28°C until puffy.
3. Heat oil to 175°C. Fry 3 at a time, 60-75 sec per side, until deep golden; drain on a rack 5 min.
4. Simmer gula melaka, coconut milk and salt 3-4 min until syrupy. Dip warm tops, sprinkle coconut, rest 10 min. Eat same day: fluffy, caramel-coconut, like klepon as a donut."""


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
