#!/usr/bin/env python3
"""Umbrella excuse: one deterministic line to /output/entry.txt."""

import os

# Umbrella confesses a selfish swap: named owner, timed downpour, rib counts
# and a priced sleeve make the collateral countable; close is two words.
EXCUSE = (
    "Sorry, Raka — at 8:17 in the station downpour I swapped myself for "
    "Sari's 3-rib umbrella: after 214 storms of 'the cheap one,' she "
    "called me 'sturdy.' She got 8 dry ribs; you got her leak and my "
    "$12 sleeve. "
    "Fair trade."
)

GATE = (1, 280)


def render() -> str:
    if not GATE[0] <= len(EXCUSE) <= GATE[1]:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, gate is {GATE}")
    if "\n" in EXCUSE:
        raise ValueError("one line only")
    for figure in ("8:17", "3-rib", "214 storms", "$12 sleeve"):
        if figure not in EXCUSE:
            raise ValueError(f"precise figure {figure!r} must survive edits")
    return EXCUSE + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
