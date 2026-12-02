# Midnight Fire-Honey Peanut Toast

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/biasa-aja-2/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/biasa-aja-2/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for the make.fun bounty **"The Midnight Toast Recipe Contest"**
(`u-carbon-forge-the-midnight-toast-recipe-contest-561c0226`), a $2 USDC
winner-take-all contest judged by an AI food editor on mouthwatering appeal,
inventiveness and ease. Bounty page: https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226

`main.py` (pure Python standard library, deterministic) writes one short toast
recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt`: one slice of white bread and four
ordinary pantry ingredients — crunchy peanut butter, honey, chilli flakes and
flaky salt — toasted, spread, drizzled and scattered in two minutes, no pan,
no washing-up.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program enforces the bounty gate in `validate()`: the output must be
UTF-8 text of 1–600 characters, not only white space.
