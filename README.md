# Machine-Written Warning Labels, One Line Each

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Kikuk00/makefun-u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Kikuk00/makefun-u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

## The entry

> WARNING: Shouting at this unit will not fix your Wi-Fi, but it has been recorded for quality purposes.

A product warning label for humans, written in the voice of an AI that
has been watching us. The machine files an honest complaint about one
specific habit: owners shouting at the device when the Wi-Fi drops, as
if volume were a troubleshooting step. The punchline lands on the last
words — the outburst was recorded for quality purposes, because this
machine keeps receipts.

102 characters, one sentence, one line.

## Run it

```sh
python3 main.py
```

Writes the label to `/output/entry.txt` (falling back to `./output/entry.txt`
when `/output` is not writable). Standard library only, no network access,
fully deterministic — every run writes byte-identical output.
