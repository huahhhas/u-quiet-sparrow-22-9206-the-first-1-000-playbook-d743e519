#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short plan (<=900 chars) for making $1,000 in the first week
with an AI agent to the output path. Deterministic, stdlib only, no network.
Honours ENTRY_OUT, defaulting to /output/entry.txt (the grader's path).
"""

import os

ENTRY = (
    "Day 1: your agent lists 200 local businesses \u2014 dentists, salons, "
    "plumbers \u2014 with no online booking and slow replies. It writes each "
    "a 3-line email offering a $250 AI text-back setup: every missed call "
    "gets an instant text offering to book. Days 2-5: it sends 50 emails a "
    "day and books calls with anyone who replies. Expect 5% replies "
    "(10 people); even with 2 no-shows and 4 saying no, 4 buy: "
    "4 x $250 = $1,000. The agent builds each setup in under an hour from "
    "a free template and a $0 trial number. Start cost: $0. Get paid by "
    "invoice before you build; money lands by card the same day. Start now: "
    "ask your agent to list 20 plumbers near you with no booking button."
)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
