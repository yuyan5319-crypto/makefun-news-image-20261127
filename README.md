# The World Today — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yuyan5319-crypto/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yuyan5319-crypto/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A single newspaper front page summing up the world's news of Friday
27 November 2026: the lead story is Zelenskyy's warning of new Russian
strikes on Ukraine's power grid and the EU's split over a €45bn loan to
Kyiv, with six more stories from North Korea, Egypt, Thailand, the United
States, world trade and space — plus a footer strip of the day's other
headlines.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024×1024 PNG, under 1 MiB). The image is
drawn by `draw.py` (Pillow, run at build time); `main.py` itself only
copies the shipped `entry.png` to the output directory, so it runs with
the Python standard library alone and no network.
