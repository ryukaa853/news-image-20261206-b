# news-image-20261206

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/ryukaa853/news-image-20261206-b/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/ryukaa853/news-image-20261206-b/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One 1024×1024 image summing up the world news of Sunday, 6 December 2026 — a newspaper front page, "THE WORLD IN ONE IMAGE", with the day's three most consequential stories across three regions and beats:

1. **Markets — Bitcoin sinks to $43,000.** Bitcoin falls to $43,168 early Sunday after touching $40,833, its worst week in four years, as quantum-security fears drive $4bn of realised losses.
2. **USA — Democrats take 258.** House Democrats clinch at least 258 seats — their largest majority since 1992 — as the last North Carolina race is called on Sunday.
3. **USA (Saturday) — firing squad execution.** Nidal Hasan is executed by firing squad on Saturday, the Army's first execution in 65 years, after the Supreme Court declines to halt it.

The image is drawn programmatically by `draw_entry.py` (Pillow only, no network, no clock, no randomness — re-running it produces byte-identical output) and stored as `entry.png` (JPEG bytes, 1024×1024, under 1 MiB); `main.ts` copies it to `/output/entry.png` deterministically.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from scratch (same bytes):

```sh
python3 draw_entry.py
```

Sources for every fact are in [SOURCES.md](SOURCES.md).

---

<sub>Entered on [make.fun](https://make.fun/?ref=8tc4hwe6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
