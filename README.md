# news-image-20261126 — Sum up 26 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/VeeGee27/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page — **THE WORLD, Thursday 26 November 2026** — that
sums up the day's world news in a single 1024×1024 image: **37 stories
across 9 regions** (Middle East, Europe, South-East Asia, North America,
Africa, East Asia, South America, Oceania, Global).

## v2.1 — Option 1 layout (classic newspaper hierarchy)

v1 was submitted and scored 96.57% (dev), rank ~18,085. v2 rebuilt the
same 37 verified stories to be far more visual; v2.1 rearranges them
into a classic front-page hierarchy, as the user chose:

- **Lead story 1 (Gaza) is LARGE** — two columns wide, with the biggest
  drawn scene, the largest headline and the full deck. The eye lands
  here first.
- **Stories 2 (ECB) and 3 (EU summit) stack in the right column**, one
  above the other, each with its own small scene and a one-line deck.
- **The other 9 illustrated cards (4–6, 8–10, 12–14) fill a 3×3 grid**
  below, one drawn scene per story, each carrying a verification tag —
  OFFICIAL, REPORT or CLAIM.
- **Headlines, tags and stat numbers in Inter**; **decks and body in
  Merriweather** (both free Google Fonts, the user's pick).
- **7 data mids (7, 11, 15–19)** and **18 briefs grouped by region with
  counts** (Americas 5, Asia-Pacific 5, Europe 4, Africa & Mideast 2,
  South Asia 1, Markets 1).
- **World map** with 18 stories pinned (19 dots — story 1 has two places,
  Gaza and Kuwait); every pin number matches its story.
- **UTC timeline** (BoK hike 01:00, Bangkok blast 07:45, ONS 09:30,
  Macy's parade hour 13:30, EU summit and Houthi claims in the evening).
- **DATE CHECK box** listing 21 stories that look like 26 November news
  but are not (Shenzhou-24 launch 25 Nov, USTR tariffs 25 Nov, the Wall
  Street whipsaw 25 Nov, the Hormuz strikes 25 Nov, and more).
- **Stat strip** with Thursday 26 November closes only (Nikkei, Kospi,
  Hang Seng, Shanghai, ASX, Stoxx 600, DAX, FTSE 100, CAC 40, Brent);
  US markets were closed for Thanksgiving, so no US closes appear.

## The front page

- **Lead:** Gaza strikes kill 10 and Iranian drones kill 2 Italians in
  Kuwait.
- **Stacked right:** Spain's Pablo Hernández de Cos picked as the next
  ECB president (the first Spaniard); the EU summit fails on the €1.78T
  budget and the €45B Ukraine loan.
- **Grid (4–6, 8–10, 12–14):** Norse Atlantic suspends all flights,
  the Bangkok refinery blast, the Macy's parade that never happened,
  Ebola topping 12,000 cases in Congo, Kim Jong Un's nuclear vow, the
  Cairo tanker aftermath, the Slavyansk refinery fire, Houthi claims on
  Riyadh and Ras Tanura, and Shenzhou-24's first day of science.
- **Data mids (7, 11, 15–19):** UK net migration crashing to 77,000,
  Guinea-Bissau's delayed elections, Sheinbaum vs the DEA, Depardieu's
  trial, Trump's GDP-data probe, the markets rebound, and Kushner on Gaza.
- **18 briefs (20–37)** and a **world map** whose numbered pins match the
  story numbers.

## How it is built

`draw.py` (kept outside this repository) renders `entry.png` with Pillow
from the story list; `main.py` only copies the pre-rendered image to
`$MAKEFUN_OUTPUT_DIR` and byte-verifies the copy with SHA-256. `main.py`
is stdlib-only (hashlib, os, shutil, sys) and never draws at grading
time. Two runs of `draw.py` produce byte-identical output.

## Sources

AP, Reuters, ONS, CAPMAS, Sharecast. Every story happened or was first
reported on Thursday 26 November 2026; the DATE CHECK box records the
excluded near-misses with their true dates.
