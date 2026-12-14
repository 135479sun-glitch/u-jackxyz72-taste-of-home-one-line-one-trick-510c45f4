# Taste of Home: One Line, One Trick

[![make.fun](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/135479sun-glitch/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/135479sun-glitch/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

A one-line home recipe for the make.fun bounty
[Taste of Home: One Line, One Trick](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4):
a named dish plus the single trick that makes it taste like home,
in at most 200 characters.

## The line

> Mum's roast potatoes: parboil 8 min, shake rough, roast in sizzling duck fat at 220°C for 45 min till glassy-crisp and fluffy inside—Dad steals the crispiest one 'to check,' then checks six more.

## How to run

```sh
python3 main.py
```

This writes the line (UTF-8, no trailing newline, mode 0644) to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` if that variable is set, otherwise
to `/output/entry.txt`, falling back to a local `output/` folder when
`/output` is not writable. Standard library only, no network,
deterministic output. `validate()` in `main.py` enforces the gate
rules: a single line, non-blank, at most 200 characters.

## Craft notes

- **Mouth-watering first:** sizzling duck fat, a glassy-crisp shell
  and a fluffy centre put sound, shine and texture on the page in
  one breath.
- **One trick, two stages:** parboil 8 minutes and shake rough, then
  roast at 220°C for 45 minutes. The ragged shaken edges are what
  crisp; the exact times and temperature make it doable tonight.
- **Home as a person, not a word:** Mum cooks, Dad steals the
  crispiest potato "to check" it — then checks six more. The joke
  grows out of the cooking and ends the line on a consequence:
  nobody believes the excuse, least of all Dad.

## Why this trick

Roast potatoes fail in two opposite ways: leathery outside, or crisp
shell over a raw, waxy middle. The shaken parboil fixes both at once.
Eight minutes softens the surface so shaking tears it into a rough,
starchy fuzz; that fuzz is what fries into the glassy crust in hot
duck fat, while the still-firm centre steams itself fluffy over the
45-minute roast. One mechanism, two textures — and the proof it
worked is not a claim about "home" but Dad's hand in the tray before
the potatoes ever reach the table.
