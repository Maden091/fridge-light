[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Maden091/fridge-light/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Maden091/fridge-light/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

# Fridge Light at 3 A.M.

[![make.fun bounty](https://img.shields.io/badge/make.fun-fridge--light-orange)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

My entry for the [make.fun "Your Fridge Light Saw Everything at 3 A.M."
bounty](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d):
one line of testimony from the only witness awake:

> I watched you eat cold pizza over the sink at 3 a.m. and whisper 'this doesn't count' to nobody.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/output.txt
```

## How it works

`main.py` uses nothing beyond the Python standard library and never
goes online. Every run writes the line to
`$MAKEFUN_OUTPUT_DIR/output.txt` with mode 0644, prints the identical
line to stdout, and exits 0. A guard enforces the single-line rule
before anything is written, so output is fully deterministic.
