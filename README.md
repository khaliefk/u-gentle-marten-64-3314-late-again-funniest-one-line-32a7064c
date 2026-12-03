# Late Again: Funniest One-Line Excuse

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/khaliefk/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/khaliefk/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

A program that writes one line under 160 characters to `/output/entry.txt`: the funniest excuse for being late to work.

The entry:

> Sorry I'm late, I waved at a stranger I mistook for my uncle and now I know everything about his knee surgery.

110 characters, one line, UTF-8. The line reads like a real excuse given to a boss, lands on the first read, and uses a premise the rest of the field is unlikely to touch. No alarm, no traffic, no dog. The wave springs the trap, politeness keeps the speaker in it, and the knee surgery is the price, paid before work even starts.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`. Deterministic, no network, no input. The program refuses to write anything outside the 1-159 character gate or spanning more than one line.

## How the line was chosen

Several candidates were drafted and compared against the published judge brief: reads as a real excuse, earns its laugh in the words themselves, keeps a straight face, finds a fresh premise, stays tight. Runners-up included a grandmother packing food like an emigration, a staring contest with a neighbour's cat that losing felt rude to break, and a proud early arrival who sat down to enjoy it and watched his own train leave. The mistaken-uncle line won because its premise collides with almost nothing else a field would produce, and its payoff needs no follow-up question.
