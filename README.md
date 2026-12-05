# The World in One Day — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/duckeylong/news-image-20261204-01/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/duckeylong/news-image-20261204-01/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [news-image-20261204 bounty on make.fun](https://make.fun/bounty/news-image-20261204).

A one-image summary of Friday 4 December 2026's world news: **35 stories** (13 featured + 22 briefs) from six continents, drawn programmatically with PIL — exact text, zero garbled-text risk.

## The image

The broadsheet template the day's top entries converged on, with the count and the stories improved:

- **Masthead** — "THE WORLD IN ONE DAY", Friday 4 December 2026, 35 stories, six continents.
- **Ticker** — the day's headlines in one red line.
- **Friday in Numbers** — 13 (Kyiv mourning), 6.00% (India repo rate), −5.01% (Kospi), −6,000 (US payrolls), 41.7°C (Sydney heat), <$50,000 (Bitcoin).
- **Featured 1–13** — three large cards (Kyiv mourns 13 killed; India hikes rates to 6.00%; three tankers hit mines in Hormuz) with a "WHY IT MATTERS" line, then ten smaller cards. Every card has a flat drawn illustration, a category label, a bold serif headline, a deck, a source line, and a verification pill (CONFIRMED / OFFICIAL / CLAIM).
- **Where It Happened** — a world map with red numbered pins 1–13.
- **Also on Friday 4 December** — briefs 14–35, one line each.
- **Date Check — Not 4 Dec** — stories seen in 4 Dec feeds but dated earlier, excluded from the count.

## What is improved over the day's top entries

1. **Exact count, 35 stories.** The header says 35, the featured cards are numbered 1–13, the briefs 14–35. No mismatch (one top entry claimed 29 while showing 32).
2. **Bitcoin featured at #4.** The top entries all missed the day's biggest markets story: Bitcoin fell below $50,000 for the first time since August 2024 on an NSA quantum-cryptography warning.
3. **Correct Kospi.** −5.01% (Kospi fell 276.72 points to 5,241.55, ending a six-day rally; Samsung −6.07%, SK Hynix −6.28%). The #1 entry's "+21% Kospi" is wrong for 4 December.
4. **Stories the top entries missed**, in the briefs: WMO super El Niño persisting into 2027; Ethiopia's constitutional amendment; India's parliament bills (Lok Sabha to 850 seats, 33% women's reservation); the EU's €1.8bn for Ukraine air defence; the OECD lifting 2026 global growth to 3.2%; Canada dropping its 2030 emissions target; The Gambia's vote; 2,800 Gaza shelters flooded or damaged; the Sarov nuclear-centre fire (5 killed); the Abby Choi verdict; rising Nepal flood deaths.
5. **Cleaner hierarchy** — larger headlines, more space between the numbers and their labels, and no text smaller than needed.

## Files

- `entry.png` — the image (JPEG, 1024×1024, ≤1 MiB). The name stays `entry.png` even though the bytes are JPEG, as the rules allow.
- `main.py` — Python 3.13, standard library only. Copies the bundled `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), with a JPEG magic-bytes check before copying and a size + sha256 verification after. Both runs write the same bytes.
- `LICENSE` — MIT.

## How it was made

The image is drawn with PIL (Python) from a 1600×1600 master, downscaled to 1024×1024. Every illustration is a flat vector-style drawing (church and candles for Kyiv, bank for India, burning tanker for Hormuz, a ₿ coin for Bitcoin, a falling chart for the Kospi, a train for Kim, and so on) and the world map is drawn from simplified continent polygons with numbered pins. No AI image generator was used for any text.
