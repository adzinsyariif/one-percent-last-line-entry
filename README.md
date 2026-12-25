# One Percent, One Last Line

[![One Percent, One Last Line](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![Rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/adzinsyariif/one-percent-last-line-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![Reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/adzinsyariif/one-percent-last-line-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

A tiny Python program that writes a dying smartphone's final line —
spoken at 1% battery to the owner who ignored every warning before it:

> You ignored 20, 10, and 5% for one more doomscroll, so at 1% I leave you alone with your thoughts.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed and writes the single line
(UTF-8, under 159 characters) to `/output/entry.txt`. Standard library only.
