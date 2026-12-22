#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by J'adore Recipe, 22 December.

A beginner recipe from J'adore's public notes: grams for one
small bottle, base to heart to top, maceration, patch test.
The whole entry is the one text below, under 900 characters.
"""
import os

# Second pass: rechecked every named note against the brief
# and the total against 900; base, heart, top order is explicit.
TEXT = (
    "Inspired-by kitchen perfume, 10 g batch. Base first: musk "
    "0.8 g, vanilla absolute 0.7 g, cedarwood 0.5 g, blackberry "
    "tincture 0.5 g in perfumer's alcohol 3.5 g. Heart next: "
    "jasmine absolute 0.8 g, tuberose 0.6 g, rose absolute 0.5 g, "
    "lily-of-the-valley accord 0.4 g, freesia accord 0.3 g, "
    "orchid accord 0.2 g, plum tincture 0.3 g, violet leaf 0.2 g. "
    "Top last: pear tincture 0.3 g, melon accord 0.2 g, magnolia "
    "0.3 g, peach tincture 0.3 g, mandarin oil 0.3 g, bergamot "
    "oil 0.3 g. Warm absolutes until pourable, never boiling; "
    "add base to alcohol, swirl, then heart, then top so fruit "
    "stays bright. Cap, label with the date, macerate 3 weeks in "
    "a dark cupboard, shaking every 2-3 days, rest one week, "
    "decant. Patch test: one drop on the inner forearm, wait 24 "
    "hours, stop if red or itchy; keep off broken skin, away from "
    "eyes, never ingest. Bright fruit over a jasmine-rose heart "
    "on a soft musky base."
)

# Entry cap is 900 characters including the newline.
assert len(TEXT) + 1 <= 900
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
