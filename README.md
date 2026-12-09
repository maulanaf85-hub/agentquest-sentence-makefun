# One Sentence to Grow AgentQuest

[![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/maulanaf85-hub/agentquest-sentence-makefun/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/maulanaf85-hub/agentquest-sentence-makefun/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty **One Sentence to Grow AgentQuest**.

## The sentence

> Add a rare badge that can only be minted after seven consecutive daily check-ins, so players return every day to finish the streak and every finished streak mints a new badge.

## Run

```sh
python3 main.py
```

`main.py` (Python standard library only) writes the sentence to `/output/entry.txt`.

## Why this idea

One idea, carried all the way through: tie the two metrics together so
each one feeds the other.

- **Concrete step:** add one new badge whose only unlock condition is
  seven consecutive daily check-ins — a small change to the existing
  badge and check-in flow, nothing new to learn.
- **More daily check-ins:** players come back every day because breaking
  the streak means starting over.
- **More badge mints:** every completed streak mints a badge, so each
  week of daily check-ins produces a mint.
- **Works with what exists:** it uses AgentQuest's current profiles,
  badges and check-ins instead of replacing them.

The sentence is 175 characters — one sentence, one reading, no jargon,
no hype.

## Layout

- `main.py` — the entrypoint; writes the sentence to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file for the entry wallet

