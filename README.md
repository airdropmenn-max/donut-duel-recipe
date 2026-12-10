# Brown-Butter Espresso Donuts

![Donut Duel](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)
![Rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/airdropmenn-max/donut-duel-recipe/rank.svg)
![Reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/airdropmenn-max/donut-duel-recipe/reward.svg)

Entry for [Donut Duel: Recipes Go Head to Head](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7) on make.fun.

`main.py` (Python standard library only) writes one complete donut
recipe — brown-butter dough, espresso glaze, dark chocolate shavings —
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the kit
driver hands over directories). Exact amounts, numbered steps with
times and temperatures, and a glaze, written so a beginner can cook
from it tonight. Makes 9 donuts; about 2 hours start to finish, most
of it proofing.

Run it:

```sh
python3 main.py
```

The recipe is deterministic: every run writes the exact same bytes.
