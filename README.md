[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/hakeno337/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/hakeno337/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# THE DAILY GLOBE — Saturday 5 December 2026

One image that sums up the world's news of **Saturday 5 December 2026**:
38 stories, each dated that day, with the source outlet named on every
story — three illustrated lead panels (Fort Hood execution cleared, Kyiv
strikes kill 25, hostages seized at Pakistan's Reko Diq mine), a
big-number stat strip, a world map with 12 numbered pins, and a DATE
CHECK box naming the other days' news that was left out.

## How it is built

`draw.py` draws `entry.png` (1024×1024, Pillow, no network) from the
story list in `RESEARCH.md`. `main.py` (Python 3 stdlib only) copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and validates it:
PNG, 1024×1024, at most 1 MiB. The copy is byte-identical on every run.

```sh
python3 draw.py            # regenerate entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `entry.png` — the entry image (1024×1024)
- `draw.py` — the drawing program (all artwork and text laid out by hand)
- `main.py` — the entrypoint: copies and validates `entry.png`
- `RESEARCH.md` — the 38 stories, their sources, and the wire-read time
- `LICENSE` — MIT

## Competition

[news-image-20261205 on make.fun](https://make.fun/bounty/news-image-20261205)
— "Sum up 5 December's world news in one image". $100 pool, 50 paid
places (1st $20). Deadline 7 December 2026, 00:00 UTC.
