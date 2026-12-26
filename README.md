# makefun-battery-12-excuse

[![make.fun · u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/hanaich/makefun-battery-12-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/hanaich/makefun-battery-12-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

One funny line, in the dying battery's own smug voice: the 12% was
never real, it had been running on spite for hours — and spite has
finally clocked out.

## The line

> That 12% was decorative: I've run on spite since 40%, through your 3 a.m. doomscroll, and spite just clocked out.

## Why this line

- **Unexpected angle:** it does not beg, warn, or blame the charger —
  it confesses the percentage itself was a lie ("decorative"), which
  reframes every low-battery warning the reader has ever seen.
- **Battery voice:** smug and done, not pleading. The battery is an
  employee who stayed late out of spite, not a victim.
- **Concrete detail:** 40%, the 3 a.m. doomscroll — a specific night
  everyone recognizes, not a generic "you used me too much".
- **Punchy last beat:** "spite just clocked out" lands in four words
  at the very end, with no run-up after it.
- **Quotable:** "that 12% was decorative" is the phrase that sticks
  after one read.

**113 characters** (gate: UTF-8, 1–140 characters, not only white
space, one line).

## Candidate scoring

Scored against the judge brief, most important first: (1) a funny
one-line excuse a phone battery gave for dying at 12 percent;
(2) wit — a clever, unexpected angle, not a stock joke;
(3) punchiness — the turn comes fast, the last word does the work;
(4) voice — smug, pleading, or sly, from the battery itself;
(5) freshness — not a recycled internet line.

| Candidate | Chars | Verdict |
| --- | ---: | --- |
| I didn't die at 12%, I retired: you burned the other 88% stalking your ex at 3 a.m., and I won't die for that. | 110 | Specific and relatable, but "retired" is a well-worn quit costume. |
| I'm not dead, I'm on strike: you ignored 20%, 15%, and my feelings, so 12% is my resignation letter. | 100 | Clean escalation; strike/resignation is a familiar excuse frame. |
| 12% was plenty for one last text; I spent it dying dramatically so you'd finally look up from me. | 97 | Elegant and meta, but gentler — a smile more than a laugh. |
| I kept 12% as a tip for the charger; the rest of me quit after your 3 a.m. doomscroll. | 86 | Fresh tip angle, yet the charger steals the punchline from the battery. |
| You had 88% to find a charger and chose the flashlight, 47 tabs, and denial — at 12%, I chose myself. | 101 | Funny list, but "I chose myself" is a stock self-care tag. |
| **That 12% was decorative: I've run on spite since 40%, through your 3 a.m. doomscroll, and spite just clocked out.** | **113** | **Winner: the percentage was a lie, spite was the fuel, and the last four words clock out.** |

## Run it

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (falling back to a local
`output/entry.txt` when `/output` is not writable) and prints the
line with its character count. The program self-validates the gate —
non-blank, one line, 1–140 characters, UTF-8 — before writing, so a
bad edit fails locally instead of at the sealed scorer. Output is
deterministic: repeated runs produce byte-identical `entry.txt`.

License: MIT (see `LICENSE`).
