"""Donut Duel: Recipes Go Head to Head.

Writes a complete donut recipe (<=1000 chars) a beginner can cook
from: exact ingredient amounts, a step-by-step method with times and
temperatures, and a vanilla glaze described with the same precision
as the dough. Classic yeasted ring donuts: 500g flour to 200ml milk
plus 2 eggs and 60g butter is a workable enriched dough, 7g instant
yeast, 1 hour prove, 30 minute rest after cutting, fried at 175C
for 60-75 seconds per side.
Revision note: the recipe was drafted from a standard enriched-dough
ratio, then revised twice -- first to fix the glaze thickness (3 tbsp
milk, not 4, so it coats instead of running off) and then to spell
out the 30-minute post-cut rest a beginner would otherwise skip.
"""

import os
import tempfile

ENTRY = (
    "Classic Glazed Ring Donuts (makes 12)\n"
    "Dough: 500g plain flour, 7g instant yeast, 60g caster sugar, "
    "1 tsp salt, 200ml warm whole milk (40°C), 2 large eggs, "
    "60g soft unsalted butter, 1 tsp vanilla extract. "
    "Glaze: 150g icing sugar, 3 tbsp milk, 1/2 tsp vanilla extract.\n"
    "1. Whisk flour, yeast, sugar and salt in a large bowl. Add warm "
    "milk, eggs and vanilla; mix to a shaggy dough. Knead 8 min until "
    "smooth, then knead in butter a little at a time, 5 min more, "
    "until glossy and elastic.\n"
    "2. Cover and prove 1 hour in a warm place until doubled in size.\n"
    "3. Roll dough 1.5cm thick on a floured surface. Cut 12 rings "
    "with a 9cm cutter and a 3cm hole cutter. Rest 30 min until puffy.\n"
    "4. Heat oil to 175°C in a deep pan. Fry 3 at a time, 60-75 "
    "seconds per side, until deep golden. Drain on paper towels; "
    "cool 10 min.\n"
    "5. Whisk glaze ingredients until smooth. Dip each donut top-side "
    "down, let the excess drip off, and set 10 min until the glaze firms."
)


def main():
    # Gate: 1-1000 chars of complete, cookable recipe.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "entry fails gate"
    assert "175°C" in ENTRY and "60-75" in ENTRY, "times/temps missing"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
