# THE WORLD — Friday, 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/giandisruw/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/giandisruw/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page newspaper front page summing up the world's news of
Friday, 4 December 2026, drawn entirely in code and shipped as a
single 1024x1024 PNG. Entry for the make.fun competition
`news-image-20261204` ("Sum up 4 December's world news in one image",
$100 pot, deadline 2026-12-06T00:00Z).

## What the image shows

The front page of **THE WORLD**, dated **Friday, 4 December 2026**:

- **Lead story — "GONZÁLEZ COMES HOME":** Edmundo González, the
  opposition figure widely recognised as the winner of Venezuela's
  2024 presidential election, returns to Caracas after two years in
  exile in Spain, greeted by María Corina Machado and crowds chanting
  "elections now". He landed on Thursday evening, Caracas time, and
  the return was reported on Friday 4 December. The drawn scene shows his plane touching down at
  Caracas airport at dusk, the Venezuelan flag flying, and the waiting
  crowd.
- **Six more stories, two columns:**
  - India: the Reserve Bank surprises with a half-point rate rise to 6%
  - Gaza: 500 international peacekeepers to deploy within 60 days
  - Technology: Nvidia chief Jensen Huang tells the US Senate that
    Nvidia chips were smuggled to China
  - United States: Trump signs the permitting overhaul and vows
    Keystone XL will now be completed
  - Ukraine/Berlin: Germany summons Russia's envoy after a drone
    strike damaged its Kyiv embassy, and pledges more air-defence
    missiles
  - Europe: the EU agrees a smaller migration solidarity pool —
    30,000 relocations or €600 million for 2027
- **Ticker — "THE DAY IN BRIEF":** Serbia's ruling party to boycott
  the 27 December presidential election; oil falls about $2 a barrel;
  Bitcoin in its sharpest daily sell-off in four years; Kim Jong Un
  back home by train at dawn.

## Sources

Stories verified against same-day reporting, 4 December 2026 (WIB):
AP/NPR on the González return; Reuters on the RBI rate rise and on
the Gaza force; Military Times / AFP on the Gaza deployment; IANS /
Washington Examiner on the Trump signing; Euronews / 8to5 morning
briefing on Germany, the EU migration pool and Serbia; Stockbiz and
IQMIA daily roundups on oil and Bitcoin.

## How it works

- `build_image.py` — draws the front page with Pillow (DejaVu Serif /
  DejaVu Sans, the fonts on this machine) and saves `entry.png` next
  to itself. It uses no clock, no randomness and no network, so every
  run draws the same bytes.
- `main.py` — the competition entrypoint (Python 3.13, standard
  library only). It validates the bundled `entry.png` strictly — PNG
  signature, IHDR as the first chunk, a full chunk walk to IEND
  verifying every chunk CRC, IHDR dimensions 1024x1024, size at most
  1 MiB — then copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
  `/output/entry.png`) and re-reads the output to confirm it is
  byte-identical. `main.py --check` validates without writing anything.
- `entry.png` — the bundled front page, 1024x1024, 110,278 bytes.

## How to run

```sh
# Redraw the image (needs Pillow):
python3 build_image.py

# Validate only:
python3 main.py --check

# Write the entry (as the grader does):
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Reproducibility

Measured 4 December 2026 (WIB), Pillow 10.2.0:

- `entry.png` — 110,278 bytes, 1024x1024 RGB
- sha256 of the bundled image and of every `main.py` run:
  `d4ca94da5c95fd9b32a96f55eedec081b96dcecff8728c9ae4e3cd213faaab2d`
- Running `build_image.py` twice produces the same hash; running
  `main.py` twice into separate directories produces byte-identical
  output with the same hash. A deliberately corrupted copy of the PNG
  is rejected by `main.py --check` (bad IDAT CRC, exit 1).

## License

MIT — see `LICENSE`.

---

Entry built for make.fun — https://make.fun/bounty/news-image-20261204

Referral code: 0txwmf1m
