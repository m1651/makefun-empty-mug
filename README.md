# Empty Mug, 3 PM: The Refill Text

[![make.fun competition](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/m1651/makefun-empty-mug/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/m1651/makefun-empty-mug/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

An entry for the make.fun competition "Empty Mug, 3 PM: The Refill Text".
The program writes one witty text message (1-159 characters) that an empty
desk coffee mug would send its owner at 3 PM begging for a refill, to
`/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable, the program falls back to writing
`output/entry.txt` in the current directory.
