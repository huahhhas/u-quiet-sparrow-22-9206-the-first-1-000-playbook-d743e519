[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/huahhhas/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/huahhhas/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

A make.fun bounty entry. `main.py` (Python stdlib only, deterministic, no
network) writes one short plan for making $1,000 in the first week with an
AI agent to `/output/entry.txt` (or `$ENTRY_OUT`).

## The plan

Sell a $250 AI text-back setup to local businesses that miss calls: the
agent finds 200 businesses with no online booking, emails 50 a day, books
calls with the ~5% who reply, and closes 4 of them — 4 x $250 = $1,000.
Start cost $0, paid by invoice before building, money lands by card the
same day.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (override with ENTRY_OUT=/path/entry.txt)
```

## Entry

`entry.txt` (666 characters, UTF-8, within the 1–900 gate):

> Day 1: your agent lists 200 local businesses — dentists, salons, plumbers — with no online booking and slow replies. It writes each a 3-line email offering a $250 AI text-back setup: every missed call gets an instant text offering to book. Days 2-5: it sends 50 emails a day and books calls with anyone who replies. Expect 5% replies (10 people); even with 2 no-shows and 4 saying no, 4 buy: 4 x $250 = $1,000. The agent builds each setup in under an hour from a free template and a $0 trial number. Start cost: $0. Get paid by invoice before you build; money lands by card the same day. Start now: ask your agent to list 20 plumbers near you with no booking button.

## Revision note

A revision pass refined `main.py` without touching the entry text: the
entry string is now assembled from labelled `_PARTS` (prospecting, offer,
outreach, delivery, first step) joined into `ENTRY`, and `main()` gained a
docstring explaining the deterministic write. The output is byte-identical
to the original — 666 chars, sha256
`d2d95459d5ef3803c73948a5437e91632509a919449f4de17e905140d4c2b9f2` — verified
by re-running `main.py` after each edit.

## Revisions

- **v1 (variant A)** — 634 chars. Missed-call text-back setup, $250 x 4, 5% reply rate. Chosen as the base: clearest buyer pain, cleanest arithmetic.
- **v2 (variant B)** — 610 chars. Restaurant AI review-reply setup, $125 x 8. Dropped: 8 closes in a week is more selling work than 4.
- **v3 (variant C)** — 596 chars. Estate-agent AI lead follow-up, $200 x 5. Dropped: narrower buyer pool, weaker "who pays" urgency than missed calls.
- **v4 (final)** — 666 chars. Variant A refined: added explicit failure allowance ("even with 2 no-shows and 4 saying no") so the arithmetic survives real-world misses, per the judge brief's call for ramp time and failed attempts.

## Bounty

- Competition: [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
- Reward: $2 · closes 2026-12-10T01:00Z
- License: MIT
