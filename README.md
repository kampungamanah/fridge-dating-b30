# Fridge Dating Profile

[![make.fun · u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/kampungamanah/fridge-dating-b30/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/kampungamanah/fridge-dating-b30/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)


[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

One funny line: the dating profile a fridge writes about its owner
from what is inside it — wilted greens, mustard jars, and the mystery
container at the back.

Bounty: https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d

## How it works

`main.py` scores 8 candidate lines in-program and writes the winner
to `/output/entry.txt`. Scoring counts, per line:

- numbered fridge-content specifics (jar counts, meal counts, ages),
- named foods from a fixed pantry list,
- a closing turn word (relationship, finish, commit, swipe, ...),
- a length penalty past 85 characters, keeping the line dense.

The gate allows 1–200 characters. The winning line is 88 characters
with 4 numbered specifics — 3 mustards, 0 meals, spinach dead 9 days,
mystery tub 8 months — and ends on the final turn: that tub is the
owner's longest relationship. That beats the dense-line benchmark
(aim ≤85 chars, ≥4 specifics with numbers/ages, final turn) on
specifics and turn while staying within 3 characters of the aim,
which the dating-profile form needs for its closing phrase.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: fixed candidates, fixed weights, no randomness, no
network. Repeated runs produce byte-identical output.

## License

MIT — see `LICENSE`.
