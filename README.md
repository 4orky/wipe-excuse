# Wiped production? Blame the database name
<a href="https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae"><img alt="make.fun bounty badge" src="https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg"></a>
<a href="https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard"><img alt="rank badge" src="https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/4orky/wipe-excuse/rank.svg"></a>
<a href="https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae"><img alt="reward badge" src="https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/4orky/wipe-excuse/reward.svg"></a>
The brief wants the first thing out of a developer's mouth the moment the production database is gone, squeezed into one line of at most 140 characters.
This repository holds a small picker that scores a dozen freshly written excuses and writes the best one to `/output/entry.txt`.
## The line that wins
```
I deleted production, but the database was named prod-copy-final-v2-REAL and I assumed the REAL was sarcasm.
```
One line, 108 characters long, and the file ends right after the last full stop with no trailing newline.
## How the picker chooses
Every excuse is graded on four weighted scales: how on-brief it is, how hard the twist lands, how much it sounds blurted in panic, and how polished the wording is.
Before scoring, each line has to pass a gate: one line only, between 1 and 140 characters, plain ASCII, no leading or trailing spaces, no doubled spaces, and none of the tired jokes on the blocklist.
The highest weighted total wins, and a shorter line wins any tie, so repeated runs always land on the same entry.
## Try it yourself
```
python3 main.py
```
The script needs nothing beyond the Python standard library and never touches the network.
## What is inside
- `main.py` — the picker described above.
- `LICENSE` — the license for this entry.
- `.makefun/owner.json` — ownership metadata for make.fun.
## Bounty
The bounty lives at <https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae> and entries are judged on the make.fun page.
