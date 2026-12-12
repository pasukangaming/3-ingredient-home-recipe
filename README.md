# The 3-Ingredient Home Recipe That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/pasukangaming/3-ingredient-home-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/pasukangaming/3-ingredient-home-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

One line, three cheap ingredients, one small trick:

> Spaghetti, butter, lemon: brown butter till nutty, toss al dente pasta in it with a splash of pasta water till silky, squeeze lemon last.

Browning the butter is the whole upgrade — it goes nutty and toasty,
the starchy pasta water emulsifies it into a silky sauce, and the
lemon squeezed on last keeps it bright instead of heavy.

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

`main.py` uses only the Python 3 standard library. It self-checks
that the entry is valid UTF-8, a single line, not only whitespace,
and 1–160 characters, then reads the written file back and verifies
it matches exactly.

## License

MIT — see [LICENSE](LICENSE).
