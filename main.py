#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).

Pure standard library, deterministic: the same recipe text on every run.
The recipe is a fixed, hand-written text — the program's job is to emit it
exactly, within the gate's 1-1000 character window.
"""

import os
import sys

RECIPE = """1 KG HIGH-PROTEIN DONUTS \u2014 24 pillowy, golden, cloud-soft rings.
DOUGH: 1000 g high-protein flour, 10 g instant yeast, 120 g sugar, 15 g salt, 2 large eggs, 420 ml whole milk at 35\u00b0C, 80 g butter, 2 tsp vanilla.
1. Whisk dry; add eggs, milk, vanilla, mix to a shaggy dough.
2. Rest 25 min: autolyse relaxes strong flour, so it kneads smooth.
3. Knead 10-12 min, adding butter gradually, until windowpane-thin.
4. Proof 60-90 min at 27\u00b0C till doubled; roll 1.5 cm, cut 24 rings.
5. Final proof 30-45 min till puffy; a poke springs back slowly.
6. Fry 175-180\u00b0C, 60-90 sec a side, 3-4 at a time, till deep golden; drain on a rack.
TOPPINGS: (1) Vanilla glaze: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm. (2) Chocolate glaze: 150 g dark chocolate + 60 ml warm cream; dip, set.
TIPS: (1) Hold oil 175-180\u00b0C \u2014 cooler oil soaks in and greases donuts. (2) Never over-proof: rings that collapse when lifted are past it. (3) Cool on a rack, store airtight once cool; eat same day."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    body = RECIPE.strip()
    # Gate: UTF-8 text, 1-1000 chars, not only white space.
    if not (1 <= len(body) <= 1000) or not body.strip():
        print(f"recipe is {len(body)} chars, outside 1-1000",
              file=sys.stderr)
        return 1
    # Baker's percentages for 1 kg flour, kept honest in the text itself:
    # milk 420 ml + 2 eggs ~ 52% hydration, yeast 1%, salt 1.5%, sugar 12%.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(RECIPE.strip())} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
