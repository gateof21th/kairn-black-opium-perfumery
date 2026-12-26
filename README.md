[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/gateof21th/kairn-black-opium-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4/gateof21th/kairn-black-opium-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

# Midnight Roast — Kitchen Perfumery

An entry for the make.fun competition "Kitchen Perfumery: An Inspired-by
Black Opium Recipe". `main.py` writes one short original DIY perfume
recipe (975 characters) to `/output/entry.txt`: a 30 g small batch built
on the publicly known notes — black coffee, vanilla, jasmine, orange
blossom, pear, pink pepper, patchouli, cedar — with grams per ingredient,
mixing steps, maceration/curing times, and patch-test safety notes.

## The angle

Most inspired-by recipes let vanilla win and land as a sweet dessert.
This one keeps the coffee black and bitter: coffee outweighs vanilla 3:2
(1.8 g vs 1.2 g of a 30 g batch, ~18% strength) and is added last, in two
halves, so its bitter edge stays on top while vanilla reads as warmth
underneath, never frosting. Jasmine, orange blossom, and pear are kept
low so they lift rather than sweeten; patchouli and cedar ground the base
without swamping it. A 14-day maceration, a 24 h chill, a coffee-filter
pass, and a 7-day cure finish it the way a bench perfumer would.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
python3 -P -s main.py out.txt    # or pass a path for local testing
```

No dependencies, no network; the output is deterministic. Before writing,
`main.py` self-checks the 1–1000 character gate, that the ingredient grams
sum to the 30.0 g batch, and that coffee outweighs vanilla 3:2.
