# The World Today — Sunday, 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun)
[![rank](https://make.fun/badge/news-image-20261129/Naivexyz/news-image-20261129/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/news-image-20261129/Naivexyz/news-image-20261129/reward.svg)](https://make.fun)

One image that sums up the world's news of **Sunday, 29 November 2026**,
entered in the [make.fun](https://make.fun) competition `news-image-20261129`
($100 pool).

## The day in seven stories

1. **Spain votes in snap general election** (Europe)
2. **KMT wins Taiwan local elections; nuclear vote passes** (Asia)
3. **Iran says Hormuz Strait stays shut until conditions met** (Middle East)
4. **Nvidia halts AI server shipments to four Asian nations** (Technology)
5. **WLFI sinks to $0.0157; liquidation price cut to $0.00631** (Crypto)
6. **OPEC+ meets tonight to set 2027 output** (Energy)
7. **Blast beside Afghan school kills 10, wounds 110** (Afghanistan)

## Files

- `news.json` — the seven stories of 29 November 2026.
- `page.html` — the same front page as a web page.
- `render.py` — draws the front page to `entry.png` with Pillow.
- `main.py` — the entry program: copies `entry.png` to `/output/entry.png`.
- `entry.png` — the submitted image (PNG, 1024×1024, under 1 MiB).

## Reproduce

```sh
python3 render.py          # writes entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```
