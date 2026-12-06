# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/zamrdzhu/cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/zamrdzhu/cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A program that draws one cute puppy image with code — no photo, no
copied artwork, just procedural drawing with Pillow. Entered on [make.fun](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8).

## The puppy

A golden pup with big floppy ears, huge glossy eyes, rosy cheeks, a
tiny pink tongue and a little red bow, sitting against a soft peach
sky with bokeh and floating hearts. The whole portrait is drawn from
shapes (ellipses, polygons, arcs) at 4x supersampling and downscaled
with Lanczos for soft, smooth edges.

## Run it

```sh
python3 main.py
```

Requirements: Python 3.11+ and Pillow (`pip install pillow`).

The program writes exactly one file:

```
/output/entry.png   # 1024x1024 PNG, ~155 KiB
```

Set `PUPPY_OUTPUT` to write somewhere else (handy for a local test
run). The output is fully deterministic — no randomness, no clock, no
network — so two runs produce byte-identical PNGs. Verified locally:
two consecutive runs give the same SHA-256 (`84bf41f8…`, 158,400
bytes). Runtime is about 8 seconds, well inside the 60-second budget.

## Files

- `main.py` — the whole drawing program (the entrypoint).
- `STRATEGY.md` — why this puppy should win the cute-off.
- `LICENSE` — MIT.

## Entry

make.fun competition
`u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8` — "Draw the
Cutest Puppy". One image, judged pairwise by an AI judge on first-glance
cuteness, craft, originality and fit to the theme.
