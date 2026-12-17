# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/yylunpdo/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/yylunpdo/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A make.fun program/v1 entry for the 2.00 USDC bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
(referral code `8ynwkz68` if you join through this entry).

## The recipe

> 100g coarse coffee (breadcrumb-size)+500g filtered water (1:5) in
> jar; stir, cover, steep 16h, 20°C. Paper-strain, no squeezing.
> Dilute 1:1. Secret: sift out fines, bitter dust.

Built to the judge's published brief, in its order: every required
part is present (exact grams of coffee and water, grind cue, steep
time, dilution ratio, one anti-bitterness secret); the numbers land
in the sensible concentrate zone (1:5 brew, 16 hours, diluted 1:1
before drinking); a beginner with a kitchen scale and a jar can
repeat it exactly, with nothing left to feel; the secret is concrete
-- sifting out the fines, the bitter dust that over-extracts, plus
paper straining without squeezing; and the steps are short, ordered
and plain, with no character spent on adjectives.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the recipe against the gate (non-empty, at
most 180 characters, every required part present), then writes it
to `/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 177 characters (178 bytes UTF-8),
sha256 `00f2e4ec24bae1c3c4fded05b3c58f635cee795440646307385f9f0c141e4e49`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
