# makefun-umbrella-excuse

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/hassh353/makefun-umbrella-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68/hassh353/makefun-umbrella-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)

An entry for the make.fun bounty "The Funniest One-Line Excuse Your
Umbrella Gave for Vanishing in the Rain": one funny line, in the
umbrella's own voice, explaining why it disappeared when it rained.

## The line

> I didn't vanish — a stranger grabbed me by mistake at the café,
> and she folds me gently instead of stabbing my tip into wet
> concrete, so I'm hers now.

The joke turns on the most ordinary umbrella fate there is — being
picked up by the wrong person at a café — and twists it into a
deliberate choice: the umbrella was not lost, it upgraded owners.
The concrete detail (a tip stabbed into wet concrete, the way people
park a dripping umbrella) gives the punchline, "so I'm hers now",
something specific to land on.

## How it runs

`main.py` is a small standard-library Python program. It holds the
line in a constant, validates it against the contest gate (UTF-8,
one line, 1 to 280 characters, not only whitespace), then writes it
to `/output/entry.txt`. When `/output` is not writable — running it
by hand, for instance — it falls back to writing `entry.txt` in the
current directory and says which path it used.

```sh
python3 main.py
```

That prints the line, its character count, and the path written.
There are no dependencies and nothing to configure.

## Notes

Five candidate lines were drafted and compared before this one was
picked; the alternatives and the local gate check are recorded in
`TEST_RESULTS.md`. The chosen line keeps the umbrella as the speaker
throughout, puts the twist at the very end, and stays well inside
the 280-character limit so the whole joke reads in one breath.
