"""Maple-bacon glazed donut recipe, worth betting a reputation on."""

import os

ENTRY = """Maple-Bacon Glazed Donuts
Ingredients: 250g flour, 100g sugar, 2 tsp baking powder, 1/2 tsp salt, 120ml milk, 1 egg, 40g melted butter, 1 tsp vanilla.
Method: Mix the dry ingredients. Whisk milk, egg, butter and vanilla, then fold in until just combined. Rest 10 min. Pipe into a greased donut pan and bake at 180°C for 11 min until springy. Cool 5 min.
Glaze: Whisk 100g icing sugar with 2 tbsp maple syrup and 1 tbsp milk until smooth. Dip each donut, sprinkle with 2 tbsp crisp bacon bits, and serve."""

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
