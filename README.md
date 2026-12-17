# The Umbrella's Excuse

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Hasanrdp/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/Hasanrdp/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

A tiny deterministic program for the make.fun bounty "The Funniest One-Line
Excuse Your Umbrella Gave for Vanishing in the Rain".

Running `main.py` writes a single English line (169 characters) to
`/output/entry.txt`: the umbrella explains, in its own voice, that it did not
vanish at all — it was bent against the wind, forgotten in a café, and left
in a taxi, where it found someone who keeps it by the door.

The program pins the expected byte count and SHA-256 of its output and checks
both before writing, so the judged text can never drift silently.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness.
