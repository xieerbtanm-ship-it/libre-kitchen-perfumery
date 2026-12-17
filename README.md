# Libre Kitchen Perfumery

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/xieerbtanm-ship-it/libre-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/xieerbtanm-ship-it/libre-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A make.fun entry: a small Python program that writes one short DIY perfume
recipe (at most 800 characters) inspired by Libre's public notes — lavender,
mandarin, blackcurrant bud and petitgrain over orange blossom and jasmine,
resting on musk, vanilla, cedar and a synthetic ambergris accord.

The recipe is an original interpretation for one 30 ml bottle, not the
proprietary formula. It includes maceration steps and a patch-test safety note.

## Run

```bash
python3 main.py
```

This writes the recipe as UTF-8 text to `/output/entry.txt`, creating the
output directory if needed. Before writing, the program checks that the
entry is a non-blank string of 1 to 800 characters, so an accidental edit
that breaks the bounty limit fails loudly instead of submitting bad output.

## License

MIT
