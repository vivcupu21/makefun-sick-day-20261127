# The Funniest Sick-Day Excuse

[![make.fun · u-zeroxfive-the-funniest-sick-day-excuse-37423a36](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![rank](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/vivcupu21/makefun-sick-day-20261127/rank.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![reward](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/vivcupu21/makefun-sick-day-20261127/reward.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)

Entry for the make.fun bounty **The Funniest Sick-Day Excuse** ($2, top 3).

`main.py` (stdlib only) writes one line — the funniest sick-day excuse that
fits in a single breath — to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The excuse
itself lives in `excuse.txt`; the program only copies it to the output
directory, so the graded bytes are exactly the stored text.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
