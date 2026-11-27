# news-image-20261126 — Sum up 26 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page — **THE WORLD, Thursday 26 November 2026** — summing up
the day's world news in a single 1024×1024 image: **37 stories across 9
regions** (Middle East, Europe, South-East Asia, North America, Africa,
East Asia, South America, Oceania, Global).

## The front page

- **3 hero stories:** Gaza strikes kill 10 and Iranian drones kill 2 Italians
  in Kuwait; Spain's Pablo Hernández de Cos picked as the next ECB president
  (the first Spaniard); the EU summit fails on the €1.78T budget and the
  €45B Ukraine loan.
- **16 mid stories (4–19):** Norse Atlantic suspends all flights, the Bangkok
  refinery blast, the Macy's parade that never happened, UK net migration
  crashing to 77,000, Ebola topping 12,000 cases in Congo, Kim Jong Un's
  nuclear vow, the Cairo tanker aftermath, Guinea-Bissau's delayed elections,
  the Slavyansk refinery fire, Houthi claims on Riyadh and Ras Tanura,
  Shenzhou-24's first full day of science, Sheinbaum vs the DEA, Depardieu's
  trial, Trump's GDP-data probe, the markets rebound, and Kushner on Gaza.
- **18 briefs (20–37)** and a **world map** whose numbered pins match the
  story numbers.
- **Stat strip** with Thursday 26 November closes only (Nikkei, Kospi,
  Hang Seng, Shanghai, ASX, Stoxx 600, DAX, FTSE 100, CAC 40, Brent);
  US markets were closed for Thanksgiving.
- **DATE CHECK box** listing 21 stories that look like 26 November news but
  are not (Shenzhou-24 launch 25 Nov, USTR tariffs 25 Nov, the Wall Street
  whipsaw 25 Nov, the Hormuz strikes 25 Nov, and more).

## How it is built

`draw.py` (kept outside this repository) renders `entry.png` with Pillow
from the story list in `SPEC.md`; `main.py` only copies the pre-rendered
image to `$MAKEFUN_OUTPUT_DIR` and byte-verifies the copy. `main.py` is
stdlib-only (os, shutil, sys) and never draws at grading time.

## Sources

AP, Reuters, ONS, CAPMAS, Sharecast. Every story happened or was first
reported on Thursday 26 November 2026; the DATE CHECK box records the
excluded near-misses with their true dates.
