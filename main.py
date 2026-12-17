#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Pure standard library. Writes one cold brew concentrate recipe
(at most 180 characters) to /output/entry.txt.

The recipe is built to the judge's published order: exact grams of
coffee and water with the 1:5 concentrate ratio stated, a concrete
grind cue (breadcrumb-size), an exact steep (16h at 20 degrees C),
paper straining, a 1:1 dilution, and one concrete anti-bitterness
secret -- sift out the fines, the bitter dust that over-extracts.
Every number is exact so a beginner with a kitchen scale and a jar
gets the same cup twice; no character is spent on adjectives.
"""

import os

RECIPE = (
    "100g coarse coffee (breadcrumb-size)+500g filtered water (1:5) "
    "in jar; stir, cover, steep 16h, 20°C. Paper-strain, no "
    "squeezing. Dilute 1:1. Secret: sift out fines, bitter dust."
)

# Every part the brief demands, checked before anything is written:
# exact grams, ratio, grind cue, steep, dilution, bitterness secret.
REQUIRED_PARTS = (
    "100g",
    "500g",
    "1:5",
    "breadcrumb-size",
    "16h",
    "Dilute 1:1",
    "Secret:",
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"recipe is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    missing = [part for part in REQUIRED_PARTS if part not in text]
    if missing:
        raise ValueError(f"recipe is missing required parts: {missing}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
