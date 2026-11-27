# news-image-20261126 — Sum up 26 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page — **THE WORLD, Thursday 26 November 2026** — that
sums up the day's world news in a single 1024×1024 image: **37 stories
across 9 regions** (Middle East 4, Europe 10, SE Asia 1, Americas 8,
Africa 4, Asia-Pacific 7, South Asia 1, Markets 1, Global 1).

## v2.2 — news-27 v1.3 structure, classic-newspaper card layout kept

v2.1 was submitted (dev 96.19%, rank 19,750 provisional). v2.2 keeps its
Option 1 card layout exactly and rebuilds the top of the page the way
the top news-27 entries do, with the same 37 verified stories — no new
stories, no changed facts:

- **HUGE serif masthead date** — "THURSDAY 26 NOVEMBER 2026" in
  Merriweather Bold (731 px of ink), the single most dominant element,
  with "THE WORLD" as a small gold brand line above it.
- **Red italic sub-headline** naming the 3 top stories: Gaza strikes
  kill 10 · EU summit fails on €1.78T · Asia rallies as US shuts.
- **Region chips with counts** under the masthead (Middle East 4,
  Europe 10, SE Asia 1, Americas 8, Africa 4, Asia-Pacific 7,
  South Asia 1, Markets 1, Global 1 — summing to 37).
- **THE DAY IN NUMBERS strip**: 10 killed in Gaza · €1.78T EU budget ·
  57,499 Nikkei close · $96.57 Brent · 12,021 Ebola cases ·
  77,000 UK net migration.
- **13 illustrated cards** (was 12): UK net migration (#7) is promoted
  to a full card with a to-scale bar chart (2023 ~1m → 2025 204,000 →
  2026 77,000) in the MORE ON THE DAY band, beside the 6 remaining
  data mids (11, 15–19) and a WHY IT MATTERS line.
- **Lead story 1 is Gaza only** — "GAZA STRIKES KILL 10", with the
  hospital-officials attribution in the deck. Kuwait's facts move to
  brief #37 ("Kuwait downs Iranian drones; debris kills 2 Italians,
  injures 2."); Egypt's road-death fact (5,829 in 2025, +10.8%) moves
  into card 10's deck. Numbers 1–37 each appear exactly once.
- **Headlines, tags and stat numbers in Inter**; **decks and body in
  Merriweather** (both free Google Fonts, the user's pick); the red
  sub-headline in Liberation Serif Italic.
- **18 briefs grouped by region with counts** (Americas 5, Asia-Pacific
  5, Europe 4, Africa & Mideast 2, South Asia 1, Markets 1), shortened
  to one line each except #37.
- **World map** with 18 stories pinned (19 dots — story 1 has two
  places, Gaza and Kuwait); every pin number matches its story.
- **UTC timeline** (BoK hike 01:00, Bangkok blast 07:45, ONS 09:30,
  Macy's parade hour 13:30, EU summit and Houthi claims in the evening).
- **DATE CHECK box** listing 21 stories that look like 26 November news
  but are not (Shenzhou-24 launch 25 Nov, USTR tariffs 25 Nov, the Wall
  Street whipsaw 25 Nov, the Hormuz strikes 25 Nov, and more).
- **Stat strip** with Thursday 26 November closes only (Nikkei, Kospi,
  Hang Seng, Shanghai, ASX, Stoxx 600, DAX, FTSE 100, CAC 40, Brent);
  US markets were closed for Thanksgiving, so no US closes appear.

## The front page

- **Lead:** Gaza strikes kill 10 (Hamas official Khaled Abu Nada among
  them, third straight night despite the year-old ceasefire).
- **Stacked right:** Spain's Pablo Hernández de Cos picked as the next
  ECB president (the first Spaniard); the EU summit fails on the €1.78T
  budget and the €45B Ukraine loan.
- **Grid (4–6, 8–10, 12–14):** Norse Atlantic suspends all flights,
  the Bangkok refinery blast, the Macy's parade that never happened,
  Ebola topping 12,000 cases in Congo, Kim Jong Un's nuclear vow, the
  Cairo tanker aftermath (plus Egypt's 5,829 road deaths in 2025), the
  Slavyansk refinery fire, Houthi claims on Riyadh and Ras Tanura, and
  Shenzhou-24's first day of science.
- **More on the day (#7, 11, 15–19):** UK net migration crashing to
  77,000 (illustrated), Guinea-Bissau's delayed elections, Sheinbaum vs
  the DEA, Depardieu's trial, Trump's GDP-data probe, the markets
  rebound, and Kushner on Gaza.
- **18 briefs (20–37)** and a **world map** whose numbered pins match
  the story numbers.

## How it is built

`draw.py` (kept outside this repository) renders `entry.png` with Pillow
from the story list; `main.py` only copies the pre-rendered image to
`$MAKEFUN_OUTPUT_DIR` and byte-verifies the copy with SHA-256. `main.py`
is stdlib-only (hashlib, os, shutil, struct, sys), checks the PNG
signature and 1024×1024 IHDR dimensions plus the 1 MiB limit, and never
draws at grading time. Two runs of `draw.py` produce byte-identical
output.

## Sources

AP, Reuters, ONS, CAPMAS, Sharecast. Every story happened or was first
reported on Thursday 26 November 2026; the DATE CHECK box records the
excluded near-misses with their true dates.
