# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/vickyair1/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/vickyair1/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c

`main.py` reads the only file in `/input` (one line of space-separated
integers, each up to 1,000 digits, negatives included) and writes the
sum of the squares of the even integers to `/output/<id>.out` as one
decimal line (`1 2 3 4` -> `20`; no evens -> `0`). Python 3 standard
library only, no network.

## Method

Parity is read from each token's last digit byte (`'0'` is 48, even),
so odd integers — including 1,000-digit ones — are never converted.
Only evens go through `int()` and exact big-integer squaring, which
keeps the answer exact far beyond 64 bits and beyond float precision.
Splitting on any whitespace accepts a missing final line feed and
stray spacing; the int-to-text digit limit is raised well past the
2,006-digit maximum answer.

## Verification

All four public examples match exactly (including the practice case
with 300-digit integers). Edge cases checked against a naive oracle:
lone zero, all-odd, negatives, missing final newline, extra
whitespace/tabs, a 1,000-digit odd beside a 1,000-digit even, and 30
randomized inputs mixing 1–1,000-digit values of both signs.
Synthetic worst shapes (500,000 small integers; 4,000 integers of
100–1,000 digits; 250,000 odds) all produce exact answers well inside
the 5-second caps.
