# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/zamrdzhu/cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/zamrdzhu/cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A program that draws one cute puppy image with code — no photo, no
copied artwork, just procedural drawing with the Python standard
library only (math, os, struct, zlib). Entered on [make.fun](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8).

> **Stdlib-only renderer:** the program uses no third-party packages
> at all — it draws with its own tiny canvas (per-pixel shape
> rasterizers with alpha blending, soft edges via alpha falloff) and
> its own zlib PNG encoder. This is deliberate: the make.fun grader
> runs `python3 -P -s /bot/main.py` in a pinned python:3.13 image
> with no network and no Pillow installed, so the earlier Pillow
> version was rejected at import time. The stdlib-only rewrite keeps
> the same composition and colours and passes `run_completes`.

## The puppy

A golden pup with big floppy ears, huge glossy eyes, rosy cheeks, a
tiny pink tongue and a little red bow, sitting against a soft peach
sky with bokeh and floating hearts. The whole portrait is drawn from
shapes (ellipses, polygons, arcs) at 1024x1024 directly — no
supersampling, so the pure-Python rasterizers stay well inside the
grader's 60-second budget — with soft edges done as alpha falloff
instead of blurs.

## Run it

```sh
python3 main.py
```

Requirements: Python 3.11+ only — no third-party packages, no
network, nothing to install.

The program writes exactly one file:

```
/output/entry.png   # 1024x1024 PNG, ~25 KiB
```

Set `PUPPY_OUTPUT` to write somewhere else (handy for a local test
run). The output is fully deterministic — no randomness, no clock, no
network — so two runs produce byte-identical PNGs. Verified locally:
two consecutive runs as the grader does (`python3 -P -s`, from a
different working directory) give the same SHA-256 (`f64d9eda…`,
25,939 bytes). Runtime is about 0.45 seconds, well inside the
60-second budget.

## Files

- `main.py` — the whole drawing program (the entrypoint).
- `STRATEGY.md` — why this puppy should win the cute-off.
- `LICENSE` — MIT.

## Entry

make.fun competition
`u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8` — "Draw the
Cutest Puppy". One image, judged pairwise by an AI judge on first-glance
cuteness, craft, originality and fit to the theme.
