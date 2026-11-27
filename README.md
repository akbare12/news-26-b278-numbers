# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b278-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b278-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up world news on **Thursday 26 November 2026** — 36 stories, built for the [news-image-20261126](https://make.fun/bounty/news-image-20261126) bounty on make.fun.

## The day in one line

Three stories lead the page: the **Macy's 100th Thanksgiving Parade postponed by storm** (the first weather postponement in parade history), **India marking 18 years since the 26/11 Mumbai attacks** (166 killed in 2008), and **Gukesh drawing Game 3 of the World Championship in 60 moves** (match level 1.5-1.5).

## What is on the page

- Giant serif dateline: **Thursday 26 November 2026**
- A strip of 6 big numbers: 100th · 166 · 18 yrs · $94.61 · 14 · 9
- Region bar (N. America 5 · Europe 3 · Middle East 2 · Asia 2 · Africa 1) and a **THE DAY IN UTC** strip with 7 timestamps
- 3 hero columns with art above the headline, each with WHY IT MATTERS and its source line
- 13 story cards, every one with its own drawn scene, source line, and a C / R / CL confidence tag
- A dotted tan world map with numbered pins on the right cities (Cologne, Kyiv, Gaza, Bogor, Mumbai, New York, Cologny…)
- ALSO: 20 more stories, each tagged C / R / CL
- **DATE CHECK** (red box): stories deliberately left out because they happened on other days — Shenzhou-24 (25 Nov), Cairo tanker blast (25 Nov), Huawei verdict (24 Nov), Australia–Solomon pact (25 Nov), Belgium general strike (23 Nov)
- **HOW SURE** legend: C = confirmed (2+ outlets), R = reported (1 outlet), CL = claim (one side, unverified)

## How it is built

- `gen.py` renders `entry.png` (1024×1024) with Pillow at build time. It asserts the page layout (36 distinct stories, no banned phrases, title font largest, every card with art, pins on the right cities) before saving.
- `main.py` is stdlib-only (`os` + `shutil`): it copies `entry.png` into `MAKEFUN_OUTPUT_DIR` with mode 0644 so any user can read it.
- Run: `python3 gen.py && python3 main.py`

## Sources

Reuters, AP, AFP, BBC, CNN, ONS, KCNA, Chess.com, FIDE, NPR, UKMTO, Tasnim. All stories are dated Thursday 26 November 2026 unless marked otherwise.
