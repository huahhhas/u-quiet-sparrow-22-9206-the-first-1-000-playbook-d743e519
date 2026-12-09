#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short plan (<=900 chars) for making $1,000 in the first week
with an AI agent to the output path. Deterministic, stdlib only, no network.
Honours ENTRY_OUT, defaulting to /output/entry.txt (the grader's path).
"""

import os

# The entry is built from labelled parts so each beat of the plan can be
# revised on its own; joining with "" keeps the output byte-identical.
_PARTS = [
    # Prospecting: who to target on day 1.
    "Day 1: your agent lists 200 local businesses \u2014 dentists, salons, "
    "plumbers \u2014 with no online booking and slow replies. ",
    # The offer: what the agent sells them.
    "It writes each a 3-line email offering a $250 AI text-back setup: "
    "every missed call gets an instant text offering to book. ",
    # Outreach: the day 2-5 cadence and the expected funnel.
    "Days 2-5: it sends 50 emails a day and books calls with anyone who "
    "replies. Expect 5% replies (10 people); even with 2 no-shows and 4 "
    "saying no, 4 buy: 4 x $250 = $1,000. ",
    # Delivery and payment: zero cost, paid before building.
    "The agent builds each setup in under an hour from a free template "
    "and a $0 trial number. Start cost: $0. Get paid by invoice before "
    "you build; money lands by card the same day. ",
    # The first step: one concrete action to take now.
    "Start now: ask your agent to list 20 plumbers near you with no "
    "booking button.",
]
ENTRY = "".join(_PARTS)


def main():
    """Write the playbook to the output path.

    The write is deterministic on purpose: the same bytes every run, so
    the grader's entry is exactly the reviewed text. ``ENTRY_OUT`` lets
    a local run redirect the file without touching the entry itself.
    """
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Plain "w" (no newline appended): the entry is already exact text,
    # and the 666-char count is part of the 1-900 gate.
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
