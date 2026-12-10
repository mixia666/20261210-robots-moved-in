#!/usr/bin/env python3
"""One-line joke: robots quietly taking over everyday life.

The entry is a single sentence with a three-beat arc. The vacuum
starts as a helper, becomes a roommate with opinions, and ends up
as the landlord — the human is demoted to a guest in the machine's
charging station. Built from separate clauses so each beat can be
tuned without touching the others.
"""

import os

SETUP = "My robot vacuum mapped my apartment"
TURN = "learned my schedule, and started leaving passive-aggressive notes on the floor"
PUNCHLINE = "I used to own a house, now I just live in its charging station"


def build_joke() -> str:
    return f"{SETUP}, {TURN} — {PUNCHLINE}."


def main() -> None:
    joke = build_joke()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    print(joke)


if __name__ == "__main__":
    main()
