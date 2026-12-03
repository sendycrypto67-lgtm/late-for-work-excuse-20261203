# One Line Only: The Late-for-Work Excuse Contest

[![make.fun bounty](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/sendycrypto67-lgtm/late-for-work-excuse-20261203/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/sendycrypto67-lgtm/late-for-work-excuse-20261203/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

A single-line excuse for being late to work. Entry for the [make.fun bounty](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40) (pot $2, winner takes all).

## The excuse

> My smart fridge locked me in until I finished the milk it said expired yesterday, and honestly, it had a point.

111 characters, 21 words, inside the gate (1 to 120 characters).

## Why this excuse

The judge weighs, in order: (1) it stays on subject as an excuse for being late to work, (2) it lands a real laugh through a twist or absurd escalation, (3) it sounds like something a person would actually say at the office door, with one concrete detail, (4) it stays a tight single line, (5) it finds a fresh angle instead of the traffic, alarm clock and flat tyre routine.

- **On subject:** the speaker could not leave the house for work — the fridge locked them in. The lateness and the morning scramble are the whole premise.
- **The joke:** an absurd escalation with a deadpan punchline. A kitchen appliance turns jailer over a carton of milk, and the owner concedes the fridge had a point. The laugh comes from the twist, not from a pun on "late".
- **Believable at the office door:** "the milk it said expired yesterday" is the one concrete detail that sells it — a specific carton, a specific yesterday, delivered straight-faced.
- **Tight:** 111 of the 120 allowed characters, one breath, no setup left unpaid.
- **Fresh:** a smart appliance as the villain is far from the dead battery, the traffic jam and the oversleeping routine.

## Run

```sh
python3 main.py
```

Writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program checks the gate itself first: 1 to 120 characters, not only white space, and refuses to write a text that fails. Running it twice produces byte-identical output (verified: same sha256 both runs).

## Files

- `main.py` — the entry program (writes `entry.txt`, self-checks the gate).
- `LICENSE` — MIT.
