"""Donut Duel entry: writes one complete donut recipe to entry.txt.

Standard library only. The grader runs this as
`python3 -P -s /bot/main.py` with cwd `/`, `/bot` read-only and no
network, and expects `/output/entry.txt`. When the kit driver hands
over directories through MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR,
the output directory from the environment is honoured instead.
The recipe is a fixed, deterministic string: re-running this program
always writes the exact same bytes, with no trailing newline. Before
writing, the program checks the text against the competition gate
(1-1000 characters, UTF-8, not only whitespace) and refuses to write
an invalid entry, so a bad edit fails loudly here instead of on the
grader.
"""

import os

RECIPE = (
    "Brown-Butter Espresso Donuts (makes 9)\n"
    "\n"
    "Dough: 280 g bread flour, 6 g instant yeast, 40 g caster sugar, "
    "4 g fine salt, 130 ml warm whole milk (40\u00b0C), 1 egg, 35 g brown "
    "butter, cooled; 500 ml neutral oil, for frying.\n"
    "Glaze: 120 g icing sugar, 25 ml strong espresso, 15 g brown butter, "
    "1 pinch salt; 20 g dark chocolate, shaved.\n"
    "\n"
    "1. Whisk flour, yeast, sugar and salt. Add milk and egg; "
    "knead 8 minutes until smooth.\n"
    "2. Knead in brown butter, 2 minutes, until glossy. Cover; "
    "rise 60 minutes until doubled.\n"
    "3. Roll to 1.5 cm; cut 9 rings with a 7 cm cutter and 2.5 cm hole. "
    "Rest 30 minutes.\n"
    "4. Heat oil to 175\u00b0C. Fry 3 at a time, 75 seconds per side until "
    "golden; drain 2 minutes on a rack.\n"
    "5. Whisk glaze until it ribbons; dip each warm donut halfway, "
    "hold 3 seconds, then scatter chocolate.\n"
    "Best within 2 hours, while the glaze is still soft and the crumb "
    "still warm.\n"
    "Serve the same hour: the donut that waited for no one \u2014 and the "
    "glaze that waited for it."
)


def main():
    if not 1 <= len(RECIPE) <= 1000 or not RECIPE.strip():
        raise SystemExit("recipe fails the 1-1000 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
