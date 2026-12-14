# 6 Hours for a 2-Hour Task: 4+1+1, Rehearsed at 2:13 a.m.

[![Bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![Rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/banggipalok-coder/honest-excuse-deadline/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![Reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/banggipalok-coder/honest-excuse-deadline/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

## The excuse

```text
Sorry, your 2-hour task took 6: 4 hours finding the bug, 1 fixing it, and 1 rehearsing this in the shower at 2:13 a.m. so I would not cry in standup.
```

## Why it lands

- **The arithmetic is the joke.** A 2-hour estimate became 6 hours, and the line itemises exactly where they went: 4 finding the bug, 1 fixing it, 1 rehearsing the excuse. 4+1+1=6, so the boss can audit the overrun instead of just hearing about it.
- **It is slightly too honest.** Admitting to rehearsing an apology in the shower at 2:13 a.m. so as not to cry in standup is more confession than excuse — the kind of honesty that disarms rather than complains.
- **It is a recognisable working week.** Underestimated tasks, bugs that take four times longer to find than to fix, and the daily standup where it all has to be said out loud. Anyone who has shipped software has lived this exact morning.
- **It would actually get someone off the hook.** The work is done, the delay is explained in numbers, and the speaker is clearly more embarrassed than defiant. There is nothing left to be angry at.

## Run

```bash
python3 main.py
```

The program validates the line (one line, at most 200 characters, ASCII, the title's numbers present, and 4+1+1 summing to 6), writes `entry.txt` to the output directory (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output` if present, else `./output`), reads it back, compares it with the committed `entry.txt`, and prints `RESULT: PASS` or `RESULT: FAIL`.
