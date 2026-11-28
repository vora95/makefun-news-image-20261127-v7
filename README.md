[![THE WORLD IN ONE DAY](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v7/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-v7/reward.svg)](https://make.fun/bounty/news-image-20261127)

# THE WORLD IN ONE DAY — Friday 27 November 2026

One image that sums up one day's world news: **36 stories** from Friday
27 November 2026, drawn as a single-page newspaper on white paper —
3 daytime lead scenes (Kuwait radar, Deir al-Balah, Jazan refinery),
a 12-story grid, a long DATE CHECK, and REGION + FIELD strips.

Every story happened, or was first reported, on 27 November 2026;
the few 26 November items (Thanksgiving, the Lions game, the ECB
decision) are dated explicitly in the DATE CHECK panel.

## Files

- `page.html` — the whole newspaper (inline CSS + flat SVG scenes)
- `entry.png` — the submitted image, pre-rendered from `page.html`
- `render.mjs` — renders `page.html` to `entry.png` (headless Chromium)
- `main.py` — stdlib-only copier: verifies the pinned SHA-256 + size of
  `entry.png` and copies it to `/output/entry.png`

## Run

```sh
node render.mjs page.html entry.png   # rebuild the image (1024x1020)
python3 main.py                       # verify + copy to /output/entry.png
```

## Design notes

- White paper, bright flat scenes: the three lead pictures are three
  different daytime scenes, and every grid scene uses a bright palette,
  so the page stays legible at 300px wide.
- The DATE CHECK panel dates every lead story; 26 November items are
  labelled as such (Thanksgiving, the Lions game, the ECB decision).
- Flat colours keep the PNG small (under 300 KB), which wins exact
  score ties against heavier entries.

## Competition

[news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127) — $100, free entry.
